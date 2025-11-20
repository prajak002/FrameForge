# AI Product Imagery from YouTube Videos

Full-stack application for extracting and enhancing product images from YouTube videos using AI.

## Project Structure

```
fullstack-ai-eng/
├── backend/                 # Python FastAPI backend
│   ├── app/
│   │   ├── models.py       # Data models (WorkflowState, ProductState)
│   │   ├── database.py     # In-memory database
│   │   ├── gemini_client.py # Gemini API integration
│   │   ├── workflow_nodes.py # LangGraph nodes
│   │   └── workflow.py     # LangGraph workflow definition
│   ├── media/              # Generated media files (videos, frames, crops, enhanced)
│   ├── main.py             # FastAPI application entry point
│   ├── requirements.txt    # Python dependencies
│   └── .env.example        # Environment variables template
│
├── frontend/               # Next.js React frontend
│   ├── app/
│   │   ├── layout.tsx      # Root layout
│   │   ├── page.tsx        # Main page with UI
│   │   └── globals.css     # Global styles
│   ├── package.json        # Node dependencies
│   └── next.config.js      # Next.js configuration
│
└── README.md               # This file
```

## Quick Start

See [README.md](README.md) for complete setup instructions.

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
# Add GEMINI_API_KEY to .env
uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Visit http://localhost:3000

## Features

- YouTube video download and frame extraction
- AI-powered product detection using Gemini Pro Vision
- Intelligent frame selection per product
- Product segmentation/cropping
- Enhanced product shot generation (3 styles)
- Real-time job status polling
- Responsive web interface

## Technologies

- **Backend:** FastAPI, LangGraph, Google Gemini, Python 3.10+
- **Frontend:** Next.js 14, React, Tailwind CSS, TypeScript
- **AI:** Google Gemini Pro Vision for multimodal understanding
- **Tools:** yt-dlp (video download), ffmpeg (frame extraction)

## API Endpoints

- `POST /api/jobs` - Create new processing job
- `GET /api/jobs/{id}` - Get job status and results
- `GET /media/*` - Static file serving for images

## License

MIT
