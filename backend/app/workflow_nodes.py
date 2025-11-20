"""LangGraph workflow nodes for video processing pipeline."""
import os
import subprocess
from typing import List
from pathlib import Path
from app.models import WorkflowState, ProductState
from app.gemini_client import GeminiClient
from PIL import Image


def video_loader_node(state: WorkflowState, gemini_client: GeminiClient) -> WorkflowState:
    """
    Node 1: Download YouTube video and extract frames.
    
    Uses yt-dlp to download video and ffmpeg to extract frames.
    """
    job_id = state.job_id
    youtube_url = state.youtube_url
    
    # Create job directory
    job_dir = Path(f"media/{job_id}")
    job_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"[video_loader] Downloading video for job {job_id}...")
    
    try:
        # Download video using yt-dlp
        video_path = job_dir / "video.mp4"
        subprocess.run([
            "yt-dlp",
            "-f", "best[ext=mp4]",
            "-o", str(video_path),
            youtube_url
        ], check=True, capture_output=True)
        
        state.raw_video_path = str(video_path)
        
        print(f"[video_loader] Extracting frames...")
        
        # Extract frames (1 frame per second)
        frames_dir = job_dir / "frames"
        frames_dir.mkdir(exist_ok=True)
        
        subprocess.run([
            "ffmpeg",
            "-i", str(video_path),
            "-vf", "fps=0.2",  # 1 frame every 5 seconds (optimized)
            "-q:v", "2",  # High quality
            str(frames_dir / "frame_%04d.jpg")
        ], check=True, capture_output=True)
        
        # Collect frame paths
        frame_paths = sorted([str(f) for f in frames_dir.glob("*.jpg")])
        state.frames = frame_paths
        
        print(f"[video_loader] Extracted {len(frame_paths)} frames")
        
    except Exception as e:
        print(f"[video_loader] Error: {e}")
        state.metadata["error"] = str(e)
    
    return state


def product_detection_node(state: WorkflowState, gemini_client: GeminiClient) -> WorkflowState:
    """
    Node 2: Detect products in frames using Gemini vision model.
    
    For each frame, calls Gemini to detect products with bounding boxes.
    """
    print(f"[product_detection] Analyzing {len(state.frames)} frames...")
    
    detections = []
    
    # Sample frames to reduce API calls - take max 10 frames evenly distributed
    total_frames = len(state.frames)
    if total_frames > 10:
        step = total_frames // 10
        sampled_frames = state.frames[::step][:10]
    else:
        sampled_frames = state.frames
    
    print(f"[product_detection] Processing {len(sampled_frames)} frames out of {total_frames}...")
    
    for frame_path in sampled_frames:
        print(f"[product_detection] Processing {Path(frame_path).name}...")
        products = gemini_client.detect_products(frame_path)
        
        if products:
            detections.append({
                "frame": frame_path,
                "products": products
            })
    
    # Group detections by product name
    products_map = {}
    for detection in detections:
        for product in detection["products"]:
            name = product.get("name", "Unknown Product")
            if name not in products_map:
                products_map[name] = []
            
            products_map[name].append({
                "frame": detection["frame"],
                "bbox": product.get("bbox"),
                "confidence": product.get("confidence", 0.5)
            })
    
    state.metadata["detections"] = detections
    state.metadata["products_map"] = products_map
    
    print(f"[product_detection] Found {len(products_map)} unique products")
    
    return state


def best_frame_picker_node(state: WorkflowState, gemini_client: GeminiClient) -> WorkflowState:
    """
    Node 3: Select best frame for each detected product.
    
    Picks frame with highest confidence and largest bounding box.
    """
    print(f"[best_frame_picker] Selecting best frames...")
    
    products = []
    products_map = state.metadata.get("products_map", {})
    
    # Limit to top 10 products for optimization
    product_items = list(products_map.items())[:10]
    if len(products_map) > 10:
        print(f"[best_frame_picker] Limited to top 10 products (from {len(products_map)})") 
    
    for idx, (name, detections) in enumerate(product_items, 1):
        # Score each detection: confidence * bbox_area
        best = max(detections, key=lambda d: d["confidence"] * (
            d["bbox"][2] * d["bbox"][3] if d.get("bbox") else 0.5
        ))
        
        product = ProductState(
            id=f"product_{idx}",
            name=name,
            key_frame_path=best["frame"],
            crop_path=None,
            enhanced_paths=[]
        )
        
        # Store bbox for segmentation
        state.metadata[f"product_{idx}_bbox"] = best.get("bbox")
        
        products.append(product)
    
    state.products = products
    print(f"[best_frame_picker] Selected {len(products)} products")
    
    return state


