#!/bin/bash

# Backend setup and run script

echo "Setting up backend..."

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate  # For Linux/Mac
# For Windows use: venv\Scripts\activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Check for .env file
if [ ! -f ".env" ]; then
    echo "⚠️  WARNING: .env file not found!"
    echo "Please create .env file from .env.example and add your GEMINI_API_KEY"
    exit 1
fi

# Check for ffmpeg
if ! command -v ffmpeg &> /dev/null; then
    echo "⚠️  WARNING: ffmpeg not found!"
    echo "Please install ffmpeg: https://ffmpeg.org/download.html"
    exit 1
fi

echo "✅ Setup complete!"
echo ""
echo "Starting FastAPI server..."
uvicorn main:app --reload --host 0.0.0.0 --port 8000
