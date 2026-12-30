"""공식 엔진 파일이 배포판과 같은지 확인한다.

막지는 않는다. 다르면 "공식 배포판과 다른 수정판"이라고 알리기만 한다.
줄바꿈(CRLF/LF) 차이는 같은 것으로 본다(Windows에서 내려받아도 공식판으로 판정되도록).
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "ENGINE_MANIFEST.json"

# 보호 대상. 이 목록을 바꾸면 ENGINE_MANIFEST.json도 다시 만들어야 한다(tools/build_manifest.py).
PROTECTED_GLOBS = (
    "legacy/*.py",
    "mandu/**/*.py",
    "mandu/stem/data/*.json",
    "mandoopapa/runner.py",
    "mandoopapa/engine_bridge.py",
    "mandoopapa/gui_bridge.py",
    "mandoopapa/integrity.py",
    "mandoopapa/verify/*.py",
)


def digest(path):
    data = Path(path).read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def protected_files(root=ROOT):
    found = set()
    for pattern in PROTECTED_GLOBS:
        for path in root.glob(pattern):
            if path.is_file() and "__pycache__" not in path.parts:
                found.add(path.relative_to(root).as_posix())
    return sorted(found)


def build(root=ROOT, engine_label=""):
    return {
        "schema": 1,
        "engine": engine_label,
        "files": {name: digest(root / name) for name in protected_files(root)},
    }


def load_manifest(path=MANIFEST):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def check(root=ROOT, manifest=None):
    """{"official": bool, "engine": 이름, "changed": [...], "missing": [...], "added": [...], "error": 문구}"""
    try:
        if manifest is None:
            manifest = load_manifest(root / "ENGINE_MANIFEST.json")
    except (OSError, ValueError) as exc:
        return {"official": False, "engine": "", "changed": [], "missing": [], "added": [],
                "error": f"ENGINE_MANIFEST.json을 읽지 못했습니다: {exc}"}
    if not isinstance(manifest, dict) or not isinstance(manifest.get("files"), dict):
        return {"official": False, "engine": "", "changed": [], "missing": [], "added": [],
                "error": "ENGINE_MANIFEST.json 구조가 올바르지 않습니다 (schema 1: {\"engine\": ..., \"files\": {이름: 해시}})."}
    expected = manifest.get("files", {})
    changed, missing = [], []
    for name, value in expected.items():
        path = root / name
        if not path.is_file():
            missing.append(name)
        elif digest(path) != value:
            changed.append(name)
    added = [name for name in protected_files(root) if name not in expected]
    return {"official": not (changed or missing or added), "engine": manifest.get("engine", ""),
            "changed": changed, "missing": missing, "added": added, "error": ""}


def notice(result=None):
    """사람에게 보일 한 줄 또는 여러 줄 안내. 공식판이면 빈 문자열."""
    result = result or check()
    if result["official"]:
        return ""
    lines = ["※ 이 프로그램은 만두파파 공식 배포판과 다른 수정판입니다. 결과의 신뢰성은 수정한 사람이 확인해야 합니다."]
    if result["error"]:
        lines.append("  " + result["error"])
    for label, key in (("바뀐 파일", "changed"), ("없는 파일", "missing"), ("더한 파일", "added")):
        if result[key]:
            shown = ", ".join(result[key][:8]) + (f" 외 {len(result[key]) - 8}개" if len(result[key]) > 8 else "")
            lines.append(f"  {label}: {shown}")
    return "\n".join(lines)
