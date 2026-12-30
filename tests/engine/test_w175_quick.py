"""W-175 새 시간표 계산은 이동 배치 후보를 고르지 않고 곧바로 개선한다. 여러 후보를 고르게 하면 동시에 만든다. 자료는 가상이다."""
import json
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from mandu.grapes.placement import tasks as placement
from mandu.grapes.sisu import tasks as sisu
from mandu.grapes.timetable import tasks, timetable_runs as runs
from mandu.stem.worker import Context
from tests.engine.fake_data import School


class Together(unittest.TestCase):
    def search(self, answers, workers, rounds=3):
        """푸는 동안 겹친 수를 센다. answers: 번호 → 배치"""
        self.now = self.most = self.building = 0
        self.asked, lock = [], threading.Lock()

        def solve(*args):
            with lock:
                self.now += 1
                self.most = max(self.most, self.now)
            time.sleep(.1)
            with lock:
                self.now -= 1

        engine = SimpleNamespace(solve_with_stop=solve)

        def make(d, plan, puzzles, cfg, previous, excluded, index):
            self.building += 1
            self.assertEqual(self.building, 1)          # 모델은 한 번에 하나씩 만든다
            time.sleep(.01)
            self.building -= 1
            engine.solve_with_stop(None, None, None)
            self.asked.append((index, len(excluded)))
            place = answers[index] if answers[index] not in excluded else {"u": 99}
            return dict(status="FEASIBLE", placement=place)

        m = SimpleNamespace(backend=lambda: engine, solve_movement_candidate=make, staged_config=lambda book: dict(rounds=rounds))
        state, got = dict(generated=0), []
        with runs.movement_search(m, None, state, Mock(), workers=workers):
            m.staged_config(None)
            for i in range(rounds):
                got.append(m.solve_movement_candidate({}, {}, [], {}, None, got, i)["placement"])
        self.assertIs(engine.solve_with_stop, solve)
        self.assertEqual(state["generated"], rounds)
        return got

    def test_at_once_within_the_cores(self):
        self.assertEqual(self.search([{"u": 1}, {"u": 2}, {"u": 3}], 8), [{"u": 1}, {"u": 2}, {"u": 3}])
        self.assertEqual(self.most, 3)
        self.search([{"u": 1}, {"u": 2}, {"u": 3}], 2)
        self.assertEqual(self.most, 2)
        self.search([{"u": 1}, {"u": 2}, {"u": 3}], 1)
        self.assertEqual((self.most, self.asked), (1, [(0, 0), (1, 1), (2, 2)]))       # 한 코어면 예전과 같다

    def test_unfound_candidate_does_not_add_more(self):
        asked = []

        def make(*args):
            asked.append(args[6])
            return dict(status="UNKNOWN") if args[6] == 0 else dict(status="FEASIBLE", placement={"u": args[6]})
        m = SimpleNamespace(backend=lambda: SimpleNamespace(solve_with_stop=None), solve_movement_candidate=make, staged_config=Mock())
        state, have = dict(generated=0), [{"u": 0}]
        with runs.movement_search(m, None, state, Mock(), workers=2, total=4):
            for i in range(3):
                got = m.solve_movement_candidate({}, {}, [], {}, None, have, i)
                have += [got["placement"]] if "placement" in got else []
        self.assertEqual((sorted(asked), state["generated"]), ([0, 1, 2], 2))

    def test_same_placement_is_made_again(self):
        self.assertEqual(self.search([{"u": 1}, {"u": 1}, {"u": 3}], 8), [{"u": 1}, {"u": 99}, {"u": 3}])


