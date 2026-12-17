@echo off
call "%~dp0START.cmd" --check
exit /b %errorlevel%
