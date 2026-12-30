"""가상 구버전 시간표 한 파일로 교사 배정과 편성 기준 검증."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from mandu.stem import programs, tasks, worker

from mandu.grapes.timetable import tasks as timetable_tasks, timetable_ws


def example(path):
    m = programs.load("timetable")
    data = m.new_annual()
    term = data["terms"]["1"]
    term["result"] = r"C:\old\missing.xlsx"
    term["roster"] = [dict(id=str(i), name=name, bucket="과학" if i < 3 else "국어")
                      for i, name in enumerate(["교사가", "교사나", "교사다", "교사라"])]
    term["waves"] = [dict(id="wave", sync="same", label="A", grade=2, hours=3, participants=[1, 2],
                          sections=[dict(id=str(i), subject=subject, bucket="과학", room=i+1, fixed=None,
                                         teachers=[dict(teacher=term["roster"][i]["name"], hours=3)])
                                    for i, subject in enumerate(["화학", "물리학"])])]
    table, subjects = m.decode_books(term)
    m.write_json_sheet(table, m.POLICY_SHEET, dict(m.POLICY_DEFAULTS, mode="v24"))
    m.encode_books(term, table, subjects)
    path.write_text(json.dumps(data), encoding="utf-8")


def update(*parts, section="0"):
    return {"wave": "wave", "id": section, "teachers": [
        {"teacher": name, "hours": hours} for name, hours in parts]}


class TimetableTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src = self.root / "old.manduy"
        example(self.src)
        self.dst = self.root / "new.manduy"

    def save(self, *updates):
        return timetable_ws.apply_timetable_patch(self.src, self.dst, {"moving_sections": list(updates)}, "new")

    def test_original_and_other_sections_unchanged(self):
        before = self.src.read_bytes()
        data = self.save(update(("교사가", 2), ("교사다", 1)))
        self.assertEqual(before, self.src.read_bytes())
        self.assertTrue(data["requires_mode"])
        self.assertFalse(data["has_result"])
        first, second = data["moving_sections"]
        self.assertEqual([x["hours"] for x in first["teachers"]], [2, 1])
        self.assertEqual(second["teachers"], [{"teacher": "교사나", "hours": 3}])
        self.assertNotIn("교사라", first["choices"])
        self.assertNotIn("students", data)
        other = timetable_ws.load_timetable_workspace(self.dst, "new", 2)
        self.assertEqual(other["moving_sections"], [])
        self.assertFalse(other["requires_mode"])

    def test_conflict_hours_roster_and_id(self):
        for row in (update(("교사나", 3)), update(("교사라", 3)), update(("교사가", 2)),
                    update(("교사가", 3.5)), update(section="missing")):
            with self.subTest(row=row), self.assertRaises(ValueError):
                self.save(row)
            self.assertFalse(self.dst.exists())

    def test_swap_and_clear(self):
        data = self.save(update(("교사나", 3)), update(("교사가", 3), section="1"))
        self.assertEqual(data["preflight"]["moving_assigned"], 2)
        self.src, self.dst = self.dst, self.root / "next.manduy"
        self.assertEqual(self.save(update())["preflight"]["moving_unassigned"], 1)

    def test_v24_no_implicit_mode(self):
        for mode in (None, "v24", "unknown"):
            with self.assertRaisesRegex(ValueError, "편성 기준"):
                timetable_tasks.timetable_solve(worker.Context(self.root), self.src, 1, legacy_mode=mode)

    def test_mode_reaches_preparation_without_overwriting_source(self):
        m = programs.load("timetable")
        original = self.src.read_bytes()
        for mode in ("balance", "sum", "worst"):
            with self.subTest(mode=mode), patch.object(m, "materialize_fixed_homes", side_effect=StopIteration) as prepare:
                with self.assertRaises(StopIteration):
                    timetable_tasks.timetable_solve(worker.Context(self.root), self.src, 1, legacy_mode=mode)
                self.assertEqual(m.policy_config(prepare.call_args.args[1])["mode"], mode)
                self.assertEqual(self.src.read_bytes(), original)
