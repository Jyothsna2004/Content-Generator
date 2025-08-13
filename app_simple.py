from flask import Flask, render_template, jsonify
import random
import time
import os
import glob
import requests
from bs4 import BeautifulSoup
import json
import re
from PIL import Image, ImageDraw, ImageFont

# API Keys for automatic generation
OPENAI_API_KEY = "YOUR_OPENAI_KEY_HERE"  # Add your OpenAI key
REPLICATE_API_KEY = "YOUR_REPLICATE_KEY_HERE"  # Add your Replicate key

# Colab API URL (add your ngrok URL here)
COLAB_API_URL = "YOUR_COLAB_NGROK_URL_HERE"  # e.g., "https://abc123.ngrok.io"

app = Flask(__name__)

# Ensure static/images directory exists
os.makedirs('static/images', exist_ok=True)

def get_available_images():
    """Get all available Zomato images from static/images folder"""
    image_patterns = [
        'static/images/zomato_*.png',
        'static/images/zomato_*.jpg',
        'static/images/*.png',
        'static/images/*.jpg'
    ]
    
    available_images = []
    for pattern in image_patterns:
        available_images.extend(glob.glob(pattern))
    
    return available_images

def get_synced_trending_topics():
    """Get trending topics using SHARED logic for Colab sync"""

    print("� Getting synced trending topics (matches Colab)...")

    try:
        # Import shared configuration
        from shared_config import get_shared_trending_topics, convert_to_zomato_shared

        # Get same trending topics as Colab
        trending_topics = get_shared_trending_topics()

        # Convert using same logic as Colab
        zomato_trends = []
        for topic in trending_topics[:8]:
            zomato_topic = convert_to_zomato_shared(topic)
            zomato_trends.append(zomato_topic)

        print(f"✅ Synced {len(zomato_trends)} topics with Colab")
        return zomato_trends[:5]

    except Exception as e:
        print(f"⚠️ Sync failed: {e}")

    # Fallback to curated trends
    return get_fallback_trends_flask()

def make_zomato_relevant(trend):
    """Turn any trending topic into Zomato-relevant content"""

    zomato_templates = [
        f"POV: {trend} but you're ordering food",
        f"{trend} energy but make it food delivery",
        f"Explaining {trend} to your Zomato delivery driver",
        f"{trend} era activated through food delivery",
        f"Current mood: {trend} and ordering comfort food",
        f"{trend} plot twist: it's actually about food",
        f"That {trend} vibe but with late night snacks"
    ]

    return random.choice(zomato_templates)

def get_fallback_trends_flask():
    """Fallback trends if PyTrends fails"""

    fallback_trends = [
        "New Year New Me but make it realistic food choices",
        "Winter arc activated through comfort food delivery",
        "POV: Your food delivery driver knows your order better than you",
        "Seasonal depression but make it aesthetic with food",
        "Main character energy activated through late night snacks"
    ]

    return fallback_trends

def generate_openai_prompt_auto(zomato_topic):
    """Generate SDXL prompt using OpenAI automatically"""

    print(f"🤖 Auto-generating OpenAI prompt for: {zomato_topic[:50]}...")

    if OPENAI_API_KEY == "YOUR_OPENAI_KEY_HERE":
        print("⚠️ No OpenAI key, using smart fallback")
        return f"Professional Zomato social media post about '{zomato_topic}', modern design, red branding, Instagram format, high quality"

    try:
        import openai
        openai.api_key = OPENAI_API_KEY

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

        openai_prompt = response.choices[0].message.content.strip()
        print(f"✅ OpenAI generated: {openai_prompt[:80]}...")
        return openai_prompt

    except Exception as e:
        print(f"❌ OpenAI failed: {e}")
        return f"Professional Zomato social media post about '{zomato_topic}', modern design, red branding, Instagram format, high quality"

def call_colab_api_automatically(trending_topic):
    """Call Colab API for professional SDXL generation - NO MANUAL WORK!"""

    print(f"🚀 Calling Colab API for: {trending_topic}")

    if COLAB_API_URL == "YOUR_COLAB_NGROK_URL_HERE":
        print("⚠️ No Colab API URL configured, using fallback")
        return None

    try:
        # Call Colab API
        api_url = f"{COLAB_API_URL}/api/generate-complete"

        response = requests.post(
            api_url,
            json={"trending_topic": trending_topic},
            timeout=60  # SDXL takes time
        )

        if response.status_code == 200:
            data = response.json()

            if data.get("success"):
                # Save image from base64
                import base64
                image_data = base64.b64decode(data["image_base64"])

                filename = f"colab_{int(time.time())}.png"
                filepath = f"static/images/{filename}"

                with open(filepath, 'wb') as f:
                    f.write(image_data)

                print(f"✅ Professional SDXL image from Colab saved!")

                return {
                    "image_url": f"/static/images/{filename}",
                    "zomato_topic": data["zomato_topic"],
                    "openai_prompt": data["openai_prompt"],
                    "all_trends": data["all_trends"]
                }

        print(f"⚠️ Colab API failed: {response.status_code}")
        return None

    except Exception as e:
        print(f"⚠️ Colab API call failed: {e}")
        return None

