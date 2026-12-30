"""W-078: 편제표 선택군 학점 자동 확정(A안: 부분 기입 확정, 전 행 기입 모호 경고) 검증."""
import tempfile
import unittest
from pathlib import Path

import openpyxl

from mandu.stem import programs

from mandu.grapes.sisu import workspace


def _make_curriculum_xlsx(path: Path, *, with_meta_sheet: bool = False):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "전학년"
    # 머리글 (3~4행, 실제 편제표와 동일한 2단 구조)
    ws.cell(3, 1, "구분")
    ws.cell(3, 2, "교과(군)")
    ws.cell(3, 3, "과목 유형")
    ws.cell(3, 4, "과목")
    ws.cell(3, 5, "기본 학점")
    ws.cell(3, 6, "운영 학점")
    ws.cell(3, 7, "1학년")
    ws.cell(3, 9, "2학년")
    ws.cell(3, 11, "3학년")
    for idx, lab in enumerate(["1학기", "2학기"] * 3, start=7):
        ws.cell(4, idx, lab)

    # 학교지정 1행 (5행)
    ws.cell(5, 1, "학교지정")
    ws.cell(5, 2, "국어")
    ws.cell(5, 3, "공통")
    ws.cell(5, 4, "공통국어1")
    ws.cell(5, 5, 4)
    ws.cell(5, 6, 4)
    ws.cell(5, 7, 4)

    # 선택군A (6~13행, 8과목 중 3칸에만 3·3·3 → 3선택 9학점 자동 확정)
    ws.merge_cells("A6:A13")
    ws.cell(6, 1, "선택군A")
    subs_a = ["인문학과 윤리", "동아시아 역사 기행", "세계시민과 지리", "사회와 문화",
              "물리학", "화학", "생명과학", "지구과학"]
    for i, name in enumerate(subs_a):
        r = 6 + i
        ws.cell(r, 2, "사회" if i < 4 else "과학")
        ws.cell(r, 3, "일반선택")
        ws.cell(r, 4, name)
        ws.cell(r, 5, 3)
        ws.cell(r, 6, 3)
        if i < 3:
            ws.cell(r, 9, 3)  # 2-1 열 3칸만 기입

    # 선택군B (14~15행, 2과목 중 1칸에만 3 → 1선택 3학점 자동 확정)
    ws.merge_cells("A14:A15")
    ws.cell(14, 1, "선택군B")
    for i, (area, name) in enumerate([("수학", "기하"), ("영어", "영어 독해와 작문")]):
        r = 14 + i
        ws.cell(r, 2, area)
        ws.cell(r, 3, "진로선택")
        ws.cell(r, 4, name)
        ws.cell(r, 5, 3)
        ws.cell(r, 6, 3)
        if i == 0:
            ws.cell(r, 10, 3)  # 2-2 열 1칸만 기입

    # 선택군X (16~19행, 4과목 전 행 모두 3 기입 → 진짜 모호: 미확인 경고 유지)
    ws.merge_cells("A16:A19")
    ws.cell(16, 1, "선택군X")
    for i, name in enumerate(["경제", "세계사", "윤리와 사상", "법과 사회"]):
        r = 16 + i
        ws.cell(r, 2, "사회")
        ws.cell(r, 3, "일반선택")
        ws.cell(r, 4, name)
        ws.cell(r, 5, 3)
        ws.cell(r, 6, 3)
        ws.cell(r, 11, 3)  # 3-1 열 전 행 기입

    if with_meta_sheet:
        ms = wb.create_sheet("선택군이수")
        ms.append(["선택군", "학년", "학기", "이수학점"])
        ms.append(["선택군A", 2, 1, 9])
        ms.append(["선택군B", 2, 2, 3])
        ms.append(["선택군X", 3, 1, 6])

    wb.save(path)


class ElectiveBlocksAutoConfirmTests(unittest.TestCase):
    def test_01_partial_fill_confirmed_and_full_fill_remains_ambiguous(self):
        with tempfile.TemporaryDirectory() as td:
            xlsx = Path(td) / "curr.xlsx"
            _make_curriculum_xlsx(xlsx, with_meta_sheet=False)

            m = programs.load("sisu")
            p = m.Project()
            m.load_curriculum(p, str(xlsx), "전학년")
            m.sync_career_rows(p)

            blocks = {(b["block"], b["grade"], b["sem"]): b["credits"] for b in p.blocks}
            # 부분 기입 선택군A(8중 3칸=9) · 선택군B(2중 1칸=3)은 자동 확정
            self.assertEqual(blocks.get(("선택군A", 2, 1)), 9.0)
            self.assertEqual(blocks.get(("선택군B", 2, 2)), 3.0)
            # 전 행 기입 선택군X(4중 4칸)는 모호 판정 유지(미확인)
            self.assertNotIn(("선택군X", 3, 1), blocks)
            self.assertTrue(any("선택군X" in msg for msg in p.curriculum_review))
            self.assertFalse(any("선택군A" in msg for msg in p.curriculum_review))
            self.assertFalse(any("선택군B" in msg for msg in p.curriculum_review))

            # 작업공간 직렬화에서도 선택군A·B는 확인 완료, 선택군X만 미확인
            proj = workspace.serialize_sisu_project(p, "file:test")
            by_blk = {g["block"]: g for g in proj["choice_groups"]}
            self.assertFalse(by_blk["선택군A"]["needs_confirm"])
            self.assertEqual(by_blk["선택군A"]["confirmed_credits"], 9.0)
            self.assertFalse(by_blk["선택군B"]["needs_confirm"])
            self.assertEqual(by_blk["선택군B"]["confirmed_credits"], 3.0)
            self.assertTrue(by_blk["선택군X"]["needs_confirm"])
            self.assertIsNone(by_blk["선택군X"]["confirmed_credits"])

    def test_02_explicit_meta_sheet_still_overrides(self):
        with tempfile.TemporaryDirectory() as td:
            xlsx = Path(td) / "curr_meta.xlsx"
            _make_curriculum_xlsx(xlsx, with_meta_sheet=True)

            m = programs.load("sisu")
            p = m.Project()
            m.load_curriculum(p, str(xlsx), "전학년")
            blocks = {(b["block"], b["grade"], b["sem"]): b["credits"] for b in p.blocks}
            self.assertEqual(blocks.get(("선택군A", 2, 1)), 9.0)
            self.assertEqual(blocks.get(("선택군B", 2, 2)), 3.0)
            self.assertEqual(blocks.get(("선택군X", 3, 1)), 6.0)
            self.assertEqual(p.curriculum_review, [])


if __name__ == "__main__":
    unittest.main()
