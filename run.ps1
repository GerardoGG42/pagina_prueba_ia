param()

# Create virtual environment if missing
if (-not (Test-Path -Path .venv)) {
    python -m venv .venv
}

# Activate and install
. .\.venv\Scripts\Activate.ps1
pip install -r .\requirements.txt

# Run the app
python .\app.py
