from flask import Flask, render_template, jsonify
import requests
from bs4 import BeautifulSoup
import json
import random
import base64
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
import os
import threading
import time
import datetime

app = Flask(__name__)

# Create static/images directory if it doesn't exist
os.makedirs('static/images', exist_ok=True)

# Configuration - No Colab, no torch, just placeholder images (like yesterday)
COLAB_URL = ""
USE_LOCAL_MODEL = False
STABLE_DIFFUSION_AVAILABLE = False

# Global variables
sd_pipeline = None
pipeline_loading = False

def create_placeholder_image(text, filename):
    """
    Creates beautiful placeholder images (like yesterday)
    """
    try:
        # Create image dimensions (Instagram square format)
        width, height = 1080, 1080

        # Create beautiful gradient effect
        gradient_styles = [
            [(255, 94, 77), (255, 154, 0)],    # Sunset
            [(64, 224, 208), (70, 130, 180)],  # Ocean
            [(102, 126, 234), (118, 75, 162)], # Purple
            [(255, 105, 180), (255, 20, 147)], # Pink
            [(34, 193, 195), (253, 187, 45)]   # Green
        ]

        # Select random gradient
        start_color, end_color = random.choice(gradient_styles)
        
        # Create image with gradient
        img = Image.new('RGB', (width, height), color=start_color)
        draw = ImageDraw.Draw(img)
        
        for i in range(height):
            r = int(start_color[0] + (end_color[0] - start_color[0]) * i / height)
            g = int(start_color[1] + (end_color[1] - start_color[1]) * i / height)
            b = int(start_color[2] + (end_color[2] - start_color[2]) * i / height)
            draw.line([(0, i), (width, i)], fill=(r, g, b))

        # Add fonts
        try:
            title_font = ImageFont.truetype("arial.ttf", 80)
            text_font = ImageFont.truetype("arial.ttf", 50)
            small_font = ImageFont.truetype("arial.ttf", 35)
        except:
            title_font = ImageFont.load_default()
            text_font = ImageFont.load_default()
            small_font = ImageFont.load_default()

        # Add Zomato branding
        brand_colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
        brand_color = random.choice(brand_colors)
        
        # Shadow
        draw.text((52, 52), "Zomato", font=title_font, fill=(0, 0, 0, 120))
        # Main text
        draw.text((50, 50), "Zomato", font=title_font, fill=brand_color)

        # Add main text
        words = text.split()
        lines = []
        current_line = []

        for word in words:
            current_line.append(word)
            line_text = ' '.join(current_line)
            bbox = draw.textbbox((0, 0), line_text, font=text_font)
            if bbox[2] > width - 120:
                if len(current_line) > 1:
                    current_line.pop()
                    lines.append(' '.join(current_line))
                    current_line = [word]
                else:
                    lines.append(word)
                    current_line = []

        if current_line:
            lines.append(' '.join(current_line))

        # Draw text
        y_start = height // 2 - (len(lines) * 30) // 2
        for line in lines[:4]:
            bbox = draw.textbbox((0, 0), line, font=text_font)
            x = (width - bbox[2]) // 2
            # Shadow
            draw.text((x+1, y_start+1), line, font=text_font, fill=(0, 0, 0, 100))
            # Main text
            draw.text((x, y_start), line, font=text_font, fill='white')
            y_start += 60

        # Add decorative circles
        circle_colors = [(255, 255, 255, 50), (255, 255, 255, 30), (255, 255, 255, 70)]
        for i in range(3):
            x_circle = random.randint(50, width - 100)
            y_circle = random.randint(50, height - 150)
            radius = random.randint(20, 50)
            color = random.choice(circle_colors)
            draw.ellipse([x_circle-radius, y_circle-radius, x_circle+radius, y_circle+radius], fill=color)

        # Add footer
        footer_text = "AI Generated Content"
        bbox = draw.textbbox((0, 0), footer_text, font=small_font)
        x = (width - bbox[2]) // 2
        draw.text((x, height - 100), footer_text, font=small_font, fill=(255, 255, 255, 200))

        # Save image
        image_path = f'static/images/{filename}'
        img.save(image_path, 'PNG', quality=95)

        print(f"✅ Beautiful placeholder image created: {filename}")
        return f'/static/images/{filename}'

    except Exception as e:
        print(f"Error creating placeholder image: {e}")
        return None

