"""
Example usage script for the AI Product Imagery system.

This demonstrates how to use the API programmatically.
"""
import requests
import time
import json


def process_youtube_video(youtube_url: str, backend_url: str = "http://localhost:8000"):
    """
    Process a YouTube video and wait for results.
    
    Args:
        youtube_url: YouTube video URL
        backend_url: Backend API URL
        
    Returns:
        Job result with products
    """
    # Create job
    print(f"🎬 Creating job for: {youtube_url}")
    response = requests.post(
        f"{backend_url}/api/jobs",
        json={"youtubeUrl": youtube_url}
    )
    response.raise_for_status()
    
    job_data = response.json()
    job_id = job_data["jobId"]
    print(f"✅ Job created: {job_id}")
    print(f"📊 Status: {job_data['status']}")
    
    # Poll for results
    print("\n⏳ Waiting for processing to complete...")
    while True:
        time.sleep(5)  # Poll every 5 seconds
        
        response = requests.get(f"{backend_url}/api/jobs/{job_id}")
        response.raise_for_status()
        
        job_data = response.json()
        status = job_data["status"]
        
        print(f"📊 Status: {status}")
        
        if status == "DONE":
            print("\n✅ Processing complete!")
            print(f"\n📦 Found {len(job_data['products'])} products:")
            
            for product in job_data["products"]:
                print(f"\n  • {product['name'] or product['id']}")
                print(f"    Key Frame: {product['keyFrameUrl']}")
                print(f"    Crop: {product['cropUrl']}")
                print(f"    Enhanced: {len(product['enhancedUrls'])} shots")
            
            return job_data
            
        elif status == "ERROR":
            print(f"\n❌ Error: {job_data.get('errorMessage', 'Unknown error')}")
            return None


if __name__ == "__main__":
    # Example usage
    YOUTUBE_URL = "https://www.youtube.com/watch?v=YOUR_VIDEO_ID"
    
    print("=" * 60)
    print("AI Product Imagery - Example Usage")
    print("=" * 60)
    print()
    
    result = process_youtube_video(YOUTUBE_URL)
    
    if result:
        print("\n" + "=" * 60)
        print("Full Result:")
        print("=" * 60)
        print(json.dumps(result, indent=2))
