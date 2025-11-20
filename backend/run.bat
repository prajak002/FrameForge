@echo off
REM Backend setup and run script for Windows

echo Setting up backend...

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Check for .env file
if not exist ".env" (
    echo WARNING: .env file not found!
    echo Please create .env file from .env.example and add your GEMINI_API_KEY
    exit /b 1
)

REM Check for ffmpeg
where ffmpeg >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo WARNING: ffmpeg not found!
    echo Please install ffmpeg: https://ffmpeg.org/download.html
    exit /b 1
)

echo Setup complete!
echo.
echo Starting FastAPI server...
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
