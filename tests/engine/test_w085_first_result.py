import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from mandu.grapes.timetable import timetable_runs as runs


class FirstResult(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.folder = self.root / "편성"
        self.stop = self.root / "stop"
        self.cfg = dict(budget_mode="total", search="staged", mode="balance", total_seconds=1800,
                        candidates=6, trial_seconds=90, finalists=2)
        self.engine = SimpleNamespace(solve_movement_candidate=None, optimize_policy=None, policy_metrics=None,
                                      staged_config=lambda book: {"rounds": 6},
                                      policy_config=lambda *a: self.cfg, main=self.main,
                                      policy_rank=lambda metrics, *a: metrics["balance"])
        self.calls = []
        self.argv = ["engine", "--output", str(self.folder), "--budget-seconds", "1800"]
        self.cancel = False
        self.scores = [10, 20]

    def main(self):
        args = dict(zip(sys.argv[1::2], sys.argv[2::2]))
        i = len(self.calls)
        self.calls.append(args)
        out = Path(args["--output"]) / "비교_1"
        out.mkdir(parents=True)
        xlsx = out / "candidate.xlsx"
        xlsx.touch()
        record = dict(id=str(i), mode="balance", path=str(xlsx), seconds=5, metrics={"balance": self.scores[i]})
        (out / "비교실행.json").write_text(json.dumps(dict(input_digest="same", winners=[record], attempts=[record])))
        if self.cancel:
            self.stop.touch()
        return 0

    def run_search(self):
        with patch.object(sys, "argv", self.argv):
            code = runs.run_search(self.engine, self.root, self.cfg, 8, None)
            self.assertIs(sys.argv, self.argv)
        self.assertEqual(code, 0)
        return runs.winner(self.engine, self.folder, self.cfg)

    def test_resume_uses_original_hint_and_full_budget(self):
        self.argv += ["--start-from", "original.xlsx"]
        self.assertEqual(self.run_search()["id"], "0")
        self.assertEqual(self.calls, [{"--output": str(self.folder), "--budget-seconds": "1800",
                                       "--start-from": "original.xlsx"}])

    def test_fresh_has_no_injected_hint_or_preliminary_search(self):
        self.run_search()
        self.assertEqual(self.calls, [{"--output": str(self.folder), "--budget-seconds": "1800"}])
        self.assertEqual([x["recommended"] for x in runs.candidates(self.root)], [True])

    def test_stop_after_saved_result(self):
        self.cancel = True
        self.assertEqual(self.run_search()["id"], "0")
        self.assertEqual(len(self.calls), 1)

    def test_no_solution_returns_original_code(self):
        self.engine.main = lambda: 3
        self.assertEqual(runs.run_search(self.engine, self.root, self.cfg, 8, None), 3)

    def test_preserve_strategy_and_mode(self):
        for search, mode in [("screen", "balance"), ("staged", "balance"), ("screen", "compare")]:
            self.cfg.update(search=search, mode=mode)
            self.engine.main = lambda: self.calls.append(self.engine.policy_config().copy()) or 0
            self.assertEqual(runs.run_search(self.engine, self.root, self.cfg, 8, 4), 0)
            self.assertEqual(self.calls[-1], self.cfg)

    def test_previous_two_pass_results_remain_readable(self):
        with patch.object(sys, "argv", ["engine", "--output", str(self.folder / "출발")]):
            self.main()
        self.assertEqual(self.run_search()["id"], "0")
        self.assertEqual([x["recommended"] for x in runs.candidates(self.root)], [True, False])
