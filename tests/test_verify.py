"""검증기 회귀 시험 — tests/fixtures/sample.manduy 를 변형해 H* 위반을 잡는다."""

import base64
import contextlib
import io
import json
import os
import tempfile
import unittest
from openpyxl import load_workbook

from mandoopapa.verify import verify_data, verify_file
from mandoopapa.verify.__main__ import main as verify_main

SAMPLE = os.path.join(os.path.dirname(__file__), 'fixtures', 'sample.manduy')


def load_sample():
    with open(SAMPLE, encoding='utf-8') as f:
        return json.load(f)


def result_wb(data):
    return load_workbook(io.BytesIO(
        base64.b85decode(data['terms']['1']['result_bytes'])))


def reencode(data, wb):
    buf = io.BytesIO()
    wb.save(buf)
    data['terms']['1']['result_bytes'] = base64.b85encode(buf.getvalue()).decode('ascii')


def codes_of(data):
    out = verify_data(data)
    assert out['error'] == '' and out['terms']['1']['checked']
    return out, {v['code'] for v in out['terms']['1']['violations']}


def col_of(ws, label):
    for cell in ws[1]:
        if isinstance(cell.value, str) and cell.value.strip() == label:
            return cell.column
    raise KeyError(label)


def row_of(ws, cls):
    for row in ws.iter_rows(min_col=1, max_col=1):
        if row[0].value == cls:
            return row[0].row
    raise KeyError(cls)


def set_cell(ws, cls, label, value):
    ws.cell(row=row_of(ws, cls), column=col_of(ws, label)).value = value


def cell_value(ws, cls, label):
    return ws.cell(row=row_of(ws, cls), column=col_of(ws, label)).value


def class_slots(ws, cls):
    """{열라벨: 값} — 빈 칸은 ''."""
    r = row_of(ws, cls)
    out = {}
    for cell in ws[1]:
        if isinstance(cell.value, str) and '교시' in cell.value:
            v = ws.cell(row=r, column=cell.column).value
            out[cell.value.strip()] = str(v).strip() if v else ''
    return out


def slot_label(day, per):
    return f'{day} {per}교시'


def subjects_wb(data):
    return load_workbook(io.BytesIO(
        base64.b85decode(data['terms']['1']['subjects'])))


def table_wb(data):
    return load_workbook(io.BytesIO(
        base64.b85decode(data['terms']['1']['table'])))


def reencode_key(data, wb, key):
    buf = io.BytesIO()
    wb.save(buf)
    data['terms']['1'][key] = base64.b85encode(buf.getvalue()).decode('ascii')


def read_json_sheet(wb, name):
    rows = list(wb[name].iter_rows(values_only=True))
    return json.loads(''.join(str(r[0] or '') for r in rows[1:] if r))


def write_json_sheet(wb, name, data):
    if name in wb.sheetnames:
        del wb[name]
    ws = wb.create_sheet(name)
    text = json.dumps(data, ensure_ascii=False)
    ws.append(['만두 JSON', 1])
    for i in range(0, len(text), 24000):
        ws.append([text[i:i + 24000]])


class SamplePassTest(unittest.TestCase):
    def test_untouched_sample(self):
        result = verify_file(SAMPLE)
        self.assertEqual(result['error'], '')
        self.assertTrue(result['ok'])
        t1 = result['terms']['1']
        self.assertTrue(t1['checked'])
        self.assertEqual(t1['violations'], [])
        self.assertIn('적합', t1['engine_verdict'])
        t2 = result['terms']['2']
        self.assertFalse(t2['checked'])
        self.assertEqual(t2['violations'], [])
        self.assertTrue(t2['report'] == {} or 'teachers' in t2['report'])
        teachers = t1['report']['teachers']
        self.assertTrue(teachers and all(
            set(d) == {'max_consecutive', 'days_6plus'} for d in teachers.values()))

    def test_missing_file(self):
        result = verify_file(os.path.join(os.path.dirname(__file__), '없음.manduy'))
        self.assertFalse(result['ok'])
        self.assertNotEqual(result['error'], '')


