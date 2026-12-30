#!/bin/bash
# macOS 설치: 이 폴더 안에 .venv를 만들고 정해진 판의 라이브러리를 설치한다.
cd "$(dirname "$0")/.."

fail() {
  echo "$1"
  read -r -p "엔터를 누르면 닫힙니다."
  exit 1
}

PY=""
for cand in python3.12 python3.13 python3.11 python3; do
  path=$(command -v "$cand" 2>/dev/null || true)
  [ -n "$path" ] || continue
  if "$path" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)'; then
    PY="$path"
    break
  fi
done
if [ -z "$PY" ]; then
  fail "파이썬 3.11 이상이 필요합니다(권장 3.12): https://www.python.org/downloads/"
fi

"$PY" -m venv .venv || fail "가상환경(.venv)을 만들지 못했습니다."
.venv/bin/python -m pip install --upgrade pip || fail "pip 업그레이드에 실패했습니다. 네트워크 연결을 확인하세요."
.venv/bin/python -m pip install -r requirements-gui.txt || fail "라이브러리 설치에 실패했습니다. 네트워크 연결을 확인하세요."
.venv/bin/python -m mandoopapa doctor || fail "설치 점검(doctor)에서 문제를 찾았습니다. 위 안내를 확인하세요."
read -r -p "설치가 끝났습니다. 엔터를 누르면 닫힙니다."
