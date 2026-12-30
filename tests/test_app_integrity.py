"""무결성 검사와 검증기 독립성 시험."""
import ast
import contextlib
import io
import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from mandoopapa import integrity

ROOT = Path(__file__).resolve().parents[1]


class IntegrityTest(unittest.TestCase):
    def test_shipped_engine_is_official(self):
        result = integrity.check()
        self.assertTrue(result["official"], integrity.notice(result))

    def test_changed_missing_added_and_crlf(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in integrity.protected_files() + ["ENGINE_MANIFEST.json"]:
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / name, root / name)
            self.assertTrue(integrity.check(root)["official"])
            target = root / "mandu/stem/timetable_penalty.py"
            target.write_bytes(target.read_bytes().replace(b"\n", b"\r\n"))       # Windows 줄바꿈은 같은 것으로 본다
            self.assertTrue(integrity.check(root)["official"])
            target.write_bytes(target.read_bytes().replace(b"RUN4, LUNCH3", b"RUN4,  LUNCH3"))
            (root / "legacy/정원시수계산기_1.4.py").unlink()
            (root / "mandu/stem/extra.py").write_text("x = 1\n", encoding="utf-8")
            got = integrity.check(root)
            self.assertFalse(got["official"])
            self.assertEqual(got["changed"], ["mandu/stem/timetable_penalty.py"])
            self.assertEqual(got["missing"], ["legacy/정원시수계산기_1.4.py"])
            self.assertEqual(got["added"], ["mandu/stem/extra.py"])
            self.assertIn("수정판", integrity.notice(got))


class MalformedManifestTest(unittest.TestCase):
    def test_malformed_manifest_structure(self):
        for bad in ([], {"files": []}, {"files": 3}, "nope"):
            got = integrity.check(ROOT, manifest=bad)
            self.assertFalse(got["official"], bad)
            self.assertTrue(got["error"], bad)


class InterruptableStdout(io.BytesIO):
    """readline이 정해 둔 예외를 차례로 던지는 가짝 프로세스 출력."""

    def __init__(self, data=b"hello\n", readline_exc=None):
        super().__init__(data)
        self._exc = list(readline_exc or [])

    def readline(self, *args):
        if self._exc:
            raise self._exc.pop(0)
        return super().readline(*args)


class RunnerTest(unittest.TestCase):
    """runner: 상대 workdir 절대화, Ctrl+C는 읽기·proc.wait() 양쪽을 합쳐 센다."""

    class FakeProc:
        def __init__(self, wait_exc=None, readline_exc=None):
            self.stdout = InterruptableStdout(readline_exc=readline_exc)
            self.stdin = io.BytesIO()
            self.returncode = 0
            self.wait_exc = wait_exc
            self._wait_calls = 0
            self.killed = False

        def wait(self):
            self._wait_calls += 1
            if self.wait_exc and self._wait_calls <= len(self.wait_exc):
                raise self.wait_exc[self._wait_calls - 1]
            return self.returncode

        def kill(self):
            self.killed = True
            self.returncode = -9

    def setUp(self):
        self._cwd = os.getcwd()
        self._tmp = tempfile.mkdtemp()
        os.chdir(self._tmp)

    def tearDown(self):
        os.chdir(self._cwd)
        shutil.rmtree(self._tmp, ignore_errors=True)

    def run_fake(self, wait_exc=None, workdir="relwork", readline_exc=None):
        import mandoopapa.runner as runner
        proc = self.FakeProc(wait_exc, readline_exc)
        with mock.patch.object(runner.subprocess, "Popen", return_value=proc) as popen:
            with contextlib.redirect_stdout(io.StringIO()) as buf:
                answer = runner.run_task("demo_task", {}, workdir=workdir, echo=True)
        return answer, proc, popen, buf

    def test_relative_workdir_is_absolute(self):
        answer, proc, popen, _ = self.run_fake()
        folder = Path(answer["folder"])
        self.assertTrue(folder.is_absolute())
        self.assertEqual(folder.parent.name, "relwork")
        self.assertTrue(folder.name.endswith("demo_task"))
        self.assertTrue((folder / "작업.json").is_file())
        cmd = popen.call_args[0][0]
        self.assertTrue(Path(cmd[-1]).is_absolute(), cmd)
        self.assertEqual(json.loads((folder / "작업.json").read_text(encoding="utf-8"))["task"], "demo_task")
        self.assertEqual(answer["returncode"], 0)
        self.assertFalse(proc.killed)

    def test_keyboard_interrupt_during_wait_first_touches_stop_flag(self):
        answer, proc, _, buf = self.run_fake(wait_exc=[KeyboardInterrupt])
        self.assertTrue((Path(answer["folder"]) / "중지요청").is_file())
        self.assertFalse(proc.killed)
        self.assertEqual(answer["returncode"], 0)
        self.assertIn("[중지]", buf.getvalue())

    def test_keyboard_interrupt_during_wait_second_kills(self):
        answer, proc, _, _ = self.run_fake(wait_exc=[KeyboardInterrupt, KeyboardInterrupt])
        self.assertTrue((Path(answer["folder"]) / "중지요청").is_file())
        self.assertTrue(proc.killed)
        self.assertEqual(answer["returncode"], -9)

    def test_keyboard_interrupt_during_read_first_touches_stop_flag(self):
        answer, proc, _, buf = self.run_fake(readline_exc=[KeyboardInterrupt])
        self.assertTrue((Path(answer["folder"]) / "중지요청").is_file())
        self.assertFalse(proc.killed)
        self.assertEqual(answer["returncode"], 0)
        self.assertIn("[중지]", buf.getvalue())

    def test_keyboard_interrupt_during_read_second_kills(self):
        answer, proc, _, _ = self.run_fake(readline_exc=[KeyboardInterrupt, KeyboardInterrupt])
        self.assertTrue((Path(answer["folder"]) / "중지요청").is_file())
        self.assertTrue(proc.killed)
        self.assertEqual(answer["returncode"], -9)

    def test_keyboard_interrupt_counted_across_read_and_wait(self):
        # 읽는 동안 첫 Ctrl+C(중지 요청) + proc.wait() 중 둘째 Ctrl+C(강제 종료).
        answer, proc, _, _ = self.run_fake(readline_exc=[KeyboardInterrupt],
                                           wait_exc=[KeyboardInterrupt])
        self.assertTrue((Path(answer["folder"]) / "중지요청").is_file())
        self.assertTrue(proc.killed)
        self.assertEqual(answer["returncode"], -9)


class VerifierIndependenceTest(unittest.TestCase):
    def test_verifier_does_not_import_engine(self):
        for path in (ROOT / "mandoopapa/verify").glob("*.py"):
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                names = [a.name for a in node.names] if isinstance(node, ast.Import) else \
                    [node.module or ""] if isinstance(node, ast.ImportFrom) and node.level == 0 else []
                for name in names:
                    self.assertNotIn(name.split(".")[0], ("mandu", "legacy", "ortools"), f"{path.name}: {name}")


if __name__ == "__main__":
    unittest.main()
