$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
        throw "Python 3 is not installed or not on PATH. Install Python 3 and enable Add Python to PATH."
    }
    $PythonCommand = "python"
} else {
    $PythonCommand = "py"
}

if (-not (Test-Path ".venv")) {
    if ($PythonCommand -eq "py") { py -3 -m venv .venv } else { python -m venv .venv }
}
$Python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
& $Python -m pip install --upgrade pip
& $Python -m pip install -r requirements.txt
& $Python -m playwright install chromium

if (-not (Test-Path "data\sample.xlsx")) {
    & $Python create_sample.py
}
& $Python main.py
