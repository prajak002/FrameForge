@echo off
echo ========================================
echo Starting Full-Stack AI Application
echo ========================================
echo.

REM Kill existing processes
echo Stopping existing servers...
taskkill /F /IM python.exe /T >nul 2>&1
taskkill /F /IM node.exe /T >nul 2>&1
timeout /t 2 /nobreak >nul

REM Start backend in new window
echo Starting Backend (FastAPI + LangGraph)...
start "Backend Server" cmd /k "cd backend && python -m uvicorn main:app --host 127.0.0.1 --port 8001 --timeout-keep-alive 300"
timeout /t 3 /nobreak >nul

REM Start frontend in new window
echo Starting Frontend (Next.js)...
start "Frontend Server" cmd /k "cd frontend && npm run dev"
timeout /t 2 /nobreak >nul

echo.
echo ========================================
echo Servers Started!
echo ========================================
echo Backend:  http://127.0.0.1:8001
echo Frontend: http://localhost:3000
echo.
echo Press any key to stop all servers...
pause >nul

REM Cleanup on exit
taskkill /F /IM python.exe /T >nul 2>&1
taskkill /F /IM node.exe /T >nul 2>&1
