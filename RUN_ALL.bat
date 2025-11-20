@echo off
echo ========================================
echo Starting AI Product Imagery Application
echo ========================================
echo.
echo This will open 2 windows:
echo   1. Backend (Python/FastAPI)
echo   2. Frontend (Next.js)
echo.
echo Press any key to start...
pause >nul

REM Start Backend in new window
echo Starting Backend...
start "AI Product Imagery - Backend" cmd /k "cd /d %~dp0backend && call START_BACKEND.bat"

REM Wait a bit for backend to start
timeout /t 3 /nobreak >nul

REM Start Frontend in new window
echo Starting Frontend...
start "AI Product Imagery - Frontend" cmd /k "cd /d %~dp0frontend && call START_FRONTEND.bat"

echo.
echo ========================================
echo Application Starting!
echo ========================================
echo.
echo Backend:  http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Wait 10-15 seconds, then open: http://localhost:3000
echo.
echo Close this window if both servers started successfully.
echo.
pause
