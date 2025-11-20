"""Simple in-memory database for job storage."""
from typing import Dict, Optional
from datetime import datetime
from app.models import JobStatus, ProductState


class Job:
    """Job data model."""
    def __init__(self, id: str, youtube_url: str):
        self.id = id
        self.youtube_url = youtube_url
        self.status = JobStatus.PENDING
        self.created_at = datetime.now()
        self.products: list[ProductState] = []
        self.raw_video_path: Optional[str] = None
        self.frames: list[str] = []
        self.error_message: Optional[str] = None


class Database:
    """In-memory database for jobs."""
    def __init__(self):
        self.jobs: Dict[str, Job] = {}
    
    def create_job(self, job_id: str, youtube_url: str) -> Job:
        """Create a new job."""
        job = Job(job_id, youtube_url)
        self.jobs[job_id] = job
        return job
    
    def get_job(self, job_id: str) -> Optional[Job]:
        """Get a job by ID."""
        return self.jobs.get(job_id)
    
    def update_job_status(self, job_id: str, status: JobStatus, error_message: Optional[str] = None):
        """Update job status."""
        if job_id in self.jobs:
            self.jobs[job_id].status = status
            if error_message:
                self.jobs[job_id].error_message = error_message
    
    def update_job_products(self, job_id: str, products: list[ProductState]):
        """Update job products."""
        if job_id in self.jobs:
            self.jobs[job_id].products = products
    
    def update_job_metadata(self, job_id: str, raw_video_path: Optional[str] = None, frames: Optional[list[str]] = None):
        """Update job metadata (video path and frames)."""
        if job_id in self.jobs:
            if raw_video_path:
                self.jobs[job_id].raw_video_path = raw_video_path
            if frames:
                self.jobs[job_id].frames = frames


# Global database instance
db = Database()
