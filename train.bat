@echo off
REM Quick training script

cd /d "%~dp0"
call venv\Scripts\activate.bat
python main.py --mode train --data-dir data/authors_dataset_expanded --compare
pause