class Quick(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root, cls.count = Path(tmp.name), 0
        school = School(cls.root, ["화학", "물리학", "생명과학", "지구과학"], pick=2, classes=4)
        plan = cls.run_task(sisu.sisu_import, curriculum=str(school.curriculum()), settings=school.settings, staff=school.staff)["file"]
        files = cls.run_task(placement.placement_import, students=str(school.students(grade=2)), settings=school.placement(grade=2))["files"]
        files = cls.run_task(placement.placement_solve, placements=files, seconds=5, seed=1)["files"]
        moves = cls.run_task(placement.placement_export, placements=files)
        work = cls.run_task(tasks.timetable_new, sisu=plan)["file"]
        work = cls.run_task(tasks.timetable_import_moves, manduy=work, moveplan=moves["moveplan"], links_file=moves["links"], hours=4)["file"]
        cls.work = cls.run_task(tasks.timetable_assign, manduy=work, semester=1, seed=1)["file"]

    @classmethod
    def run_task(cls, task, **args):
        cls.count += 1
        cls.folder = cls.root / f"작업{cls.count}"
        cls.folder.mkdir()
        with patch.object(sys, "argv", list(sys.argv)):
            return task(Context(cls.folder), **args)

    def test_starts_from_anything_and_improves(self):
        got = self.run_task(tasks.timetable_solve, manduy=self.work, semester=1, seconds=45, cores=4, mode="balance")
        self.assertEqual((got["student_issues"], got["heavy"]["run4"]), ([], 0))
        data = json.loads(next(self.folder.glob("결과/편성/비교_*/비교실행.json")).read_text(encoding="utf-8"))
        self.assertEqual(data["movement"], [])          # 후보를 고르는 단계가 없다
        stages = data["attempts"][0]["stages"]
        self.assertEqual((stages[0]["stage"], stages[0]["workers"]), ("첫 완성 해", 4))
        self.assertTrue(any(s["stage"].startswith("블록 교환") for s in stages))          # 이동수업 자리도 옮긴다
        run = runs.progress(self.folder)
        points = run["trends"]["balance"]
        self.assertLess(points[0][0], 20)
        self.assertLess(points[-1][1], points[0][1])
        self.assertEqual(min(a["metrics"]["balance"] for a in data["attempts"] if a.get("metrics")), points[-1][1])          # 화면의 점수가 저장한 시간표의 점수다

    def test_falls_back_when_the_first_does_not_fit(self):
        """대충 만든 배치로 시간표가 나오지 않으면 후보를 만드는 예전 방식으로 다시 한다."""
        real, calls = runs.run_search, []

        def search(m, folder, config, workers, candidates, **how):
            calls.append((candidates, how.get("quick"), config["total_seconds"]))
            if len(calls) == 1:
                (Path(folder) / "결과" / "편성" / "비교_x").mkdir()
                time.sleep(1.1)
                return 3
            sys.argv += ["--candidate-count", "1"]          # 시험 시간을 줄이려고 후보만 하나로
            return real(m, folder, config, workers, 1, **how)
        with patch.object(runs, "run_search", search):
            got = self.run_task(tasks.timetable_solve, manduy=self.work, semester=1, seconds=20, cores=4, mode="balance")
        self.assertEqual(got["student_issues"], [])
        self.assertEqual([c[:2] for c in calls], [(1, True), (None, None)])
        self.assertLess(calls[1][2], 20)

    def test_error_while_improving_keeps_the_timetable(self):
        """T-052: 개선이 오류로 끝나도 찾아 둔 시간표가 남는다."""
        broken = Mock(side_effect=RuntimeError("시험"))
        for also in (False, True):
            with self.subTest(also=also), patch.object(runs.timetable_swap, "optimize", broken):
                with patch.object(runs.timetable_repair, "optimize", broken if also else runs.timetable_repair.optimize):
                    got = self.run_task(tasks.timetable_solve, manduy=self.work, semester=1, seconds=45 if also else 42, cores=2, mode="balance")
                self.assertEqual(got["student_issues"], [])
                self.assertTrue(Path(got["timetable"]).is_file())

    def test_chosen_count_keeps_the_comparison(self):
        seen = []
        with patch.object(runs, "run_search", lambda *a, **how: seen.append((a[4], how)) or 2):
            for more in (dict(candidates=3), dict(mode="worst"), dict(mode="compare")):
                with self.assertRaises(tasks.TaskError):
                    self.run_task(tasks.timetable_solve, manduy=self.work, semester=1, seconds=20, cores=2, **dict(dict(mode="balance"), **more))
        self.assertEqual([(c, how["quick"], how["focus"]) for c, how in seen], [(3, False, False), (None, False, False), (None, False, False)])


if __name__ == "__main__":
    unittest.main()
