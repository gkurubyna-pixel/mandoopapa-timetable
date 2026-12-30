#!/bin/bash
# macOS 설치: 이 폴더 안에 .venv를 만들고 정해진 판의 라이브러리를 설치한다.
cd "$(dirname "$0")/.."

fail() {
  echo "$1"
  read -r -p "엔터를 누르면 닫힙니다."
  exit 1
}

# 계산 엔진(OR-Tools)이 지원하는 파이썬은 3.11~3.14다. 3.12를 먼저 찾는다.
# 다른 파이썬을 쓰려면: MANDOOPAPA_PYTHON=/경로/python3.12 scripts/install.command
ok_version='import sys; sys.exit(0 if (3, 11) <= sys.version_info[:2] <= (3, 14) else 1)'
PY=""
for cand in "${MANDOOPAPA_PYTHON:-}" python3.12 python3.13 python3.11 python3.14 python3; do
  [ -n "$cand" ] || continue
  path=$(command -v "$cand" 2>/dev/null || true)
  [ -n "$path" ] || continue
  if "$path" -c "$ok_version" 2>/dev/null; then
    PY="$path"
    break
  fi
done
if [ -z "$PY" ]; then
  fail "파이썬 3.11~3.14가 필요합니다(권장 3.12). 지금 있는 파이썬: $(python3 -V 2>&1). https://www.python.org/downloads/ 에서 3.12를 설치하세요."
fi
echo "사용할 파이썬: $PY ($("$PY" -V 2>&1))"
rm -rf .venv
"$PY" -m venv .venv || fail "가상환경(.venv)을 만들지 못했습니다."
.venv/bin/python -m pip install --upgrade pip || fail "pip 업그레이드에 실패했습니다. 네트워크 연결을 확인하세요."
.venv/bin/python -m pip install -r requirements-gui.txt || fail "라이브러리 설치에 실패했습니다. 네트워크 연결을 확인하세요."
.venv/bin/python -m mandoopapa doctor || fail "설치 점검(doctor)에서 문제를 찾았습니다. 위 안내를 확인하세요."
read -r -p "설치가 끝났습니다. 엔터를 누르면 닫힙니다."
