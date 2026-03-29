# Start helper for PowerShell: ensure venv, install deps if needed, then run project
Set-Location -Path (Split-Path -Parent $MyInvocation.MyCommand.Definition)\..
if (-not (Test-Path .venv)) {
    Write-Output ".venv not found — creating and installing requirements..."
    python -m venv .venv
    . .venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt
} else {
    Write-Output "Using existing .venv"
    . .venv\Scripts\Activate.ps1
}
Write-Output "Starting project (run_project.py will verify imports then start Flask)"
python run_project.py
Read-Host -Prompt "Press Enter to exit"
