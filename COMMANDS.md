# Quick Reference Commands

## Installation Commands

### Backend

```bash
# Windows
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Mac/Linux
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Frontend

```bash
cd frontend
npm install
```

### System Dependencies

```bash
# Install ffmpeg (Mac)
brew install ffmpeg

# Install ffmpeg (Ubuntu/Debian)
sudo apt update
sudo apt install ffmpeg

# Install yt-dlp
pip install yt-dlp
```

## Running the Application

### Backend (Terminal 1)

```bash
# Windows
cd backend
venv\Scripts\activate
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Mac/Linux
cd backend
source venv/bin/activate
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Alternative: Use run script
# Windows: run.bat
# Mac/Linux: chmod +x run.sh && ./run.sh
```

### Frontend (Terminal 2)

```bash
cd frontend
npm run dev
```

## Testing Commands

### Test Backend Directly

```bash
# Health check
curl http://localhost:8000/

# Create a job (replace URL)
curl -X POST http://localhost:8000/api/jobs \
  -H "Content-Type: application/json" \
  -d '{"youtubeUrl": "https://www.youtube.com/watch?v=YOUR_VIDEO_ID"}'

# Check job status (replace JOB_ID)
curl http://localhost:8000/api/jobs/JOB_ID
```

### Test with Python Script

```bash
cd backend
python example_usage.py
```

### Verify Installations

```bash
# Python version
python --version

# Node version
node --version

# npm version
npm --version

# ffmpeg version
ffmpeg -version

# yt-dlp version
yt-dlp --version

# Pip packages
pip list
```

## Development Commands

### Backend

```bash
# Activate environment
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# Install new package
pip install package-name
pip freeze > requirements.txt

# Check Python syntax
python -m py_compile main.py

# Run tests (if you add them)
pytest

# Format code (if you add black)
black app/ main.py
```

### Frontend

```bash
# Install new package
npm install package-name

# Remove package
npm uninstall package-name

# Update all packages
npm update

# Build for production
npm run build

# Start production server
npm start

# Lint code
npm run lint

# Type check
npx tsc --noEmit
```

## Debugging Commands

### Check Ports

```bash
# Windows
netstat -ano | findstr :8000
netstat -ano | findstr :3000

# Mac/Linux
lsof -i :8000
lsof -i :3000
```

### Kill Process on Port

```bash
# Windows (replace PID from netstat output)
taskkill /PID <PID> /F

# Mac/Linux
kill -9 $(lsof -ti:8000)
kill -9 $(lsof -ti:3000)
```

### View Logs

```bash
# Backend logs (if running in background)
tail -f backend.log

# Frontend logs (if running in background)
tail -f frontend.log
```

### Environment Variables

```bash
# Windows
type backend\.env

# Mac/Linux
cat backend/.env

# Check if variable is set
# Windows: echo %GEMINI_API_KEY%
# Mac/Linux: echo $GEMINI_API_KEY
```

## Maintenance Commands

### Clean Up

```bash
# Remove Python cache
# Windows
del /s /q __pycache__
del /s /q *.pyc

# Mac/Linux
find . -type d -name __pycache__ -exec rm -rf {} +
find . -type f -name "*.pyc" -delete

# Remove node_modules
rm -rf frontend/node_modules

# Remove media files
# Windows: rmdir /s /q backend\media
# Mac/Linux: rm -rf backend/media/*
```

### Reset Environment

```bash
# Backend
cd backend
rm -rf venv
python -m venv venv
# Activate and reinstall...

# Frontend
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Update Dependencies

```bash
# Backend
pip list --outdated
pip install --upgrade package-name

# Frontend
npm outdated
npm update package-name
```

## Git Commands

```bash
# Initialize repo
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: AI Product Imagery system"

# Create .gitignore is already created

# Check status
git status

# View changes
git diff

# Create branch
git checkout -b feature/new-feature

# Push to remote
git remote add origin <your-repo-url>
git push -u origin main
```

