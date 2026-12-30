"""W-124 이어 계산의 블록 교환(이동수업+일반수업). 자료는 모두 가상이다."""
import contextlib
import io
import json
import os
import random
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from mandu.stem import programs, tasks, timetable_penalty, worker

from mandu.grapes.sisu import tasks as sisu_tasks

from mandu.grapes.placement import tasks as placement_tasks

from mandu.grapes.timetable import tasks as timetable_tasks, timetable_runs, timetable_swap as S
from tests.engine import result_audit
from tests.engine.fake_data import School

LONG = int(os.environ.get("MANDU_LONG") or 1)           # 밤샘 검토(tools/night.py)는 계산 시간을 이만큼 곱한다

class Parts(unittest.TestCase):
    def test_deck_does_not_repeat_until_all_are_used(self):
        deck = S.Deck(random.Random(1))
        seen = [tuple(sorted(deck.choose("a", range(5), 2))) for _ in range(20)]
        self.assertEqual((len(set(seen[:10])), len(set(seen[10:]))), (10, 10))
        self.assertEqual((deck.choose("b", [], 2), deck.choose("c", [3], 2)), ([], [3]))

    def test_seconds_fit_the_total(self):
        for total in (40, 100, 240, 480, 1800):
            long_, short, fix = S.plan_seconds(total)
            self.assertTrue(0 < short <= long_ < total and 0 < fix < total)

    def test_focus_picks_the_heaviest_day_and_the_lightest_day(self):
        info = {(d - 1) * 7 + p: dict(day=d, period=p) for d in range(1, 6) for p in range(1, 8)}
        lessons = {0: 1, 1: 2, 2: 3, 3: 4, 4: 8, 5: 9, 6: 15, 7: 29}          # 1일 4연강, 2일 2시간, 3·5일 1시간, 4일 없음
        pen = SimpleNamespace(names=["가"], fixed={"가": set()}, owner=dict.fromkeys(lessons, "가"), days=[1, 2, 3, 4, 5], last=7, noon=4)
        state = dict(meta=dict(penalty=pen), result=dict(assignment={(p, s): 1 for p, s in lessons.items()}))
        self.assertEqual(S.focus_days(state, info, 0), (1, 4))
        state["result"]["assignment"] = {(0, 1): 1}
        self.assertIsNone(S.focus_days(state, info, 0))


@unittest.skipUnless(shutil.which("node"), "node가 없습니다")
@unittest.skip("공개판에는 웹 화면(week.js)이 없다")
class Lunch(unittest.TestCase):
    def test_line_follows_the_school_lunch(self):
        """시간표 표의 점심 앞 교시에만 선을 긋는다. 설정이 없으면 4교시."""
        text = (Path(timetable_tasks.__file__).parent / "web" / "week.js").read_text(encoding="utf-8")
        lines = "\n".join(x for x in text.splitlines() if x.startswith(("const lunchAfter", "const lunchCol")))
        code = f"""const TT = {{now: {{data: null}}}};
{lines}
const heads = ["학급", "월 4교시", "화4", "수3", "금 5교시", "4차", "월4차"], pick = () => heads.filter(lunchCol);
const a = pick(); TT.now.data = {{settings: {{lunch_after: 3}}}}; console.log(JSON.stringify([a, pick()]));"""
        out = subprocess.run(["node", "-e", code], capture_output=True, text=True, check=True).stdout
        self.assertEqual(json.loads(out), [["월 4교시", "화4"], ["수3"]])


