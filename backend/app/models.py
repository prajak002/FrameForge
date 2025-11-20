"""Data models for the application."""
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
from enum import Enum


class JobStatus(str, Enum):
    """Job processing status."""
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    DONE = "DONE"
    ERROR = "ERROR"


class ProductState(BaseModel):
    """State for a single detected product."""
    id: str
    name: Optional[str] = None
    key_frame_path: Optional[str] = None
    crop_path: Optional[str] = None
    enhanced_paths: List[str] = []
    marketing_data: Dict[str, Any] = {}  # Brand marketing insights


class WorkflowState(BaseModel):
    """State passed through the LangGraph workflow."""
    job_id: str
    youtube_url: str
    raw_video_path: Optional[str] = None
    frames: List[str] = []
    products: List[ProductState] = []
    metadata: Dict[str, Any] = {}


class JobCreate(BaseModel):
    """Request model for creating a job."""
    youtubeUrl: str


class ProductResponse(BaseModel):
    """Response model for a product."""
    id: str
    name: Optional[str]
    keyFrameUrl: str
    cropUrl: str
    enhancedUrls: List[str]
    marketingData: Optional[Dict[str, Any]] = None  # Brand marketing insights


class JobResponse(BaseModel):
    """Response model for a job."""
    jobId: str
    status: JobStatus
    products: List[ProductResponse]
    videoUrl: Optional[str] = None
    frameUrls: List[str] = []
    errorMessage: Optional[str] = None
