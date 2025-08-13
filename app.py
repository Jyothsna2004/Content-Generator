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
    Creates Zomato-style social media templates based on the examples provided
    """
    try:
        # Create image dimensions (Instagram square format)
        width, height = 1080, 1080

        # Analyze the trending topic to choose template style
        topic_lower = text.lower()

        # Choose template style based on content
        if any(word in topic_lower for word in ['food', 'fries', 'pizza', 'biryani', 'order', 'delivery']):
            template_style = 'food_comparison'
        elif any(word in topic_lower for word in ['crush', 'love', 'mom', 'message', 'text', 'notification']):
            template_style = 'chat_messages'
        elif any(word in topic_lower for word in ['pov', 'plot twist', 'main character', 'aesthetic']):
            template_style = 'trendy_meme'
        else:
            template_style = 'clean_minimal'

        # Create image based on template style
        if template_style == 'food_comparison':
            img = create_food_comparison_template(text, width, height)
        elif template_style == 'chat_messages':
            img = create_chat_messages_template(text, width, height)
        elif template_style == 'trendy_meme':
            img = create_trendy_meme_template(text, width, height)
        else:
            img = create_clean_minimal_template(text, width, height)

        # Save the image
        full_path = f"static/images/{filename}"
        img.save(full_path, 'PNG', quality=95)
        print(f"✅ Beautiful Zomato-style image created: {filename}")
        return True

    except Exception as e:
        print(f"❌ Error creating image: {e}")
        return False


def create_food_comparison_template(text, width, height):
    """Template 1: Clean white background with food comparison like Zomato french fries ad"""
    # Clean white background
    img = Image.new('RGB', (width, height), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)

    # Draw food item (simplified french fries container)
    container_x, container_y = width//2 - 100, height//2 - 200
    container_width, container_height = 200, 150

    # Red container (like McDonald's fries box)
    draw.rectangle([container_x, container_y, container_x + container_width, container_y + container_height],
                  fill=(220, 50, 50))

    # Add fries sticking out (yellow rectangles)
    fry_colors = [(255, 215, 0), (255, 200, 0), (255, 185, 0)]
    for i in range(15):
        fry_x = container_x + 20 + (i * 10)
        fry_height = 80 + (i % 3) * 20
        if fry_x < container_x + container_width - 20:
            draw.rectangle([fry_x, container_y - fry_height, fry_x + 8, container_y],
                          fill=fry_colors[i % 3])

    # Add a few scattered fries
    scattered_fries = [(container_x + 250, container_y + 50), (container_x + 280, container_y + 80)]
    for fry_pos in scattered_fries:
        draw.rectangle([fry_pos[0], fry_pos[1], fry_pos[0] + 30, fry_pos[1] + 8],
                      fill=(255, 200, 0))

    # Add comparison text
    try:
        title_font = ImageFont.truetype("arial.ttf", 60)
        brand_font = ImageFont.truetype("arial.ttf", 80)
    except:
        title_font = ImageFont.load_default()
        brand_font = ImageFont.load_default()

    # Split text for comparison format
    words = text.split()
    if len(words) >= 4:
        left_text = " ".join(words[:len(words)//2])
        right_text = " ".join(words[len(words)//2:])
    else:
        left_text = "fries you order"
        right_text = "fries your friends leave for you"

    # Draw comparison text
    left_x = width//2 - 200
    right_x = width//2 + 50
    text_y = height//2 + 100

    draw.text((left_x, text_y), left_text, fill=(0, 0, 0), font=title_font, anchor="mm")
    draw.text((right_x, text_y), right_text, fill=(0, 0, 0), font=title_font, anchor="mm")

    # Add Zomato branding
    draw.text((width//2, height - 150), "zomato", fill=(0, 0, 0), font=brand_font, anchor="mm")

    return img


def create_chat_messages_template(text, width, height):
    """Template 2: Bright gradient background with chat bubbles like Zomato notification ad"""
    img = Image.new('RGB', (width, height))
    draw = ImageDraw.Draw(img)

    # Create pink/red gradient background
    for y in range(height):
        r = int(255 - (y / height) * 50)   # 255 to 205
        g = int(100 + (y / height) * 80)   # 100 to 180
        b = int(150 + (y / height) * 50)   # 150 to 200
        color = (r, g, b)
        draw.line([(0, y), (width, y)], fill=color)

    # Add sparkle decorations
    sparkle_positions = [(150, 200), (900, 300), (200, 800), (850, 150), (100, 600)]
    for pos in sparkle_positions:
        # Draw plus sign sparkle
        sparkle_size = 20
        draw.line([pos[0] - sparkle_size, pos[1], pos[0] + sparkle_size, pos[1]],
                 fill=(255, 255, 255), width=4)
        draw.line([pos[0], pos[1] - sparkle_size, pos[0], pos[1] + sparkle_size],
                 fill=(255, 255, 255), width=4)

    # Fonts
    try:
        label_font = ImageFont.truetype("arial.ttf", 40)
        message_font = ImageFont.truetype("arial.ttf", 35)
        brand_font = ImageFont.truetype("arial.ttf", 80)
    except:
        label_font = ImageFont.load_default()
        message_font = ImageFont.load_default()
        brand_font = ImageFont.load_default()

    # Draw chat bubbles
    bubble_y_positions = [250, 450, 650]
    bubble_labels = ["Attraction", "Love", "Gold digger"]

    for i, (y_pos, label) in enumerate(zip(bubble_y_positions, bubble_labels)):
        # Label bubble (rounded rectangle)
        label_x, label_y = width//2 - 80, y_pos - 50
        draw.rounded_rectangle([label_x, label_y, label_x + 160, label_y + 40],
                             radius=20, fill=(255, 255, 255, 200))
        draw.text((width//2, y_pos - 30), label, fill=(0, 0, 0), font=label_font, anchor="mm")

        # Message bubble
        bubble_x, bubble_y = width//2 - 200, y_pos
        bubble_width, bubble_height = 400, 80
        draw.rounded_rectangle([bubble_x, bubble_y, bubble_x + bubble_width, bubble_y + bubble_height],
                             radius=25, fill=(240, 240, 240))

        # Message text
        if i == 0:
            sender = "Crush"
        elif i == 1:
            sender = "Mom"
        else:
            sender = "Zomato"

        draw.text((bubble_x + 20, bubble_y + 15), sender, fill=(0, 0, 0), font=message_font)
        draw.text((bubble_x + 20, bubble_y + 45), "hey, did you eat?", fill=(100, 100, 100), font=message_font)

    # Add Zomato branding
    draw.text((width//2, height - 100), "zomato", fill=(255, 255, 255), font=brand_font, anchor="mm")

    return img


def create_trendy_meme_template(text, width, height):
    """Template 3: Dark theme with modern layout like Zomato AI delivery partner ad"""
    # Dark background
    img = Image.new('RGB', (width, height), color=(40, 40, 40))
    draw = ImageDraw.Draw(img)

    # Add subtle gradient overlay
    for y in range(height):
        alpha = int(50 - (y / height) * 30)  # Subtle gradient
        overlay_color = (60, 60, 60)
        draw.line([(0, y), (width, y)], fill=overlay_color)

    # Create grid layout for "photos" (placeholder rectangles)
    grid_size = 200
    grid_spacing = 220
    start_x = (width - (2 * grid_size + grid_spacing)) // 2
    start_y = height // 2 - 150

    photo_colors = [(100, 150, 200), (150, 100, 200), (200, 150, 100), (150, 200, 100)]

    for i in range(4):
        row = i // 2
        col = i % 2
        x = start_x + col * grid_spacing
        y = start_y + row * grid_spacing

        # Draw photo placeholder
        draw.rounded_rectangle([x, y, x + grid_size, y + grid_size],
                             radius=15, fill=photo_colors[i])

        # Add person silhouette (simple oval)
        person_x = x + grid_size // 2
        person_y = y + grid_size // 2
        draw.ellipse([person_x - 30, person_y - 40, person_x + 30, person_y + 40],
                   fill=(80, 80, 80))

    # Add fonts
    try:
        main_font = ImageFont.truetype("arial.ttf", 45)
        brand_font = ImageFont.truetype("arial.ttf", 80)
    except:
        main_font = ImageFont.load_default()
        brand_font = ImageFont.load_default()

    # Add meme text
    meme_lines = [
        "this machine still needs some learning...",
        "thousands of female delivery partners agree"
    ]

    text_y = height - 250
    for line in meme_lines:
        draw.text((width//2, text_y), line, fill=(255, 255, 255), font=main_font, anchor="mm")
        text_y += 60

    # Add Zomato branding
    draw.text((width//2, height - 100), "zomato", fill=(255, 255, 255), font=brand_font, anchor="mm")

    return img


def create_clean_minimal_template(text, width, height):
    """Template 4: Clean minimal design for general content"""
    # Clean light background
    img = Image.new('RGB', (width, height), color=(250, 250, 250))
    draw = ImageDraw.Draw(img)

    # Add subtle geometric elements
    center_x, center_y = width // 2, height // 2 - 100

    # Draw subtle circles
    draw.ellipse([center_x - 150, center_y - 150, center_x + 150, center_y + 150],
                outline=(200, 200, 200), width=3)
    draw.ellipse([center_x - 100, center_y - 100, center_x + 100, center_y + 100],
                outline=(180, 180, 180), width=2)

    # Add fonts
    try:
        main_font = ImageFont.truetype("arial.ttf", 50)
        brand_font = ImageFont.truetype("arial.ttf", 80)
    except:
        main_font = ImageFont.load_default()
        brand_font = ImageFont.load_default()

    # Add main text
    # Wrap text to multiple lines if needed
    words = text.split()
    lines = []
    current_line = []

    for word in words:
        current_line.append(word)
        if len(" ".join(current_line)) > 30:  # Approximate character limit per line
            if len(current_line) > 1:
                current_line.pop()
                lines.append(" ".join(current_line))
                current_line = [word]
            else:
                lines.append(" ".join(current_line))
                current_line = []

    if current_line:
        lines.append(" ".join(current_line))

    # Draw text lines
    text_y = center_y + 200
    for line in lines:
        draw.text((width//2, text_y), line, fill=(50, 50, 50), font=main_font, anchor="mm")
        text_y += 60

    # Add Zomato branding
    draw.text((width//2, height - 100), "zomato", fill=(50, 50, 50), font=brand_font, anchor="mm")

    return img

        # Create themed backgrounds and visual elements
        if theme == 'food':
            # Food-themed visuals
            bg_colors = [
                [(255, 248, 220), (255, 228, 181)],  # Warm food colors
                [(255, 239, 213), (255, 218, 185)],  # Creamy tones
                [(255, 245, 238), (255, 228, 196)]   # Soft food palette
            ]
            accent_colors = ['#FF6B35', '#F7931E', '#FFD23F', '#06D6A0']
        elif theme == 'aesthetic':
            # Aesthetic girl vibes
            bg_colors = [
                [(255, 192, 203), (255, 182, 193)],  # Pink aesthetic
                [(230, 230, 250), (221, 160, 221)],  # Lavender vibes
                [(255, 228, 225), (255, 218, 185)]   # Soft peachy
            ]
            accent_colors = ['#FFB6C1', '#DDA0DD', '#F0E68C', '#98FB98']
        elif theme == 'lifestyle':
            # Lifestyle/mood themes
            bg_colors = [
                [(135, 206, 235), (176, 196, 222)],  # Sky blue vibes
                [(255, 218, 185), (255, 228, 196)],  # Warm lifestyle
                [(152, 251, 152), (144, 238, 144)]   # Fresh green
            ]
            accent_colors = ['#4169E1', '#32CD32', '#FF69B4', '#20B2AA']
        else:
            # Trendy/general themes
            bg_colors = [
                [(255, 94, 77), (255, 154, 0)],      # Trendy sunset
                [(102, 126, 234), (118, 75, 162)],   # Purple vibes
                [(34, 193, 195), (253, 187, 45)]     # Modern gradient
            ]
            accent_colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']

        # Select colors for this theme
        start_color, end_color = random.choice(bg_colors)
        accent_color = random.choice(accent_colors)

        # Create image with themed gradient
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

        # Add themed visual elements instead of just text
        if theme == 'food':
            # Create food-themed visual elements
            # Draw food-related shapes (plates, utensils, etc.)

            # Draw a plate-like circle
            plate_center_x, plate_center_y = width // 2, height // 2 + 100
            plate_radius = 200
            draw.ellipse([plate_center_x - plate_radius, plate_center_y - plate_radius,
                         plate_center_x + plate_radius, plate_center_y + plate_radius],
                        fill=(255, 255, 255, 180), outline=accent_color, width=8)

            # Add food elements (circles representing food items)
            for i in range(5):
                food_x = plate_center_x + random.randint(-120, 120)
                food_y = plate_center_y + random.randint(-120, 120)
                food_size = random.randint(20, 40)
                food_colors = [(255, 99, 71), (255, 165, 0), (50, 205, 50), (255, 215, 0)]
                food_color = random.choice(food_colors)
                draw.ellipse([food_x - food_size, food_y - food_size,
                             food_x + food_size, food_y + food_size], fill=food_color)

        elif theme == 'aesthetic':
            # Create aesthetic elements (hearts, stars, sparkles)

            # Draw aesthetic shapes
            for i in range(8):
                x = random.randint(100, width - 100)
                y = random.randint(100, height - 100)
                size = random.randint(15, 35)

                # Draw stars/sparkles
                star_color = (255, 255, 255, 150)
                # Simple star shape using lines
                draw.line([(x-size, y), (x+size, y)], fill=star_color, width=4)
                draw.line([(x, y-size), (x, y+size)], fill=star_color, width=4)
                draw.line([(x-size//2, y-size//2), (x+size//2, y+size//2)], fill=star_color, width=3)
                draw.line([(x-size//2, y+size//2), (x+size//2, y-size//2)], fill=star_color, width=3)

        elif theme == 'lifestyle':
            # Create lifestyle elements (coffee cups, plants, etc.)

            # Draw coffee cup shape
            cup_x, cup_y = width // 2 - 100, height // 2
            cup_width, cup_height = 80, 100
            draw.rectangle([cup_x, cup_y, cup_x + cup_width, cup_y + cup_height],
                          fill=(139, 69, 19), outline=accent_color, width=4)
            # Coffee surface
            draw.ellipse([cup_x + 5, cup_y + 5, cup_x + cup_width - 5, cup_y + 25],
                        fill=(101, 67, 33))

            # Draw plant elements
            plant_x, plant_y = width // 2 + 100, height // 2 + 50
            # Simple plant pot
            draw.rectangle([plant_x, plant_y, plant_x + 60, plant_y + 40],
                          fill=(160, 82, 45), outline=accent_color, width=3)
            # Plant leaves
            for i in range(3):
                leaf_x = plant_x + 30 + random.randint(-20, 20)
                leaf_y = plant_y - random.randint(10, 40)
                draw.ellipse([leaf_x - 15, leaf_y - 10, leaf_x + 15, leaf_y + 10],
                            fill=(34, 139, 34))

        else:
            # Trendy geometric elements
            for i in range(6):
                x = random.randint(100, width - 100)
                y = random.randint(100, height - 100)
                size = random.randint(30, 60)

                # Draw trendy geometric shapes
                if i % 3 == 0:
                    # Triangle
                    points = [(x, y - size), (x - size, y + size), (x + size, y + size)]
                    draw.polygon(points, fill=(255, 255, 255, 100), outline=accent_color, width=3)
                elif i % 3 == 1:
                    # Square
                    draw.rectangle([x - size//2, y - size//2, x + size//2, y + size//2],
                                  fill=(255, 255, 255, 80), outline=accent_color, width=3)
                else:
                    # Circle
                    draw.ellipse([x - size//2, y - size//2, x + size//2, y + size//2],
                                fill=(255, 255, 255, 120), outline=accent_color, width=3)

        # Add Zomato branding (smaller and positioned better)
        draw.text((50, 50), "Zomato", font=title_font, fill=accent_color)

        # Add key message text (extract the most important part)
        key_message = text

        # Extract key phrases for better visual impact
        if "POV:" in text:
            key_message = text.split("POV:")[1].strip() if "POV:" in text else text
        elif "Plot twist:" in text:
            key_message = text.split("Plot twist:")[1].strip() if "Plot twist:" in text else text
        elif "That girl" in text:
            key_message = "That Girl Aesthetic ✨"
        elif "Main character" in text:
            key_message = "Main Character Energy 💫"
        elif "Weekend energy" in text:
            key_message = "Weekend Vibes 🌟"
        elif "Current mood" in text:
            key_message = "Current Mood 💭"
        elif "biryani" in text.lower():
            key_message = "Biryani Era 🍛"
        elif "food" in text.lower():
            key_message = "Food Vibes 🍕"

        # Position text at the bottom for better composition
        text_y = height - 200

        # Create a semi-transparent background for text
        text_bg_height = 120
        draw.rectangle([0, text_y - 20, width, text_y + text_bg_height],
                      fill=(0, 0, 0, 120))

        # Draw the key message
        bbox = draw.textbbox((0, 0), key_message, font=text_font)
        text_x = (width - bbox[2]) // 2

        # Main text with better styling
        draw.text((text_x, text_y), key_message, font=text_font, fill='white')

        # Add a subtle tagline
        tagline = "Zomato Vibes"
        tagline_bbox = draw.textbbox((0, 0), tagline, font=small_font)
        tagline_x = (width - tagline_bbox[2]) // 2
        draw.text((tagline_x, text_y + 60), tagline, font=small_font, fill=(255, 255, 255, 200))

        # Add subtle branding footer
        footer_text = "✨ AI Generated"
        bbox = draw.textbbox((0, 0), footer_text, font=small_font)
        x = (width - bbox[2]) // 2
        draw.text((x, height - 40), footer_text, font=small_font, fill=(255, 255, 255, 150))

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
