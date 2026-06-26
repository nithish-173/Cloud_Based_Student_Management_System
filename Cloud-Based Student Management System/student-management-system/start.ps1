$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

$venvActivate = Join-Path $root ".venv\Scripts\Activate.ps1"
if (Test-Path $venvActivate) {
    Write-Host "Activating virtual environment..."
    & $venvActivate
} else {
    Write-Warning "Virtual environment not found. Run .\setup.ps1 first or install requirements manually."
}

Write-Host "Starting Student Management System..."
python .\backend\app.py
