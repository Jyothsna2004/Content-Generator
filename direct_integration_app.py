from flask import Flask, render_template, jsonify
import requests
import json
import random
import re
import time
import os
from PIL import Image, ImageDraw, ImageFont
import base64
import io

app = Flask(__name__)

# Ensure static/images directory exists
os.makedirs('static/images', exist_ok=True)

# API Keys - Add your keys here
OPENAI_API_KEY = "YOUR_OPENAI_KEY_HERE"  # Add your OpenAI key
REPLICATE_API_KEY = "YOUR_REPLICATE_KEY_HERE"  # Alternative to local SDXL

# DIRECT INTEGRATION: No manual downloads needed!
def get_trending_topics_direct():
    """Get real trending topics directly"""
    
    print("🔍 Getting trending topics directly...")
    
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
    
    # Fallback trends
    return [
        "Birthday party planning stress",
        "Winter depression but aesthetic", 
        "New year gym membership regret",
        "Late night food delivery confessions",
        "Seasonal comfort food therapy"
    ]

def convert_to_zomato_direct(topic):
    """Convert trending topic to Zomato content directly"""
    
    templates = [
        f"POV: {topic} but you're ordering food delivery",
        f"{topic} energy but make it late night snacks",
        f"Explaining {topic} to your Zomato delivery driver",
        f"Current mood: {topic} and ordering biryani",
        f"{topic} plot twist: it's actually about food delivery"
    ]
    
    return random.choice(templates)

