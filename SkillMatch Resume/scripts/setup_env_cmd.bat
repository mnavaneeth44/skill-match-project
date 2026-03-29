@echo off
REM Creates a virtual environment and installs requirements (Windows CMD)
cd /d "%~dp0\.."
if exist .venv (
  echo ".venv already exists. Skipping venv creation."
) else (
  echo "Creating virtual environment .venv..."
  python -m venv .venv
)
echo "Activating .venv and installing requirements..."
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
echo "Setup complete. To run the app: call .venv\Scripts\activate.bat && python app.py"
pause
