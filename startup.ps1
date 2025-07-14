# NOTE ::: Navigate to the root folder where venv is present first

# Activate virtual environment
& "venv\Scripts\Activate.ps1"

# Run the FastAPI app
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