class CorruptionTest(unittest.TestCase):
    """결과 xlsx를 고쳐 만든 변형이 각각 알맞은 위반 코드로 잡히는지 본다."""

    def check(self, edit, expected):
        data = load_sample()
        wb = result_wb(data)
        edit(wb)
        reencode(data, wb)
        out, got = codes_of(data)
        self.assertIn(expected, got,
                      f'{expected} 예상했으나 {got} / {out["terms"]["1"]["violations"]}')
        self.assertFalse(out['ok'])
        return out

    def test_h1_teacher_clash(self):
        # 국어2가 이미 가르치는 슬롯에 다른 반 같은 과목을 얹어 중복을 만든다.
        def edit(ws):
            ct = ws['반시간표']
            s1 = class_slots(ct, '1-1')
            s2 = class_slots(ct, '1-2')
            for label, v in s1.items():
                if v == '공통국어1(국어2)' and s2[label] and '국어2' not in s2[label]:
                    set_cell(ct, '1-2', label, '공통국어1(국어2)')
                    return
            raise AssertionError('클래시 만들 슬롯을 못 찾음')
        self.check(edit, 'H1')

    def test_h3_missing_hours(self):
        # 일반수업 한 칸을 지워 학급 시수를 모자라게 한다.
        def edit(ws):
            set_cell(ws['반시간표'], '1-1', slot_label('월', 2), None)
        self.check(edit, 'H3')

    def test_h3_extra_lesson(self):
        # 빈 칸에 없던 수업을 하나 더 넣는다 (그 슬롯에 국어2가 비어 있는지 확인).
        def edit(ws):
            ct = ws['반시간표']
            for cell in ct[1]:
                label = str(cell.value or '').strip()
                if '교시' not in label:
                    continue
                col = cell.column
                vals = {str(r[col - 1] or '')
                        for r in ct.iter_rows(min_row=2, values_only=True)}
                if any('국어2' in v for v in vals):
                    continue  # 국어2가 이미 있는 슬롯은 피한다
                if cell_value(ct, '1-1', label) in (None, ''):
                    set_cell(ct, '1-1', label, '공통국어1(국어2)')
                    return
            raise AssertionError('빈 슬롯을 못 찾음')
        self.check(edit, 'H3')

    def test_h3_wrong_teacher(self):
        # 그 반·과목 입력 교사가 아닌 사람(다른 반 수학 교사)으로 바꾼다.
        def edit(ws):
            ct = ws['반시간표']
            # 월 2교시 현재 1-1 공통수학1(수학3) → 1-2 교사 수학2로 교체.
            # 수학2가 그 슬롯에 다른 반을 가르치고 있지 않은지 확인.
            col = col_of(ct, slot_label('월', 2))
            values = {str(r[col - 1] or '') for r in ct.iter_rows(min_row=2, values_only=True)}
            self.assertFalse(any('수학2' in v for v in values))
            set_cell(ct, '1-1', slot_label('월', 2), '공통수학1(수학2)')
        self.check(edit, 'H3')

    def test_h2_code_missing_in_one_class(self):
        # 2학년 BB 코드를 2-3반에서만 지운다.
        def edit(ws):
            self.assertEqual(cell_value(ws['반시간표'], '2-3', slot_label('월', 2)), 'BB')
            set_cell(ws['반시간표'], '2-3', slot_label('월', 2), None)
        self.check(edit, 'H2')

    def test_h2_code_in_other_grade(self):
        # 2학년 코드를 3학년 반에 넣는다.
        def edit(ws):
            set_cell(ws['반시간표'], '3-1', slot_label('월', 2), 'BB')
        self.check(edit, 'H2')

    def test_h2_code_extra_slot(self):
        # 2학년 전 반의 빈 슬롯에 AA를 한 번 더 넣어 시수를 늘린다.
        def edit(ws):
            ct = ws['반시간표']
            for day in ('월', '화', '수', '목', '금'):
                for per in range(1, 8):
                    label = slot_label(day, per)
                    if all(class_slots(ct, f'2-{c}').get(label, '') == ''
                           for c in (1, 2, 3, 4)):
                        for c in (1, 2, 3, 4):
                            set_cell(ct, f'2-{c}', label, 'AA')
                        return
            raise AssertionError('전 반이 빈 슬롯을 못 찾음')
        self.check(edit, 'H2')

    def test_h4_fixed_placement_removed(self):
        # 고정 창체 칸(월 1교시)을 지운다.
        def edit(ws):
            self.assertEqual(cell_value(ws['반시간표'], '1-1', slot_label('월', 1)), '창체')
            set_cell(ws['반시간표'], '1-1', slot_label('월', 1), None)
        out = self.check(edit, 'H4')
        self.assertEqual({v['code'] for v in out['terms']['1']['violations']}, {'H4'})

    def test_h5_beyond_period_limit(self):
        # 1학년 화요일은 6교시까지인데 7교시에 수업을 넣는다.
        def edit(ws):
            self.assertIn(cell_value(ws['반시간표'], '1-1', slot_label('화', 7)), (None, ''))
            set_cell(ws['반시간표'], '1-1', slot_label('화', 7), '공통국어1(국어2)')
        self.check(edit, 'H5')

    def test_h6_teacher_sheet_mismatch(self):
        # 교사시간표의 일반수업 칸 하나를 다른 반으로 바꾼다.
        def edit(ws):
            ts = ws['교사시간표']
            for row in ts.iter_rows(min_row=2):
                for cell in row[1:]:
                    if isinstance(cell.value, str) and cell.value.startswith('2-3 '):
                        cell.value = '2-1 ' + cell.value.split(' ', 1)[1]
                        return
            raise AssertionError('교사시간표 일반수업 칸을 못 찾음')
        out = self.check(edit, 'H6')
        self.assertEqual({v['code'] for v in out['terms']['1']['violations']}, {'H6'})


