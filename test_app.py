"""
Quick test script to verify the application works end-to-end.
Run this AFTER starting both servers with start-servers.bat
"""

import requests
import time
import json

BACKEND_URL = "http://127.0.0.1:8001"
TEST_VIDEO_URL = "https://www.youtube.com/watch?v=fwCoVtB6JV8"

def test_application():
    print("=" * 60)
    print("🧪 Testing Full-Stack AI Application")
    print("=" * 60)
    
    # Test 1: Health check
    print("\n1. Testing backend health...")
    try:
        response = requests.get(f"{BACKEND_URL}/")
        assert response.status_code == 200
        print("   ✅ Backend is running")
    except Exception as e:
        print(f"   ❌ Backend not accessible: {e}")
        return False
    
    # Test 2: Create job
    print("\n2. Creating processing job...")
    try:
        response = requests.post(
            f"{BACKEND_URL}/api/jobs",
            json={"youtubeUrl": TEST_VIDEO_URL}
        )
        assert response.status_code == 200
        job_data = response.json()
        job_id = job_data["jobId"]
        print(f"   ✅ Job created: {job_id}")
        print(f"   Status: {job_data['status']}")
    except Exception as e:
        print(f"   ❌ Failed to create job: {e}")
        return False
    
    # Test 3: Monitor job progress
    print("\n3. Monitoring job progress...")
    print("   (This will take 30-60 seconds with optimizations)")
    print("   " + "-" * 50)
    
    start_time = time.time()
    last_status = None
    
    while True:
        try:
            response = requests.get(f"{BACKEND_URL}/api/jobs/{job_id}")
            data = response.json()
            status = data["status"]
            
            if status != last_status:
                elapsed = time.time() - start_time
                print(f"   [{elapsed:.1f}s] Status: {status}")
                last_status = status
            
            if status == "DONE":
                print(f"\n   ✅ Job completed in {elapsed:.1f} seconds!")
                print(f"   Products found: {len(data['products'])}")
                print(f"   Video URL: {data.get('videoUrl', 'N/A')}")
                print(f"   Frames extracted: {len(data.get('frameUrls', []))}")
                
                # Show first 3 products
                if data['products']:
                    print("\n   First 3 detected products:")
                    for i, product in enumerate(data['products'][:3], 1):
                        print(f"   {i}. {product['name']}")
                        print(f"      - Key frame: {product['keyFrameUrl']}")
                        print(f"      - Crop: {product['cropUrl']}")
                        print(f"      - Enhanced: {len(product['enhancedUrls'])} versions")
                
                break
                
            elif status == "ERROR":
                print(f"\n   ❌ Job failed: {data.get('errorMessage', 'Unknown error')}")
                break
            
            time.sleep(2)  # Poll every 2 seconds
            
        except KeyboardInterrupt:
            print("\n\n   ⚠️  Test interrupted by user")
            break
        except Exception as e:
            print(f"\n   ❌ Error checking status: {e}")
            break
    
    print("\n" + "=" * 60)
    print("🎉 Test Complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Open http://localhost:3000 in your browser")
    print("2. Enter a YouTube URL")
    print("3. View the results with all media displayed")
    print("\nNote: If you hit rate limits, wait 60 seconds between tests")
    return True

if __name__ == "__main__":
    test_application()
