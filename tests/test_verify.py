"""검증기 회귀 시험 — tests/fixtures/sample.manduy 를 변형해 H* 위반을 잡는다."""

import base64
import io
import json
import os
import unittest
from openpyxl import load_workbook

from mandoopapa.verify import verify_data, verify_file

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


if __name__ == '__main__':
    unittest.main()
