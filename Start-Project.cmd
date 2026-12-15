@echo off
setlocal
set "SERVER_ONLY="
if /I "%~1"=="--ai-only" (
    set "SERVER_ONLY=-ServerOnly"
    set "MODEL_PYTHON=%~2"
) else (
    set "MODEL_PYTHON=%~1"
)
if not defined MODEL_PYTHON set "MODEL_PYTHON=%USERPROFILE%\Documents\Codex\2026-12-14\uhd\work\model-smoke-venv\Scripts\python.exe"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0Start-Synthetic-Model.ps1" -ModelPython "%MODEL_PYTHON%" %SERVER_ONLY%
exit /b %errorlevel%
