# Architecture & Flow Diagrams

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                          │
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │           Next.js Frontend (Port 3000)                    │ │
│  │                                                           │ │
│  │  • YouTube URL Input                                      │ │
│  │  • Job Status Polling (every 3s)                         │ │
│  │  • Product Display Grid                                   │ │
│  │  • Image Gallery (Key Frame / Crop / Enhanced)          │ │
│  └───────────────────────────────────────────────────────────┘ │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP REST API
                         │ POST /api/jobs
                         │ GET /api/jobs/{id}
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                      BACKEND API LAYER                          │
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │           FastAPI Server (Port 8000)                      │ │
│  │                                                           │ │
│  │  • Job Creation Endpoint                                  │ │
│  │  • Job Status Endpoint                                    │ │
│  │  • Static Media Serving                                   │ │
│  │  • CORS Configuration                                     │ │
│  │  • Async Task Management                                  │ │
│  └───────────────────────────────────────────────────────────┘ │
└────────────────────────┬────────────────────────────────────────┘
                         │ Invokes
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                   ORCHESTRATION LAYER                           │
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │              LangGraph Workflow Engine                    │ │
│  │                                                           │ │
│  │  State: WorkflowState(job_id, youtube_url, frames...)   │ │
│  │                                                           │ │
│  │  Flow:                                                    │ │
│  │    video_loader                                          │ │
│  │         ↓                                                 │ │
│  │    product_detection                                     │ │
│  │         ↓                                                 │ │
│  │    best_frame_picker                                     │ │
│  │         ↓                                                 │ │
│  │    segmentation                                          │ │
│  │         ↓                                                 │ │
│  │    enhancement                                           │ │
│  │         ↓                                                 │ │
│  │       END                                                 │ │
│  └───────────────────────────────────────────────────────────┘ │
└────────────────────────┬────────────────────────────────────────┘
                         │ Uses
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    EXTERNAL SERVICES                            │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐ │
│  │   yt-dlp     │  │    ffmpeg    │  │  Google Gemini API   │ │
│  │              │  │              │  │                      │ │
│  │  • Download  │  │  • Extract   │  │  • Vision Detection  │ │
│  │    YouTube   │  │    Frames    │  │  • Segmentation     │ │
│  │    Videos    │  │    (1 FPS)   │  │  • Enhancement      │ │
│  └──────────────┘  └──────────────┘  │    Prompts          │ │
│                                       └──────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
                         │ Saves to
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                     STORAGE LAYER                               │
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │              Local File System                            │ │
│  │                                                           │ │
│  │  media/{job_id}/                                         │ │
│  │    ├── video.mp4                  (original video)       │ │
│  │    ├── frames/                    (extracted frames)     │ │
│  │    │   ├── frame_0001.jpg                               │ │
│  │    │   ├── frame_0002.jpg                               │ │
│  │    │   └── ...                                          │ │
│  │    ├── crops/                     (segmented products)   │ │
│  │    │   ├── product_1_crop.png                          │ │
│  │    │   └── ...                                          │ │
│  │    └── enhanced/                  (enhanced shots)       │ │
│  │        ├── product_1_enhanced_1_studio.png             │ │
│  │        ├── product_1_enhanced_2_lifestyle.png          │ │
│  │        └── product_1_enhanced_3_dark_theme.png         │ │
│  └───────────────────────────────────────────────────────────┘ │
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │              In-Memory Database (Python Dict)             │ │
│  │                                                           │ │
│  │  jobs = {                                                │ │
│  │    "job_id": Job(                                        │ │
│  │      status: JobStatus,                                  │ │
│  │      products: List[ProductState],                       │ │
│  │      error_message: Optional[str]                        │ │
│  │    )                                                     │ │
│  │  }                                                       │ │
│  └───────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow Sequence

