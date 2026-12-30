"""만두파파 시간표 결과 독립 검증기.

엔진(`mandu`, `legacy`)을 전혀 import 하지 않고, .manduy 파일에 담긴
입력(교과표·이동수업표·고정배치표)과 결과 xlsx를 직접 대조한다.

HARD 위반(H*)은 검증 실패, 보고 항목(report)은 참고용이다.
H0은 구조가 깨져 검증 자체를 할 수 없다는 뜻이다.
E1은 엔진이 확정하지 않은 결과(미확정·부적합 판정·입력 변경 뒤 미재계산)다.
엔진의 work_signature는 엔진 없이는 다시 계산할 수 없으므로, 검증기는
result_signature 값 자체가 'stale' 표시인지만 본다(서명 재계산은 하지 않는다).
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
_CLS = re.compile(r'^(\d+)\s*-\s*(\d+)$')
_MEETING_CODE = re.compile(r'^Z[A-Z]?$')
_MEETING_ROW_MARKS = ('회의', '회의 코드', '')
_SLOTISH = re.compile(r'^[월화수목금]\s*\d')


class BadInput(Exception):
    """.manduy 안의 데이터가 해독 불능(잘못된 b85/zip 등)일 때."""


def _book(data_b85, what):
    """b85 문자열 -> openpyxl Workbook (빈 문자열이면 None). 해독 실패는 BadInput.

    data_only=True로 읽어 수식 셀도 계산값으로 본다."""
    if not data_b85:
        return None
    try:
        return load_workbook(io.BytesIO(base64.b85decode(data_b85)),
                             data_only=True)
    except Exception as exc:
        raise BadInput(f'{what}을(를) 해독할 수 없습니다: {exc}') from None


def _slots(ws):
    """시트 1행에서 '월 3교시' 형태 열을 찾는다.

    반환: ([(열, 요일, 교시)], 중복 라벨, 형식 오류 라벨)
    교시처럼 보이는데 완전한 '요일 N교시' 꼴이 아닌 빈 칸 아닌 머리글은
    형식 오류로 올린다(빈 머리글·일반 머리글은 그냥 지나친다).
    """
    out, seen, dups, bad = [], set(), [], []
    for row in ws.iter_rows(min_row=1, max_row=1, values_only=True):
        for i, v in enumerate(row):
            if not isinstance(v, str) or not v.strip():
                continue
            text = v.strip()
            m = _SLOT.match(text)
            if m:
                key = (m.group(1), int(m.group(2)))
                if key in seen:
                    dups.append(text)
                    continue
                seen.add(key)
                out.append((i, m.group(1), int(m.group(2))))
            elif '교시' in text or _SLOTISH.match(text):
                bad.append(text)
    return out, dups, bad


def _cellmap(ws, class_labels=True):
    """반시간표류 시트 -> ({행 라벨: {(요일,교시): 값}}, 중복 행, 중복 교시,
    형식 오류 행, 형식 오류 교시 머리글).

    class_labels=True면 A열을 '학년-반' 라벨로, False면 교사 이름 행으로
    읽는다. 빈 칸이 아닌 A열 값이 행 라벨로 읽히지 않으면 형식 오류다.
    """
    slots, dup_labels, bad_labels = _slots(ws)
    table, dups, bad_rows = {}, [], []
    for row in ws.iter_rows(min_row=2, values_only=True):
        first = row[0] if row else None
        if first is None or (isinstance(first, str) and not first.strip()):
            continue
        if class_labels:
            text = str(first).strip()
            if not _CLS.match(text):
                bad_rows.append(text)
                continue
            key = text
        else:
            if not isinstance(first, str):
                bad_rows.append(str(first))
                continue
            key = first.strip()
        if key in table:
            dups.append(key)
            continue
        cells = {}
        for i, day, per in slots:
            v = row[i] if i < len(row) else None
            if v is not None and str(v).strip() != '':
                cells[(day, per)] = str(v).strip()
        table[key] = cells
    return table, dups, dup_labels, bad_rows, bad_labels


def _int(v):
    """엑셀 값을 정수로. 불리언·정수가 아닌 소수('3.5', 3.5)는 거절한다."""
    if isinstance(v, bool):
        return None
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return int(f) if f.is_integer() else None


def _input_subjects(wb):
    """교과표 통합. ([행], 중복 (학년,반,과목), [형식 오류]) 반환.

    행 = (학년, 과목, 학점, 반, 이동여부, [(교사, 시수), ...])
    엔진이 쓰는 열(A..N: 학년·교과·과목·학점·반·이동수업·교사1..4·시수1..4)만 읽고
    그 오른쪽에 더 있는 열(비고 등)은 무조건 무시한다. 교사·시수 짝은 머리글
    이름으로 찾는다(머리글 비교는 공백을 덜어 한다). 과목 칸이 빈 칸(공백만
    있는 칸 포함)인 행은 교과표 행이 아니다. 과목이 적힌 행에서 학년·반·학점·
    시수를 정수로 읽을 수 없거나 1보다 작으면, 교사를 적었는데 시수를 비웠으면
    그 행은 형식 오류(H0)로 올리고 조용히 넘기지 않는다. 교사 칸은 쉼표로만
    나눈다(반시간표·교사시간표와 같은 규칙).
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
            if r[2] is None or str(r[2]).strip() == '':
                continue          # 과목이 빈 칸(공백만)인 행은 교과표 행이 아니다
            subject = str(r[2]).strip()
            ok = True

            def need(value, what):
                n = _int(value)
                if n is None:
                    bad.append(f'{ws.title} 시트 {subject} 행: {what}을(를) '
                               f'정수로 읽을 수 없습니다 ({value!r}).')
                    return None, False
                if n < 1:
                    bad.append(f'{ws.title} 시트 {subject} 행: {what}은(는) '
                               f'1 이상이어야 합니다 ({value!r}).')
                    return n, False
                return n, True

            grade, ok1 = need(r[0], '학년')
            credit, ok2 = need(r[3], '학점')
            cls, ok3 = need(r[4], '반')
            ok = ok1 and ok2 and ok3
            moving = str(r[5]).strip() if r[5] else ''
            teachers = []
            for ti, hi in pairs:
                t_cell = r[ti]
                t_named = t_cell is not None and str(t_cell).strip() != ''
                h_cell = r[hi]
                if not t_named:
                    if h_cell is not None and str(h_cell).strip() != '':
                        bad.append(f'{ws.title} 시트 {subject} 행: 교사 없이 '
                                   f'시수만 적혀 있습니다 (시수 {h_cell!r}).')
                        ok = False
                    continue
                if h_cell is None or str(h_cell).strip() == '':
                    bad.append(f'{ws.title} 시트 {subject} 행: 교사를 적었으면 '
                               f'시수도 함께 입력해야 합니다 (교사 {t_cell!r}).')
                    ok = False
                    continue
                hours = _int(h_cell)
                if hours is None or hours < 1:
                    bad.append(f'{ws.title} 시트 {subject} 행: 시수는 1 이상의 '
                               f'정수여야 합니다 (교사 {t_cell!r}, '
                               f'시수 {h_cell!r}).')
                    ok = False
                    continue
                for name in _teachers_in(t_cell):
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
    """이동수업 시트 -> ({(학년, 코드): 정보}, 중복 (학년, 코드), [형식 오류]).

    정보 = {'grade': 학년, 'credit': 학점, 'classes': [반], 'teachers': {분반: [교사]}}
    교사N 열은 그대로 N분반이다(중간에 빈 칸이 있어도 분반 번호는 유지).
    회의 코드(Z, ZA~ZZ) 행과 육아시간(Y) 행은 이동수업 정의가 아니므로 건너뛴다.
    학년·학점·참여 반을 정수로 읽을 수 없으면 예외 대신 형식 오류(H0)로 올린다.
    """
    codes, dups, bad = {}, [], []
    if '이동수업' not in wb.sheetnames:
        return codes, dups, bad
    for r in wb['이동수업'].iter_rows(min_row=2, values_only=True):
        r = list(r) + [None] * 8
        code = str(r[2]).strip() if r[2] is not None else ''
        mark = str(r[3]).strip() if r[3] is not None else ''
        if code.upper() == 'Y':
            continue                        # 육아시간 예약 행
        if _MEETING_CODE.match(code.upper()) and mark in _MEETING_ROW_MARKS:
            continue                        # 회의 전용 행
        if r[0] is None and r[2] is None:
            continue
        if r[0] is None or r[2] is None:
            continue
        key_code = code
        grade = _int(r[0])
        if grade is None or grade < 1:
            bad.append(f'이동수업 시트 {key_code} 행: 학년을 1 이상의 정수로 '
                       f'읽을 수 없습니다 ({r[0]!r}).')
            continue
        credit = _int(r[1])
        if credit is None or credit < 1:
            bad.append(f'이동수업 시트 {grade}학년 {key_code} 행: 학점을 '
                       f'1 이상의 정수로 읽을 수 없습니다 ({r[1]!r}).')
            continue
        classes, ok = [], True
        for x in str(r[3]).replace(' ', '').split(',') if r[3] is not None else []:
            if not x:
                continue
            n = _int(x)
            if n is None or n < 1:
                bad.append(f'이동수업 시트 {grade}학년 {key_code} 행: 참여 반을 '
                           f'정수로 읽을 수 없습니다 ({x!r}).')
                ok = False
                break
            classes.append(n)
        if not ok:
            continue
        if not classes:
            bad.append(f'이동수업 시트 {grade}학년 {key_code} 행: 참여 반이 '
                       f'비어 있습니다.')
            continue
        key = (grade, key_code)
        if key in codes:
            dups.append(key)
            continue
        teachers = {}                       # 분반 번호 -> [교사]
        for i, x in enumerate(r[4:]):
            if x is None or str(x).strip() == '':
                continue
            teachers[i + 1] = _teachers_in(x)
        codes[key] = {'grade': grade, 'credit': credit,
                      'classes': classes, 'teachers': teachers}
    return codes, dups, bad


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


