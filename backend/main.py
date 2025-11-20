import os
import uuid
import asyncio
from pathlib import Path
from typing import Optional
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from app.models import (
    JobCreate, 
    JobResponse, 
    ProductResponse, 
    JobStatus,
    WorkflowState,
    ProductState
)
from app.database import db
from app.gemini_client import GeminiClient
from app.workflow import create_workflow

# Load environment variables
load_dotenv()

# Initialize Gemini client
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in environment variables")

gemini_client = GeminiClient(GEMINI_API_KEY)
workflow_app = create_workflow(gemini_client)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup/shutdown."""
    # Startup: Create media directory
    Path("media").mkdir(exist_ok=True)
    yield
    # Shutdown: cleanup if needed


app = FastAPI(
    title="AI Product Imagery API",
    description="Extract and enhance product images from YouTube videos",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve media files
app.mount("/media", StaticFiles(directory="media"), name="media")


async def process_job_async(job_id: str, youtube_url: str):
    """Process a job asynchronously using LangGraph workflow."""
    try:
        db.update_job_status(job_id, JobStatus.PROCESSING)
        
        # Create initial state as WorkflowState
        initial_state = WorkflowState(
            job_id=job_id,
            youtube_url=youtube_url
        )
        
        # Run workflow (blocking, but in async context)
        result_state = await asyncio.to_thread(
            workflow_app.invoke,
            initial_state
        )
        
        print(f"[DEBUG] result_state type: {type(result_state)}")
        
        # Handle both dict and WorkflowState return types
        if isinstance(result_state, dict):
            # LangGraph returned a dict - convert to WorkflowState
            products = [ProductState(**p) if isinstance(p, dict) else p for p in result_state.get("products", [])]
            raw_video_path = result_state.get("raw_video_path")
            frames = result_state.get("frames", [])
        else:
            # LangGraph returned a WorkflowState object
            products = result_state.products
            raw_video_path = result_state.raw_video_path
            frames = result_state.frames
        
        print(f"[DEBUG] Number of products: {len(products)}")
        print(f"[DEBUG] Video path: {raw_video_path}")
        print(f"[DEBUG] Number of frames: {len(frames)}")
        
        # Update database with results
        db.update_job_products(job_id, products)
        db.update_job_metadata(job_id, raw_video_path, frames)
        db.update_job_status(job_id, JobStatus.DONE)
        
    except Exception as e:
        error_msg = str(e)
        print(f"[ERROR] Job {job_id} failed: {error_msg}")
        import traceback
        traceback.print_exc()
        db.update_job_status(job_id, JobStatus.ERROR, error_msg)


@app.post("/api/jobs", response_model=JobResponse)
async def create_job(payload: JobCreate):
    """
    Create a new job to process a YouTube video.
    
    This endpoint:
    1. Creates a job in the database
    2. Starts the LangGraph workflow asynchronously
    3. Returns the job ID immediately
    """
    # Generate unique job ID
    job_id = str(uuid.uuid4())
    
    # Create job in database with PENDING status
    job = db.create_job(job_id, payload.youtubeUrl)
    
    # Start processing in background (fire and forget)
    asyncio.create_task(process_job_async(job_id, payload.youtubeUrl))
    
    # Return immediately with PENDING status
    return JobResponse(
        jobId=job_id,
        status=JobStatus.PENDING,
        products=[]
    )


@app.get("/api/jobs/{job_id}", response_model=JobResponse)
async def get_job(job_id: str):
    """
    Get job status and results.
    
    Returns:
    - Job status (PENDING, PROCESSING, DONE, ERROR)
    - List of detected products with images
    """
    job = db.get_job(job_id)
    
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    # Convert products to response format
    products = []
    for product in job.products:
        products.append(ProductResponse(
            id=product.id,
            name=product.name,
            keyFrameUrl=f"/{product.key_frame_path}".replace("\\", "/") if product.key_frame_path else "",
            cropUrl=f"/{product.crop_path}".replace("\\", "/") if product.crop_path else "",
            enhancedUrls=[f"/{path}".replace("\\", "/") for path in product.enhanced_paths],
            marketingData=product.marketing_data if product.marketing_data else None
        ))
    
    # Get video and frame URLs from metadata
    video_url = None
    frame_urls = []
    
    if job.raw_video_path:
        video_url = f"/{job.raw_video_path}".replace("\\", "/")
    
    if job.frames:
        frame_urls = [f"/{frame}".replace("\\", "/") for frame in job.frames]
    
    return JobResponse(
        jobId=job.id,
        status=job.status,
        products=products,
        videoUrl=video_url,
        frameUrls=frame_urls,
        errorMessage=job.error_message
    )


@app.get("/")
async def root():
    """Health check endpoint."""
    return {
        "status": "ok",
        "message": "AI Product Imagery API is running"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
