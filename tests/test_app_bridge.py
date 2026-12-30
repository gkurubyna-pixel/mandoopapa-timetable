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


if __name__ == "__main__":
    unittest.main()
