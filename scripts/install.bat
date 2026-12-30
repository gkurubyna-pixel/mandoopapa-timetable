@echo off
setlocal
rem Windows 설치: 이 폴더 안에 .venv를 만들고 정해진 판의 라이브러리를 설치한다.
chcp 65001 >nul
cd /d "%~dp0.." || goto :cdfail
rem 계산 엔진(OR-Tools)이 지원하는 파이썬은 3.12~3.14다(numpy는 3.12 이상). 3.12를 먼저 찾는다.
rem 다른 파이썬을 쓰려면: set MANDOOPAPA_PYTHON=C:\경로\python.exe 뒤에 실행
set "MP="
if defined MANDOOPAPA_PYTHON set "MP=%MANDOOPAPA_PYTHON:"=%"
set "PY="
if defined MP set "PY="%MP%""
where py >nul 2>nul
if not errorlevel 1 (
  for %%V in (3.12 3.13 3.14) do (
    if not defined PY (
      py -%%V -c "import sys" >nul 2>nul && set "PY=py -%%V"
    )
  )
)
if not defined PY set "PY=python"
%PY% -c "import sys; sys.exit(0 if (3, 12) <= sys.version_info[:2] <= (3, 14) else 1)"
if errorlevel 1 (
  echo 파이썬 3.12~3.14가 필요합니다^(권장 3.12^). https://www.python.org/downloads/ 에서 3.12를 설치하세요.
  pause
  exit /b 1
)
if not exist requirements.txt goto :badplace
if not exist mandoopapa goto :badplace
if exist .venv (
  rmdir /s /q .venv
  if exist .venv (
    echo 가상환경 .venv 를 지우지 못했습니다. 만두 시간표 화면을 모두 닫고 다시 실행하세요.
    pause
    exit /b 1
  )
)
%PY% -m venv .venv || (
  echo 가상환경 .venv 를 만들지 못했습니다.
  pause
  exit /b 1
)
.venv\Scripts\python -m pip install --upgrade pip || (
  echo pip 업그레이드에 실패했습니다. 네트워크 연결을 확인하세요.
  pause
  exit /b 1
)
.venv\Scripts\python -m pip install -r requirements-gui.txt || (
  echo 라이브러리 설치에 실패했습니다. 네트워크 연결을 확인하세요.
  pause
  exit /b 1
)
.venv\Scripts\python -m mandoopapa doctor || (
  echo 설치 점검 doctor 에서 문제를 찾았습니다. 위 안내를 확인하세요.
  pause
  exit /b 1
)
pause
exit /b 0
:badplace
echo 이 폴더에는 requirements.txt 나 mandoopapa 폴더가 없습니다. 저장소의 scripts 폴더 안에서 실행하세요.
pause
exit /b 1
:cdfail
echo 작업 폴더로 이동하지 못했습니다.
pause
exit /b 1
