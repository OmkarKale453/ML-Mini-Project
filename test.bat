@echo off
REM Quick test script

cd /d "%~dp0"
call venv\Scripts\activate.bat
python test_model.py
pause