def _term_settings(t):
    """.manduy 학기 항목에서 설정 관련 값을 모은다(없으면 빈 값).

    형식이 깨진 항목(roster: 1 따위)은 예외를 일으키지 않고 오류 문구로
    올린다(H0). 반환:
    (settings, block_labels, meeting_names, roster_names, [형식 오류],
     [(교사, 요일, 교시)] 회의 배정)"""
    bad = []
    settings = t.get('settings')
    if settings is None:
        settings = {}
    elif not isinstance(settings, dict):
        bad.append('settings 값이 올바르지 않습니다(딕셔너리여야 합니다).')
        settings = {}
    roster = t.get('roster')
    if roster is None:
        roster = []
    elif not isinstance(roster, list):
        bad.append('roster 값이 올바르지 않습니다(배열이어야 합니다).')
        roster = []
    waves = t.get('waves')
    if waves is None:
        waves = []
    elif not isinstance(waves, list):
        bad.append('waves 값이 올바르지 않습니다(배열이어야 합니다).')
        waves = []
    block_labels = {str(x).strip() for x in (settings.get('block_labels') or [])
                    if isinstance(x, str) and x.strip()}
    block_labels |= {'수업없음'}
    meeting_names = {'육아', '회의'}
    meetings = settings.get('meetings')
    if meetings is None:
        meetings = []
    elif not isinstance(meetings, list):
        bad.append('settings meetings 값이 올바르지 않습니다(배열이어야 합니다).')
        meetings = []
    meeting_slots = []
    for m in meetings:
        if not isinstance(m, dict):
            bad.append('settings meetings 항목이 올바르지 않습니다'
                       '(객체여야 합니다).')
            continue
        if isinstance(m.get('name'), str) and m['name'].strip():
            meeting_names.add(m['name'].strip())
        slots = m.get('slots')
        if slots is None:
            slots = []
        elif not isinstance(slots, list):
            bad.append('회의 시간 목록이 올바르지 않습니다(배열이어야 합니다).')
            slots = []
        teachers = m.get('teachers')
        if teachers is None:
            teachers = []
        elif not isinstance(teachers, list):
            bad.append('회의 교사 목록이 올바르지 않습니다(배열이어야 합니다).')
            teachers = []
        for s in slots:
            if not isinstance(s, (list, tuple)) or len(s) != 2:
                bad.append(f'회의 시간 형식이 올바르지 않습니다 ({s!r}).')
                continue
            day, per = s
            p = _int(per)
            if not isinstance(day, str) or day.strip() not in DAYS \
                    or p is None or p < 1:
                bad.append(f'회의 시간이 올바르지 않습니다 ({s[0]!r}, {s[1]!r}).')
                continue
            for name in teachers:
                if isinstance(name, str) and name.strip():
                    meeting_slots.append((name.strip(), day.strip(), p))
    roster_names = set()
    for r in roster:
        if isinstance(r, dict) and isinstance(r.get('name'), str):
            roster_names.add(r['name'].strip())
    return (settings, block_labels, meeting_names, roster_names, bad,
            meeting_slots)


