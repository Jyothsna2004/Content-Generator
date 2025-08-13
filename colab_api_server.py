# =============================
# COLAB API SERVER - Run this in Google Colab
# Creates an API that VS Code can call automatically
# =============================

# STEP 1: Install in Colab (FIXED VERSION CONFLICTS)
# !pip uninstall torch torchvision torchaudio -y
# !pip install torch==2.1.0 torchvision==0.16.0 torchaudio==2.1.0 --index-url https://download.pytorch.org/whl/cu118
# !pip install diffusers==0.21.4 transformers==4.35.2 accelerate safetensors
# !pip install flask pyngrok requests beautifulsoup4 openai
# !pip install --upgrade huggingface_hub

# STEP 2: Import libraries
import torch
from diffusers import StableDiffusionXLPipeline
from huggingface_hub import login
from flask import Flask, request, jsonify, send_file
import requests
import json
import random
import re
import time
import os
import base64
import io
from PIL import Image

# STEP 3: Setup
app = Flask(__name__)

# API Keys
HF_TOKEN = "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"  # Hugging Face token
OPENAI_KEY = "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"  # OpenAI API key (optional)

# Login to Hugging Face
login(token=HF_TOKEN)

# STEP 4: Load SDXL models (once)
device = "cuda"
print("🚀 Loading SDXL models in Colab...")

base = StableDiffusionXLPipeline.from_pretrained(
    "stabilityai/stable-diffusion-xl-base-1.0",
    torch_dtype=torch.float16,
    variant="fp16",
    use_safetensors=True
).to(device)

refiner = StableDiffusionXLPipeline.from_pretrained(
    "stabilityai/stable-diffusion-xl-refiner-1.0",
    torch_dtype=torch.float16,
    variant="fp16",
    use_safetensors=True
).to(device)

print("✅ SDXL models loaded in Colab!")

# STEP 5: Trending topics function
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
            
            return trends[:8]
        
    except Exception as e:
        print(f"⚠️ Reddit failed: {e}")
    
    return ["Birthday party planning stress", "Winter depression but aesthetic"]

# STEP 6: OpenAI prompt generation
def generate_openai_prompt_colab(zomato_topic):
    """Generate OpenAI prompt in Colab"""
    
    if OPENAI_KEY == "YOUR_OPENAI_KEY_HERE":
        return f"Professional Zomato social media post about '{zomato_topic}', modern design, red branding, Instagram format, high quality"
    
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
        
        return response.choices[0].message.content.strip()
        
    except Exception as e:
        print(f"❌ OpenAI failed: {e}")
        return f"Professional Zomato social media post about '{zomato_topic}', modern design, red branding, Instagram format, high quality"

# STEP 7: SDXL generation in Colab
def generate_sdxl_image_colab(prompt):
    """Generate professional SDXL image in Colab"""
    
    print(f"🎨 Generating SDXL image in Colab...")
    print(f"📝 Prompt: {prompt[:80]}...")
    
    try:
        # Generate with base model
        image_base = base(
            prompt=prompt,
            negative_prompt="blurry, lowres, amateur, poor quality, watermark, unclear text",
            num_inference_steps=50,
            guidance_scale=8.5,
            width=1024,
            height=1024,
            output_type="latent"
        ).images

        # Refine with refiner model
        image = refiner(
            prompt=prompt,
            negative_prompt="blurry, lowres, amateur, poor quality, watermark, unclear text",
            num_inference_steps=25,
            guidance_scale=8.5,
            image=image_base[0]
        ).images[0]
        
        print("✅ SDXL image generated successfully!")
        return image
        
    except Exception as e:
        print(f"❌ SDXL generation failed: {e}")
        return None

# STEP 8: API Endpoints for VS Code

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
        
        # Step 4: Generate SDXL image
        sdxl_image = generate_sdxl_image_colab(openai_prompt)
        
        if sdxl_image:
            # Convert image to base64 for API response
            buffer = io.BytesIO()
            sdxl_image.save(buffer, format='PNG')
            image_base64 = base64.b64encode(buffer.getvalue()).decode()
            
            response_data = {
                "success": True,
                "trending_topic": top_trend,
                "zomato_topic": zomato_topic,
                "openai_prompt": openai_prompt,
                "image_base64": image_base64,
                "all_trends": trending_topics,
                "message": "Professional SDXL image generated in Colab!"
            }
            
            print("✅ COLAB API: Complete generation successful!")
            return jsonify(response_data)
        
        else:
            return jsonify({
                "success": False,
                "error": "SDXL generation failed",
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
        "message": "Colab SDXL API is running",
        "models_loaded": True
    })

# STEP 9: Start Colab API server
if __name__ == '__main__':
    print("🚀 Starting Colab SDXL API Server...")
    print("🎯 VS Code can now call this API automatically!")
    
    # Use ngrok to expose Colab to internet
    try:
        from pyngrok import ngrok
        
        # Start ngrok tunnel
        public_url = ngrok.connect(5000)
        print(f"🌐 Colab API available at: {public_url}")
        print(f"📋 Copy this URL to your VS Code app!")
        
        # Start Flask app
        app.run(host='0.0.0.0', port=5000, debug=False)
        
    except Exception as e:
        print(f"❌ Ngrok failed: {e}")
        print("🔄 Running without ngrok (local only)")
        app.run(host='0.0.0.0', port=5000, debug=False)

# INSTRUCTIONS FOR USE:
# 1. Copy this entire code to Google Colab
# 2. Add your HF_TOKEN and OPENAI_KEY
# 3. Run the code
# 4. Copy the ngrok URL (e.g., https://abc123.ngrok.io)
# 5. Add this URL to your VS Code app
# 6. VS Code will automatically call Colab for professional images!
