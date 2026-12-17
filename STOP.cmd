@echo off
call "%~dp0START.cmd" --stop
exit /b %errorlevel%