## Docker Commands (Future Enhancement)

```dockerfile
# Backend Dockerfile (create this file)
FROM python:3.10-slim
WORKDIR /app
RUN apt-get update && apt-get install -y ffmpeg
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

# Frontend Dockerfile (create this file)
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build
CMD ["npm", "start"]
```

```bash
# Build images
docker build -t ai-product-backend ./backend
docker build -t ai-product-frontend ./frontend

# Run containers
docker run -d -p 8000:8000 --env-file backend/.env ai-product-backend
docker run -d -p 3000:3000 ai-product-frontend

# Docker Compose (create docker-compose.yml)
docker-compose up -d
docker-compose down
docker-compose logs -f
```

## Performance Commands

### Monitor Backend

```bash
# Watch backend process
# Windows: Task Manager
# Mac: Activity Monitor
# Linux: htop or top

# Python profiling
python -m cProfile main.py

# Memory usage
# pip install memory_profiler
python -m memory_profiler main.py
```

### Monitor Frontend

```bash
# Bundle size analysis
npm run build
# Check .next/build-stats

# Lighthouse audit
npx lighthouse http://localhost:3000

# Performance profiling
# Use Chrome DevTools > Performance tab
```

## Useful One-Liners

```bash
# Count lines of code
# Windows (PowerShell):
(Get-ChildItem -Recurse -Include *.py,*.tsx,*.ts,*.jsx,*.js | Get-Content).Count

# Mac/Linux:
find . -name "*.py" -o -name "*.tsx" -o -name "*.ts" | xargs wc -l

# Find TODO comments
grep -r "TODO" backend/ frontend/

# Check file sizes
du -sh backend/media/*

# Monitor API requests
# Install httpie: pip install httpie
http GET http://localhost:8000/api/jobs/123

# Pretty print JSON response
curl http://localhost:8000/api/jobs/123 | python -m json.tool
```

## Troubleshooting Commands

```bash
# Test Gemini API key
python -c "import google.generativeai as genai; genai.configure(api_key='YOUR_KEY'); print('API key works!')"

# Test video download
yt-dlp --list-formats "https://www.youtube.com/watch?v=VIDEO_ID"

# Test frame extraction
ffmpeg -i video.mp4 -vf fps=1 frames/frame_%04d.jpg

# Test imports
python -c "import fastapi, langgraph, google.generativeai; print('All imports successful')"

# Check CORS
curl -H "Origin: http://localhost:3000" \
     -H "Access-Control-Request-Method: POST" \
     -H "Access-Control-Request-Headers: Content-Type" \
     -X OPTIONS http://localhost:8000/api/jobs -v
```

## Production Deployment (Future)

```bash
# Build frontend for production
cd frontend
npm run build

# Run backend with gunicorn (install first)
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker

# Setup Nginx reverse proxy
# Create /etc/nginx/sites-available/ai-product-imagery

# Setup SSL with Let's Encrypt
sudo certbot --nginx -d yourdomain.com

# Setup systemd service (Linux)
sudo systemctl enable ai-product-backend
sudo systemctl start ai-product-backend

# Setup PM2 for Node (alternative)
npm install -g pm2
pm2 start npm --name "frontend" -- start
pm2 save
pm2 startup
```

## Quick Fixes

```bash
# "Port already in use"
# Kill the process using the port (see "Kill Process on Port" above)

# "Module not found"
# Reinstall dependencies
cd backend && pip install -r requirements.txt
cd frontend && npm install

# "Permission denied"
# Windows: Run as Administrator
# Mac/Linux: Add sudo or fix permissions
chmod +x run.sh

# "ffmpeg not found"
# Install ffmpeg and add to PATH
# Windows: Set PATH environment variable
# Mac/Linux: Ensure it's in /usr/local/bin or /usr/bin

# "API key invalid"
# Verify .env file exists and has correct key
# Ensure no spaces around the = sign
# Restart backend after changing .env
```

---

Save this file as **COMMANDS.md** for quick reference!
