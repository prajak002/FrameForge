"""Gemini API client for multimodal operations."""
import os
import json
import base64
from typing import List, Dict, Any, Optional
import google.generativeai as genai
from PIL import Image
import io


class GeminiClient:
    """Client for interacting with Gemini API with brand marketing capabilities."""
    
    def __init__(self, api_key: str):
        """Initialize Gemini client."""
        genai.configure(api_key=api_key)
        # Use gemini-2.5-flash for multimodal tasks
        self.vision_model = genai.GenerativeModel('models/gemini-2.5-flash')
        self.text_model = genai.GenerativeModel('models/gemini-2.5-flash')
        
        # Brand marketing defaults (can be customized per brand)
        self.brand_guidelines = {
            "tone": "professional and approachable",
            "target_audience": "millennials and gen-z consumers",
            "key_values": ["quality", "innovation", "sustainability"],
            "color_palette": ["modern and vibrant"],
            "messaging_focus": ["benefits over features", "emotional connection"]
        }
    
    def detect_products(self, image_path: str) -> List[Dict[str, Any]]:
        """
        Detect products in an image using Gemini vision model.
        
        Returns list of detected products with:
        - name: product label
        - bbox: [x, y, width, height] normalized 0-1
        - confidence: detection score
        """
        try:
            image = Image.open(image_path)
            
            prompt = """Analyze this image and detect all visible objects, items, or elements of interest.
This could include products, people, animals, vehicles, electronics, clothing, accessories, or any other distinct objects.

For each object detected, provide:
1. A descriptive name/label
2. Approximate bounding box coordinates (x, y, width, height) as percentages (0-100) where:
   - x, y is the top-left corner
   - width, height are the dimensions
3. Confidence score (0-1)

Return ONLY valid JSON in this exact format:
{
  "products": [
    {
      "name": "Object Name",
      "bbox": [x, y, width, height],
      "confidence": 0.95
    }
  ]
}

Detect at least 1-3 main objects if any are visible. If nothing is visible, return: {"products": []}"""
            
            # Add retry logic for rate limiting
            import time
            max_retries = 3
            for attempt in range(max_retries):
                try:
                    response = self.vision_model.generate_content([prompt, image])
                    break
                except Exception as e:
                    error_str = str(e)
                    if "429" in error_str or "ResourceExhausted" in error_str:
                        if attempt < max_retries - 1:
                            # Extract retry delay from error message (usually 50-60 seconds)
                            wait_time = 60  # Default to 60 seconds
                            if "retry in" in error_str.lower():
                                import re
                                match = re.search(r'(\d+\.?\d*)\s*s', error_str)
                                if match:
                                    wait_time = float(match.group(1)) + 2  # Add 2s buffer
                            print(f"[gemini] Rate limited. Waiting {wait_time}s before retry {attempt + 1}/{max_retries}...")
                            time.sleep(wait_time)
                        else:
                            raise
                    else:
                        raise
            
            # Parse response
            text = response.text.strip()
            # Clean up markdown code blocks if present
            if text.startswith('```json'):
                text = text[7:]
            if text.startswith('```'):
                text = text[3:]
            if text.endswith('```'):
                text = text[:-3]
            text = text.strip()
            
            result = json.loads(text)
            products = result.get("products", [])
            
            # Normalize bbox values to 0-1 range
            for product in products:
                if "bbox" in product:
                    bbox = product["bbox"]
                    product["bbox"] = [v / 100.0 for v in bbox]
            
            return products
            
        except Exception as e:
            print(f"Error detecting products: {e}")
            import traceback
            traceback.print_exc()
            return []
    
    def segment_product(self, image_path: str, bbox: Optional[List[float]] = None) -> Optional[Image.Image]:
        """
        Segment/extract product from image using Gemini.
        
        For assignment purposes, we'll use a simplified approach:
        1. Ask Gemini to identify the product region
        2. Crop based on bbox
        3. Apply basic background removal techniques
        
        In production, you'd use dedicated segmentation models.
        """
        try:
            image = Image.open(image_path)
            
            if bbox:
                # Crop to bounding box
                width, height = image.size
                x, y, w, h = bbox
                left = int(x * width)
                top = int(y * height)
                right = int((x + w) * width)
                bottom = int((y + h) * height)
                
                # Ensure bounds are valid
                left = max(0, left)
                top = max(0, top)
                right = min(width, right)
                bottom = min(height, bottom)
                
                cropped = image.crop((left, top, right, bottom))
                return cropped
            else:
                # If no bbox, return original (in real scenario, you'd do full-image segmentation)
                return image
                
        except Exception as e:
            print(f"Error segmenting product: {e}")
            return None
    
    def enhance_product(self, image_path: str, style: str = "studio") -> Optional[str]:
        """
        Generate enhanced product shot using Gemini.
        
        Note: Gemini doesn't directly support image generation.
        For this assignment, we'll document the workflow and simulate
        by returning style descriptions that would be used with
        an image generation model (Imagen, DALL-E, etc.)
        
        In practice, you'd:
        1. Use Gemini to generate detailed prompt
        2. Pass to image generation API
        3. Return generated image
        """
        try:
            image = Image.open(image_path)
            
            style_prompts = {
                "studio": "professional studio lighting, clean white background, soft shadows, commercial product photography",
                "lifestyle": "lifestyle setting with wooden desk, natural lighting, blurred background, magazine quality",
                "dark_theme": "dramatic dark background, moody lighting, premium aesthetic, high contrast"
            }
            
            base_prompt = style_prompts.get(style, style_prompts["studio"])
            
            prompt = f"""Generate a detailed prompt for creating an enhanced product photograph with this style:
{base_prompt}

Keep the product as the focal point. Provide a detailed, professional photography prompt."""
            
            response = self.text_model.generate_content(prompt)
            enhancement_prompt = response.text.strip()
            
            # For this assignment, we'll document this workflow
            # In production, you'd call an image generation API here
            # For now, return the prompt that would be used
            return enhancement_prompt
            
        except Exception as e:
            print(f"Error enhancing product: {e}")
            return None
    
    def analyze_brand_consistency(self, image_path: str, brand_name: str = "Your Brand") -> Dict[str, Any]:
        """Analyze image for brand consistency and marketing effectiveness."""
        try:
            image = Image.open(image_path)
            
            prompt = f"""Analyze this product image from a brand marketing perspective for '{brand_name}'.

Evaluate and score (0-10) the following:
1. Visual Appeal: Overall aesthetic quality and eye-catching nature
2. Brand Alignment: Does the image style fit a modern consumer brand?
3. Product Clarity: How clear and prominent is the product?
4. Marketing Potential: Suitability for advertising campaigns
5. Emotional Impact: Does it evoke positive emotions?

Provide:
- Overall marketing score (0-10)
- Strengths (list 2-3 strong points)
- Improvements (list 2-3 suggestions)
- Best use cases (e.g., social media, website hero, email campaign)

Return ONLY valid JSON:
{{
  "overall_score": 8.5,
  "scores": {{
    "visual_appeal": 9,
    "brand_alignment": 8,
    "product_clarity": 9,
    "marketing_potential": 8,
    "emotional_impact": 7
  }},
  "strengths": ["Clear product focus", "Good lighting"],
  "improvements": ["Add lifestyle context", "Enhance colors"],
  "best_use_cases": ["Instagram posts", "Product pages"]
}}"""
            
            response = self.vision_model.generate_content([prompt, image])
            text = response.text.strip()
            
            # Clean markdown
            if text.startswith('```json'):
                text = text[7:]
            if text.startswith('```'):
                text = text[3:]
            if text.endswith('```'):
                text = text[:-3]
            text = text.strip()
            
            return json.loads(text)
            
        except Exception as e:
            print(f"Error analyzing brand consistency: {e}")
            return {
                "overall_score": 0,
                "scores": {},
                "strengths": [],
                "improvements": [],
                "best_use_cases": []
            }
    
    def generate_marketing_copy(self, image_path: str, product_name: str = "Product") -> Dict[str, Any]:
        """Generate marketing copy for the product image."""
        try:
            image = Image.open(image_path)
            
            guidelines = self.brand_guidelines
            prompt = f"""You are a creative marketing copywriter. Analyze this product image and generate compelling marketing content.

Product: {product_name}
Brand Tone: {guidelines['tone']}
Target Audience: {guidelines['target_audience']}
Key Values: {', '.join(guidelines['key_values'])}

Generate:
1. Headline (5-8 words, attention-grabbing)
2. Short Description (1-2 sentences, benefit-focused)
3. Long Description (3-4 sentences, detailed and persuasive)
4. Call-to-Action (3-5 words, action-oriented)
5. Instagram Caption (engaging, 1-2 sentences with emojis)
6. Facebook Post (conversational, 2-3 sentences)
7. Email Subject Line (compelling, under 50 chars)
8. SEO Keywords (5-7 relevant keywords)
9. Hashtags (5-8 relevant hashtags for social media)

Return ONLY valid JSON:
{{
  "headline": "Transform Your Space Today",
  "short_description": "Experience...",
  "long_description": "Discover...",
  "cta": "Shop Now",
  "instagram_caption": "✨ ...",
  "facebook_post": "Looking for...",
  "email_subject": "New Arrival: ...",
  "seo_keywords": ["keyword1", "keyword2"],
  "hashtags": ["#lifestyle", "#quality"]
}}"""
            
            response = self.vision_model.generate_content([prompt, image])
            text = response.text.strip()
            
            # Clean markdown
            if text.startswith('```json'):
                text = text[7:]
            if text.startswith('```'):
                text = text[3:]
            if text.endswith('```'):
                text = text[:-3]
            text = text.strip()
            
            return json.loads(text)
            
        except Exception as e:
            print(f"Error generating marketing copy: {e}")
            return {}
    
    def generate_ab_test_suggestions(self, image_path: str) -> Dict[str, Any]:
        """Generate A/B testing suggestions for marketing optimization."""
        try:
            image = Image.open(image_path)
            
            prompt = """Analyze this product image and suggest A/B testing variations for marketing optimization.

Provide 3 alternative approaches to test:
1. Composition variations (framing, angles, zoom levels)
2. Background variations (colors, contexts, minimalist vs detailed)
3. Styling variations (lighting, mood, props)

For each variation, explain:
- What to change
- Expected impact on engagement
- Best audience segment to test with

Return ONLY valid JSON:
{
  "variations": [
    {
      "type": "Composition",
      "suggestion": "Close-up shot focusing on product details",
      "expected_impact": "Higher click-through rate for detail-oriented buyers",
      "target_segment": "Quality-conscious consumers"
    }
  ],
  "recommended_test_order": ["variation1", "variation2", "variation3"]
}"""
            
            response = self.vision_model.generate_content([prompt, image])
            text = response.text.strip()
            
            # Clean markdown
            if text.startswith('```json'):
                text = text[7:]
            if text.startswith('```'):
                text = text[3:]
            if text.endswith('```'):
                text = text[:-3]
            text = text.strip()
            
            return json.loads(text)
            
        except Exception as e:
            print(f"Error generating A/B test suggestions: {e}")
            return {"variations": [], "recommended_test_order": []}
    
    def generate_social_media_variants(self, image_path: str) -> Dict[str, str]:
        """Generate platform-specific optimization suggestions."""
        try:
            image = Image.open(image_path)
            
            prompt = """Analyze this product image and provide platform-specific recommendations.

For each platform, suggest:
1. Instagram: Composition, filters, caption style
2. Facebook: How to frame it, context to add
3. Pinterest: Vertical composition tips, text overlay ideas
4. TikTok: How to make it video-ready, trending elements
5. LinkedIn: Professional angle, B2B positioning

Return ONLY valid JSON:
{
  "instagram": "Use bright, vibrant tones. Crop to 1:1 square...",
  "facebook": "Add lifestyle context showing product in use...",
  "pinterest": "Create vertical 2:3 format with text overlay...",
  "tiktok": "Add motion elements, show before/after...",
  "linkedin": "Professional setting, emphasize business value..."
}"""
            
            response = self.vision_model.generate_content([prompt, image])
            text = response.text.strip()
            
            # Clean markdown
            if text.startswith('```json'):
                text = text[7:]
            if text.startswith('```'):
                text = text[3:]
            if text.endswith('```'):
                text = text[:-3]
            text = text.strip()
            
            return json.loads(text)
            
        except Exception as e:
            print(f"Error generating social media variants: {e}")
            return {}
    
    def analyze_competitive_positioning(self, image_path: str, competitor_context: str = "similar products") -> Dict[str, Any]:
        """Analyze how the product image stands against competition."""
        try:
            image = Image.open(image_path)
            
            prompt = f"""Analyze this product image from a competitive marketing perspective.

Compare against: {competitor_context}

Provide:
1. Unique Selling Points visible in the image (3-5 points)
2. Competitive Advantages (how this stands out)
3. Areas where competitors might be stronger
4. Differentiation Strategy recommendations
5. Market positioning suggestion (Premium/Mid-range/Budget)

Return ONLY valid JSON:
{{
  "unique_selling_points": ["Modern design", "High quality materials"],
  "competitive_advantages": ["Better presentation", "Clear value prop"],
  "competitor_strengths": ["May have more lifestyle context"],
  "differentiation_strategy": "Position as premium quality with modern aesthetic",
  "market_positioning": "Premium",
  "confidence_score": 8.5
}}"""
            
            response = self.vision_model.generate_content([prompt, image])
            text = response.text.strip()
            
            # Clean markdown
            if text.startswith('```json'):
                text = text[7:]
            if text.startswith('```'):
                text = text[3:]
            if text.endswith('```'):
                text = text[:-3]
            text = text.strip()
            
            return json.loads(text)
            
        except Exception as e:
            print(f"Error analyzing competitive positioning: {e}")
            return {}
