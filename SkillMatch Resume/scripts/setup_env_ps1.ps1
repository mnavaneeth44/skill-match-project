# Creates a virtual environment and installs requirements (PowerShell)
Set-Location -Path (Split-Path -Parent $MyInvocation.MyCommand.Definition)\..
if (Test-Path .venv) {
    Write-Output ".venv already exists. Skipping venv creation."
} else {
    Write-Output "Creating virtual environment .venv..."
    python -m venv .venv
}
Write-Output "Activating .venv and installing requirements..."
. .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Write-Output "Setup complete. To run the app: . .venv\Scripts\Activate.ps1; python app.py"
Read-Host -Prompt "Press Enter to exit"
