@echo off
rem Windows 실행: 인자가 없으면 시간표 화면을 띄운다. 예) scripts\run.bat demo
chcp 65001 >nul
cd /d "%~dp0.."
if not exist .venv\Scripts\python.exe (
  echo 먼저 scripts\install.bat을 실행하세요.
  pause
  exit /b 1
)
set PYTHONUTF8=1
if "%~1"=="" (
  .venv\Scripts\python -B -m mandoopapa gui timetable
) else (
  .venv\Scripts\python -B -m mandoopapa %*
)
if errorlevel 1 (
  echo 실행에 실패했습니다.
  pause
  exit /b 1
)
