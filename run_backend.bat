@echo off
echo Starting AAI Backend...
echo Ensure you have Python installed and dependencies from requirements.txt:
echo pip install -r requirements.txt
echo.
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
pause
