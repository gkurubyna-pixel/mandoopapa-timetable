"""엔진 판을 올릴 때만 쓴다: python tools/build_manifest.py "판 이름"

보호 파일의 해시를 ENGINE_MANIFEST.json에 다시 적는다. 공식 판은 저작권자만 올린다(CONTRIBUTING.md).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mandoopapa import integrity  # noqa: E402

label = sys.argv[1] if len(sys.argv) > 1 else integrity.load_manifest().get("engine", "")
data = integrity.build(engine_label=label)
integrity.MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"{label}: 파일 {len(data['files'])}개")
