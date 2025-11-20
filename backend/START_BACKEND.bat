@echo off
echo ========================================
echo AI Product Imagery - Backend Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.10+ from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/5] Checking virtual environment...
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created!
) else (
    echo Virtual environment already exists.
)

echo.
echo [2/5] Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo [3/5] Installing dependencies...
pip install -r requirements.txt

echo.
echo [4/5] Checking for .env file...
if not exist ".env" (
    echo WARNING: .env file not found!
    echo Copying .env.example to .env...
    copy .env.example .env
    echo.
    echo IMPORTANT: Please edit .env file and add your GEMINI_API_KEY
    echo Opening .env file in notepad...
    timeout /t 2 >nul
    notepad .env
    echo.
    echo After saving your API key, press any key to continue...
    pause >nul
)

echo.
echo [5/5] Checking ffmpeg...
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo WARNING: ffmpeg is not installed or not in PATH
    echo Please install ffmpeg from https://ffmpeg.org/download.html
    echo Or use: winget install ffmpeg
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Setup Complete! Starting Backend...
echo ========================================
echo.
echo Backend will run at: http://localhost:8000
echo Press CTRL+C to stop the server
echo.

python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