def _move_locks(fix_wb):
    """고정배치 통합 문서의 '이동잠금' 시트 -> {(학년, 요일, 교시)} 잠금 칸."""
    locks = set()
    if fix_wb is None or '이동잠금' not in fix_wb.sheetnames:
        return locks
    for row in fix_wb['이동잠금'].iter_rows(min_row=2, values_only=True):
        r = list(row) + [None] * 3
        g, d, p = _int(r[0]), r[1], _int(r[2])
        if g is None or not isinstance(d, str) or p is None:
            continue
        locks.add((g, d.strip(), p))
    return locks


def _json_sheet(wb, name):
    """숨김 JSON 시트('만두 JSON' 형태)를 읽는다. 반환: (값, 오류 문구).

    시트가 없으면 (None, None)이다. 값은 엔진의 read_json_sheet 과 같이
    첫 행을 제외한 첫 열을 이어 붙여 json.loads 한다."""
    if wb is None or name not in wb.sheetnames:
        return None, None
    rows = list(wb[name].iter_rows(values_only=True))
    if not rows or not rows[0] \
            or str(rows[0][0]).strip() != '만두 JSON':
        return None, f'{name} 시트 형식이 올바르지 않습니다.'
    try:
        return json.loads(''.join(str(r[0] or '')
                                  for r in rows[1:] if r)), None
    except ValueError as exc:
        return None, f'{name} 시트 JSON을 해독하지 못했습니다 ({exc}).'


