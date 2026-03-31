@echo off
echo.
echo ===================================
echo Mandi Price Analysis - Both
echo ===================================
echo.
echo Starting Flask API and Streamlit Dashboard
echo.
echo This will open 2 terminal windows:
echo 1. Flask API (http://localhost:5000)
echo 2. Streamlit Dashboard (http://localhost:8501)
echo.
timeout /t 2

cd /d C:\Users\gagan\Desktop\live_project\project

echo Starting Flask API...
start "Flask API" cmd /k "c:/Users/gagan/Desktop/live_project/.venv/Scripts/python.exe server.py"

timeout /t 3

echo Starting Streamlit Dashboard...
start "Streamlit Dashboard" cmd /k "c:/Users/gagan/Desktop/live_project/.venv/Scripts/python.exe -m streamlit run app.py"

echo.
echo Both applications are starting...
echo Flask API: http://localhost:5000
echo Dashboard: http://localhost:8501
echo.
pause
