"""시간표 화면의 계산이 판만두 알고리즘(engine_bridge)으로 가는지."""
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class BridgeTest(unittest.TestCase):
    def test_gui_points_engine_to_bridge_and_penalty(self):
        code = ("import sys; sys.path.insert(0, %r)\n"
                "from mandoopapa import gui_bridge\n"
                "m = gui_bridge.load(); T = m.backend(); prog, args = T.engine_command()\n"
                "print(args[-1]); print(m.common_policy_model.__module__)\n") % str(ROOT)
        env = dict(os.environ, QT_QPA_PLATFORM="offscreen")
        try:
            import PySide6  # noqa: F401
        except ImportError:
            self.skipTest("PySide6가 없습니다")
        out = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, env=env, timeout=120)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        lines = out.stdout.strip().splitlines()
        self.assertTrue(lines[-2].endswith("engine_bridge.py"), lines)
        self.assertEqual(lines[-1], "mandu.stem.timetable_penalty")

    def test_bridge_passes_help_to_original_engine(self):
        out = subprocess.run([sys.executable, "-B", str(ROOT / "mandoopapa" / "engine_bridge.py"), "--engine-only", "--help"],
                             capture_output=True, text=True, timeout=120)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        self.assertIn("--engine-only", out.stdout)


class RetryTest(unittest.TestCase):
    def test_quick_failure_retries_with_left_time_and_keeps_old_folders(self):
        import tempfile
        from unittest import mock
        sys.path.insert(0, str(ROOT))
        from mandoopapa import engine_bridge as B
        from mandu.grapes.timetable import timetable_runs
        from mandu.stem import programs, worker
        fake = mock.Mock(PARTIAL_EDIT_SHEET="부분수정기준")
        fake.policy_config.return_value = dict(mode="balance", adoption="policy", total_seconds=1800)
        fake.read_json_sheet.return_value = {}
        calls = []
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            (out / "비교_예전").mkdir(parents=True)

            def run(m, folder, config, workers, candidates, **kw):
                calls.append((list(sys.argv), config["total_seconds"], candidates, kw))
                if len(calls) == 1:
                    (out / "비교_이번").mkdir()
                    return 3
                return 0
            with mock.patch.object(programs, "load", return_value=fake), \
                 mock.patch.object(timetable_runs, "run_search", side_effect=run), \
                 mock.patch.object(worker, "limit_cores"), \
                 mock.patch("openpyxl.load_workbook"):
                code = B.main(["--engine-only", "--table", "T.xlsx", "--output", str(out), "--budget-seconds", "100"])
            names = sorted(p.name for p in out.iterdir())
        self.assertEqual(code, 0)
        self.assertEqual(names, ["비교_예전", "처음_비교_이번"])
        self.assertEqual(calls[0][1], 100)
        self.assertTrue(calls[0][3]["quick"])
        self.assertLessEqual(calls[1][1], 100)
        self.assertNotIn("--candidate-count", calls[1][0])
        self.assertIn("--budget-seconds", calls[1][0])


if __name__ == "__main__":
    unittest.main()
