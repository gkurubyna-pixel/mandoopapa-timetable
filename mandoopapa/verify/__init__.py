"""만두파파 시간표 결과 독립 검증기.

엔진(`mandu`, `legacy`)을 전혀 import 하지 않고, .manduy 파일에 담긴
입력(교과표·이동수업표·고정배치표)과 결과 xlsx를 직접 대조한다.

HARD 위반(H*)은 검증 실패, 보고 항목(report)은 참고용이다.
"""

import base64
import io
import json
import re
from collections import Counter, defaultdict
from openpyxl import load_workbook

DAYS = ('월', '화', '수', '목', '금')
_SLOT = re.compile(r'^([월화수목금])\s*(\d+)교시$')
_LESSON = re.compile(r'^(.+)\(([^()]*)\)$')
_TSHIFT = re.compile(r'^(\d+)\s*-\s*(\d+)\s+(.+)$')


def _book(data_b85):
    """b85 문자열 -> openpyxl Workbook (빈 문자열이면 None)."""
    if not data_b85:
        return None
    return load_workbook(io.BytesIO(base64.b85decode(data_b85)))


def _slots(ws):
    """시트 1행에서 '월 3교시' 형태 열을 찾아 [(col, 요일, 교시)] 반환."""
    out = []
    for row in ws.iter_rows(min_row=1, max_row=1, values_only=True):
        for i, v in enumerate(row):
            if isinstance(v, str):
                m = _SLOT.match(v.strip())
                if m:
                    out.append((i, m.group(1), int(m.group(2))))
    return out


def _cellmap(ws):
    """반시간표류 시트 -> {학급: {(요일,교시): 문자열값}} (빈 칸은 제외)."""
    slots = _slots(ws)
    table = {}
    for row in ws.iter_rows(min_row=2, values_only=True):
        cls = row[0] if row else None
        if not isinstance(cls, str) or '-' not in cls:
            continue
        cells = {}
        for i, day, per in slots:
            v = row[i] if i < len(row) else None
            if v is not None and str(v).strip() != '':
                cells[(day, per)] = str(v).strip()
        table[cls.strip()] = cells
    return table


def _input_subjects(wb):
    """교과표 통합. [(학년, 과목, 학점, 반, 이동여부, [교사])] 반환."""
    rows = []
    for ws in wb.worksheets:
        head = next(ws.iter_rows(min_row=1, max_row=1, values_only=True))
        head = list(head) + [None] * 8
        if head[0] != '학년' or head[2] != '과목' or head[5] != '이동수업':
            continue
        for r in ws.iter_rows(min_row=2, values_only=True):
            r = list(r) + [None] * 8
            if r[0] is None or r[2] is None or r[4] is None:
                continue
            teachers = [str(r[i]).strip() for i in range(6, len(r), 2)
                        if i < len(r) and r[i]]
            moving = str(r[5]).strip() if r[5] else ''
            rows.append((int(r[0]), str(r[2]).strip(), int(r[3] or 0),
                         int(r[4]), moving, teachers))
    return rows


def _moving_codes(wb):
    """이동수업 시트 -> {코드: {학년, 학점, 참여반, [교사]}}."""
    codes = {}
    if '이동수업' not in wb.sheetnames:
        return codes
    for r in wb['이동수업'].iter_rows(min_row=2, values_only=True):
        r = list(r) + [None] * 8
        if r[0] is None or r[2] is None:
            continue
        classes = [int(x) for x in str(r[3]).replace(' ', '').split(',') if x]
        teachers = [str(x).strip() for x in r[4:] if x]
        codes[str(r[2]).strip()] = {
            'grade': int(r[0]), 'credit': int(r[1] or 0),
            'classes': classes, 'teachers': teachers}
    return codes


def _teachers_in(text):
    return [x.strip() for x in re.split(r'[,·/]', text) if x.strip()]


