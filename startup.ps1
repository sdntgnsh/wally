# NOTE ::: Navigate to the root folder where venv is present first

# Activate virtual environment
& "venv\Scripts\Activate.ps1"

# Navigate to the app folder (where api/ exists)
Set-Location "app"

# Run the FastAPI app
uvicorn api:app --reload