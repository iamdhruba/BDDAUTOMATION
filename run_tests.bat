@echo off
cd /d "%~dp0"
myenv\Scripts\behave.exe Features
pause