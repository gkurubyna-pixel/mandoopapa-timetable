"""이어 계산 기본 배치 수 및 작업 대기열의 가변 워커 검증."""
import json
import tempfile
import unittest
from unittest.mock import patch

from mandu.stem import jobs

from mandu.grapes.timetable import timetable_runs


class ResumeSearch(unittest.TestCase):
    def test_focus_existing_only_for_single_mode_resume(self):
        for mode in ("balance", "sum", "worst", "compare"):
            for strategy in ("screen", "staged"):
                config = {"mode": mode, "search": strategy}
                with self.subTest(mode=mode, strategy=strategy):
                    self.assertEqual(timetable_runs.search_count(config, None, True),
                                     None if mode == "compare" else 1)
                    self.assertIsNone(timetable_runs.search_count(config, None, False))
                    for count in (1, 2, 12):
                        for resume in (True, False):
                            self.assertEqual(timetable_runs.search_count(config, count, resume), count)

    def test_waiting_job_uses_capacity_at_start(self):
        with tempfile.TemporaryDirectory() as folder, patch("subprocess.Popen"), patch("threading.Thread.start"):
            manager = jobs.JobManager(folder, cores=11)
            manager.submit("other", cores=3)
            first = manager.submit("other", cores=1)
            queued = manager.submit("timetable.solve", cores=0, resume=True)
            self.assertEqual(queued.state, jobs.WAITING)
            first.state = jobs.DONE
            manager._start_waiting()
            self.assertEqual(queued.state, jobs.RUNNING)
            self.assertEqual(queued.cores, 8)
            order = json.loads((queued.folder / "작업.json").read_text())
            self.assertEqual(order["cores"], queued.cores)
            self.assertTrue(order["args"]["resume"])


class ClassRepair(unittest.TestCase):
    def setUp(self):
        from ortools.sat.python import cp_model
        self.cp = cp_model
        self.model = cp_model.CpModel()
        self.x = {(i, 0): self.model.NewBoolVar(str(i)) for i in range(10)}
        self.puzzles = [dict(id=i, grade=1, teacher=i, **{"class": i}) for i in range(10)]
        self.hint = dict.fromkeys(self.x, 1)

    def solve(self, scores, **options):
        from types import SimpleNamespace
        from mandu.grapes.timetable import timetable_repair
        self.calls = []

        def fake(engine, model, x, meta, puzzles, slots, seconds, mode, seed, stop, initial, *args):
            i = len(self.calls)
            self.calls.append((len(model.Proto().constraints), initial, seconds))
            score = scores[i]
            row = [{"stage": "검증"}]
            if score is None:
                return None, row
            result = dict(status=self.cp.OPTIMAL if i == 1 else self.cp.FEASIBLE,
                          metrics={"teachers": {0: {"cost": 100}}}, solver=SimpleNamespace(bound=1),
                          assignment=self.hint.copy(), key=(score,), last_improvement=0.1)
            return result, row

        return timetable_repair.optimize(fake, None, self.model, self.x, {}, self.puzzles, [],
                                         options.get("seconds", 90), "balance", 5,
                                         lambda: len(self.calls) == len(scores), self.hint)

    def test_only_local_proof_keep_best_on_worse_unknown_and_stop(self):
        best, records = self.solve([20, 10, 12, None])
        self.assertEqual(best["key"], (10,))
        self.assertEqual(best["status"], self.cp.FEASIBLE)
        self.assertIsNone(best["solver"].bound)
        self.assertEqual(best["end_reason"], "사용자 중단")
        self.assertEqual(len(records), 4)
        self.assertEqual([c[0] for c in self.calls], [0, 8, 7, 5])
        self.assertEqual(len(self.model.Proto().constraints), 0)

    def test_stall_reopens_every_class(self):
        self.solve([20] * 14)
        self.assertEqual(self.calls[-1][0], 0)
        self.assertEqual(self.calls[-1][2], 10)

    def test_missing_initial_solution_falls_back(self):
        best, records = self.solve([None, 11])
        self.assertEqual(best["key"], (11,))
        self.assertEqual(len(records), 2)
        self.assertEqual(self.calls[-1][0], 0)

    def test_short_budget_uses_legacy_once(self):
        self.solve([11], seconds=4)
        self.assertEqual(self.calls, [(0, self.hint, 4)])
