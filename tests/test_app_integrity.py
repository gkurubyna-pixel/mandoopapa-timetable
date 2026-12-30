"""무결성 검사와 검증기 독립성 시험."""
import ast
import shutil
import tempfile
import unittest
from pathlib import Path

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
