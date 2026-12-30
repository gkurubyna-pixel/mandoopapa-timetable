@echo off
rem Windows 설치: 이 폴더 안에 .venv를 만들고 정해진 판의 라이브러리를 설치한다.
chcp 65001 >nul
cd /d "%~dp0.."
where py >nul 2>nul && (set PY=py -3.12) || (set PY=python)
%PY% -c "import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)"
if errorlevel 1 (
  echo 파이썬 3.12를 먼저 설치하세요: https://www.python.org/downloads/
  pause
  exit /b 1
)
%PY% -m venv .venv || (pause & exit /b 1)
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\python -m pip install -r requirements-gui.txt || (pause & exit /b 1)
.venv\Scripts\python -m mandoopapa doctor
pause
