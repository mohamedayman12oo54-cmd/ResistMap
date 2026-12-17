@echo off
setlocal
cd /d "%~dp0"
set "API_PYTHON=backend\.venv\Scripts\python.exe"
if not exist "%API_PYTHON%" set "API_PYTHON=runtime\python\python.exe"
if not exist "%API_PYTHON%" (
  echo Set up the Windows demo environment as described in frontend\RESTORED-DASHBOARD.md.
  exit /b 1
)
set "MODEL_PYTHON=backend\.venv-ml\Scripts\python.exe"
if not exist "%MODEL_PYTHON%" set "MODEL_PYTHON=%API_PYTHON%"
if /I "%~1"=="--stop" goto utility
if /I "%~1"=="--check" goto utility
"%API_PYTHON%" -B -u backend\demo.py --enable-ml --model-python "%MODEL_PYTHON%" %*
exit /b %errorlevel%

:utility
"%API_PYTHON%" -B -u backend\demo.py %*
exit /b %errorlevel%