```
1. USER ACTION
   User enters: "https://youtube.com/watch?v=abc123"
   
   ↓

2. FRONTEND (Next.js)
   POST /api/jobs {"youtubeUrl": "..."}
   
   ↓

3. BACKEND (FastAPI)
   • Generate job_id
   • Create Job in DB (status: PENDING)
   • Start async task
   • Return {"jobId": "...", "status": "PROCESSING"}
   
   ↓

4. LANGGRAPH WORKFLOW STARTS
   Initial State:
   {
     "job_id": "123",
     "youtube_url": "...",
     "frames": [],
     "products": []
   }
   
   ↓

5. NODE 1: video_loader
   • Download video with yt-dlp
   • Extract frames with ffmpeg (1 FPS)
   • Save: media/123/frames/frame_*.jpg
   • Update state.frames = [...]
   
   ↓

6. NODE 2: product_detection
   For each frame:
     • Call Gemini Vision API
     • Detect products + bboxes
   • Group by product name
   • Update state.metadata["products_map"]
   
   ↓

7. NODE 3: best_frame_picker
   For each product:
     • Calculate score: confidence × bbox_area
     • Select highest scoring frame
   • Update state.products = [ProductState(...)]
   
   ↓

8. NODE 4: segmentation
   For each product:
     • Crop using bbox from best frame
     • Save: media/123/crops/product_1_crop.png
   • Update product.crop_path
   
   ↓

9. NODE 5: enhancement
   For each product, for each style [studio, lifestyle, dark]:
     • Generate enhancement prompt with Gemini
     • Save: media/123/enhanced/product_1_enhanced_*.png
   • Update product.enhanced_paths = [...]
   
   ↓

10. WORKFLOW COMPLETE
    • Update Job status: DONE
    • Store products in DB
    
    ↓

11. FRONTEND POLLING (Every 3 seconds)
    GET /api/jobs/123
    
    Response:
    {
      "jobId": "123",
      "status": "DONE",
      "products": [
        {
          "id": "product_1",
          "name": "Smartphone",
          "keyFrameUrl": "/media/123/frames/frame_0042.jpg",
          "cropUrl": "/media/123/crops/product_1_crop.png",
          "enhancedUrls": [
            "/media/123/enhanced/product_1_enhanced_1_studio.png",
            "/media/123/enhanced/product_1_enhanced_2_lifestyle.png",
            "/media/123/enhanced/product_1_enhanced_3_dark_theme.png"
          ]
        }
      ]
    }
    
    ↓

12. FRONTEND DISPLAY
    • Stop polling (status === "DONE")
    • Render product cards
    • Display all images in grid layout
    • User can view key frame, crop, and enhanced shots
```

## LangGraph State Transitions

```
┌─────────────────────────────────────────────────────────────┐
│                   WorkflowState Evolution                   │
└─────────────────────────────────────────────────────────────┘

INITIAL STATE:
{
  job_id: "123",
  youtube_url: "https://...",
  raw_video_path: null,
  frames: [],
  products: [],
  metadata: {}
}

        ↓ video_loader_node

AFTER video_loader:
{
  job_id: "123",
  youtube_url: "https://...",
  raw_video_path: "media/123/video.mp4",  ✓ ADDED
  frames: [                                ✓ ADDED
    "media/123/frames/frame_0001.jpg",
    "media/123/frames/frame_0002.jpg",
    ...
  ],
  products: [],
  metadata: {}
}

        ↓ product_detection_node

AFTER product_detection:
{
  ...previous state...,
  metadata: {                              ✓ ADDED
    "detections": [...],
    "products_map": {
      "Smartphone": [
        {frame: "...", bbox: [...], confidence: 0.9},
        ...
      ],
      "Laptop": [...]
    }
  }
}

        ↓ best_frame_picker_node

AFTER best_frame_picker:
{
  ...previous state...,
  products: [                              ✓ ADDED
    ProductState(
      id="product_1",
      name="Smartphone",
      key_frame_path="media/123/frames/frame_0042.jpg"
    ),
    ProductState(
      id="product_2",
      name="Laptop",
      key_frame_path="media/123/frames/frame_0087.jpg"
    )
  ]
}

        ↓ segmentation_node

AFTER segmentation:
{
  ...previous state...,
  products: [
    ProductState(
      id="product_1",
      name="Smartphone",
      key_frame_path="media/123/frames/frame_0042.jpg",
      crop_path="media/123/crops/product_1_crop.png"  ✓ UPDATED
    ),
    ...
  ]
}

        ↓ enhancement_node

AFTER enhancement (FINAL):
{
  ...previous state...,
  products: [
    ProductState(
      id="product_1",
      name="Smartphone",
      key_frame_path="media/123/frames/frame_0042.jpg",
      crop_path="media/123/crops/product_1_crop.png",
      enhanced_paths=[                     ✓ UPDATED
        "media/123/enhanced/product_1_enhanced_1_studio.png",
        "media/123/enhanced/product_1_enhanced_2_lifestyle.png",
        "media/123/enhanced/product_1_enhanced_3_dark_theme.png"
      ]
    ),
    ...
  ]
}
```

