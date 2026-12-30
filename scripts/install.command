#!/bin/bash
# macOS 설치: 이 폴더 안에 .venv를 만들고 정해진 판의 라이브러리를 설치한다.
set -e
cd "$(dirname "$0")/.."
PY=$(command -v python3.12 || command -v python3 || true)
if [ -z "$PY" ]; then echo "파이썬 3.12를 먼저 설치하세요: https://www.python.org/downloads/"; read -r -p "엔터를 누르면 닫힙니다."; exit 1; fi
"$PY" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)' || { echo "파이썬 3.11 이상이 필요합니다(지금: $("$PY" -V))."; exit 1; }
"$PY" -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements-gui.txt
.venv/bin/python -m mandoopapa doctor
read -r -p "설치가 끝났습니다. 엔터를 누르면 닫힙니다."