def generate_image_with_stable_diffusion(prompt, filename):
    """
    Always use placeholder images (like yesterday)
    """
    print("Using beautiful placeholder images")
    return create_placeholder_image(prompt, filename)

def get_trends():
    """
    Get viral trending topics
    """
    trends = []
    
    print("🔥 Fetching viral entertainment trends...")
    
    # Current viral social media trends
    current_viral_trends = [
        "Main character energy activated",
        "Soft life era in progress", 
        "Plot twist: it's actually good",
        "POV: You're living your best life",
        "That girl aesthetic unlocked",
        "Comfort zone but make it trendy",
        "Weekend energy vs Monday reality",
        "Aesthetic moments that hit different",
        "Current mood: unbothered",
        "Living rent-free in my head",
        "Healing era activated",
        "Manifestation actually working",
        "Boundaries set successfully",
        "Self care Sunday everyday",
        "Toxic positivity not allowed"
    ]
    
    # Add 3-4 random viral trends
    selected_viral = random.sample(current_viral_trends, 4)
    trends.extend(selected_viral)
    
    # Add some food-related viral trends
    food_viral_trends = [
        "Food adventures with friends",
        "Midnight snack runs be like",
        "Food delivery plot twists",
        "That biryani era was unmatched",
        "When late night snacks becomes your personality",
        "Food that hits different at 3am",
        "Comfort food therapy sessions",
        "Weekend vs weekday food energy"
    ]
    
    selected_food = random.sample(food_viral_trends, 3)
    trends.extend(selected_food)
    
    print(f"🔥 Viral entertainment trends: {trends}")
    return trends[:5]

def generate_content(trending_topic, brand_profile):
    """
    Generate social media content with images
    """
    # Generate unique filenames for images
    timestamp = str(int(time.time()))

    # Generate images
    print("Generating images for social media posts...")
    x_image_url = generate_image_with_stable_diffusion(trending_topic, f"x_post_{timestamp}.png")
    instagram_image_url = generate_image_with_stable_diffusion(trending_topic, f"instagram_post_{timestamp}.png")

    # Create content
    content_variations = [
        {
            "post_options": [
                {
                    "platform": "X",
                    "caption_text": f"{trending_topic} 💫 But honestly, we're just here for the vibes and good food! What's your current mood meal? #ZomatoVibes #FoodMood",
                    "image_prompt": f"Aesthetic lifestyle scene about {trending_topic}, cozy vibes, soft lighting, Instagram-worthy composition",
                    "image_url": x_image_url,
                    "hashtags": ["#FoodFirst", "#Zomato", "#ComfortFood", "#Trending"],
                    "reasoning": "Connects the trend to food in a relatable way, encouraging user engagement through questions"
                },
                {
                    "platform": "Instagram",
                    "caption_text": f"Current vibe: {trending_topic} ✨ But honestly, we're just here living our best life with good food and aesthetic moments 📸 What's your current mood meal? Drop it below! 👇",
                    "image_prompt": f"Aesthetic lifestyle flat lay, {trending_topic} vibes, soft pastel colors, cozy elements, Instagram-worthy styling, natural lighting",
                    "image_url": instagram_image_url,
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
    """
    Main endpoint for generating content
    """
    try:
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
            **content_result
        }
        
        return jsonify(response_data)
    
    except Exception as e:
        return jsonify({
            "error": f"Failed to generate content: {str(e)}",
            "post_options": []
        }), 500

if __name__ == '__main__':
    print("🚀 Starting AI Social Media Agent (Clean Version)...")
    print("📱 Using beautiful placeholder images only...")
    print("🌐 Starting Flask server...")
    print("📍 Open http://localhost:5000 in your browser")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
