# =============================
# SIMPLE COLAB API - AVOIDS VERSION CONFLICTS
# Copy this to Google Colab and run
# =============================

# STEP 1: Install (Simple approach - avoids conflicts)
# !pip install replicate flask pyngrok requests beautifulsoup4 openai pillow

# STEP 2: Import libraries
from flask import Flask, request, jsonify
import requests
import json
import random
import re
import time
import os
import base64
import io
from PIL import Image, ImageDraw, ImageFont

# STEP 3: Setup
app = Flask(__name__)

# API Keys (your keys are already added)
HF_TOKEN = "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"  # Hugging Face token
OPENAI_KEY = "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"  # OpenAI API key
REPLICATE_TOKEN = "r8_6wQG8zKzQzQzQzQzQzQzQzQzQzQzQzQzQz"  # Add your Replicate token here

print("🚀 Simple Colab API starting...")

# STEP 4: Trending topics function
def get_trending_topics_colab():
    """Get trending topics in Colab"""
    try:
        url = "https://www.reddit.com/r/popular.json?limit=15"
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            trends = []
            
            for post in data['data']['children']:
                title = post['data']['title']
                if len(title) > 10 and len(title) < 80:
                    clean_title = re.sub(r'\[.*?\]', '', title).strip()
                    if clean_title and not clean_title.startswith(('AITA', 'ELI5', 'TIL', 'LPT')):
                        trends.append(clean_title)
            
            print(f"✅ Found {len(trends)} trending topics")
            return trends[:8]
        
    except Exception as e:
        print(f"⚠️ Reddit failed: {e}")
    
    return ["Birthday party planning stress", "Winter depression but aesthetic", "Food delivery confessions"]

# STEP 5: OpenAI prompt generation
def generate_openai_prompt_colab(zomato_topic):
    """Generate OpenAI prompt in Colab"""
    
    print(f"🤖 Generating OpenAI prompt for: {zomato_topic[:50]}...")
    
    try:
        import openai
        openai.api_key = OPENAI_KEY
        
        system_prompt = """Create a detailed Stable Diffusion XL prompt for a professional Zomato social media post.

        Requirements:
        - Instagram square format (1024x1024)
        - Professional commercial quality
        - Zomato red and white branding
        - Modern typography with readable text
        - High detail and sharp focus
        - Food delivery theme

        Return only the prompt, no explanation."""
        
        user_prompt = f"Create an SDXL prompt for a Zomato post about: '{zomato_topic}'"
        
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=150,
            temperature=0.7
        )
        
        openai_prompt = response.choices[0].message.content.strip()
        print(f"✅ OpenAI generated: {openai_prompt[:80]}...")
        return openai_prompt
        
    except Exception as e:
        print(f"❌ OpenAI failed: {e}")
        return f"Professional Zomato social media post about '{zomato_topic}', modern design, red branding, Instagram format, high quality, food delivery theme"

# STEP 6: Replicate SDXL generation (avoids local PyTorch conflicts)
def generate_replicate_image_colab(prompt):
    """Generate professional SDXL image using Replicate API"""
    
    print(f"🎨 Generating SDXL image via Replicate...")
    print(f"📝 Prompt: {prompt[:80]}...")
    
    try:
        import replicate
        
        # Set Replicate token
        os.environ["REPLICATE_API_TOKEN"] = REPLICATE_TOKEN
        
        # Generate image using SDXL
        output = replicate.run(
            "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
            input={
                "prompt": prompt,
                "negative_prompt": "blurry, lowres, amateur, poor quality, watermark, unclear text, small text",
                "width": 1024,
                "height": 1024,
                "num_inference_steps": 50,
                "guidance_scale": 8.5,
                "scheduler": "K_EULER"
            }
        )
        
        if output and len(output) > 0:
            # Download image
            image_response = requests.get(output[0])
            if image_response.status_code == 200:
                image = Image.open(io.BytesIO(image_response.content))
                print("✅ Replicate SDXL image generated successfully!")
                return image
        
        print("⚠️ Replicate returned no image")
        return None
        
    except Exception as e:
        print(f"❌ Replicate generation failed: {e}")
        return None

