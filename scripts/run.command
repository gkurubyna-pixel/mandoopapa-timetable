#!/bin/bash
# macOS 실행: 인자가 없으면 시간표 화면을 띄운다. 예) scripts/run.command demo
cd "$(dirname "$0")/.."
if [ ! -x .venv/bin/python ]; then echo "먼저 scripts/install.command를 실행하세요."; exit 1; fi
if [ $# -eq 0 ]; then set -- gui timetable; fi
exec .venv/bin/python -B -m mandoopapa "$@"