def _verify_term(t, term_id):
    out = {'checked': False, 'violations': [], 'report': {}, 'engine_verdict': ''}
    res = _book(t.get('result_bytes'))
    if res is None:
        out['note'] = '결과 없음'
        return out
    viol = out['violations']

    def add(code, where, detail):
        viol.append({'code': code, 'term': term_id,
                     'where': where, 'detail': detail})

    inp_wb = _book(t.get('subjects'))
    codes = _moving_codes(inp_wb) if inp_wb else {}
    gp_all = t.get('grade_periods') or {}
    ct = _cellmap(res['반시간표']) if '반시간표' in res.sheetnames else {}
    if not ct:
        out['note'] = '결과에 반시간표 시트가 없습니다.'
        return out

    # 결과 칸 분류: 일반수업 / 이동코드 / 창체 / 알 수 없음
    normal = []   # (학급, 요일, 교시, 과목, [교사])
    for cls, cells in ct.items():
        try:
            grade = int(cls.split('-')[0])
        except (ValueError, IndexError):
            continue
        gp = gp_all.get(str(grade), {})
        for (day, per), v in sorted(cells.items()):
            if gp and day in gp and per > gp[day]:       # H5 교시 범위
                add('H5', f'{day} {per}교시',
                    f'{cls}: 학년 교시 한도({gp[day]}) 초과 배치 ({v})')
            if v == '창체':
                continue
            if v in codes:
                continue
            m = _LESSON.match(v)
            if m:
                normal.append((cls, day, per, m.group(1).strip(),
                               _teachers_in(m.group(2))))
            else:
                add('H2', f'{day} {per}교시',
                    f'{cls}: 알 수 없는 배치 ({v})')

    # H1 교사 중복 (일반수업 + 이동코드는 슬롯당 1회만 집계)
    usage = defaultdict(list)  # (교사, 요일, 교시) -> [무엇]
    for cls, day, per, subject, teachers in normal:
        for name in teachers:
            usage[(name, day, per)].append(f'{cls} {subject}')
    code_slots = defaultdict(lambda: defaultdict(set))  # 코드 -> 슬롯 -> 학급들
    for cls, cells in ct.items():
        for (day, per), v in cells.items():
            if v in codes:
                code_slots[v][(day, per)].add(cls)
    for code in codes:
        for (day, per) in code_slots[code]:
            for name in codes[code]['teachers']:
                usage[(name, day, per)].append(f'이동 {code}')
    for (name, day, per), what in sorted(usage.items()):
        if len(what) > 1:
            add('H1', f'{day} {per}교시', f'{name} 교사 중복: ' + ', '.join(what))

    # H2 이동코드 무결성
    for code, info in codes.items():
        participants = {f"{info['grade']}-{c}" for c in info['classes']}
        for (day, per), clss in sorted(code_slots[code].items()):
            wrong = clss - participants
            missing = participants - clss
            if wrong:
                add('H2', f'{day} {per}교시',
                    f'{code}: 참여하지 않는 학급에 배치 (' +
                    ', '.join(sorted(wrong)) + ')')
            if missing:
                add('H2', f'{day} {per}교시',
                    f'{code}: 참여 학급 누락 (' + ', '.join(sorted(missing)) + ')')
        if len(code_slots[code]) != info['credit']:
            add('H2', '-', f'{code}: 배치 시수 {len(code_slots[code])}'
                          f'≠ 학점 {info["credit"]}')

    # H3 학급별 시수·교사 (입력의 일반(비이동) 행만)
    inp = {}  # (학급, 과목) -> [학점, {교사}]
    for grade, subject, credit, cls, moving, teachers in _input_subjects(inp_wb):
        if moving:
            continue
        key = (f'{grade}-{cls}', subject)
        inp.setdefault(key, [credit, set()])
        inp[key][0] += 0
        inp[key][1].update(teachers)
    got = Counter((cls, subject) for cls, _, _, subject, _ in normal)
    for key, (credit, tset) in inp.items():
        if got.pop(key, 0) != credit:
            add('H3', key[0], f'시수 불일치: {key[1]} '
                              f'{got.get(key, 0)}시간 ≠ 학점 {credit}시간')
    for (cls, subject) in got:  # 입력에 없는 일반수업
        add('H3', cls, f'입력에 없는 수업: {subject}')
    for cls, day, per, subject, teachers in normal:
        tset = inp.get((cls, subject), (0, set()))[1]
        for name in teachers:
            if name not in tset:
                add('H3', f'{day} {per}교시',
                    f'{cls} {subject}: 입력에 없는 교사 ({name})')

    # H4 고정 배치 유지
    fix_wb = _book(t.get('table'))
    if fix_wb is not None and 'Sheet1' in fix_wb.sheetnames:
        for cls, cells in _cellmap(fix_wb['Sheet1']).items():
            for (day, per), fixed in sorted(cells.items()):
                got_v = ct.get(cls, {}).get((day, per), '')
                if got_v != fixed:
                    add('H4', f'{day} {per}교시',
                        f'{cls}: 고정 배치 불일치 '
                        f'(기대 {fixed}, 실제 {got_v or "없음"})')

    # H6 교사시간표 일반수업 정합성 (이동 슬롯의 칸은 제외)
    if '교사시간표' in res.sheetnames:
        ws = res['교사시간표']
        from_class = Counter()
        for cls, day, per, subject, teachers in normal:
            for name in teachers:
                from_class[(name, day, per, cls, subject)] += 1
        from_sheet = Counter()
        for row in ws.iter_rows(min_row=2, values_only=True):
            name = row[0]
            if not isinstance(name, str) or not name.strip():
                continue
            name = name.strip()
            for i, day, per in _slots(ws):
                v = row[i] if i < len(row) else None
                if v is None:
                    continue
                m = _TSHIFT.match(str(v).strip())
                if not m:
                    continue
                cls = f'{m.group(1)}-{m.group(2)}'
                if ct.get(cls, {}).get((day, per), '') in codes:
                    continue  # 그 학급이 그 슬롯에 이동수업이면 이동 관련 칸
                from_sheet[(name, day, per, cls, m.group(3).strip())] += 1
        for key, n in sorted((from_class - from_sheet).items()):
            add('H6', f'{key[1]} {key[2]}교시',
                f'반시간표에만 있음: {key[0]} {key[3]} {key[4]}')
        for key, n in sorted((from_sheet - from_class).items()):
            add('H6', f'{key[1]} {key[2]}교시',
                f'교사시간표에만 있음: {key[0]} {key[3]} {key[4]}')

    # 참고 보고: 교사별 최대 연속 교시, 6시간 이상 일수
    by_teacher = defaultdict(lambda: defaultdict(list))
    for (name, day, per) in usage:
        by_teacher[name][day].append(per)
    report = {}
    for name, days in sorted(by_teacher.items()):
        max_run = 0
        days6 = 0
        for day, pers in days.items():
            pers.sort()
            run = mx = 1
            for a, b in zip(pers, pers[1:]):
                run = run + 1 if b == a + 1 else 1
                mx = max(mx, run)
            max_run = max(max_run, mx)
            if len(pers) >= 6:
                days6 += 1
        report[name] = {'max_consecutive': max_run, 'days_6plus': days6}
    out['report'] = {'teachers': report}

    if '최종검증' in res.sheetnames:
        v = res['최종검증'].cell(row=1, column=1).value
        out['engine_verdict'] = str(v) if v is not None else ''
    out['checked'] = True
    return out


def verify_data(data):
    """이미 읽은 .manduy 데이터(dict)를 검증한다."""
    terms_out = {}
    ok = True
    terms = data.get('terms')
    if not isinstance(terms, dict):
        return {'ok': False, 'terms': {}, 'error': 'terms 항목이 없습니다.'}
    for tid, t in terms.items():
        if not isinstance(t, dict):
            continue
        r = _verify_term(t, str(tid))
        terms_out[str(tid)] = r
        if r['checked'] and r['violations']:
            ok = False
    return {'ok': ok, 'terms': terms_out, 'error': ''}


def verify_file(path):
    """.manduy 파일을 읽어 검증한다. 읽기 실패 시 error 를 채운다."""
    try:
        with open(path, encoding='utf-8') as f:
            data = json.load(f)
    except (OSError, ValueError) as exc:
        return {'ok': False, 'terms': {}, 'error': f'{exc}'}
    return verify_data(data)