class Resume(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        holder = tempfile.TemporaryDirectory()
        cls.addClassCleanup(holder.cleanup)
        cls.tmp, cls.n = Path(holder.name), 0
        names = ["화학", "물리학", "생명과학", "지구과학"]
        school = School(cls.tmp, names, pick=2, classes=4, staff={"과학(화학)": 3, "과학(물리)": 3, "과학(생명과학)": 3, "과학(지구과학)": 3})
        pairs = [[a, b] for i, a in enumerate(names) for b in names[i + 1:]]
        run = cls.run_task
        sisu = run(sisu_tasks.sisu_import, curriculum=school.curriculum(), settings=school.settings, staff=school.staff)["file"]
        got = run(placement_tasks.placement_import, students=school.students(choices=[pairs[i % 6] for i in range(112)]), settings=school.placement())
        plan = run(placement_tasks.placement_export, placements=run(placement_tasks.placement_solve, placements=got["files"], seconds=5, seed=1)["files"])
        work = run(timetable_tasks.timetable_import_moves, manduy=run(timetable_tasks.timetable_new, sisu=sisu)["file"], moveplan=plan["moveplan"], links_file=plan["links"], hours=4)["file"]
        cls.first = run(timetable_tasks.timetable_solve, manduy=run(timetable_tasks.timetable_assign, manduy=work, semester=1, seed=1)["file"], semester=1, seconds=6, candidates=1, mode="balance")
        cls.m = programs.load("timetable")

    @classmethod
    def run_task(cls, task, **args):
        cls.n += 1
        folder = cls.tmp / f"작업{cls.n}"
        folder.mkdir()
        with contextlib.redirect_stdout(io.StringIO()):
            out = task(worker.Context(folder), **{k: str(v) if isinstance(v, Path) else v for k, v in args.items()})
        cls.folder = folder
        return out

    def resume(self, manduy, seconds=24, **more):
        with patch.object(S, "MIN_SECONDS", 10):
            return self.run_task(timetable_tasks.timetable_solve, manduy=manduy, semester=1, seconds=seconds * LONG, cores=2, resume=True, **more)

    def test_best_seen_timetable_is_the_one_saved(self):
        """솔버의 마지막 해가 도중에 본 해보다 나빠도, 화면에 보인 최고 점수의 시간표를 저장한다(W-142)."""
        original, calls = self.m.optimize_policy, []

        def ends_badly(E, model, x, meta, puzzles, slots, seconds, mode, seed, stop, initial=None, on_seed=None):
            calls.append(1)
            if len(calls) > 1:
                return original(E, model, x, meta, puzzles, slots, seconds, mode, seed, stop, initial, on_seed)
            start = original(E, model, x, meta, puzzles, slots, 0.3, mode, seed, stop, initial, None)       # 출발 시간표 그대로
            self.assertIsNotNone(start[0])
            better = original(E, model, x, meta, puzzles, slots, seconds - 1, mode, seed, stop, initial, on_seed)
            self.assertLess(better[0]["key"], start[0]["key"])
            return start

        with patch.object(self.m, "optimize_policy", ends_badly):
            done = self.resume(self.first["file"], seconds=12, candidates=1)
        self.assertEqual(len(calls), 2)                                       # 다시 확인한 뒤 저장했다
        shown = timetable_runs.progress(self.folder)["trends"]["balance"][-1][1]
        self.assertEqual(self.stages()["metrics"]["balance"], shown)
        self.assertEqual(done["student_issues"], [])
        _counts, bad, _places = self.audit(self.first["timetable"], done["timetable"], done["file"])
        self.assertEqual(bad, [])

    def stages(self):
        path = next(self.folder.glob("결과/편성/비교_*/비교실행.json"))
        return json.loads(path.read_text(encoding="utf-8"))["winners"][0]

    def audit(self, before, after, manduy):
        annual = self.m.load_annual(str(manduy), str(self.tmp / "캐시"))
        table, _s = self.m.decode_books(annual["terms"]["1"])
        E = self.m.backend()
        occ = self.m.read_json_sheet(table, "연간이동구조", {})["occurrences"]
        return result_audit.audit(before, after, occ, E.FACILITY_RULES, E.facility_match_puzzle, E.read_settings(table)[0]["lunch_after"])

    def test_movement_moves_and_every_hard_rule_holds(self):
        done = self.resume(self.first["file"])
        best = self.stages()
        self.assertTrue(any(s["stage"].startswith("블록 교환") for s in best["stages"]))
        self.assertTrue(any("채택" in s["stage"] for s in best["stages"]))
        # 이동수업 탐색을 곧바로 시작하고, 채택할 때마다 실제 점수를 확인한다(W-125)
        names = [s["stage"] for s in best["stages"]]
        first = next(i for i, n in enumerate(names) if n.startswith("블록 교환"))
        self.assertLessEqual(sum(s["seconds"] for s in best["stages"][:first]), S.OPEN_SECONDS + 1)
        self.assertTrue(all(names[i + 1] == "첫 완성 해" for i, n in enumerate(names[:-1]) if n.endswith("채택")))
        self.assertEqual((done["students"], done["student_issues"]), (112, []))
        _c, _b, start = self.audit(self.first["timetable"], self.first["timetable"], done["file"])
        counts, bad, places = self.audit(self.first["timetable"], done["timetable"], done["file"])
        self.assertEqual(bad, [])
        self.assertEqual((counts["차수중복"], counts["같은과목하루2"]), (0, 0))
        self.assertNotEqual(places, start)                                    # 이동수업 자리가 실제로 바뀌었다
        self.assertEqual((counts["day6"], done["heavy"]["day6"], done["heavy"]["lunch3"]), (done["heavy"]["day6"], counts["day6"], counts["lunch3"]))
        points = timetable_runs.progress(self.folder)["trends"]["balance"]
        self.assertEqual(points[-1][1], best["metrics"]["balance"])            # 화면의 최고 기록 = 저장한 결과의 점수
        self.assertLess(points[-1][1], points[0][1])
        again = self.resume(done["file"], seconds=12)                          # 옮긴 결과에서 다시 이어 계산
        self.assertEqual(again["student_issues"], [])
        self.assertLessEqual(self.stages()["metrics"]["balance"], best["metrics"]["balance"])

    def test_locked_movement_stays(self):
        annual = self.m.load_annual(str(self.first["file"]), str(self.tmp / "캐시"))
        term = annual["terms"]["1"]
        table, subjects = self.m.decode_books(term)
        E = self.m.backend()
        _c, _b, start = self.audit(self.first["timetable"], self.first["timetable"], self.first["file"])
        # 결과의 이동 위치를 입력 표에 쓰고 모두 잠근다.
        sheet = table["Sheet1"]
        cols = {E.slot_key(c.value): c.column for c in sheet[1] if E.slot_key(c.value)}
        rows = {E.class_key(r[0].value): r[0].row for r in sheet.iter_rows(min_row=2) if E.class_key(r[0].value)}
        occ = {(o["grade"], o["code"]): o for o in self.m.read_json_sheet(table, "연간이동구조", {})["occurrences"]}
        for (g, code), o in occ.items():
            for c in o["participants"]:
                for col in cols.values():
                    if str(sheet.cell(rows[g, c], col).value or "").strip() == code:
                        sheet.cell(rows[g, c], col).value = None
        locks = E.ensure_sheet(table, E.LOCK_SHEET, ["학년", "요일", "교시"])
        for (g, code), (day, period) in start.items():
            for c in occ[g, code]["participants"]:
                sheet.cell(rows[g, c], cols[day, period]).value = code
            locks.append([g, day, period])
        self.m.encode_books(term, table, subjects)
        path = self.tmp / "잠금.manduy"
        self.m.save_annual(str(path), annual)
        done = self.resume(str(path), seconds=14)
        _c, bad, places = self.audit(self.first["timetable"], done["timetable"], done["file"])
        self.assertEqual((bad, places), ([], start))

    def test_failed_swap_keeps_the_start_and_polishes(self):
        with patch.object(S.Joint, "solve", lambda *a, **k: (None, None, None, "INFEASIBLE")):
            done = self.resume(self.first["file"], seconds=14)
        self.assertEqual(done["student_issues"], [])
        names = [s["stage"] for s in self.stages()["stages"]]
        self.assertEqual(sum(n.startswith("블록 교환") for n in names), 1)
        self.assertTrue(any("개 반 개선" in n for n in names[names.index(next(n for n in names if n.startswith("블록 교환"))):]))

    def test_sum_mode_and_other_paths(self):
        self.resume(self.first["file"], seconds=20, mode="sum")
        self.assertTrue(any(s["stage"].startswith("블록 교환") for s in self.stages()["stages"]))
        with patch.object(S, "optimize", side_effect=AssertionError("부르면 안 된다")):
            self.resume(self.first["file"], seconds=11, candidates=1)          # 후보 수를 정하면 이전 방식
            self.run_task(timetable_tasks.timetable_solve, manduy=self.first["file"], semester=1, seconds=12, resume=True)      # 짧은 계산


class Penalty(unittest.TestCase):
    def test_moving_lessons_use_the_given_reference(self):
        """결합 모델의 벌점이 이동수업을 교사 수업으로 세고, 쏠림 기준은 지금 배치의 것을 쓴다."""
        from tests.engine.test_w123_penalty import SLOTS, school
        s = school(random.Random(3))
        moving = {"M0": "T0"}
        x = {**s.x, ("M0", 1): s.model.NewConstant(1)}
        m = SimpleNamespace(opportunity_limit=lambda *a: 2)
        E = SimpleNamespace(TEACHER_FIXED_DETAILS={}, FACILITY_RULES=[], facility_match_puzzle=None, PE_SHARED_CLASS_HOUR_PENALTY=30, level_weight=lambda _k, v: v)
        got = timetable_penalty.Penalty(m, E, s.model, x, s.meta, [dict(id=p, teacher=p[:2]) for p, _s in s.want], SLOTS, moving=moving.items(), like=s.pen)
        self.assertEqual((got.base, got.weekly), (s.pen.base, s.pen.weekly))
        self.assertEqual(len(got.cells["T0", (1, 1)]), len([1 for p, c in x if c == 1 and (p == "M0" or p.startswith("T0"))]))


if __name__ == "__main__":
    unittest.main()
