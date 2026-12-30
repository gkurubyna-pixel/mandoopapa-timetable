#!/bin/bash
# macOS 실행: 인자가 없으면 시간표 화면을 띄운다. 예) scripts/run.command demo
cd "$(dirname "$0")/.."
if [ ! -x .venv/bin/python ]; then
  echo "먼저 scripts/install.command를 실행하세요."
  read -r -p "엔터를 누르면 닫힙니다."
  exit 1
fi
if [ $# -eq 0 ]; then set -- gui timetable; fi
.venv/bin/python -B -m mandoopapa "$@"
status=$?
if [ $status -ne 0 ]; then
  echo "실행에 실패했습니다(종료 코드 $status)."
  read -r -p "엔터를 누르면 닫힙니다."
  exit $status
fi
