$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

if (-Not (Test-Path ".venv")) {
    Write-Host "Creating virtual environment..."
    python -m venv .venv
}

$venvActivate = Join-Path $root ".venv\Scripts\Activate.ps1"
if (Test-Path $venvActivate) {
    Write-Host "Activating virtual environment..."
    & $venvActivate
} else {
    Write-Error "Failed to locate virtual environment activation script."
    exit 1
}

Write-Host "Installing requirements..."
python -m pip install --upgrade pip
python -m pip install -r .\backend\requirements.txt
Write-Host "Setup complete. Run .\start.ps1 to start the app."
