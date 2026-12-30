@echo off
rem Windows 설치: 이 폴더 안에 .venv를 만들고 정해진 판의 라이브러리를 설치한다.
chcp 65001 >nul
cd /d "%~dp0.."
rem 계산 엔진(OR-Tools)이 지원하는 파이썬은 3.11~3.14다. 3.12를 먼저 찾는다.
rem 다른 파이썬을 쓰려면: set MANDOOPAPA_PYTHON=C:\경로\python.exe 뒤에 실행
set "PY="
if defined MANDOOPAPA_PYTHON set "PY="%MANDOOPAPA_PYTHON%""
where py >nul 2>nul
if not errorlevel 1 (
  for %%V in (3.12 3.13 3.11 3.14) do (
    if not defined PY (
      py -%%V -c "import sys" >nul 2>nul && set "PY=py -%%V"
    )
  )
)
if not defined PY set "PY=python"
%PY% -c "import sys; sys.exit(0 if (3, 11) <= sys.version_info[:2] <= (3, 14) else 1)"
if errorlevel 1 (
  echo 파이썬 3.11~3.14가 필요합니다^(권장 3.12^). https://www.python.org/downloads/ 에서 3.12를 설치하세요.
  pause
  exit /b 1
)
if exist .venv rmdir /s /q .venv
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
