# 🚀 How to Run - Simple Guide

## Super Easy Way (Recommended)

### First Time Setup

1. **Double-click**: `SETUP_ALL.bat`
   - This will install everything automatically
   - When Notepad opens, add your Gemini API key
   - Save and close Notepad

### Running the App

2. **Double-click**: `RUN_ALL.bat`
   - This opens 2 windows (Backend + Frontend)
   - Wait 10-15 seconds
   - Open browser: http://localhost:3000

That's it! 🎉

---

## Manual Way (2 Terminals)

### Terminal 1 - Backend
```
Double-click: backend\START_BACKEND.bat
```

### Terminal 2 - Frontend  
```
Double-click: frontend\START_FRONTEND.bat
```

Then open: http://localhost:3000

---

## Prerequisites

Before running, make sure you have:

- ✅ **Python 3.10+** - https://www.python.org/downloads/
- ✅ **Node.js 18+** - https://nodejs.org/
- ✅ **ffmpeg** - Install with: `winget install ffmpeg`
- ✅ **Gemini API Key** - Get from: https://makersuite.google.com/app/apikey

---

## Files You Can Run

| File | What It Does |
|------|--------------|
| **SETUP_ALL.bat** | First-time setup (run once) |
| **RUN_ALL.bat** | Start both backend + frontend |
| **backend\START_BACKEND.bat** | Start only backend |
| **frontend\START_FRONTEND.bat** | Start only frontend |

---

## Troubleshooting

**"Python is not installed"**
- Install Python from: https://www.python.org/downloads/
- Make sure to check "Add Python to PATH" during installation

**"Node.js is not installed"**
- Install Node.js from: https://nodejs.org/

**"ffmpeg is not installed"**
- Run: `winget install ffmpeg`
- Or download from: https://ffmpeg.org/download.html

**"Cannot run scripts"**
- Open PowerShell as Administrator
- Run: `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser`

---

## Using the Application

1. Open http://localhost:3000
2. Paste a YouTube URL (product review videos work best)
3. Click "Process Video"
4. Wait 1-3 minutes
5. See your extracted products!

---

**Need more help?** See `SETUP.md` for detailed instructions.