def _id_move_locks(fix_wb):
    """'차수잠금ID' JSON 시트의 이동 잠금 -> [(학년, 코드, 요일, 교시, [반])].

    차수 ID는 '연간이동구조' 시트의 occurrences 로 (학년, 코드)에 붙인다.
    반환: (잠금 목록, [형식 오류])."""
    locks, bad = [], []
    if fix_wb is None or '차수잠금ID' not in fix_wb.sheetnames:
        return locks, bad
    saved, err = _json_sheet(fix_wb, '차수잠금ID')
    if err:
        bad.append(err)
        return locks, bad
    if not isinstance(saved, dict):
        bad.append('차수잠금ID 값이 올바르지 않습니다(객체여야 합니다).')
        return locks, bad
    occ = {}
    if '연간이동구조' in fix_wb.sheetnames:
        meta, err = _json_sheet(fix_wb, '연간이동구조')
        if err:
            bad.append(err)
            return locks, bad
        if meta is None or not isinstance(meta, dict):
            bad.append('연간이동구조 값이 올바르지 않습니다(객체여야 합니다).')
            return locks, bad
        for o in meta.get('occurrences') or []:
            if isinstance(o, dict) and isinstance(o.get('id'), str):
                occ[o['id']] = o
    if saved and not occ:
        bad.append('차수잠금ID에 잠금이 있는데 연간이동구조에 차수 정의가 '
                   '없어 잠금을 대조할 수 없습니다.')
        return locks, bad
    for oid, v in saved.items():
        o = occ.get(oid)
        if o is None:
            continue          # 없어진 차수의 오래된 잠금 — 잠글 대상이 없다
        if not isinstance(v, dict):
            bad.append(f'차수잠금ID {oid} 항목이 올바르지 않습니다'
                       '(객체여야 합니다).')
            continue
        g, d, p = _int(v.get('grade')), v.get('day'), _int(v.get('period'))
        if g is None or not isinstance(d, str) or d.strip() not in DAYS \
                or p is None or p < 1:
            bad.append(f'차수잠금ID {oid} 항목 형식이 올바르지 않습니다 '
                       f'(grade={v.get("grade")!r}, day={v.get("day")!r}, '
                       f'period={v.get("period")!r}).')
            continue
        grade = _int(o.get('grade'))
        if grade is None:
            grade = g
        code = o.get('code')
        if not isinstance(code, str) or not code.strip():
            bad.append(f'차수잠금ID {oid} 항목에 붙은 차수 정의의 코드가 '
                       '올바르지 않습니다.')
            continue
        raw = o.get('participants')
        if not isinstance(raw, list):
            bad.append(f'차수잠금ID {oid} 항목에 붙은 참여 반 목록이 '
                       '올바르지 않습니다(배열이어야 합니다).')
            continue
        participants = []
        for x in raw:
            n = _int(x)
            if n is None or n < 1:
                bad.append(f'차수잠금ID {oid} 항목에 붙은 참여 반을 정수로 '
                           f'읽을 수 없습니다 ({x!r}).')
                participants = None
                break
            participants.append(n)
        if participants is None:
            continue
        locks.append((grade, code.strip(), d.strip(), p, participants))
    return locks, bad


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

    # --- 엔진 확정 여부(E1): 검증 나머지와 무관하게 먼저 올린다 ---
    if '최종검증' in res.sheetnames:
        v = res['최종검증'].cell(row=1, column=1).value
        out['engine_verdict'] = str(v) if v is not None else ''
    else:
        add('E1', '-', '결과에 최종검증 시트가 없어 엔진 확정 여부를 '
                       '확인할 수 없습니다.')
    if t.get('result_unconfirmed'):
        add('E1', '-', '엔진이 확정하지 않은 결과 '
                       '(학생 개인 시간표 검증 실패: result_unconfirmed)')
    if '부적합' in out['engine_verdict']:
        add('E1', '-', '엔진이 확정하지 않은 결과 '
                       f'(엔진 최종 판정에 "부적합": {out["engine_verdict"]})')
    if t.get('moves_dirty'):
        add('E1', '-', '입력이 바뀐 뒤 다시 계산하지 않은 결과 (moves_dirty)')
    sig = t.get('result_signature')
    if isinstance(sig, str) and sig.startswith('stale'):
        add('E1', '-', '입력이 바뀐 뒤 다시 계산하지 않은 결과 '
                       f'(result_signature: {sig})')

    settings, block_labels, meeting_names, roster_names, meta_bad, \
        meeting_slots = _term_settings(t)

    # --- 구조 점검: 없으면 검증 불가(H0) ---
    structural = []

    def h0(detail):
        structural.append(detail)

    for detail in meta_bad:
        h0(f'학기 항목 형식 오류: {detail}')

    if '반시간표' not in res.sheetnames:
        h0('결과에 반시간표 시트가 없습니다.')
    if '교사시간표' not in res.sheetnames:
        h0('결과에 교사시간표 시트가 없습니다.')
    if inp_wb is None:
        h0('입력 교과표(subjects)가 없습니다.')
    if fix_wb is None:
        h0('입력 고정배치(table)가 없습니다.')
    else:
        id_locks, bad_locks = _id_move_locks(fix_wb)
        for detail in bad_locks:
            h0(f'입력 고정배치 형식 오류: {detail}')
        if 'Sheet1' not in fix_wb.sheetnames:
            h0('입력 고정배치(table)에 Sheet1이 없습니다.')

    ct, dup_cls, dup_hdr_ct, bad_cls_ct, bad_hdr_ct = ({}, [], [], [], [])
    if '반시간표' in res.sheetnames:
        ct, dup_cls, dup_hdr_ct, bad_cls_ct, bad_hdr_ct = \
            _cellmap(res['반시간표'])
    inp_rows, dup_input, bad_input = ([], [], [])
    if inp_wb is not None:
        inp_rows, dup_input, bad_input = _input_subjects(inp_wb)
        if not inp_rows and not bad_input:
            h0('입력 교과표(subjects)에서 교과표 시트(학년/과목/이동수업 머리글)를 찾을 수 없습니다.')
    for detail in bad_input:
        h0(f'입력 교과표 형식 오류: {detail}')
    codes, dup_codes, bad_codes = ({}, [], [])
    if inp_wb is not None:
        codes, dup_codes, bad_codes = _moving_codes(inp_wb)
    for detail in bad_codes:
        h0(f'입력 이동수업 시트 형식 오류: {detail}')
    for name in dup_cls:
        h0(f'반시간표에 같은 학급 행이 둘 이상 있습니다 ({name}).')
    for name in bad_cls_ct:
        h0(f'반시간표에 학년-반 꼴이 아닌 빈 칸 아닌 행이 있습니다 ({name}).')
    for label in dup_hdr_ct:
        h0(f'반시간표 머리글에 같은 교시가 둘 이상 있습니다 ({label}).')
    for label in bad_hdr_ct:
        h0(f'반시간표 머리글에 교시 형식이 아닌 값이 있습니다 ({label}).')
    if '교사시간표' in res.sheetnames:
        _, dup_ts, dup_hdr_ts, bad_ts_rows, bad_hdr_ts = \
            _cellmap(res['교사시간표'], class_labels=False)
        _ts_names, dup_teachers = _teacher_rows(res['교사시간표'])
        for name in bad_ts_rows:
            h0(f'교사시간표에 교사 이름이 아닌 빈 칸 아닌 행이 있습니다 ({name}).')
        for name in dup_teachers:
            h0(f'교사시간표에 같은 교사 행이 둘 이상 있습니다 ({name}).')
        for label in dup_hdr_ts:
            h0(f'교사시간표 머리글에 같은 교시가 둘 이상 있습니다 ({label}).')
        for label in bad_hdr_ts:
            h0(f'교사시간표 머리글에 교시 형식이 아닌 값이 있습니다 ({label}).')
    if fix_wb is not None and 'Sheet1' in fix_wb.sheetnames:
        _fix_ct, dup_fix_cls, dup_fix_hdr, bad_fix_rows, bad_fix_hdrs = \
            _cellmap(fix_wb['Sheet1'])
        for cls in dup_fix_cls:
            h0(f'고정배치 Sheet1에 같은 학급 행이 둘 이상 있습니다 ({cls}).')
        for name in bad_fix_rows:
            h0(f'고정배치 Sheet1에 학년-반 꼴이 아닌 빈 칸 아닌 행이 있습니다 ({name}).')
        for label in dup_fix_hdr:
            h0(f'고정배치 머리글에 같은 교시가 둘 이상 있습니다 ({label}).')
        for label in bad_fix_hdrs:
            h0(f'고정배치 머리글에 교시 형식이 아닌 값이 있습니다 ({label}).')
    for key in dup_codes:
        h0(f'입력 이동수업 시트에 같은 (학년, 코드) 정의가 둘 이상 있습니다 '
           f'({key[0]}학년 {key[1]}).')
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
        m = _CLS.match(cls)
        if m:
            grades_seen.add(int(m.group(1)))
    for grade in sorted(grades_seen):
        if str(grade) not in gp_all:
            h0(f'{grade}학년의 교시 수 설정(grade_periods)이 없습니다.')

    if structural:
        for detail in structural:
            add('H0', '-', f'검증 불가: {detail}')
        out['checked'] = True
        return out

    # 결과 칸 분류: 일반수업 / 이동코드 / 창체·수업없음 / 알 수 없음
    known_subjects = {subject for _, subject, _, _, _, _ in inp_rows}
    code_texts = {code for _, code in codes}
    normal = []   # (학급, 요일, 교시, 과목, [교사])
    code_slots = defaultdict(lambda: defaultdict(set))  # (학년,코드) -> 슬롯 -> 학급들
    for cls, cells in ct.items():
        grade = int(_CLS.match(cls).group(1))
        gp = gp_all.get(str(grade), {})
        for (day, per), v in sorted(cells.items()):
            if v in block_labels:                 # '수업없음' 등: 학년 교시 밖에도 허용
                continue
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
            if v in code_texts:
                if (grade, v) in codes:
                    code_slots[(grade, v)][(day, per)].add(cls)
                else:
                    add('H2', f'{day} {per}교시',
                        f'{cls}: 이 학년에 정의되지 않은 이동 코드 ({v})')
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
    for (grade, code), slots in code_slots.items():
        for (day, per) in slots:
            for names in codes[(grade, code)]['teachers'].values():
                for name in names:
                    usage[(name, day, per)].append(f'이동 {code}')
    for (name, day, per), what in sorted(usage.items()):
        if len(what) > 1:
            add('H1', f'{day} {per}교시', f'{name} 교사 중복: ' + ', '.join(what))
    # 회의에 배정된 교사는 그 교시에 수업이 없어야 한다.
    for name, day, per in meeting_slots:
        what = usage.get((name, day, per))
        if what:
            add('H1', f'{day} {per}교시',
                f'{name} 교사 중복: 회의 시간에 수업 배치 ('
                + ', '.join(sorted(what)) + ')')

    # H2 이동코드 무결성
    for (grade, code), info in codes.items():
        participants = {f"{info['grade']}-{c}" for c in info['classes']}
        for (day, per), clss in sorted(code_slots[(grade, code)].items()):
            wrong = clss - participants
            missing = participants - clss
            if wrong:
                add('H2', f'{day} {per}교시',
                    f'{code}: 참여하지 않는 학급에 배치 (' +
                    ', '.join(sorted(wrong)) + ')')
            if missing:
                add('H2', f'{day} {per}교시',
                    f'{code}: 참여 학급 누락 (' + ', '.join(sorted(missing)) + ')')
        if len(code_slots[(grade, code)]) != info['credit']:
            add('H2', '-', f'{grade}학년 {code}: 배치 시수 '
                          f'{len(code_slots[(grade, code)])}'
                          f'≠ 학점 {info["credit"]}')

    # H3 학급별 시수·교사 (입력의 일반(비이동) 행만, 교사별 시수까지)
    # 한 칸은 그 학급에게는 어디까지나 '수업 1시간'이다. 여러 교사를 적은 칸
    # (예: 공통수학1(수학3,가상수학))도 학급 합계에서는 1칸으로 센다.
    # 공동수업 때문에 교사 시수 합이 학점보다 클 수 있으므로 합계 일치는
    # 검사하지 않는다.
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

    # H4 고정 배치 유지. 고정배치표(Sheet1) 칸은 엔진에서 다음을 뜻한다:
    #   이동 코드 = 옮길 수 있는 초기 배치('이동잠금' 시트에 있는 칸만 제자리 고정),
    #   창체·수업없음·블록 이름 = 그대로 유지,
    #   과목명(또는 과목명(교사)) = 그 위치에 그 과목 고정,
    #   교사 이름(쉼표 나열) = 그 학급·교시에 그 교사 배치 금지 표시.
    if fix_wb is not None and 'Sheet1' in fix_wb.sheetnames:
        locks = _move_locks(fix_wb)
        for cls, cells in _cellmap(fix_wb['Sheet1'])[0].items():
            grade = int(_CLS.match(cls).group(1))
            for (day, per), fixed in sorted(cells.items()):
                got_v = ct.get(cls, {}).get((day, per), '')
                if fixed in code_texts:
                    # 이동 코드 초기 배치: 잠긴 칸만 제자리를 요구한다.
                    if (grade, day, per) in locks and got_v != fixed:
                        add('H4', f'{day} {per}교시',
                            f'{cls}: 잠긴 이동 배치 불일치 '
                            f'(기대 {fixed}, 실제 {got_v or "없음"})')
                    continue
                if fixed == '창체' or fixed in block_labels:
                    if got_v != fixed:
                        add('H4', f'{day} {per}교시',
                            f'{cls}: 고정 배치 불일치 '
                            f'(기대 {fixed}, 실제 {got_v or "없음"})')
                    continue
                fixed_subject = None
                fixed_teachers = []
                if fixed in known_subjects:
                    fixed_subject = fixed
                else:
                    m = _LESSON.match(fixed)
                    if m and m.group(1).strip() in known_subjects \
                            and m.group(2).strip():
                        fixed_subject = m.group(1).strip()
                        fixed_teachers = _teachers_in(m.group(2))
                if fixed_subject is not None:
                    # 과목 고정 칸: 결과에 그 과목이 그 칸에 있어야 하고,
                    # 고정 칸에 교사까지 적혀 있으면 그 교사도 맞아야 한다.
                    got_subject = None
                    got_teachers = []
                    if got_v == fixed_subject:
                        got_subject = fixed_subject
                    else:
                        mg = _LESSON.match(got_v)
                        if mg and mg.group(1).strip() == fixed_subject:
                            got_subject = fixed_subject
                            got_teachers = _teachers_in(mg.group(2))
                    if got_subject is None:
                        add('H4', f'{day} {per}교시',
                            f'{cls}: 고정 과목 불일치 '
                            f'(기대 {fixed}, 실제 {got_v or "없음"})')
                    elif fixed_teachers and \
                            not set(fixed_teachers) <= set(got_teachers):
                        add('H4', f'{day} {per}교시',
                            f'{cls}: 고정 과목의 교사 불일치 '
                            f'(기대 {fixed}, 실제 {got_v or "없음"})')
                    continue
                if all(name in roster_names
                       for name in _teachers_in(fixed)) and _teachers_in(fixed):
                    continue                     # 교사 배치금지 표시 칸은 배치가 아니다
                if got_v != fixed:
                    add('H4', f'{day} {per}교시',
                        f'{cls}: 고정 배치 불일치 '
                        f'(기대 {fixed}, 실제 {got_v or "없음"})')
        # '차수잠금ID' 시트에 잠긴 이동 차수: 참여 반 전체가 잠긴 교시에
        # 그 코드를 그대로 두어야 한다('이동잠금' 시트와 달리 고정배치
        # Sheet1 칸이 아니라 차수 ID로 지정한다).
        for g, code, day, per, participants in id_locks:
            for c in participants:
                cls = f'{g}-{c}'
                got_v = ct.get(cls, {}).get((day, per), '')
                if got_v != code:
                    add('H4', f'{day} {per}교시',
                        f'{cls}: 잠긴 이동 차수 배치 불일치 '
                        f'(기대 {code}, 실제 {got_v or "없음"})')

    # H6 교사시간표 정합성 (일반수업은 학급·과목까지, 이동수업은 슬롯에 더해
    # 학년·강의실·과목 내용까지 대조한다)
    ws = res['교사시간표']
    slots_ts, _, _ = _slots(ws)
    normal_at = defaultdict(set)   # (교사, 요일, 교시) -> {(학급, 과목)}
    for cls, day, per, subject, teachers in normal:
        for name in teachers:
            normal_at[(name, day, per)].add((cls, subject))
    moving_at = defaultdict(set)   # (교사, 요일, 교시) -> {코드}
    for (grade, code), slots in code_slots.items():
        for (day, per) in slots:
            for names in codes[(grade, code)]['teachers'].values():
                for name in names:
                    moving_at[(name, day, per)].add(code)
    # 이동수업 칸의 기대 내용: 교사N = 그 코드의 N분반이므로, 분반과목표에서
    # 과목을 찾는다. 분반과목 정의가 없으면 학년만 검사한다.
    section_sub = _section_subjects(inp_wb) if inp_wb is not None else {}
    expected = {}                  # (코드, 교사) -> [(학년, 기대 과목 or None)]
    for (grade, code), info in codes.items():
        for sec, names in info['teachers'].items():
            subj = section_sub.get((grade, code, sec))
            for name in names:
                expected.setdefault((code, name), []).append((grade, subj))
    # 학년별 실제 강의실 목록(waves의 분반 room). 그 학년 정보가 없으면
    # 강의실 검사는 양의 정수 확인으로 물러난다.
    valid_rooms = defaultdict(set)
    sec_by_teacher = defaultdict(list)   # (학년, 교사) -> [(차수 라벨, 분반, 실, 과목)]
    for wave in (t.get('waves') or []):
        if not isinstance(wave, dict):
            continue
        for sec in (wave.get('sections') or []):
            if not isinstance(sec, dict):
                continue
            room = sec.get('room')
            if isinstance(room, int) and not isinstance(room, bool):
                valid_rooms[wave.get('grade')].add(room)
            for td in (sec.get('teachers') or []):
                name = td.get('teacher') if isinstance(td, dict) else None
                if isinstance(name, str) and name.strip():
                    sec_by_teacher[(wave.get('grade'), name.strip())].append(
                        (str(wave.get('label') or ''), sec.get('room'),
                         str(sec.get('subject') or '')))

    def resolve_section(grade, name, subj, code):
        """이동 칸의 (학년, 교사[, 과목])를 분반 신분으로 좁힌다.

        먼저 waves의 분반으로 좁히고, 좁히지 못하면 입력 이동수업표의
        교사N 열(그 교사가 맡은 분반 번호)로 좁힌다. 어느 쪽으로도 분반을
        가리지 못할 때만 같은 코드끼리 합친다(공동수업은 구분할 수 없다)."""
        cands = sec_by_teacher.get((grade, name), [])
        if subj:
            filtered = [c for c in cands if c[2] == subj]
            if filtered:
                cands = filtered
        if len(cands) == 1:
            return ('분반', cands[0][0], cands[0][1])
        secs = [s for s, names in
                (codes.get((grade, code)) or {}).get('teachers', {}).items()
                if name in names]
        if len(secs) == 1:
            return ('입력분반', code, secs[0])
        return ('미특정', code, subj)

    def moving_matches(key, grade, subj):
        """교사시간표 이동 칸의 학년·과목이 코드 정의와 맞는지. 분반과목표에
        과목이 정의되어 있으면 칸에도 그 과목이 적혀 있어야 한다.
        맞으면 짝이 되는 코드를 돌려준다."""
        for code in moving_at.get(key, ()):
            for want_grade, want_subj in expected.get((code, key[0]), ()):
                if want_grade != grade:
                    continue
                if want_subj is not None and subj != want_subj:
                    continue
                return code
        return None

    room_claims = defaultdict(set)   # (학년, 실, 요일, 교시) -> {분반 신분}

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
        else:
            code = moving_matches(key, grade, subj)
            if code:
                actual.add(key)
                room_claims[(grade, room, day, per)].add(
                    resolve_section(grade, name, subj, code))
            else:
                what = (f'{name}: 이동수업 칸 내용이 코드 정의와 맞지 '
                        f'않습니다 ({text})')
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
                if text in meeting_names:
                    continue          # 회의·육아 등 비수업 칸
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

    # H7 교실 중복: 같은 학년의 이동수업 분반 둘이 같은 요일·교시에 같은
    # 강의실을 쓰면 안 된다. 분반 신분은 waves에서 좁히고, 좁히지 못하면
    # 코드가 다를 때만 잡는다(같은 코드의 같은 과목 분반·공동수업은
    # 구분할 수 없으므로 넘어간다).
    for (grade, room, day, per), ids in sorted(room_claims.items()):
        if len(ids) > 1:
            add('H7', f'{day} {per}교시',
                f'{grade}학년 {room}강의실을 같은 교시에 여러 이동수업 분반이 '
                f'쓰고 있습니다 ({len(ids)}개 분반)')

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
