@echo off
echo ========================================
echo AI Product Imagery - Complete Setup
echo ========================================
echo.
echo This will set up both backend and frontend.
echo.

cd backend
echo Setting up BACKEND...
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed
    echo Install from: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Create venv if needed
if not exist "venv" (
    echo Creating Python virtual environment...
    python -m venv venv
)

REM Install backend dependencies
echo Installing backend dependencies...
call venv\Scripts\activate.bat
pip install -q -r requirements.txt

REM Check for .env
if not exist ".env" (
    echo.
    echo Creating .env file...
    copy .env.example .env
    echo.
    echo ========================================
    echo IMPORTANT: ADD YOUR GEMINI API KEY
    echo ========================================
    echo.
    echo 1. Get API key from: https://makersuite.google.com/app/apikey
    echo 2. The .env file will open in Notepad
    echo 3. Replace "your_gemini_api_key_here" with your actual key
    echo 4. Save and close Notepad
    echo.
    pause
    notepad .env
)

REM Check ffmpeg
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo.
    echo WARNING: ffmpeg not found!
    echo Install: winget install ffmpeg
    echo Or download from: https://ffmpeg.org/download.html
    echo.
    pause
)

cd ..\frontend
echo.
echo Setting up FRONTEND...
echo.

REM Check Node.js
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed
    echo Install from: https://nodejs.org/
    pause
    exit /b 1
)

REM Install frontend dependencies
if not exist "node_modules" (
    echo Installing frontend dependencies (this may take a minute)...
    call npm install
)

cd ..

echo.
echo ========================================
echo SETUP COMPLETE!
echo ========================================
echo.
echo To run the application:
echo.
echo Option 1 - Manual (2 terminals):
echo   Terminal 1: Run backend\START_BACKEND.bat
echo   Terminal 2: Run frontend\START_FRONTEND.bat
echo.
echo Option 2 - Automatic (will open 2 windows):
echo   Run RUN_ALL.bat
echo.
echo Then open: http://localhost:3000
echo.
pause
