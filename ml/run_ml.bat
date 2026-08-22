@echo off
echo Starting Novacart Machine Learning Service...
python -m uvicorn app:app --port 8000
pause
