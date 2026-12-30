@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
  py -3 "backupcheck.py" gui --lang ar
  goto finished
)
where python >nul 2>nul
if not errorlevel 1 (
  python "backupcheck.py" gui --lang ar
  goto finished
)
echo Python 3.10 or later is required. See the README.
pause
exit /b 1
:finished
if errorlevel 1 pause
