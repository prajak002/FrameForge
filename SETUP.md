# Quick Setup Guide

Follow these steps to get the application running:

## 1. Prerequisites

Install these tools first:

- **Python 3.10+**: https://www.python.org/downloads/
- **Node.js 18+**: https://nodejs.org/
- **ffmpeg**: https://ffmpeg.org/download.html
  - Windows: Download and add to PATH
  - macOS: `brew install ffmpeg`
  - Linux: `sudo apt install ffmpeg`

## 2. Get Gemini API Key

1. Visit: https://makersuite.google.com/app/apikey
2. Click "Create API Key"
3. Copy the key (you'll need it in step 4)

## 3. Backend Setup

Open a terminal and run:

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Activate it (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env    # Windows
# or
cp .env.example .env      # Mac/Linux
```

## 4. Configure API Key

Edit `backend/.env` and add your Gemini API key:

```
GEMINI_API_KEY=your_actual_api_key_here
```

## 5. Start Backend

```bash
# Make sure you're in the backend directory with venv activated
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

## 6. Frontend Setup

Open a NEW terminal window and run:

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

You should see:
```
- Local:        http://localhost:3000
```

## 7. Use the Application

1. Open browser to: http://localhost:3000
2. Paste a YouTube URL (e.g., product review video)
3. Click "Process Video"
4. Wait 1-3 minutes for processing
5. View the extracted products!

## Troubleshooting

**Backend won't start:**
- Check that port 8000 is not in use
- Verify GEMINI_API_KEY is set in .env
- Ensure all dependencies installed: `pip list`

**Frontend won't start:**
- Check that port 3000 is not in use
- Delete `node_modules` and run `npm install` again
- Try `npm cache clean --force`

**"ffmpeg not found":**
- Install ffmpeg and add to system PATH
- Restart terminal after installation
- Verify: `ffmpeg -version`

**"No products detected":**
- Try videos with clear product shots
- Ensure good lighting in video
- Videos with product names in title work best

## Quick Start Script (Windows)

```batch
REM Terminal 1 - Backend
cd backend
call venv\Scripts\activate
python -m uvicorn main:app --reload

REM Terminal 2 - Frontend
cd frontend
npm run dev
```

## Quick Start Script (Mac/Linux)

```bash
# Terminal 1 - Backend
cd backend
source venv/bin/activate
python -m uvicorn main:app --reload

# Terminal 2 - Frontend
cd frontend
npm run dev
```

## Test URLs

Good videos to test with:
- Tech product reviews (phones, laptops)
- Unboxing videos
- Product demonstrations
- E-commerce ads

## Next Steps

- Read the full README.md for architecture details
- Check PROJECT_STRUCTURE.md for code organization
- See example_usage.py for programmatic API usage

## Getting Help

- Check logs in terminal for error messages
- Ensure both backend and frontend are running
- Verify API key is valid
- Try a different YouTube video

Happy coding! 🚀