## Gemini API Integration Points

```
┌─────────────────────────────────────────────────────────────┐
│                Gemini Vision API Calls                      │
└─────────────────────────────────────────────────────────────┘

DETECTION CALL (per frame):
┌────────────────────────────────────────────────────────────┐
│  Input:                                                    │
│    • Image: frame_0042.jpg                                │
│    • Model: gemini-pro-vision                             │
│    • Prompt: "Analyze this image and detect all visible   │
│               products. Return JSON with name, bbox,      │
│               confidence."                                 │
│                                                            │
│  Output:                                                   │
│    {                                                       │
│      "products": [                                         │
│        {                                                   │
│          "name": "Smartphone",                            │
│          "bbox": [0.3, 0.2, 0.4, 0.5],  // x,y,w,h       │
│          "confidence": 0.92                               │
│        }                                                   │
│      ]                                                     │
│    }                                                       │
└────────────────────────────────────────────────────────────┘

ENHANCEMENT PROMPT GENERATION (per product per style):
┌────────────────────────────────────────────────────────────┐
│  Input:                                                    │
│    • Image: product_1_crop.png                            │
│    • Model: gemini-pro                                    │
│    • Prompt: "Generate detailed prompt for enhanced       │
│               product photo with [studio] style"          │
│                                                            │
│  Output:                                                   │
│    "Professional product photography of smartphone,       │
│     studio lighting with 3-point setup, white seamless   │
│     background, soft shadows at 45°, commercial quality, │
│     sharp focus on device, subtle reflections, clean     │
│     aesthetic, 4K resolution"                             │
└────────────────────────────────────────────────────────────┘
```

## Scaling Architecture (Future)

```
                     ┌─────────────┐
                     │  CloudFront │ (CDN)
                     └──────┬──────┘
                            │
                     ┌──────▼──────┐
                     │     ALB     │ (Load Balancer)
                     └──────┬──────┘
                            │
           ┌────────────────┴────────────────┐
           │                                 │
    ┌──────▼──────┐                  ┌──────▼──────┐
    │  FastAPI 1  │                  │  FastAPI 2  │
    │  (Stateless)│                  │  (Stateless)│
    └──────┬──────┘                  └──────┬──────┘
           │                                 │
           └────────────────┬────────────────┘
                            │
                     ┌──────▼──────┐
                     │    Redis    │ (Queue + Cache)
                     └──────┬──────┘
                            │
           ┌────────────────┴────────────────┐
           │                                 │
    ┌──────▼──────┐                  ┌──────▼──────┐
    │  Celery     │                  │  Celery     │
    │  Worker 1   │                  │  Worker 2   │
    └──────┬──────┘                  └──────┬──────┘
           │                                 │
           └────────────────┬────────────────┘
                            │
           ┌────────────────┼────────────────┐
           │                │                │
    ┌──────▼──────┐  ┌─────▼─────┐   ┌─────▼─────┐
    │ PostgreSQL  │  │    S3     │   │  Gemini   │
    │ (Metadata)  │  │  (Media)  │   │    API    │
    └─────────────┘  └───────────┘   └───────────┘
```
