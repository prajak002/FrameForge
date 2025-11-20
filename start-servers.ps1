# Start Full-Stack AI Application Servers
# Optimized for production - no auto-reload

Write-Host "Starting Full-Stack AI Application..." -ForegroundColor Cyan
Write-Host ""

# Kill existing servers
Write-Host "Stopping existing servers..." -ForegroundColor Yellow
Get-Process -Name python -ErrorAction SilentlyContinue | Where-Object {$_.Path -like '*miniconda*'} | Stop-Process -Force -ErrorAction SilentlyContinue
Get-Process -Name node -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 2

Write-Host "Starting Backend Server (FastAPI + LangGraph)..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\backend'; python -m uvicorn main:app --host 127.0.0.1 --port 8001 --timeout-keep-alive 300"

Start-Sleep -Seconds 3

Write-Host "Starting Frontend Server (Next.js)..." -ForegroundColor Green  
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\frontend'; npm run dev"

Start-Sleep -Seconds 2

Write-Host ""
Write-Host "✅ Servers started!" -ForegroundColor Cyan
Write-Host ""
Write-Host "Backend:  http://127.0.0.1:8001" -ForegroundColor White
Write-Host "Frontend: http://localhost:3000" -ForegroundColor White
Write-Host ""
Write-Host "🚀 Optimizations Applied:" -ForegroundColor Yellow
Write-Host "  • Frame extraction: 1 per 5 seconds (0.2 fps)" -ForegroundColor Gray
Write-Host "  • Product limit: Top 10 most confident" -ForegroundColor Gray
Write-Host "  • Enhanced versions: 1 per product (studio)" -ForegroundColor Gray
Write-Host "  • Max frames analyzed: 10 evenly distributed" -ForegroundColor Gray
Write-Host ""
Write-Host "Press any key to exit..." -ForegroundColor DarkGray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
