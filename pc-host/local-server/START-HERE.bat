@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Python 3 was not found. Install Python 3 from https://www.python.org/downloads/windows/
  echo During setup, enable "Add Python to PATH".
  pause
  exit /b 1
)
py -3 server.py
pause