# STEP 7: Enhanced fallback generation
def create_enhanced_colab_image(zomato_topic):
    """Create enhanced image in Colab if SDXL fails"""
    
    print("🔄 Creating enhanced fallback image...")
    
    try:
        # Create professional image
        img = Image.new('RGB', (1024, 1024), color='white')
        draw = ImageDraw.Draw(img)
        
        # Gradient background
        for y in range(1024):
            color_value = int(255 - (y / 1024) * 60)
            draw.line([(0, y), (1024, y)], fill=(color_value, color_value, 255))
        
        # Zomato header
        draw.rectangle([50, 50, 974, 180], fill=(220, 53, 69))
        
        # Try to use better fonts
        try:
            font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 60)
            font_medium = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 36)
            font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
        except:
            font_large = ImageFont.load_default()
            font_medium = ImageFont.load_default()
            font_small = ImageFont.load_default()
        
        # Add "ZOMATO" text
        draw.text((512, 115), "ZOMATO", font=font_large, fill='white', anchor='mm')
        
        # Main content (wrap text)
        main_text = zomato_topic[:60]
        if len(main_text) > 30:
            # Split into two lines
            words = main_text.split()
            mid = len(words) // 2
            line1 = ' '.join(words[:mid])
            line2 = ' '.join(words[mid:])
            draw.text((512, 350), line1, font=font_medium, fill='black', anchor='mm')
            draw.text((512, 400), line2, font=font_medium, fill='black', anchor='mm')
        else:
            draw.text((512, 375), main_text, font=font_medium, fill='black', anchor='mm')
        
        # Trending indicator
        draw.text((512, 500), "🔥 TRENDING NOW", font=font_medium, fill=(220, 53, 69), anchor='mm')
        
        # Food emojis
        draw.text((512, 600), "🍕 🍔 🍜 🥘 🍰", font=font_large, fill='black', anchor='mm')
        
        # Footer
        draw.text((512, 750), "Order now on Zomato!", font=font_small, fill=(100, 100, 100), anchor='mm')
        
        print("✅ Enhanced fallback image created!")
        return img
        
    except Exception as e:
        print(f"❌ Enhanced fallback failed: {e}")
        return None

# STEP 8: API Endpoints

@app.route('/api/generate-complete', methods=['POST'])
def generate_complete():
    """Complete 3-step pipeline API for VS Code"""
    
    try:
        print("🚀 COLAB API: Starting complete generation...")
        
        # Step 1: Get trending topics
        trending_topics = get_trending_topics_colab()
        top_trend = trending_topics[0] if trending_topics else "Food delivery trends"
        
        # Step 2: Convert to Zomato content
        zomato_topic = f"POV: {top_trend} but you're ordering food delivery"
        
        # Step 3: Generate OpenAI prompt
        openai_prompt = generate_openai_prompt_colab(zomato_topic)
        
        # Step 4: Generate image (try Replicate first, then fallback)
        generated_image = generate_replicate_image_colab(openai_prompt)
        
        if not generated_image:
            print("🔄 Replicate failed, using enhanced fallback...")
            generated_image = create_enhanced_colab_image(zomato_topic)
        
        if generated_image:
            # Convert image to base64 for API response
            buffer = io.BytesIO()
            generated_image.save(buffer, format='PNG')
            image_base64 = base64.b64encode(buffer.getvalue()).decode()
            
            response_data = {
                "success": True,
                "trending_topic": top_trend,
                "zomato_topic": zomato_topic,
                "openai_prompt": openai_prompt,
                "image_base64": image_base64,
                "all_trends": trending_topics,
                "generation_method": "replicate" if generate_replicate_image_colab(openai_prompt) else "enhanced_fallback",
                "message": "Professional image generated in Colab!"
            }
            
            print("✅ COLAB API: Complete generation successful!")
            return jsonify(response_data)
        
        else:
            return jsonify({
                "success": False,
                "error": "All image generation methods failed",
                "trending_topic": top_trend,
                "zomato_topic": zomato_topic
            }), 500
            
    except Exception as e:
        print(f"❌ COLAB API failed: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check for Colab API"""
    return jsonify({
        "status": "healthy",
        "message": "Simple Colab API is running",
        "replicate_available": REPLICATE_TOKEN != "r8_6wQG8zKzQzQzQzQzQzQzQzQzQzQzQzQzQz",
        "openai_available": OPENAI_KEY != "YOUR_OPENAI_KEY_HERE"
    })

# STEP 9: Start server
if __name__ == '__main__':
    print("🚀 Starting Simple Colab API Server...")
    print("🎯 This avoids PyTorch version conflicts!")
    
    # Use ngrok to expose Colab to internet
    try:
        from pyngrok import ngrok
        
        # Start ngrok tunnel
        public_url = ngrok.connect(5000)
        print(f"🌐 Colab API available at: {public_url}")
        print(f"📋 Copy this URL to your VS Code app!")
        print(f"📝 Add to app_simple.py: COLAB_API_URL = '{public_url}'")
        
        # Start Flask app
        app.run(host='0.0.0.0', port=5000, debug=False)
        
    except Exception as e:
        print(f"❌ Ngrok failed: {e}")
        print("🔄 Running without ngrok (local only)")
        app.run(host='0.0.0.0', port=5000, debug=False)

# INSTRUCTIONS:
# 1. Copy this code to Google Colab
# 2. Add your Replicate API token (replace the placeholder)
# 3. Run the code
# 4. Copy the ngrok URL
# 5. Add URL to VS Code app_simple.py
# 6. Test by clicking "Generate Content" in VS Code!