class RegressionTest(unittest.TestCase):
    """독립 리뷰가 찾은 검증기 결함(1~11번)에 대한 회귀 시험."""

    def check(self, expected):
        data = load_sample()
        self.mutate(data)
        out, got = codes_of(data)
        self.assertIn(expected, got,
                      f'{expected} 예상했으나 {got} / {out["terms"]["1"]["violations"]}')
        self.assertFalse(out['ok'])
        return out

    def mutate(self, data):  # 각 시험에서 덮어쓴다
        raise AssertionError('mutate 정의 필요')

    # 1. 검사한 학기가 하나도 없으면 실패(종료 코드 2)
    def test_no_checked_terms(self):
        out = verify_data({'terms': {}})
        self.assertFalse(out['ok'])
        self.assertEqual(out['error'], '검증할 시간표 결과가 없습니다')
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, 'empty.manduy')
            with open(path, 'w', encoding='utf-8') as f:
                json.dump({'terms': {}}, f)
            with contextlib.redirect_stdout(io.StringIO()) as buf:
                code = verify_main([path])
        self.assertEqual(code, 2)
        self.assertIn('검증할 시간표 결과가 없습니다', buf.getvalue())

    # 2. 필수 구조가 없으면 H0(검증 불가), 생략이 아님
    def test_h0_missing_class_sheet(self):
        def m(data):
            wb = result_wb(data)
            del wb['반시간표']
            reencode(data, wb)
        self.mutate = m
        out = self.check('H0')
        self.assertTrue(out['terms']['1']['checked'])

    def test_h0_missing_teacher_sheet(self):
        def m(data):
            wb = result_wb(data)
            del wb['교사시간표']
            reencode(data, wb)
        self.mutate = m
        self.check('H0')

    def test_h0_missing_table(self):
        def m(data):
            del data['terms']['1']['table']
        self.mutate = m
        self.check('H0')

    def test_h0_missing_subjects(self):
        def m(data):
            del data['terms']['1']['subjects']
        self.mutate = m
        self.check('H0')

    def test_h0_missing_grade_periods(self):
        def m(data):
            del data['terms']['1']['grade_periods']['1']
        self.mutate = m
        self.check('H0')

    # 3. 교사 없는 일반 칸
    def test_h3_empty_teacher(self):
        def m(data):
            wb = result_wb(data)
            set_cell(wb['반시간표'], '1-1', slot_label('월', 2), '공통수학1()')
            reencode(data, wb)
        self.mutate = m
        self.check('H3')

    def test_h3_no_teacher_annotation(self):
        def m(data):
            wb = result_wb(data)
            set_cell(wb['반시간표'], '1-1', slot_label('월', 2), '공통수학1')
            reencode(data, wb)
        self.mutate = m
        self.check('H3')

    # 4 + 10. 교사별 시수 대조(합계는 같아도 교사별로 다르면 잡음, 메시지에 실제 시수)
    def test_h3_per_teacher_hours(self):
        def m(data):
            wb = result_wb(data)
            ct = wb['반시간표']
            col = col_of(ct, slot_label('월', 2))
            values = {str(r[col - 1] or '') for r in ct.iter_rows(min_row=2, values_only=True)}
            self.assertFalse(any('수학2' in v for v in values))  # H1 없게
            set_cell(ct, '1-1', slot_label('월', 2), '공통수학1(수학2)')
            reencode(data, wb)
        self.mutate = m
        out = self.check('H3')
        self.assertTrue(any(v['code'] == 'H3' and '수학3' in v['detail'] and '3시간' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    # 5. 중복 행/머리글/정의
    def test_h0_duplicate_class_row(self):
        def m(data):
            wb = result_wb(data)
            ct = wb['반시간표']
            r = row_of(ct, '1-1')
            ct.append([c.value for c in ct[r]])
            reencode(data, wb)
        self.mutate = m
        self.check('H0')

    def test_h0_duplicate_teacher_row(self):
        def m(data):
            wb = result_wb(data)
            ts = wb['교사시간표']
            r = row_of(ts, '국어1')
            ts.append([c.value for c in ts[r]])
            reencode(data, wb)
        self.mutate = m
        self.check('H0')

    def test_h0_duplicate_period_header(self):
        def m(data):
            wb = result_wb(data)
            wb['반시간표'].cell(row=1, column=40).value = '월 3교시'
            reencode(data, wb)
        self.mutate = m
        self.check('H0')

    def test_h0_duplicate_moving_code(self):
        def m(data):
            wb = subjects_wb(data)
            wb['이동수업'].append([2, 1, 'AA', '1,2,3,4', '화학2', '지구과학2', '물리1', '생명과학1'])
            reencode_key(data, wb, 'subjects')
        self.mutate = m
        self.check('H0')

    def test_h0_duplicate_input_row(self):
        def m(data):
            wb = subjects_wb(data)
            wb['국어'].append([1, '국어', '공통국어1', 4, 1, None, '국어2', 4,
                               None, None, None, None, None, None])
            reencode_key(data, wb, 'subjects')
        self.mutate = m
        self.check('H0')

    # 6. 이동수업의 교사시간표 대조
    def test_h6_moving_cell_removed(self):
        def m(data):
            wb = result_wb(data)
            ts = wb['교사시간표']
            self.assertEqual(cell_value(ts, '물리1', slot_label('월', 3)), '2-3 물리학')
            set_cell(ts, '물리1', slot_label('월', 3), None)  # AC 이동 칸 삭제
            reencode(data, wb)
        self.mutate = m
        out = self.check('H6')
        self.assertEqual({v['code'] for v in out['terms']['1']['violations']}, {'H6'})

    def test_h6_unexplained_teacher_cell(self):
        def m(data):
            wb = result_wb(data)
            ts = wb['교사시간표']
            self.assertEqual(cell_value(ts, '국어1', slot_label('월', 1)), None)
            set_cell(ts, '국어1', slot_label('월', 1), '1-1 공통국어1')
            reencode(data, wb)
        self.mutate = m
        out = self.check('H6')
        self.assertEqual({v['code'] for v in out['terms']['1']['violations']}, {'H6'})

    def test_h6_moving_room_number_may_differ(self):
        # 이동 칸의 앞 숫자는 강의실이고 분반 번호와 달라도 위반 아니다.
        # 단 같은 교시에 같은 강의실을 다른 분반이 쓰면 안 되므로(H7),
        # 네 분반의 강의실을 서로 겹치지 않게 바꿔 확인한다.
        data = load_sample()
        wb = result_wb(data)
        ts = wb['교사시간표']
        self.assertEqual(cell_value(ts, '물리1', slot_label('월', 3)), '2-3 물리학')
        set_cell(ts, '화학2', slot_label('월', 3), '2-2 화학')
        set_cell(ts, '지구과학2', slot_label('월', 3), '2-3 지구과학')
        set_cell(ts, '물리1', slot_label('월', 3), '2-4 물리학')
        set_cell(ts, '생명과학1', slot_label('월', 3), '2-1 생명과학')
        reencode(data, wb)
        out = verify_data(data)
        self.assertEqual(out['error'], '')
        self.assertTrue(out['ok'], out['terms']['1']['violations'])

    # 7. 교사시간표의 해석 불가 칸
    def test_h6_unparseable_cell(self):
        def m(data):
            wb = result_wb(data)
            set_cell(wb['교사시간표'], '국어1', slot_label('월', 1), '묵묵히 서 계심')
            reencode(data, wb)
        self.mutate = m
        self.check('H6')

    # 8. 교시 번호/요일 엄격 대조
    def test_h5_period_below_one(self):
        def m(data):
            wb = result_wb(data)
            ct = wb['반시간표']
            ct.cell(row=1, column=40).value = '월 0교시'
            set_cell(ct, '1-1', '월 0교시', '창체')
            reencode(data, wb)
        self.mutate = m
        self.check('H5')

    def test_h5_day_not_in_grade_periods(self):
        def m(data):
            del data['terms']['1']['grade_periods']['1']['화']
        self.mutate = m
        self.check('H5')

    # 9. 교사 이름은 쉼표로만 나눈다
    def test_teacher_split_comma_only(self):
        def m(data):
            wb = result_wb(data)
            set_cell(wb['반시간표'], '1-1', slot_label('월', 2), '공통수학1(수학2/수학3)')
            reencode(data, wb)
        self.mutate = m
        out = self.check('H3')
        self.assertTrue(any('수학2/수학3' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    # 11. 잘못된 입력은 추적 없이 오류 문구와 종료 코드 2
    def test_malformed_toplevel(self):
        out = verify_data([])
        self.assertFalse(out['ok'])
        self.assertTrue(out['error'])

    def test_malformed_terms(self):
        out = verify_data({'terms': 5})
        self.assertFalse(out['ok'])
        self.assertTrue(out['error'])

    def test_malformed_result_bytes(self):
        data = load_sample()
        data['terms']['1']['result_bytes'] = '!!!b85 아님!!!'
        out = verify_data(data)
        self.assertFalse(out['ok'])
        self.assertTrue(out['error'])
        self.assertEqual(out['terms'], {})

    def test_malformed_cli_exit_2(self):
        cases = ['[]', '{"terms": {}}', '{"terms": 5}']
        with tempfile.TemporaryDirectory() as tmp:
            for i, text in enumerate(cases):
                path = os.path.join(tmp, f'bad{i}.manduy')
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(text)
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(verify_main([path]), 2, text)
        data = load_sample()
        data['terms']['1']['result_bytes'] = '!!!b85 아님!!!'
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, 'badb85.manduy')
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(data, f)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(verify_main([path]), 2)


class Regression2Test(unittest.TestCase):
    """둘째 바퀴 독립 재검토(A~G)가 찾은 결함에 대한 회귀 시험."""

    def check(self, expected):
        data = load_sample()
        self.mutate(data)
        out, got = codes_of(data)
        self.assertIn(expected, got,
                      f'{expected} 예상했으나 {got} / {out["terms"]["1"]["violations"]}')
        self.assertFalse(out['ok'])
        return out

    def mutate(self, data):  # 각 시험에서 덮어쓴다
        raise AssertionError('mutate 정의 필요')

    # A. 여러 교사를 적은 한 칸은 학급에게는 수업 1시간이다.
    # 입력을 수학3 3시간 + 가상수학 1시간으로 바꾸고, 한 칸을 합쳐 쓴 뒤
    # 다른 수학 칸을 반시간표·교사시간표에서 함께 지우면 학급 합계가 모자라야 한다.
    def test_h3_combined_cell_counts_once_for_class(self):
        def m(data):
            swb = subjects_wb(data)
            ws = swb['수학']
            for row in ws.iter_rows(min_row=2):
                if row[0].value == 1 and row[2].value == '공통수학1' and row[4].value == 1:
                    row[7].value = 3            # 시수1
                    row[8].value = '가상수학'    # 교사2
                    row[9].value = 1            # 시수2
                    break
            else:
                raise AssertionError('수학 시트 1-1 행을 못 찾음')
            reencode_key(data, swb, 'subjects')
            wb = result_wb(data)
            ct = wb['반시간표']
            slots = [label for label, v in class_slots(ct, '1-1').items()
                     if v == '공통수학1(수학3)']
            self.assertEqual(len(slots), 4, slots)
            combine, drop = slots[0], slots[1]
            set_cell(ct, '1-1', combine, '공통수학1(수학3,가상수학)')
            set_cell(ct, '1-1', drop, None)
            ts = wb['교사시간표']
            self.assertEqual(cell_value(ts, '수학3', drop), '1-1 공통수학1')
            set_cell(ts, '수학3', drop, None)
            reencode(data, wb)
        self.mutate = m
        out = self.check('H3')
        self.assertTrue(any(v['code'] == 'H3' and '칸 수' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    # B. 교사시간표 이동 칸은 슬롯만이 아니라 내용(학년·강의실·과목)까지 본다.
    def test_h6_moving_wrong_subject(self):
        def m(data):
            wb = result_wb(data)
            self.assertEqual(cell_value(wb['교사시간표'], '물리1', slot_label('월', 3)), '2-3 물리학')
            set_cell(wb['교사시간표'], '물리1', slot_label('월', 3), '2-3 엉뚱한과목')
            reencode(data, wb)
        self.mutate = m
        self.check('H6')

    def test_h6_moving_wrong_grade(self):
        def m(data):
            wb = result_wb(data)
            set_cell(wb['교사시간표'], '물리1', slot_label('월', 3), '9-99 엉뚱한과목')
            reencode(data, wb)
        self.mutate = m
        out = self.check('H6')
        self.assertTrue(any(v['code'] == 'H6' and '9-99' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    def test_h6_moving_room_not_positive(self):
        def m(data):
            wb = result_wb(data)
            set_cell(wb['교사시간표'], '물리1', slot_label('월', 3), '2-0 물리학')
            reencode(data, wb)
        self.mutate = m
        self.check('H6')

    def test_h6_moving_room_only_is_valid(self):
        # 분반과목표에 그 분반의 과목이 없을 때만, 과목을 빼고 강의실만
        # 적은 이동 칸은 옳은 형식이다.
        data = load_sample()
        swb = subjects_wb(data)
        ws = swb['이동수업_분반과목']
        for row in ws.iter_rows(min_row=2):
            if row[0].value == 2 and row[1].value == 'AC' and row[2].value == 3:
                row[3].value = None
                break
        else:
            raise AssertionError('분반과목 AC-3 행을 못 찾음')
        reencode_key(data, swb, 'subjects')
        wb = result_wb(data)
        set_cell(wb['교사시간표'], '물리1', slot_label('월', 3), '2-3')
        reencode(data, wb)
        out = verify_data(data)
        self.assertEqual(out['error'], '')
        self.assertTrue(out['ok'], out['terms']['1']['violations'])

    # 셋째 바퀴: 2. 분반과목표에 과목이 정의된 분반의 칸에는 과목이 있어야 한다.
    def test_h6_moving_room_only_missing_subject(self):
        def m(data):
            wb = result_wb(data)
            self.assertEqual(cell_value(wb['교사시간표'], '물리1', slot_label('월', 3)),
                             '2-3 물리학')
            set_cell(wb['교사시간표'], '물리1', slot_label('월', 3), '2-3')
            reencode(data, wb)
        self.mutate = m
        self.check('H6')

    # 셋째 바퀴: 3. 이동 칸의 강의실은 waves에 있는 실제 강의실이어야 한다.
    def test_h6_moving_room_not_real(self):
        def m(data):
            wb = result_wb(data)
            set_cell(wb['교사시간표'], '물리1', slot_label('월', 3), '2-99 물리학')
            reencode(data, wb)
        self.mutate = m
        out = self.check('H6')
        self.assertTrue(any(v['code'] == 'H6' and '2-99' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    # C. 학년/반/학점/시수를 정수로 읽을 수 없는 교과표 행은 조용히 넘기지 않는다.
    def test_h0_unparseable_input_row(self):
        def m(data):
            swb = subjects_wb(data)
            ws = swb['국어']
            for row in ws.iter_rows(min_row=2):
                if row[0].value == 1 and row[2].value == '공통국어1' and row[4].value == 1:
                    row[0].value = '1학년'
                    break
            else:
                raise AssertionError('국어 시트 1-1 행을 못 찾음')
            reencode_key(data, swb, 'subjects')
            wb = result_wb(data)
            ct = wb['반시간표']
            for label, v in class_slots(ct, '1-1').items():
                if v.startswith('공통국어1('):
                    set_cell(ct, '1-1', label, None)
            reencode(data, wb)
        self.mutate = m
        out = self.check('H0')
        self.assertEqual({v['code'] for v in out['terms']['1']['violations']}, {'H0'})

    def test_h0_unparseable_hours_in_input(self):
        def m(data):
            swb = subjects_wb(data)
            ws = swb['영어']
            for row in ws.iter_rows(min_row=2):
                if row[0].value == 1 and row[2].value == '공통영어1' and row[4].value == 1:
                    row[7].value = '4시간'
                    break
            else:
                raise AssertionError('영어 시트 1-1 행을 못 찾음')
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        self.check('H0')

    # D. 고정배치 Sheet1에 같은 학급 행이 둘 이상 있으면 검증 불가.
    def test_h0_duplicate_fixed_class_row(self):
        def m(data):
            twb = table_wb(data)
            s1 = twb['Sheet1']
            r = row_of(s1, '1-1')
            s1.append([c.value for c in s1[r]])
            reencode_key(data, twb, 'table')
        self.mutate = m
        self.check('H0')

    # E. 교과표는 엔진이 쓰는 A..N 열만 읽는다. 오른쪽의 비고 같은 열은 무시.
    def test_subject_sheet_extra_column_ignored(self):
        data = load_sample()
        swb = subjects_wb(data)
        ws = swb['국어']
        ws.cell(row=1, column=15).value = '비고'
        for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
            if row[1].value:
                ws.cell(row=row[0].row, column=15).value = '국어2,4 확정'
        reencode_key(data, swb, 'subjects')
        out = verify_data(data)
        self.assertEqual(out['error'], '')
        self.assertTrue(out['ok'], out['terms']['1']['violations'])

    # F. grade_periods에 잘못된 타입이 들어 있으면 TypeError 대신 H0.
    def test_h0_bad_grade_periods_types(self):
        cases = [None, [1, 2], 'x',
                 {'1': None}, {'1': [7]}, {'1': '많음'},
                 {'1': {'월': '7', '화': 6}},
                 {'1': {'월': None, '화': 6}},
                 {'1': {'월': True, '화': 6}}]
        for bad in cases:
            def m(data, bad=bad):
                data['terms']['1']['grade_periods'] = bad
            self.mutate = m
            self.check('H0')

    # 셋째 바퀴: 1. 교과표 머리글에 같은 열 이름(교사N/시수N)이 A~N 안에
    # 둘 이상 있으면 조용히 첫째 열만 쓰지 않고 H0로 올린다.
    def test_h0_duplicate_subject_header(self):
        def m(data):
            swb = subjects_wb(data)
            ws = swb['수학']
            heads = [c.value for c in ws[1]]
            self.assertEqual(heads[7], '시수1')
            self.assertEqual(heads[9], '시수2')
            ws.cell(row=1, column=10).value = '시수1'   # 시수1이 둘이 된다
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        out = self.check('H0')
        self.assertTrue(any(v['code'] == 'H0' and '시수1' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])


class Regression3Test(unittest.TestCase):
    """셋째 바퇴 독립 재검토(1~7, 15~17, 20번)가 찾은 결함에 대한 회귀 시험."""

    def check(self, expected):
        data = load_sample()
        self.mutate(data)
        out, got = codes_of(data)
        self.assertIn(expected, got,
                      f'{expected} 예상했으나 {got} / {out["terms"]["1"]["violations"]}')
        self.assertFalse(out['ok'])
        return out

    def pass_check(self):
        """변형 뒤에도 깨끗하게 통과해야 하는 경우."""
        data = load_sample()
        self.mutate(data)
        out = verify_data(data)
        self.assertEqual(out['error'], '')
        self.assertTrue(out['ok'], out['terms']['1']['violations'])
        return out

    def mutate(self, data):  # 각 시험에서 덮어쓴다
        raise AssertionError('mutate 정의 필요')

    # 1. 엔진이 확정하지 않은 결과는 E1 실패
    def test_e1_result_unconfirmed(self):
        def m(data):
            data['terms']['1']['result_unconfirmed'] = True
        self.mutate = m
        out = self.check('E1')
        self.assertTrue(any('엔진이 확정하지 않은 결과' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    def test_e1_bad_engine_verdict(self):
        def m(data):
            wb = result_wb(data)
            wb['최종검증'].cell(row=1, column=1).value = \
                '최종 사용 판정: 부적합(학생 개인 시간표 오류)'
            reencode(data, wb)
        self.mutate = m
        out = self.check('E1')
        self.assertTrue(any('엔진이 확정하지 않은 결과' in v['detail']
                            and '부적합' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    def test_e1_moves_dirty(self):
        def m(data):
            data['terms']['1']['moves_dirty'] = True
        self.mutate = m
        out = self.check('E1')
        self.assertTrue(any('입력이 바뀐 뒤 다시 계산하지 않은 결과' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    def test_e1_stale_signature(self):
        def m(data):
            data['terms']['1']['result_signature'] = 'stale:' + \
                data['terms']['1']['result_signature']
        self.mutate = m
        out = self.check('E1')
        self.assertTrue(any('입력이 바뀐 뒤 다시 계산하지 않은 결과' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    # 2. 같은 학년 이동수업 분반 둘이 같은 교시에 같은 강의실을 쓰면 H7
    def test_h7_moving_room_clash(self):
        # 월 3교시 AC 분반: 화학2가 2-1 강의실을 쓰고 있는데 물리1 칸을
        # 2-1로 바꿔 두 분반이 같은 강의실을 쓰게 만든다.
        def m(data):
            wb = result_wb(data)
            ts = wb['교사시간표']
            self.assertEqual(cell_value(ts, '화학2', slot_label('월', 3)), '2-1 화학')
            set_cell(ts, '물리1', slot_label('월', 3), '2-1 물리학')
            reencode(data, wb)
        self.mutate = m
        self.check('H7')

    # 3. 교사N 열은 그대로 N분반 — 빈 칸이 있어도 분반 번호가 밀리지 않는다.
    def test_moving_sections_keep_positions_with_gap(self):
        # AC 행의 교사2 칸을 비우면(고정반 분리) 물리1은 여전히 3분반이고
        # 생명과학1은 4분반이다. 예전 검증기는 교사 목록을 한 줄로 합쳐
        # 물리1을 2분반(지구과학), 생명과학1을 3분반(물리학)으로 잘못 짝지어
        # 정상 결과를 H6으로 거부했다.
        def m(data):
            swb = subjects_wb(data)
            for row in swb['이동수업'].iter_rows(min_row=2):
                if row[2].value == 'AC':
                    row[5].value = None      # 교사2(지구과학2) 칸 비우기
                    break
            else:
                raise AssertionError('AC 행을 못 찾음')
            reencode_key(data, swb, 'subjects')
            wb = result_wb(data)
            ts = wb['교사시간표']
            self.assertEqual(cell_value(ts, '지구과학2', slot_label('월', 3)),
                             '2-2 지구과학')
            set_cell(ts, '지구과학2', slot_label('월', 3), None)  # 결과 칸도 함께 비움
            reencode(data, wb)
        self.mutate = m
        self.pass_check()

    # 4. 이동수업 시트의 학년·학점·참여 반을 읽지 못하면 조용히 넘기지
    # 않고 H0로 올린다(예외 크래시도 없어야 한다).
    def test_h0_moving_bad_credit(self):
        def m(data):
            swb = subjects_wb(data)
            for row in swb['이동수업'].iter_rows(min_row=2):
                if row[2].value == 'AC':
                    row[1].value = '1학점'
                    break
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        out = self.check('H0')
        self.assertTrue(any('학점' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    def test_h0_moving_bad_grade(self):
        def m(data):
            swb = subjects_wb(data)
            for row in swb['이동수업'].iter_rows(min_row=2):
                if row[2].value == 'AC':
                    row[0].value = '이학년'
                    break
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        self.check('H0')

    def test_h0_moving_bad_classes(self):
        def m(data):
            swb = subjects_wb(data)
            for row in swb['이동수업'].iter_rows(min_row=2):
                if row[2].value == 'AC':
                    row[3].value = '1~4'
                    break
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        out = self.check('H0')
        self.assertTrue(any('참여 반' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    def test_h0_moving_empty_classes(self):
        def m(data):
            swb = subjects_wb(data)
            for row in swb['이동수업'].iter_rows(min_row=2):
                if row[2].value == 'AC':
                    row[3].value = None
                    break
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        self.check('H0')

    # 5. 불리언·소수 시수, 1 미만 값, 교사만 있고 시수가 빈 칸은 H0.
    def test_h0_subject_zero_credit(self):
        def m(data):
            swb = subjects_wb(data)
            for row in swb['영어'].iter_rows(min_row=2):
                if row[0].value == 1 and row[2].value == '공통영어1' and row[4].value == 1:
                    row[3].value = 0
                    break
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        self.check('H0')

    def test_h0_subject_bool_hours(self):
        def m(data):
            swb = subjects_wb(data)
            for row in swb['영어'].iter_rows(min_row=2):
                if row[0].value == 1 and row[2].value == '공통영어1' and row[4].value == 1:
                    row[7].value = True
                    break
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        self.check('H0')

    def test_h0_subject_fractional_hours(self):
        def m(data):
            swb = subjects_wb(data)
            for row in swb['영어'].iter_rows(min_row=2):
                if row[0].value == 1 and row[2].value == '공통영어1' and row[4].value == 1:
                    row[7].value = 3.5
                    break
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        self.check('H0')

    def test_h0_subject_teacher_without_hours(self):
        def m(data):
            swb = subjects_wb(data)
            for row in swb['영어'].iter_rows(min_row=2):
                if row[0].value == 1 and row[2].value == '공통영어1' and row[4].value == 1:
                    row[7].value = None     # 시수1 비우기
                    break
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        self.check('H0')

    def test_h0_subject_zero_grade(self):
        def m(data):
            swb = subjects_wb(data)
            for row in swb['영어'].iter_rows(min_row=2):
                if row[0].value == 1 and row[2].value == '공통영어1' and row[4].value == 1:
                    row[0].value = 0
                    break
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        self.check('H0')

    # 6. 반시간표·교사시간표의 읽을 수 없는 빈 칸 아닌 행 라벨·교시 머리글은 H0.
    def test_h0_bad_class_row_label(self):
        def m(data):
            wb = result_wb(data)
            wb['반시간표'].append(['보충-1'])
            reencode(data, wb)
        self.mutate = m
        self.check('H0')

    def test_h0_bad_period_header(self):
        def m(data):
            wb = result_wb(data)
            wb['반시간표'].cell(row=1, column=40).value = '월 7'
            reencode(data, wb)
        self.mutate = m
        self.check('H0')

    def test_h0_bad_day_period_header(self):
        def m(data):
            wb = result_wb(data)
            wb['반시간표'].cell(row=1, column=40).value = '토 1교시'
            reencode(data, wb)
        self.mutate = m
        self.check('H0')

    def test_h0_teacher_sheet_number_row(self):
        def m(data):
            wb = result_wb(data)
            wb['교사시간표'].append([5, '묵묵히 서 계심'])
            reencode(data, wb)
        self.mutate = m
        self.check('H0')

    # 7. 결과의 '수업없음' 칸은 비수업 표기이지 H5·H2 위반이 아니다.
    def test_result_no_lesson_marker_ok(self):
        def m(data):
            wb = result_wb(data)
            ct = wb['반시간표']
            self.assertIn(cell_value(ct, '1-1', slot_label('화', 7)), (None, ''))
            set_cell(ct, '1-1', slot_label('화', 7), '수업없음')
            reencode(data, wb)
        self.mutate = m
        self.pass_check()

    # 7. 고정배치 Sheet1의 이동 코드는 옮길 수 있는 초기 배치라 H4로 재자리를
    # 요구하지 않는다. '이동잠금' 시트에 있는 칸만 제자리를 요구한다.
    def test_h4_moving_seed_may_move(self):
        def m(data):
            twb = table_wb(data)
            s1 = twb['Sheet1']
            self.assertNotEqual(cell_value(s1, '2-1', slot_label('월', 2)), 'AA')
            set_cell(s1, '2-1', slot_label('월', 2), 'AA')
            reencode_key(data, twb, 'table')
        self.mutate = m
        self.pass_check()

    def test_h4_locked_moving_stays(self):
        def m(data):
            twb = table_wb(data)
            s1 = twb['Sheet1']
            set_cell(s1, '2-1', slot_label('월', 2), 'AA')
            lock = twb.create_sheet('이동잠금')
            lock.append(['학년', '요일', '교시'])
            lock.append([2, '월', 2])
            reencode_key(data, twb, 'table')
        self.mutate = m
        self.check('H4')

    # 7. Sheet1에 과목명만 적은 과목 고정 칸은 결과에서 교사 표기가 붙어도 된다.
    def test_h4_fixed_subject_without_teacher(self):
        def m(data):
            twb = table_wb(data)
            s1 = twb['Sheet1']
            self.assertEqual(cell_value(s1, '1-1', slot_label('월', 2)), None)
            set_cell(s1, '1-1', slot_label('월', 2), '공통수학1')
            reencode_key(data, twb, 'table')
        self.mutate = m
        self.pass_check()

    # 7. Sheet1에 교사 이름을 직접 적은 칸은 배치금지 표시이지 배치가 아니다.
    def test_h4_teacher_ban_cell_ignored(self):
        def m(data):
            twb = table_wb(data)
            s1 = twb['Sheet1']
            self.assertIn(cell_value(s1, '1-1', slot_label('월', 6)), (None, ''))
            set_cell(s1, '1-1', slot_label('월', 6), '국어1')
            reencode_key(data, twb, 'table')
        self.mutate = m
        self.pass_check()

    # 15. 교사시간표의 '육아'·'회의'·회의 이름 칸은 비수업 칸이다.
    def test_teacher_sheet_childcare_cell_ok(self):
        def m(data):
            wb = result_wb(data)
            set_cell(wb['교사시간표'], '국어1', slot_label('월', 1), '육아')
            reencode(data, wb)
        self.mutate = m
        self.pass_check()

    def test_teacher_sheet_meeting_cell_ok(self):
        def m(data):
            wb = result_wb(data)
            set_cell(wb['교사시간표'], '국어1', slot_label('월', 1), '회의')
            reencode(data, wb)
        self.mutate = m
        self.pass_check()

    def test_teacher_sheet_named_meeting_cell_ok(self):
        def m(data):
            data['terms']['1']['settings']['meetings'].append(
                dict(code='Z', name='교과협의', slots=[('월', 1)],
                     teachers=['국어1']))
            wb = result_wb(data)
            set_cell(wb['교사시간표'], '국어1', slot_label('월', 1), '교과협의')
            reencode(data, wb)
        self.mutate = m
        self.pass_check()

    def test_moving_sheet_meeting_row_ignored(self):
        # 이동수업 시트에 저장된 회의 행(Z 코드)은 이동 코드 정의가 아니다.
        def m(data):
            swb = subjects_wb(data)
            swb['이동수업'].append([3, None, 'Z', '회의', '국어1'])
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        self.pass_check()

    # 16. 과목 칸이 공백만 있는 교과표 행은 건너뛴다. 머리글 비교는 공백을
    # 덮어 한다('교사 2' == '교사2').
    def test_whitespace_subject_row_skipped(self):
        def m(data):
            swb = subjects_wb(data)
            swb['국어'].append([1, '국어', ' ', 4, 1, None,
                                '국어2', 4, None, None, None, None, None, None])
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        self.pass_check()

    def test_subject_header_space_tolerated(self):
        def m(data):
            swb = subjects_wb(data)
            ws = swb['수학']
            heads = [c.value for c in ws[1]]
            self.assertEqual(heads[8], '교사2')
            ws.cell(row=1, column=9).value = '교사 2'
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        self.pass_check()

    # 17. 다른 학년에 같은 이동 코드가 있어도 중복이 아니다.
    def test_same_code_other_grade_not_duplicate(self):
        def m(data):
            swb = subjects_wb(data)
            swb['이동수업'].append(
                [3, 1, 'AA', '1,2,3,4', '역사2', '역사3', '정보2', '윤리1'])
            reencode_key(data, swb, 'subjects')
        self.mutate = m
        data = load_sample()
        self.mutate(data)
        out = verify_data(data)
        got = {v['code'] for v in out['terms']['1']['violations']}
        self.assertNotIn('H0', got,
                         f'H0 없어야 하는데 {out["terms"]["1"]["violations"]}')
        self.assertIn('H2', got)   # 3학년 AA는 배치가 없으므로 H2는 맞다
        self.assertFalse(out['ok'])

    # 20. --json 은 오류가 나도 항상 JSON을 출력한다.
    def test_json_error_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = os.path.join(tmp, '없는파일.manduy')
            with contextlib.redirect_stdout(io.StringIO()) as buf:
                code = verify_main([missing, '--json'])
            self.assertEqual(code, 2)
            parsed = json.loads(buf.getvalue())
            self.assertFalse(parsed['ok'])
            self.assertTrue(parsed['error'])
            empty = os.path.join(tmp, 'empty.manduy')
            with open(empty, 'w', encoding='utf-8') as f:
                f.write('{"terms": {}}')
            with contextlib.redirect_stdout(io.StringIO()) as buf:
                code = verify_main([empty, '--json'])
            self.assertEqual(code, 2)
            parsed = json.loads(buf.getvalue())
            self.assertFalse(parsed['ok'])
            self.assertEqual(parsed['error'], '검증할 시간표 결과가 없습니다')

    def test_json_success_output(self):
        with contextlib.redirect_stdout(io.StringIO()) as buf:
            code = verify_main([SAMPLE, '--json'])
        self.assertEqual(code, 0)
        parsed = json.loads(buf.getvalue())
        self.assertTrue(parsed['ok'])
        self.assertTrue(parsed['terms']['1']['checked'])


class Regression4Test(unittest.TestCase):
    """넷째 바퀴 독립 재검토(sol_review4)가 찬 결함에 대한 회귀 시험."""

    def check(self, expected):
        data = load_sample()
        self.mutate(data)
        out, got = codes_of(data)
        self.assertIn(expected, got,
                      f'{expected} 예상했으나 {got} / {out["terms"]["1"]["violations"]}')
        self.assertFalse(out['ok'])
        return out

    def pass_check(self):
        """변형 뒤에도 깨끗하게 통과해야 하는 경우."""
        data = load_sample()
        self.mutate(data)
        out = verify_data(data)
        self.assertEqual(out['error'], '')
        self.assertTrue(out['ok'], out['terms']['1']['violations'])
        return out

    def mutate(self, data):  # 각 시험에서 덮어쓴다
        raise AssertionError('mutate 정의 필요')

    # 1. '차수잠금ID'에 저장된 이동 잠금도 '이동잠금' 시트와 같이 지킨다.
    # 월 2교시에 잠근 AA를 결과가 BB로 두면 잡아야 한다.
    def test_h4_id_locked_moving_moved(self):
        def m(data):
            twb = table_wb(data)
            meta = read_json_sheet(twb, '연간이동구조')
            aa = next(o for o in meta['occurrences']
                      if o['grade'] == 2 and o['code'] == 'AA')
            write_json_sheet(twb, '차수잠금ID',
                             {aa['id']: dict(grade=2, day='월', period=2)})
            reencode_key(data, twb, 'table')
        self.mutate = m
        out = self.check('H4')
        self.assertTrue(any('잠긴 이동 차수' in v['detail'] and 'AA' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    def test_h4_id_locked_moving_stays_ok(self):
        # AA가 실제 있는 교시에 잠그면 통과해야 한다.
        wb = result_wb(load_sample())
        label = next(l for l, v in class_slots(wb['반시간표'], '2-1').items()
                     if v == 'AA')
        day = label.split()[0]
        per = int(label.split()[1].rstrip('교시'))

        def m(data):
            twb = table_wb(data)
            meta = read_json_sheet(twb, '연간이동구조')
            aa = next(o for o in meta['occurrences']
                      if o['grade'] == 2 and o['code'] == 'AA')
            write_json_sheet(twb, '차수잠금ID',
                             {aa['id']: dict(grade=2, day=day, period=per)})
            reencode_key(data, twb, 'table')
        self.mutate = m
        self.pass_check()

    def test_h0_malformed_id_locks(self):
        def m(data):
            twb = table_wb(data)
            write_json_sheet(twb, '차수잠금ID', '잘못된 값')
            reencode_key(data, twb, 'table')
        self.mutate = m
        self.check('H0')

    def test_stale_id_lock_ignored(self):
        # 없어진 차수를 가리키는 오래된 잠금은 엔진처럼 건너뛴다.
        def m(data):
            twb = table_wb(data)
            write_json_sheet(twb, '차수잠금ID',
                             {'없는차수': dict(grade=2, day='월', period=2)})
            reencode_key(data, twb, 'table')
        self.mutate = m
        self.pass_check()

    def test_h0_bad_id_lock_entry(self):
        def m(data):
            twb = table_wb(data)
            meta = read_json_sheet(twb, '연간이동구조')
            aa = next(o for o in meta['occurrences']
                      if o['grade'] == 2 and o['code'] == 'AA')
            write_json_sheet(twb, '차수잠금ID',
                             {aa['id']: dict(grade=2, day='월', period='2교시')})
            reencode_key(data, twb, 'table')
        self.mutate = m
        out = self.check('H0')
        self.assertTrue(any('차수잠금ID' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    # 2. 과목(교사) 고정 칸은 과목만이 아니라 교사까지 맞아야 한다.
    def test_h4_fixed_subject_teacher_mismatch(self):
        def m(data):
            twb = table_wb(data)
            s1 = twb['Sheet1']
            self.assertEqual(cell_value(s1, '1-1', slot_label('월', 2)), None)
            set_cell(s1, '1-1', slot_label('월', 2), '공통수학1(수학2)')
            reencode_key(data, twb, 'table')
        self.mutate = m
        out = self.check('H4')
        self.assertTrue(any(v['code'] == 'H4' and '교사 불일치' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    def test_h4_fixed_subject_matching_teacher_ok(self):
        def m(data):
            twb = table_wb(data)
            s1 = twb['Sheet1']
            set_cell(s1, '1-1', slot_label('월', 2), '공통수학1(수학3)')
            reencode_key(data, twb, 'table')
        self.mutate = m
        self.pass_check()

    # 3. H7은 같은 코드의 서로 다른 분반도 구별한다 — waves와 분반과목표가
    # 없으면 입력 이동수업표의 교사N 열로 분반을 가린다.
    def _strip_waves_and_section_subjects(self, data):
        data['terms']['1']['waves'] = []
        swb = subjects_wb(data)
        del swb['이동수업_분반과목']
        reencode_key(data, swb, 'subjects')

    def test_h7_same_code_sections_by_input_teachers(self):
        def m(data):
            self._strip_waves_and_section_subjects(data)
            wb = result_wb(data)
            ts = wb['교사시간표']
            self.assertEqual(cell_value(ts, '생명과학1', slot_label('월', 3)),
                             '2-4 생명과학')
            set_cell(ts, '생명과학1', slot_label('월', 3), '2-1 생명과학')
            reencode(data, wb)
        self.mutate = m
        out = self.check('H7')
        self.assertTrue(any('강의실' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    def test_h7_input_sections_distinct_rooms_ok(self):
        # waves·분반과목표가 없어도 강의실이 서로 다르면 통과해야 한다.
        def m(data):
            self._strip_waves_and_section_subjects(data)
        self.mutate = m
        self.pass_check()

    # 4. 회의에 배정된 교사는 그 교시에 수업이 없어야 한다.
    def test_h1_meeting_teacher_conflict(self):
        def m(data):
            data['terms']['1']['settings']['meetings'].append(
                dict(code='Z', name='교과협의', slots=[('월', 3)],
                     teachers=['물리1']))
        self.mutate = m
        out = self.check('H1')
        self.assertTrue(any(v['code'] == 'H1' and '회의' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    def test_h1_meeting_free_slot_ok(self):
        # 비어 있는 교시의 회의 배정은 위반이 아니다.
        def m(data):
            data['terms']['1']['settings']['meetings'].append(
                dict(code='Z', name='교과협의', slots=[('월', 1)],
                     teachers=['국어1']))
        self.mutate = m
        self.pass_check()

    # 5. 결과에 '최종검증' 시트가 없으면 엔진 확정을 못 본 것이므로 E1.
    def test_e1_missing_final_check_sheet(self):
        def m(data):
            wb = result_wb(data)
            del wb['최종검증']
            reencode(data, wb)
        self.mutate = m
        out = self.check('E1')
        self.assertTrue(any('최종검증' in v['detail']
                            for v in out['terms']['1']['violations']),
                        out['terms']['1']['violations'])

    # 6. 형식이 깨진 학기 메타데이터는 TypeError 대신 H0.
    def test_h0_malformed_term_metadata(self):
        cases = [('roster', 1), ('settings', 1), ('waves', 1)]
        for key, val in cases:
            def m(data, key=key, val=val):
                data['terms']['1'][key] = val
            self.mutate = m
            self.check('H0')

    def test_h0_malformed_meetings_metadata(self):
        cases = [1, [{'name': '협의', 'slots': [('월', 0)], 'teachers': ['국어1']}],
                 [{'name': '협의', 'slots': [('월', 2)], 'teachers': '국어1'}]]
        for val in cases:
            def m(data, val=val):
                data['terms']['1']['settings']['meetings'] = val
            self.mutate = m
            self.check('H0')

    def test_cli_json_malformed_roster(self):
        # roster: 1 이면 --json 도 오류 없이 JSON을 출력해야 한다.
        data = load_sample()
        data['terms']['1']['roster'] = 1
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, 'badroster.manduy')
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(data, f)
            with contextlib.redirect_stdout(io.StringIO()) as buf:
                code = verify_main([path, '--json'])
        self.assertEqual(code, 1)
        parsed = json.loads(buf.getvalue())
        self.assertFalse(parsed['ok'])
        self.assertEqual(parsed['error'], '')
        self.assertEqual(parsed['terms']['1']['violations'][0]['code'], 'H0')


if __name__ == '__main__':
    unittest.main()