def generate_openai_prompt_direct(zomato_topic):
    """Generate SDXL prompt using OpenAI directly"""
    
    print(f"🤖 OpenAI generating prompt for: {zomato_topic[:50]}...")
    
    if OPENAI_API_KEY == "YOUR_OPENAI_KEY_HERE":
        print("⚠️ No OpenAI key, using fallback")
        return f"Professional Zomato social media post about '{zomato_topic}', modern design, red branding, Instagram format, high quality"
    
    try:
        import openai
        openai.api_key = OPENAI_API_KEY
        
        system_prompt = """You are an expert at creating Stable Diffusion XL prompts for Zomato social media posts.

        Create a detailed SDXL prompt for a professional Zomato social media post.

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
        
        openai_prompt = response.choices[0].message.content.strip()
        print(f"✅ OpenAI generated prompt: {openai_prompt[:80]}...")
        
        return openai_prompt
        
    except Exception as e:
        print(f"❌ OpenAI failed: {e}")
        return f"Professional Zomato social media post about '{zomato_topic}', modern design, red branding, Instagram format, high quality"

def generate_image_direct(prompt, filename):
    """Generate image directly using available methods"""
    
    print(f"🎨 Generating image directly: {filename}")
    
    # Method 1: Try Replicate API (cloud SDXL)
    if REPLICATE_API_KEY != "YOUR_REPLICATE_KEY_HERE":
        try:
            print("🚀 Using Replicate SDXL...")
            
            import replicate
            
            output = replicate.run(
                "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
                input={
                    "prompt": prompt,
                    "negative_prompt": "blurry, lowres, amateur, poor quality, watermark",
                    "width": 1024,
                    "height": 1024,
                    "num_inference_steps": 50,
                    "guidance_scale": 8.5
                }
            )
            
            # Download image
            image_response = requests.get(output[0])
            if image_response.status_code == 200:
                with open(f"static/images/{filename}", 'wb') as f:
                    f.write(image_response.content)
                print(f"✅ Replicate image saved: {filename}")
                return True
                
        except Exception as e:
            print(f"⚠️ Replicate failed: {e}")
    
    # Method 2: Try Hugging Face Inference API (free)
    try:
        print("🚀 Using Hugging Face Inference...")
        
        hf_url = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"
        hf_headers = {"Authorization": "Bearer YOUR_HF_TOKEN_HERE"}  # Add your HF token
        hf_payload = {"inputs": prompt}
        
        response = requests.post(hf_url, headers=hf_headers, json=hf_payload, timeout=30)
        
        if response.status_code == 200:
            with open(f"static/images/{filename}", 'wb') as f:
                f.write(response.content)
            print(f"✅ HuggingFace image saved: {filename}")
            return True
            
    except Exception as e:
        print(f"⚠️ HuggingFace failed: {e}")
    
    # Method 3: Fallback to enhanced programmatic generation
    print("🔄 Using enhanced fallback generation...")
    return create_enhanced_fallback(prompt, filename)

def create_enhanced_fallback(prompt, filename):
    """Create enhanced fallback image"""
    
    try:
        # Create a professional-looking image
        img = Image.new('RGB', (1024, 1024), color='white')
        draw = ImageDraw.Draw(img)
        
        # Add gradient background
        for y in range(1024):
            color_value = int(255 - (y / 1024) * 50)  # Subtle gradient
            draw.line([(0, y), (1024, y)], fill=(color_value, color_value, 255))
        
        # Add Zomato branding
        draw.rectangle([50, 50, 974, 150], fill=(220, 53, 69))  # Zomato red header
        
        try:
            # Try to use a better font
            font_large = ImageFont.truetype("arial.ttf", 48)
            font_medium = ImageFont.truetype("arial.ttf", 32)
            font_small = ImageFont.truetype("arial.ttf", 24)
        except:
            font_large = ImageFont.load_default()
            font_medium = ImageFont.load_default()
            font_small = ImageFont.load_default()
        
        # Add "ZOMATO" text
        draw.text((512, 100), "ZOMATO", font=font_large, fill='white', anchor='mm')
        
        # Add main content (extract key words from prompt)
        main_text = prompt.split(',')[0][:50]  # First part of prompt
        draw.text((512, 400), main_text, font=font_medium, fill='black', anchor='mm')
        
        # Add trending indicator
        draw.text((512, 500), "🔥 TRENDING NOW", font=font_medium, fill=(220, 53, 69), anchor='mm')
        
        # Add food emojis
        draw.text((512, 600), "🍕 🍔 🍜 🥘", font=font_large, fill='black', anchor='mm')
        
        # Save image
        img.save(f"static/images/{filename}")
        print(f"✅ Enhanced fallback image created: {filename}")
        return True
        
    except Exception as e:
        print(f"❌ Fallback generation failed: {e}")
        return False

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate-content')
def generate_content_direct():
    """DIRECT INTEGRATION: Generate everything in real-time"""
    
    try:
        print("🚀 DIRECT GENERATION STARTED...")
        
        # Step 1: Get trending topics directly
        trending_topics = get_trending_topics_direct()
        top_trend = trending_topics[0] if trending_topics else "Food delivery trends"
        
        # Step 2: Convert to Zomato content directly
        zomato_topic = convert_to_zomato_direct(top_trend)
        
        # Step 3: Generate OpenAI prompt directly
        openai_prompt = generate_openai_prompt_direct(zomato_topic)
        
        # Step 4: Generate image directly
        filename = f"direct_{int(time.time())}.png"
        image_generated = generate_image_direct(openai_prompt, filename)
        
        # Step 5: Create response
        if image_generated:
            image_url = f"/static/images/{filename}"
        else:
            image_url = "/static/images/placeholder.png"  # Fallback
        
        # Create content
        content_result = {
            "post_options": [
                {
                    "platform": "Instagram",
                    "caption_text": f"Current vibe: {zomato_topic} ✨ But honestly, we're just here living our best life with good food! What's your current mood meal? Drop it below! 👇",
                    "image_prompt": openai_prompt,
                    "image_url": image_url,
                    "hashtags": ["#ZomatoLife", "#FoodieVibes", "#TrendingNow", "#FoodFirst"],
                    "reasoning": "Direct integration: Real trends → OpenAI prompts → Generated images"
                }
            ]
        }
        
        response_data = {
            "trending_topic": top_trend,
            "zomato_topic": zomato_topic,
            "openai_prompt": openai_prompt,
            "image_generated": image_generated,
            "all_trends": trending_topics,
            "brand": "Zomato",
            **content_result
        }
        
        print("✅ DIRECT GENERATION COMPLETE!")
        return jsonify(response_data)
    
    except Exception as e:
        print(f"❌ Direct generation failed: {e}")
        return jsonify({
            "error": f"Direct generation failed: {str(e)}",
            "post_options": [],
            "image_generated": False
        }), 500

if __name__ == '__main__':
    print("🚀 Starting DIRECT INTEGRATION AI Social Media Agent...")
    print("🎯 No manual downloads needed!")
    print("✨ Click Generate → Real-time image generation!")
    print("🌐 Starting Flask server...")
    print("📍 Open http://localhost:5000 in your browser")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
