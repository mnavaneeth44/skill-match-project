@echo off
REM Start helper: ensures venv exists, activates it, then runs the project
cd /d "%~dp0\.."
if not exist .venv (
  echo ".venv not found — creating and installing requirements..."
  python -m venv .venv
  call .venv\Scripts\activate.bat
  python -m pip install --upgrade pip
  python -m pip install -r requirements.txt
) else (
  echo "Using existing .venv"
  call .venv\Scripts\activate.bat
)
echo "Starting project (this will run run_project.py which verifies imports then launches Flask)"
python run_project.py
pause
