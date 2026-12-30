#!/bin/bash
# macOS 설치: 이 폴더 안에 .venv를 만들고 정해진 판의 라이브러리를 설치한다.
# 바로가기(심볼릭 링크)로 실행해도 실제 저장소 폴더로 간다.
here="$0"
while [ -L "$here" ]; do
  link=$(readlink "$here")
  case "$link" in /*) here="$link" ;; *) here="$(dirname "$here")/$link" ;; esac
done
cd -P "$(dirname "$here")/.." || { echo "저장소 폴더로 이동하지 못했습니다."; read -r -p "엔터를 누르면 닫힙니다."; exit 1; }

fail() {
  echo "$1"
  read -r -p "엔터를 누르면 닫힙니다."
  exit 1
}

# 계산 엔진(OR-Tools)이 지원하는 파이썬은 3.11~3.14다. 3.12를 먼저 찾는다.
# 다른 파이썬을 쓰려면: MANDOOPAPA_PYTHON=/경로/python3.12 scripts/install.command
ok_version='import sys; sys.exit(0 if (3, 11) <= sys.version_info[:2] <= (3, 14) else 1)'
PY=""
cands="${MANDOOPAPA_PYTHON:-} python3.12 python3.13 python3.11 python3.14"
for d in /opt/homebrew/bin /usr/local/bin /Library/Frameworks/Python.framework/Versions/3.12/bin \
         /Library/Frameworks/Python.framework/Versions/3.13/bin /Library/Frameworks/Python.framework/Versions/3.11/bin \
         /Library/Frameworks/Python.framework/Versions/3.14/bin; do
  for v in 3.12 3.13 3.11 3.14; do cands="$cands $d/python$v"; done
done
cands="$cands python3"
for cand in $cands; do
  path=$(command -v "$cand" 2>/dev/null || true)
  [ -n "$path" ] || continue
  # 개발자 도구가 없는 맥의 /usr/bin/python3는 설치 창만 띄우므로 건너뛴다
  if [ "$path" = "/usr/bin/python3" ] && ! xcode-select -p >/dev/null 2>&1; then continue; fi
  if "$path" -c "$ok_version" 2>/dev/null; then
    PY="$path"
    break
  fi
done
if [ -z "$PY" ]; then
  fail "파이썬 3.11~3.14가 필요합니다(권장 3.12). https://www.python.org/downloads/ 에서 3.12를 설치하세요."
fi
echo "사용할 파이썬: $PY ($("$PY" -V 2>&1))"
if [ ! -f requirements.txt ] || [ ! -d mandoopapa ]; then
  fail "이 폴더에 requirements.txt나 mandoopapa 폴더가 없습니다. 저장소의 scripts 폴더 안에서 실행하세요."
fi
rm -rf .venv
"$PY" -m venv .venv || fail "가상환경(.venv)을 만들지 못했습니다."
.venv/bin/python -m pip install --upgrade pip || fail "pip 업그레이드에 실패했습니다. 네트워크 연결을 확인하세요."
.venv/bin/python -m pip install -r requirements-gui.txt || fail "라이브러리 설치에 실패했습니다. 네트워크 연결을 확인하세요."
.venv/bin/python -m mandoopapa doctor || fail "설치 점검(doctor)에서 문제를 찾았습니다. 위 안내를 확인하세요."
read -r -p "설치가 끝났습니다. 엔터를 누르면 닫힙니다."
