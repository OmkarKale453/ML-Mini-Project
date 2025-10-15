@echo off
REM Activate virtual environment and run commands

cd /d "%~dp0"
call venv\Scripts\activate.bat
python %*
