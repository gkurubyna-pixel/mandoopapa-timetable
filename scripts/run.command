#!/bin/bash
# macOS 실행: 인자가 없으면 시간표 화면을 띄운다. 예) scripts/run.command demo
# 바로가기(심볼릭 링크)로 실행해도 실제 저장소 폴더로 간다.
here="$0"
while [ -L "$here" ]; do
  link=$(readlink "$here")
  case "$link" in /*) here="$link" ;; *) here="$(dirname "$here")/$link" ;; esac
done
cd -P "$(dirname "$here")/.." || { echo "저장소 폴더로 이동하지 못했습니다."; read -r -p "엔터를 누르면 닫힙니다."; exit 1; }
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
