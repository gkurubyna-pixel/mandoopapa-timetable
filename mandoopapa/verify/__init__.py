"""만두파파 시간표 결과 독립 검증기.

엔진(`mandu`, `legacy`)을 전혀 import 하지 않고, .manduy 파일에 담긴
입력(교과표·이동수업표·고정배치표)과 결과 xlsx를 직접 대조한다.

HARD 위반(H*)은 검증 실패, 보고 항목(report)은 참고용이다.
H0은 구조가 깨져 검증 자체를 할 수 없다는 뜻이다.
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
_TROOM = re.compile(r'^(\d+)\s*-\s*(\d+)$')


class BadInput(Exception):
    """.manduy 안의 데이터가 해독 불능(잘못된 b85/zip 등)일 때."""


def _book(data_b85, what):
    """b85 문자열 -> openpyxl Workbook (빈 문자열이면 None). 해독 실패는 BadInput."""
    if not data_b85:
        return None
    try:
        return load_workbook(io.BytesIO(base64.b85decode(data_b85)))
    except Exception as exc:
        raise BadInput(f'{what}을(를) 해독할 수 없습니다: {exc}') from None


def _slots(ws):
    """시트 1행에서 '월 3교시' 형태 열을 찾아 ([(열, 요일, 교시)], 중복 라벨) 반환."""
    out, seen, dups = [], set(), []
    for row in ws.iter_rows(min_row=1, max_row=1, values_only=True):
        for i, v in enumerate(row):
            if isinstance(v, str):
                m = _SLOT.match(v.strip())
                if m:
                    key = (m.group(1), int(m.group(2)))
                    if key in seen:
                        dups.append(v.strip())
                        continue
                    seen.add(key)
                    out.append((i, m.group(1), int(m.group(2))))
    return out, dups


def _cellmap(ws):
    """반시간표류 시트 -> ({학급: {(요일,교시): 값}}, 중복 학급 행, 중복 교시 머리글)."""
    slots, dup_labels = _slots(ws)
    table, dups = {}, []
    for row in ws.iter_rows(min_row=2, values_only=True):
        cls = row[0] if row else None
        if not isinstance(cls, str) or '-' not in cls:
            continue
        key = cls.strip()
        if key in table:
            dups.append(key)
            continue
        cells = {}
        for i, day, per in slots:
            v = row[i] if i < len(row) else None
            if v is not None and str(v).strip() != '':
                cells[(day, per)] = str(v).strip()
        table[key] = cells
    return table, dups, dup_labels


def _int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def _input_subjects(wb):
    """교과표 통합. ([행], 중복 (학년,반,과목), [형식 오류]) 반환.

    행 = (학년, 과목, 학점, 반, 이동여부, [(교사, 시수), ...])
    엔진이 쓰는 열(A..N: 학년·교과·과목·학점·반·이동수업·교사1..4·시수1..4)만 읽고
    그 오른쪽에 더 있는 열(비고 등)은 무조건 무시한다. 교사·시수 짝은 머리글
    이름으로 찾는다. 과목이 적힌 행에서 학년·반·학점·시수를 정수로 읽을 수 없으면
    그 행은 형식 오류(H0)로 올리고 조용히 넘기지 않는다.
    교사 칸은 쉼표로만 나눈다(반시간표·교사시간표와 같은 규칙).
    """
    rows, seen, dups, bad = [], set(), [], []
    for ws in wb.worksheets:
        head = next(ws.iter_rows(min_row=1, max_row=1, values_only=True), ())
        head = tuple(h.strip() if isinstance(h, str) else h for h in head)
        if head[:1] != ('학년',) or head[2:3] != ('과목',) \
                or head[5:6] != ('이동수업',):
            continue
        labels = list(head[:14]) + [None] * 14
        label_count = Counter(x for x in labels if isinstance(x, str))
        for n in range(1, 5):
            for base in ('교사', '시수'):
                name = f'{base}{n}'
                if label_count.get(name, 0) > 1:
                    bad.append(f'{ws.title} 시트: 머리글에 같은 열 이름이 '
                               f'A~N 안에 둘 이상 있습니다 ({name}).')
        pairs = []
        for n in range(1, 5):
            t_name, h_name = f'교사{n}', f'시수{n}'
            if t_name in labels and h_name in labels:
                pairs.append((labels.index(t_name), labels.index(h_name)))
        for r in ws.iter_rows(min_row=2, values_only=True):
            r = list(r[:14]) + [None] * 14
            if r[2] is None:            # 과목이 없는 행은 교과표 행이 아니다
                continue
            subject = str(r[2]).strip()
            ok = True
            grade, credit, cls = _int(r[0]), _int(r[3]), _int(r[4])
            if grade is None:
                bad.append(f'{ws.title} 시트 {subject} 행: 학년 값을 정수로 '
                           f'읽을 수 없습니다 ({r[0]!r}).')
                ok = False
            if credit is None:
                bad.append(f'{ws.title} 시트 {subject} 행: 학점을 정수로 '
                           f'읽을 수 없습니다 ({r[3]!r}).')
                ok = False
            if cls is None:
                bad.append(f'{ws.title} 시트 {subject} 행: 반 값을 정수로 '
                           f'읽을 수 없습니다 ({r[4]!r}).')
                ok = False
            moving = str(r[5]).strip() if r[5] else ''
            teachers = []
            for ti, hi in pairs:
                if r[ti] is None or str(r[ti]).strip() == '':
                    continue
                if r[hi] is None or str(r[hi]).strip() == '':
                    for name in _teachers_in(r[ti]):
                        teachers.append((name, 0))
                    continue
                hours = _int(r[hi])
                if hours is None:
                    bad.append(f'{ws.title} 시트 {subject} 행: 시수를 정수로 '
                               f'읽을 수 없습니다 (교사 {r[ti]!r}, 시수 {r[hi]!r}).')
                    ok = False
                    continue
                for name in _teachers_in(r[ti]):
                    teachers.append((name, hours))
            if not ok:
                continue
            key = (grade, cls, subject)
            if key in seen:
                dups.append(key)
            seen.add(key)
            rows.append((grade, subject, credit, cls, moving, teachers))
    return rows, dups, bad


def _moving_codes(wb):
    """이동수업 시트 -> ({코드: 정보}, 중복 코드 정의)."""
    codes, dups = {}, []
    if '이동수업' not in wb.sheetnames:
        return codes, dups
    for r in wb['이동수업'].iter_rows(min_row=2, values_only=True):
        r = list(r) + [None] * 8
        if r[0] is None or r[2] is None:
            continue
        code = str(r[2]).strip()
        if code in codes:
            dups.append(code)
            continue
        classes = [int(x) for x in str(r[3]).replace(' ', '').split(',') if x]
        teachers = []
        for x in r[4:]:
            if x is not None and str(x).strip() != '':
                teachers.extend(_teachers_in(x))
        grade = _int(r[0])
        if grade is None:
            continue
        codes[code] = {'grade': grade, 'credit': _int(r[1]) or 0,
                       'classes': classes, 'teachers': teachers}
    return codes, dups


def _section_subjects(wb):
    """이동수업_분반과목 시트 -> {(학년, 코드, 분반): 과목}."""
    out = {}
    if '이동수업_분반과목' not in wb.sheetnames:
        return out
    for r in wb['이동수업_분반과목'].iter_rows(min_row=2, values_only=True):
        r = list(r) + [None] * 4
        grade, code, sec = _int(r[0]), r[1], _int(r[2])
        if grade is None or code is None or sec is None or r[3] is None:
            continue
        out[(grade, str(code).strip(), sec)] = str(r[3]).strip()
    return out


def _teachers_in(text):
    """교사 목록 나누기 — 쉼표만 구분자로 쓴다('.' '/'는 이름의 일부로 본다)."""
    return [x.strip() for x in str(text).split(',') if x.strip()]


def _teacher_rows(ws):
    """교사시간표 -> ([교사명], 중복 교사 행). 교사명도 쉼표 규칙으로 나눈다."""
    names, dups = [], []
    for row in ws.iter_rows(min_row=2, values_only=True):
        first = row[0] if row else None
        if not isinstance(first, str) or not first.strip():
            continue
        for name in _teachers_in(first):
            if name in names:
                dups.append(name)
                continue
            names.append(name)
    return names, dups


def _verify_term(t, term_id):
    out = {'checked': False, 'violations': [], 'report': {}, 'engine_verdict': ''}
    res = _book(t.get('result_bytes'), f'{term_id}학기 결과(result_bytes)')
    if res is None:
        out['note'] = '결과 없음'
        return out
    viol = out['violations']

    def add(code, where, detail):
        viol.append({'code': code, 'term': term_id,
                     'where': where, 'detail': detail})

    inp_wb = _book(t.get('subjects'), f'{term_id}학기 입력 교과표(subjects)')
    fix_wb = _book(t.get('table'), f'{term_id}학기 고정배치(table)')

    # --- 구조 점검: 없으면 검증 불가(H0) ---
    structural = []

    def h0(detail):
        structural.append(detail)

    if '반시간표' not in res.sheetnames:
        h0('결과에 반시간표 시트가 없습니다.')
    if '교사시간표' not in res.sheetnames:
        h0('결과에 교사시간표 시트가 없습니다.')
    if inp_wb is None:
        h0('입력 교과표(subjects)가 없습니다.')
    if fix_wb is None:
        h0('입력 고정배치(table)가 없습니다.')
    elif 'Sheet1' not in fix_wb.sheetnames:
        h0('입력 고정배치(table)에 Sheet1이 없습니다.')

    ct, dup_cls, dup_hdr_ct = ({}, [], [])
    if '반시간표' in res.sheetnames:
        ct, dup_cls, dup_hdr_ct = _cellmap(res['반시간표'])
    inp_rows, dup_input, bad_input = ([], [], [])
    if inp_wb is not None:
        inp_rows, dup_input, bad_input = _input_subjects(inp_wb)
        if not inp_rows and not bad_input:
            h0('입력 교과표(subjects)에서 교과표 시트(학년/과목/이동수업 머리글)를 찾을 수 없습니다.')
    for detail in bad_input:
        h0(f'입력 교과표 형식 오류: {detail}')
    codes, dup_codes = ({}, [])
    if inp_wb is not None:
        codes, dup_codes = _moving_codes(inp_wb)
    for name in dup_cls:
        h0(f'반시간표에 같은 학급 행이 둘 이상 있습니다 ({name}).')
    for label in dup_hdr_ct:
        h0(f'반시간표 머리글에 같은 교시가 둘 이상 있습니다 ({label}).')
    if '교사시간표' in res.sheetnames:
        _, dup_ts, dup_hdr_ts = _cellmap(res['교사시간표'])
        _ts_names, dup_teachers = _teacher_rows(res['교사시간표'])
        _slots_ts, _ = _slots(res['교사시간표'])
        for name in dup_teachers:
            h0(f'교사시간표에 같은 교사 행이 둘 이상 있습니다 ({name}).')
        for label in dup_hdr_ts:
            h0(f'교사시간표 머리글에 같은 교시가 둘 이상 있습니다 ({label}).')
    if fix_wb is not None and 'Sheet1' in fix_wb.sheetnames:
        _fix_ct, dup_fix_cls, dup_fix_hdr = _cellmap(fix_wb['Sheet1'])
        for cls in dup_fix_cls:
            h0(f'고정배치 Sheet1에 같은 학급 행이 둘 이상 있습니다 ({cls}).')
        for label in dup_fix_hdr:
            h0(f'고정배치 머리글에 같은 교시가 둘 이상 있습니다 ({label}).')
    for code in dup_codes:
        h0(f'입력 이동수업 시트에 같은 코드 정의가 둘 이상 있습니다 ({code}).')
    for key in dup_input:
        h0(f'입력 교과표에 같은 (학년, 반, 과목) 행이 둘 이상 있습니다 '
           f'({key[0]}학년 {key[1]}반 {key[2]}).')

    # --- 학년별 교시 수 설정(grade_periods) 점검 ---
    gp_all = t.get('grade_periods')
    if not isinstance(gp_all, dict):
        if gp_all is not None:
            h0('grade_periods 값이 올바르지 않습니다(학년별 딕셔너리여야 합니다).')
        gp_all = {}
    for gkey, gp in gp_all.items():
        if not isinstance(gp, dict):
            h0(f'grade_periods[{gkey!r}] 값이 올바르지 않습니다(딕셔너리여야 합니다).')
            continue
        for day, limit in gp.items():
            if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
                h0(f'grade_periods[{gkey!r}]의 {day!r} 교시 수가 1 이상의 정수가 아닙니다.')
    grades_seen = set()
    for cls in ct:
        try:
            grades_seen.add(int(cls.split('-')[0]))
        except (ValueError, IndexError):
            continue
    for grade in sorted(grades_seen):
        if str(grade) not in gp_all:
            h0(f'{grade}학년의 교시 수 설정(grade_periods)이 없습니다.')

    if structural:
        for detail in structural:
            add('H0', '-', f'검증 불가: {detail}')
        out['checked'] = True
        return out

    # 결과 칸 분류: 일반수업 / 이동코드 / 창체 / 알 수 없음
    known_subjects = {subject for _, subject, _, _, _, _ in inp_rows}
    normal = []   # (학급, 요일, 교시, 과목, [교사])
    for cls, cells in ct.items():
        try:
            grade = int(cls.split('-')[0])
        except (ValueError, IndexError):
            continue
        gp = gp_all.get(str(grade), {})
        for (day, per), v in sorted(cells.items()):
            if day not in gp:                               # H5 없는 요일
                add('H5', f'{day} {per}교시',
                    f'{cls}: 학년 교시 설정에 없는 요일 배치 ({v})')
            elif per < 1:                                   # H5 교시 번호
                add('H5', f'{day} {per}교시',
                    f'{cls}: 교시 번호가 1보다 작습니다 ({v})')
            elif per > gp[day]:                             # H5 교시 범위
                add('H5', f'{day} {per}교시',
                    f'{cls}: 학년 교시 한도({gp[day]}) 초과 배치 ({v})')
            if v == '창체':
                continue
            if v in codes:
                continue
            m = _LESSON.match(v)
            if m:
                teachers = _teachers_in(m.group(2))
                if not teachers:                           # H3 교사 없는 칸
                    add('H3', f'{day} {per}교시',
                        f'{cls}: 교사가 없는 배치 ({v})')
                normal.append((cls, day, per, m.group(1).strip(), teachers))
            elif v in known_subjects:                      # H3 교사 표기 없음
                add('H3', f'{day} {per}교시',
                    f'{cls}: 교사 표기가 없는 배치 ({v})')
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

    # H3 학급별 시수·교사 (입력의 일반(비이동) 행만, 교사별 시수까지)
    # 한 칸은 그 학급에게는 어디까지나 '수업 1시간'이다. 여러 교사를 적은 칸
    # (예: 공통수학1(수학3,가상수학))도 학급 합계에서는 1칸으로 센다.
    inp = {}  # (학급, 과목) -> [학점, {교사: 시수}]
    for grade, subject, credit, cls, moving, teachers in inp_rows:
        if moving:
            continue
        key = (f'{grade}-{cls}', subject)
        inp.setdefault(key, [credit, {}])
        for name, hours in teachers:
            inp[key][1][name] = inp[key][1].get(name, 0) + hours
    got_cells = Counter((cls, subject)          # (학급, 과목) -> 칸 수
                        for cls, _, _, subject, _ in normal)
    got = Counter((cls, subject, name)         # (학급, 과목, 교사) -> 그 교사가 적힌 칸 수
                   for cls, _, _, subject, teachers in normal for name in teachers)
    for key, (credit, hours) in inp.items():
        cells = got_cells.pop(key, 0)
        for name, want in sorted(hours.items()):
            cnt = got.pop((key[0], key[1], name), 0)
            if cnt != want:
                add('H3', key[0], f'교사 시수 불일치: {key[1]} {name} '
                                  f'{cnt}시간 ≠ 입력 시수 {want}시간')
        for (c, s, n), cnt in sorted(got.items()):        # 입력에 없는 교사
            if (c, s) != key:
                continue
            got.pop((c, s, n))
            add('H3', c, f'입력에 없는 교사: {s} {n} {cnt}시간')
        if cells != credit:
            add('H3', key[0], f'시수 불일치: {key[1]} 학급 칸 수 {cells}개'
                              f' ≠ 학점 {credit}시간')
    for (cls, subject) in got_cells:  # 입력에 없는 일반수업
        add('H3', cls, f'입력에 없는 수업: {subject}')

    # H4 고정 배치 유지
    if fix_wb is not None and 'Sheet1' in fix_wb.sheetnames:
        for cls, cells in _cellmap(fix_wb['Sheet1'])[0].items():
            for (day, per), fixed in sorted(cells.items()):
                got_v = ct.get(cls, {}).get((day, per), '')
                if got_v != fixed:
                    add('H4', f'{day} {per}교시',
                        f'{cls}: 고정 배치 불일치 '
                        f'(기대 {fixed}, 실제 {got_v or "없음"})')

    # H6 교사시간표 정합성 (일반수업은 학급·과목까지, 이동수업은 슬롯에 더해
    # 학년·강의실·과목 내용까지 대조한다)
    ws = res['교사시간표']
    slots_ts, _ = _slots(ws)
    normal_at = defaultdict(set)   # (교사, 요일, 교시) -> {(학급, 과목)}
    for cls, day, per, subject, teachers in normal:
        for name in teachers:
            normal_at[(name, day, per)].add((cls, subject))
    moving_at = defaultdict(set)   # (교사, 요일, 교시) -> {코드}
    for code in codes:
        for (day, per) in code_slots[code]:
            for name in codes[code]['teachers']:
                moving_at[(name, day, per)].add(code)
    # 이동수업 칸의 기대 내용: 교사N = 그 코드의 N분반이므로, 분반과목표에서
    # 과목을 찾는다. 분반과목 정의가 없으면 학년만 검사한다.
    section_sub = _section_subjects(inp_wb) if inp_wb is not None else {}
    expected = {}                  # (코드, 교사) -> (학년, 기대 과목 or None)
    for code, info in codes.items():
        for i, name in enumerate(info['teachers']):
            expected[(code, name)] = (info['grade'],
                                      section_sub.get((info['grade'], code, i + 1)))
    # 학년별 실제 강의실 목록(waves의 분반 room). 그 학년 정보가 없으면
    # 강의실 검사는 양의 정수 확인으로 물러난다.
    valid_rooms = defaultdict(set)
    for wave in (t.get('waves') or []):
        if not isinstance(wave, dict):
            continue
        for sec in (wave.get('sections') or []):
            if isinstance(sec, dict):
                room = sec.get('room')
                if isinstance(room, int) and not isinstance(room, bool):
                    valid_rooms[wave.get('grade')].add(room)

    def moving_matches(key, grade, subj):
        """교사시간표 이동 칸의 학년·과목이 코드 정의와 맞는지. 분반과목표에
        과목이 정의되어 있으면 칸에도 그 과목이 적혀 있어야 한다."""
        for code in moving_at.get(key, ()):
            want = expected.get((code, key[0]))
            if want is None or want[0] != grade:
                continue
            if want[1] is not None and subj != want[1]:
                continue
            return True
        return False

    def check_moving_cell(key, day, per, name, grade, room, subj, text):
        """이동 칸 내용 점검: 학년은 코드의 학년, 강의실은 실제 강의실
        (그 학년의 waves 정보가 없으면 양의 정수), 과목은 그 교사 분반의
        과목(강의실 번호는 코드의 분반 번호와 달라도 된다)."""
        if grade is None or room is None or room < 1:
            add('H6', f'{day} {per}교시',
                f'{name}: 이동수업 칸 형식이 올바르지 않습니다 ({text})')
        elif grade in valid_rooms and room not in valid_rooms[grade]:
            add('H6', f'{day} {per}교시',
                f'{name}: 이동수업 칸의 강의실이 실제 강의실이 아닙니다 ({text})')
        elif moving_matches(key, grade, subj):
            actual.add(key)
        else:
            what = f'{name}: 이동수업 칸 내용이 코드 정의와 맞지 않습니다 ({text})'
            add('H6', f'{day} {per}교시', what)

    actual = set()                 # (교사, 요일, 교시) — 교사시간표에 실제 있는 칸
    for row in ws.iter_rows(min_row=2, values_only=True):
        first = row[0] if row else None
        if not isinstance(first, str) or not first.strip():
            continue
        for name in _teachers_in(first):
            for i, day, per in slots_ts:
                v = row[i] if i < len(row) else None
                if v is None or str(v).strip() == '':
                    continue
                text = str(v).strip()
                key = (name, day, per)
                m = _TSHIFT.match(text)
                if m:                                      # 학급-강의실 + 과목
                    cell = (f'{m.group(1)}-{m.group(2)}', m.group(3).strip())
                    if cell in normal_at.get(key, set()):
                        actual.add(key)                    # 일반수업으로 설명됨
                    elif key in moving_at:
                        check_moving_cell(key, day, per, name,
                                          _int(m.group(1)), _int(m.group(2)),
                                          m.group(3).strip(), text)
                    else:
                        add('H6', f'{day} {per}교시',
                            f'교사시간표에만 있음: {name} {cell[0]} {cell[1]}')
                    continue
                m = _TROOM.match(text)                     # 강의실만 적은 이동 칸
                if m and key in moving_at:
                    check_moving_cell(key, day, per, name,
                                      _int(m.group(1)), _int(m.group(2)),
                                      None, text)
                    continue
                add('H6', f'{day} {per}교시',              # 해석 불가 칸도 위반
                    f'{name}: 해석할 수 없는 칸 ({text})')
    for key, pairs in sorted(normal_at.items()):
        if key not in actual:
            what = ', '.join(f'{c} {s}' for c, s in sorted(pairs))
            add('H6', f'{key[1]} {key[2]}교시',
                f'반시간표에만 있음: {key[0]} {what}')
    for key, cs in sorted(moving_at.items()):
        if key not in actual:
            add('H6', f'{key[1]} {key[2]}교시',
                f'교사시간표에 이동수업 칸이 없음: {key[0]} ('
                + ', '.join(sorted(cs)) + ')')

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
    if not isinstance(data, dict):
        return {'ok': False, 'terms': {}, 'error': '최상위 값이 JSON 객체가 아닙니다.'}
    terms = data.get('terms')
    if not isinstance(terms, dict):
        return {'ok': False, 'terms': {}, 'error': 'terms 항목이 없습니다.'}
    terms_out = {}
    ok = True
    checked_any = False
    for tid, t in terms.items():
        if not isinstance(t, dict):
            return {'ok': False, 'terms': {},
                    'error': f'terms[{tid!r}] 항목이 올바르지 않습니다.'}
        try:
            r = _verify_term(t, str(tid))
        except BadInput as exc:
            return {'ok': False, 'terms': {}, 'error': str(exc)}
        terms_out[str(tid)] = r
        if r['checked']:
            checked_any = True
            if r['violations']:
                ok = False
    if not checked_any:
        return {'ok': False, 'terms': terms_out,
                'error': '검증할 시간표 결과가 없습니다'}
    return {'ok': ok, 'terms': terms_out, 'error': ''}


def verify_file(path):
    """.manduy 파일을 읽어 검증한다. 읽기 실패 시 error 를 채운다."""
    try:
        with open(path, encoding='utf-8') as f:
            data = json.load(f)
    except (OSError, ValueError) as exc:
        return {'ok': False, 'terms': {}, 'error': f'{exc}'}
    return verify_data(data)
