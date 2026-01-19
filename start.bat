@echo off
REM Quick Start Script for Windows
REM Double-click this file to install and run the ping monitor

echo ========================================
echo Network Ping Monitor - Setup
echo ========================================
echo.

echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7 or higher from https://www.python.org/
    pause
    exit /b 1
)

python --version
echo.

echo Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Installation complete!
echo.
echo Starting Network Ping Monitor...
echo Access the web interface at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

python main.py
pause