def generate_image_automatically(prompt, zomato_topic):
    """Generate image automatically - tries Colab first, then fallbacks"""

    filename = f"auto_{int(time.time())}.png"
    filepath = f"static/images/{filename}"

    print(f"🎨 Auto-generating image: {filename}")

    # Method 1: Try Replicate API (good quality)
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
                    "num_inference_steps": 50
                }
            )

            # Download and save
            image_response = requests.get(output[0])
            if image_response.status_code == 200:
                with open(filepath, 'wb') as f:
                    f.write(image_response.content)
                print(f"✅ Replicate image saved automatically!")
                return f"/static/images/{filename}"

        except Exception as e:
            print(f"⚠️ Replicate failed: {e}")

    # Method 2: Enhanced automatic fallback (always works)
    print("🔄 Using enhanced automatic generation...")
    try:
        # Create professional image automatically
        img = Image.new('RGB', (1024, 1024), color='white')
        draw = ImageDraw.Draw(img)

        # Gradient background
        for y in range(1024):
            color_value = int(255 - (y / 1024) * 50)
            draw.line([(0, y), (1024, y)], fill=(color_value, color_value, 255))

        # Zomato header
        draw.rectangle([50, 50, 974, 150], fill=(220, 53, 69))

        try:
            font_large = ImageFont.truetype("arial.ttf", 48)
            font_medium = ImageFont.truetype("arial.ttf", 32)
        except:
            font_large = ImageFont.load_default()
            font_medium = ImageFont.load_default()

        # Add text
        draw.text((512, 100), "ZOMATO", font=font_large, fill='white', anchor='mm')

        # Main content
        main_text = zomato_topic[:50]
        draw.text((512, 400), main_text, font=font_medium, fill='black', anchor='mm')

        # Trending indicator
        draw.text((512, 500), "🔥 TRENDING NOW", font=font_medium, fill=(220, 53, 69), anchor='mm')

        # Food emojis
        draw.text((512, 600), "🍕 🍔 🍜 🥘", font=font_large, fill='black', anchor='mm')

        # Save automatically
        img.save(filepath)
        print(f"✅ Enhanced image generated automatically!")
        return f"/static/images/{filename}"

    except Exception as e:
        print(f"❌ Auto generation failed: {e}")
        return None

def get_real_trends():
    """Get REAL current trending topics synced with Colab"""
    return get_synced_trending_topics()

def get_trends():
    """Get viral trending topics with real current trends"""
    return get_real_trends()

def select_image_for_topic(topic):
    """Select image using SHARED logic to match Colab-generated images"""
    available_images = get_available_images()

    if not available_images:
        print("⚠️ No images found in static/images folder")
        return None

    try:
        # Import shared logic
        from shared_config import convert_to_zomato_shared, categorize_shared, create_shared_filename

        # Convert topic using same logic as Colab
        zomato_topic = convert_to_zomato_shared(topic) if not topic.startswith(('POV:', 'Current mood:', 'That ')) else topic

        # Get expected style and filename
        expected_style = categorize_shared(zomato_topic)
        expected_filename = create_shared_filename(zomato_topic, expected_style)

        print(f"🔄 Looking for synced image: {expected_filename}")

        # Look for exact match first
        for image_path in available_images:
            image_name = os.path.basename(image_path).lower()
            if expected_filename.lower() in image_name:
                web_path = image_path.replace('static/', '/static/').replace('\\', '/')
                print(f"✅ Found SYNCED image: {web_path}")
                return web_path

        # Look for style-based match
        for image_path in available_images:
            image_name = os.path.basename(image_path).lower()
            if f"shared_{expected_style}_" in image_name or f"{expected_style}_" in image_name:
                web_path = image_path.replace('static/', '/static/').replace('\\', '/')
                print(f"🎯 Found style match: {web_path}")
                return web_path

        # Fallback to any good quality image
        priority_prefixes = ['shared_', 'improved_', 'instagram_', 'zomato_template_', 'pipeline_']
        for image_path in available_images:
            image_name = os.path.basename(image_path).lower()
            if any(prefix in image_name for prefix in priority_prefixes):
                web_path = image_path.replace('static/', '/static/').replace('\\', '/')
                print(f"🔄 Using fallback image: {web_path}")
                return web_path

        # Final fallback
        best_match = random.choice(available_images)
        web_path = best_match.replace('static/', '/static/').replace('\\', '/')
        print(f"⚠️ Using random image: {web_path}")
        return web_path

    except Exception as e:
        print(f"❌ Sync matching failed: {e}")

        # Simple fallback matching
        best_match = random.choice(available_images)
        web_path = best_match.replace('static/', '/static/').replace('\\', '/')
        print(f"🔄 Using simple fallback: {web_path}")
        return web_path