def segmentation_node(state: WorkflowState, gemini_client: GeminiClient) -> WorkflowState:
    """
    Node 4: Segment/crop products from key frames.
    
    Uses Gemini segmentation (or bbox cropping) to extract product images.
    """
    print(f"[segmentation] Segmenting {len(state.products)} products...")
    
    job_dir = Path(f"media/{state.job_id}")
    crops_dir = job_dir / "crops"
    crops_dir.mkdir(exist_ok=True)
    
    for product in state.products:
        bbox = state.metadata.get(f"{product.id}_bbox")
        
        print(f"[segmentation] Processing {product.name}...")
        cropped_image = gemini_client.segment_product(product.key_frame_path, bbox)
        
        if cropped_image:
            crop_path = crops_dir / f"{product.id}_crop.png"
            cropped_image.save(crop_path)
            product.crop_path = str(crop_path)
            print(f"[segmentation] Saved crop to {crop_path}")
    
    return state


def enhancement_node(state: WorkflowState, gemini_client: GeminiClient) -> WorkflowState:
    """
    Node 5: Generate enhanced product shots.
    
    Creates 2-3 stylized versions of each product using Gemini.
    """
    print(f"[enhancement] Enhancing {len(state.products)} products...")
    
    job_dir = Path(f"media/{state.job_id}")
    enhanced_dir = job_dir / "enhanced"
    enhanced_dir.mkdir(exist_ok=True)
    
    # Reduced to 1 style for optimization
    styles = ["studio"]
    
    for product in state.products:
        if not product.crop_path:
            continue
        
        enhanced_paths = []
        
        for i, style in enumerate(styles, 1):
            print(f"[enhancement] Generating {style} shot for {product.name}...")
            
            # Get enhancement prompt from Gemini
            prompt = gemini_client.enhance_product(product.crop_path, style)
            
            # For this assignment, we document the workflow
            # In production, you'd call an image generation API
            # For now, we'll copy the crop and add a text overlay indicating the style
            
            try:
                original = Image.open(product.crop_path)
                # Save with style indicator in metadata
                enhanced_path = enhanced_dir / f"{product.id}_enhanced_{i}_{style}.png"
                
                # Add the generated prompt as metadata
                original.save(enhanced_path, pnginfo=_create_png_info(prompt) if prompt else None)
                enhanced_paths.append(str(enhanced_path))
                
            except Exception as e:
                print(f"[enhancement] Error: {e}")
        
        product.enhanced_paths = enhanced_paths
    
    print(f"[enhancement] Enhancement complete")
    return state


def _create_png_info(prompt: str):
    """Create PNG metadata with enhancement prompt."""
    from PIL import PngImagePlugin
    metadata = PngImagePlugin.PngInfo()
    metadata.add_text("enhancement_prompt", prompt)
    return metadata


def marketing_analysis_node(state: WorkflowState, gemini_client: GeminiClient) -> WorkflowState:
    """Node 5: Generate marketing insights and copy for each product."""
    print(f"[marketing_analysis] Analyzing {len(state.products)} products for marketing insights...")
    
    job_dir = Path(f"media/{state.job_id}")
    marketing_dir = job_dir / "marketing"
    marketing_dir.mkdir(exist_ok=True)
    
    for product in state.products:
        if not product.key_frame_path:
            continue
        
        print(f"[marketing_analysis] Analyzing {product.name}...")
        
        # 1. Brand Consistency Analysis
        brand_analysis = gemini_client.analyze_brand_consistency(
            product.key_frame_path,
            brand_name=product.name or "Product"
        )
        
        # 2. Marketing Copy Generation
        marketing_copy = gemini_client.generate_marketing_copy(
            product.crop_path if product.crop_path else product.key_frame_path,
            product_name=product.name or "Product"
        )
        
        # 3. A/B Testing Suggestions
        ab_suggestions = gemini_client.generate_ab_test_suggestions(
            product.crop_path if product.crop_path else product.key_frame_path
        )
        
        # 4. Social Media Optimization
        social_variants = gemini_client.generate_social_media_variants(
            product.crop_path if product.crop_path else product.key_frame_path
        )
        
        # 5. Competitive Positioning
        competitive_analysis = gemini_client.analyze_competitive_positioning(
            product.crop_path if product.crop_path else product.key_frame_path
        )
        
        # Store all marketing data
        product.marketing_data = {
            "brand_analysis": brand_analysis,
            "marketing_copy": marketing_copy,
            "ab_suggestions": ab_suggestions,
            "social_variants": social_variants,
            "competitive_analysis": competitive_analysis
        }
        
        # Save marketing report as JSON
        import json
        report_path = marketing_dir / f"{product.id}_marketing_report.json"
        with open(report_path, 'w') as f:
            json.dump(product.marketing_data, f, indent=2)
        
        print(f"[marketing_analysis] Marketing score: {brand_analysis.get('overall_score', 0)}/10")
    
    print(f"[marketing_analysis] Marketing analysis complete")
    return state
