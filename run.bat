@echo off
echo ================================================================================
echo FactChecker AI Agent - Startup Script
echo ================================================================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)

echo Starting FactChecker server...
echo.
echo Once started, open your browser to: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.
echo ================================================================================
echo.

python app.py

pause