def generate_content(trending_topic, brand_profile):
    """Generate social media content with pre-generated images"""
    
    print(f"🚀 AUTOMATIC GENERATION: {trending_topic}")

    # Step 1: Try Colab API first (BEST QUALITY - Professional SDXL)
    colab_result = call_colab_api_automatically(trending_topic)

    if colab_result:
        print("✅ Using professional Colab SDXL image!")
        auto_image_url = colab_result["image_url"]
        zomato_topic = colab_result["zomato_topic"]
        openai_prompt = colab_result["openai_prompt"]

    else:
        print("🔄 Colab failed, using local generation...")

        # Step 2: Convert to Zomato content locally
        try:
            from shared_config import convert_to_zomato_shared
            zomato_topic = convert_to_zomato_shared(trending_topic)
        except:
            zomato_topic = f"POV: {trending_topic} but you're ordering food delivery"

        print(f"🎯 Zomato topic: {zomato_topic}")

        # Step 3: Generate OpenAI prompt locally
        openai_prompt = generate_openai_prompt_auto(zomato_topic)

        # Step 4: Generate image locally
        auto_image_url = generate_image_automatically(openai_prompt, zomato_topic)

        # Step 5: Fallback to existing images if all fails
        if not auto_image_url:
            print("🔄 All generation failed, using existing images")
            auto_image_url = select_image_for_topic(trending_topic)

        if not auto_image_url:
            auto_image_url = "/static/images/placeholder.png"  # Final fallback

    print(f"✅ AUTOMATIC GENERATION COMPLETE!")
    
    # Create content
    content_variations = [
        {
            "post_options": [
                {
                    "platform": "X",
                    "caption_text": f"{trending_topic} 💫 But honestly, we're just here for the vibes and good food! What's your current mood meal? #ZomatoVibes #FoodMood",
                    "image_prompt": f"Zomato-style template about {trending_topic}, professional design, food-focused branding",
                    "image_url": auto_image_url,
                    "hashtags": ["#FoodFirst", "#Zomato", "#ComfortFood", "#Trending"],
                    "reasoning": "Connects the trend to food in a relatable way, encouraging user engagement through questions"
                },
                {
                    "platform": "Instagram",
                    "caption_text": f"Current vibe: {trending_topic} ✨ But honestly, we're just here living our best life with good food and aesthetic moments 📸 What's your current mood meal? Drop it below! 👇",
                    "image_prompt": f"Zomato-style Instagram template, {trending_topic} vibes, professional branding, engaging design",
                    "image_url": auto_image_url,
                    "hashtags": ["#ZomatoLife", "#FoodieVibes", "#TrendingNow", "#FoodFirst"],
                    "reasoning": "Visual-first approach perfect for Instagram, includes call-to-action for tagging and engagement"
                }
            ]
        }
    ]

    return content_variations[0]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate-content')
def generate_content_api():
    """Main endpoint for generating content with pre-generated images"""
    try:
        # Check available images
        available_images = get_available_images()
        print(f"📁 Found {len(available_images)} images in static/images folder")
        
        # Get trending topics
        trends = get_trends()
        
        # Select top trend
        top_trend = trends[0] if trends else "Food delivery trends"
        
        # Brand profile
        brand_profile = {
            "name": "Zomato",
            "persona": "Witty, fun, and obsessed with food."
        }
        
        # Generate content
        content_result = generate_content(top_trend, brand_profile)
        
        # Response
        response_data = {
            "trending_topic": top_trend,
            "all_trends": trends,
            "brand": brand_profile["name"],
            "available_images": len(available_images),
            **content_result
        }
        
        return jsonify(response_data)
    
    except Exception as e:
        return jsonify({
            "error": f"Failed to generate content: {str(e)}",
            "post_options": [],
            "available_images": 0
        }), 500

@app.route('/api/images')
def list_images():
    """List all available images"""
    available_images = get_available_images()
    web_paths = [img.replace('static/', '/static/') for img in available_images]
    
    return jsonify({
        "total_images": len(available_images),
        "images": web_paths
    })

if __name__ == '__main__':
    print("🚀 Starting AI Social Media Agent (Simple Version)...")
    print("🎨 Using pre-generated Zomato-style images...")
    
    # Check for images
    available_images = get_available_images()
    if available_images:
        print(f"✅ Found {len(available_images)} images in static/images folder")
    else:
        print("⚠️ No images found in static/images folder")
        print("📝 Generate images using the Colab script first!")
    
    print("🌐 Starting Flask server...")
    print("📍 Open http://localhost:5000 in your browser")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
