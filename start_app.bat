@echo off
echo Starting Insurance Due Diligence AI System...
echo ---------------------------------------------
echo 1. Opening Web Interface...
start http://localhost:5000
echo 2. Starting Backend Server...
echo    (Keep this window open while using the app)
echo ---------------------------------------------
python app.py
pause
