@echo off
cd /d "%~dp0"
python scripts\coach.py
if errorlevel 1 pause
