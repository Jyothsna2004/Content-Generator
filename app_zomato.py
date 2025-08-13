from flask import Flask, render_template, jsonify
from PIL import Image, ImageDraw, ImageFont
import random
import time
import os
import math

app = Flask(__name__)

# Ensure static/images directory exists
os.makedirs('static/images', exist_ok=True)

# Local Stable Diffusion XL Configuration
HF_TOKEN = "YOUR_HF_ACCESS_TOKEN_HERE"  # Get from https://huggingface.co/settings/tokens
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# Global variables for SDXL models
base_model = None
refiner_model = None
SDXL_LOADED = False

def initialize_sdxl():
    """Initialize SDXL models locally"""
    global base_model, refiner_model, SDXL_LOADED

    try:
        if HF_TOKEN != "YOUR_HF_ACCESS_TOKEN_HERE":
            print("🔐 Logging into Hugging Face...")
            login(token=HF_TOKEN)

        print("🚀 Loading SDXL Base Model...")
        base_model = StableDiffusionXLPipeline.from_pretrained(
            "stabilityai/stable-diffusion-xl-base-1.0",
            torch_dtype=torch.float16 if DEVICE == "cuda" else torch.float32,
            variant="fp16" if DEVICE == "cuda" else None,
            use_safetensors=True
        ).to(DEVICE)

        print("🎨 Loading SDXL Refiner Model...")
        refiner_model = StableDiffusionXLPipeline.from_pretrained(
            "stabilityai/stable-diffusion-xl-refiner-1.0",
            torch_dtype=torch.float16 if DEVICE == "cuda" else torch.float32,
            variant="fp16" if DEVICE == "cuda" else None,
            use_safetensors=True
        ).to(DEVICE)

        SDXL_LOADED = True
        print("✅ SDXL Models loaded successfully!")
        print(f"🖥️  Using device: {DEVICE}")

    except Exception as e:
        print(f"❌ Failed to load SDXL models: {e}")
        print("🔄 Will use fallback image generation")
        SDXL_LOADED = False

# Try to initialize SDXL on startup
print("🎨 Initializing Local SDXL Image Generation...")
try:
    initialize_sdxl()
except Exception as e:
    print(f"⚠️  SDXL initialization failed: {e}")
    print("✅ Fallback generation available")

def generate_sdxl_image(text, filename):
    """
    Generate professional images using local SDXL models
    """
    global base_model, refiner_model, SDXL_LOADED

    if not SDXL_LOADED:
        print("🔄 SDXL not loaded, using fallback generation...")
        return create_fallback_image(text, filename)

    try:
        # Analyze the trending topic to choose the right prompt style
        topic_lower = text.lower()

        # Create professional prompts based on content type
        if any(word in topic_lower for word in ['food', 'fries', 'pizza', 'biryani', 'order', 'delivery']):
            prompt = f"Professional food delivery social media advertisement about {text}, clean white background, realistic food photography, modern typography, red Zomato branding, Instagram square format, commercial photography style, high quality, detailed"
            negative_prompt = "blurry, lowres, bad anatomy, poorly drawn, low quality, text overlay, watermark"

        elif any(word in topic_lower for word in ['crush', 'love', 'mom', 'message', 'text', 'notification']):
            prompt = f"Social media post showing smartphone with notifications about {text}, bright gradient background, realistic phone interface, modern UI design, Instagram square format, high quality, detailed"
            negative_prompt = "blurry, lowres, bad quality, distorted phone, unclear interface"

        elif any(word in topic_lower for word in ['pov', 'plot twist', 'main character', 'aesthetic']):
            prompt = f"Trendy aesthetic social media post about {text}, dark modern background, Gen-Z style design, Instagram square format, professional design, high quality, cinematic"
            negative_prompt = "blurry, lowres, bad quality, amateur, poorly designed"

        else:
            prompt = f"Clean minimal social media post about {text}, professional design, modern typography, red and white branding, Instagram square format, commercial quality, high detail"
            negative_prompt = "blurry, lowres, bad quality, cluttered, unprofessional"

        print(f"🎨 Generating SDXL image: {text}")
        print(f"📝 Prompt: {prompt[:100]}...")
        print(f"🖥️  Using device: {DEVICE}")

        # Generate with base model
        print("🚀 Running SDXL Base model...")
        image_base = base_model(
            prompt=prompt,
            negative_prompt=negative_prompt,
            num_inference_steps=40,
            guidance_scale=8.0,
            width=1024,
            height=1024,
            output_type="latent"
        ).images

        # Refine with refiner model
        print("✨ Running SDXL Refiner model...")
        image = refiner_model(
            prompt=prompt,
            negative_prompt=negative_prompt,
            num_inference_steps=20,
            guidance_scale=8.0,
            image=image_base[0]
        ).images[0]

        # Save the image
        full_path = f"static/images/{filename}"
        image.save(full_path, "PNG", quality=95)

        print(f"✅ Professional SDXL image created: {filename}")
        return True

    except Exception as e:
        print(f"❌ SDXL generation error: {e}")
        print("🔄 Falling back to enhanced programmatic generation...")
        return create_fallback_image(text, filename)


def create_fallback_image(text, filename):
    """
    Enhanced fallback image generation when DALL-E is not available
    """
    try:
        print(f"🎨 Creating enhanced fallback image for: {text}")

        # Create high-quality image
        width, height = 1080, 1080
        img = Image.new('RGB', (width, height), color=(255, 255, 255))
        draw = ImageDraw.Draw(img)

        # Analyze content for better visuals
        topic_lower = text.lower()

        if any(word in topic_lower for word in ['food', 'delivery', 'biryani', 'pizza']):
            # Food-themed design
            # Gradient background
            for y in range(height):
                r = int(255 - (y / height) * 30)
                g = int(248 - (y / height) * 20)
                b = int(240 - (y / height) * 10)
                draw.line([(0, y), (width, y)], fill=(r, g, b))

            # Food icon representation
            center_x, center_y = width//2, height//2 - 100

            # Plate
            draw.ellipse([center_x-150, center_y-150, center_x+150, center_y+150],
                        fill=(240, 240, 240), outline=(220, 50, 50), width=8)

            # Food items
            food_positions = [
                (center_x-60, center_y-60), (center_x+60, center_y-60),
                (center_x-60, center_y+60), (center_x+60, center_y+60),
                (center_x, center_y)
            ]
            colors = [(255, 100, 100), (255, 200, 0), (100, 200, 100), (255, 150, 50), (200, 100, 255)]

            for pos, color in zip(food_positions, colors):
                draw.ellipse([pos[0]-25, pos[1]-25, pos[0]+25, pos[1]+25], fill=color)

        elif any(word in topic_lower for word in ['message', 'notification', 'crush', 'mom']):
            # Chat/notification theme
            # Vibrant gradient
            for y in range(height):
                r = int(255 - (y / height) * 50)
                g = int(120 + (y / height) * 80)
                b = int(180 + (y / height) * 40)
                draw.line([(0, y), (width, y)], fill=(r, g, b))

            # Phone mockup
            phone_x, phone_y = width//2 - 150, height//2 - 200
            draw.rounded_rectangle([phone_x, phone_y, phone_x+300, phone_y+400],
                                 radius=30, fill=(50, 50, 50))
            draw.rounded_rectangle([phone_x+10, phone_y+10, phone_x+290, phone_y+390],
                                 radius=25, fill=(255, 255, 255))

            # Notification bubbles
            bubble_y_positions = [phone_y + 80, phone_y + 180, phone_y + 280]
            for i, y_pos in enumerate(bubble_y_positions):
                draw.rounded_rectangle([phone_x+30, y_pos, phone_x+270, y_pos+60],
                                     radius=15, fill=(240, 240, 240))

        else:
            # Clean aesthetic theme
            # Subtle gradient
            for y in range(height):
                r = int(250 - (y / height) * 20)
                g = int(250 - (y / height) * 15)
                b = int(255 - (y / height) * 25)
                draw.line([(0, y), (width, y)], fill=(r, g, b))

            # Geometric elements
            center_x, center_y = width//2, height//2 - 100

            # Concentric circles with Zomato colors
            for radius in range(200, 50, -30):
                alpha = int(255 - (200 - radius) * 2)
                if radius > 120:
                    color = (220, 50, 50, alpha)
                else:
                    color = (255, 255, 255, alpha)
                draw.ellipse([center_x-radius, center_y-radius, center_x+radius, center_y+radius],
                           outline=color[:3], width=3)

        # Professional typography
        try:
            title_font = ImageFont.truetype("arial.ttf", 70)
            brand_font = ImageFont.truetype("arial.ttf", 90)
        except:
            title_font = ImageFont.load_default()
            brand_font = ImageFont.load_default()

        # Smart text processing
        words = text.split()
        if len(words) > 4:
            main_text = " ".join(words[:3])
            subtitle = " ".join(words[3:])
        else:
            main_text = text
            subtitle = ""

        # Text positioning
        text_y = height - 300

        # Main text with shadow
        draw.text((width//2 + 3, text_y + 3), main_text, fill=(100, 100, 100),
                 font=title_font, anchor="mm")
        draw.text((width//2, text_y), main_text, fill=(50, 50, 50),
                 font=title_font, anchor="mm")

        if subtitle:
            draw.text((width//2, text_y + 80), subtitle, fill=(120, 120, 120),
                     font=title_font, anchor="mm")

        # Zomato branding
        brand_y = height - 120
        draw.text((width//2 + 3, brand_y + 3), "zomato", fill=(180, 180, 180),
                 font=brand_font, anchor="mm")
        draw.text((width//2, brand_y), "zomato", fill=(220, 50, 50),
                 font=brand_font, anchor="mm")

        # Save image
        full_path = f"static/images/{filename}"
        img.save(full_path, 'PNG', quality=95)
        print(f"✅ Enhanced fallback image created: {filename}")
        return True

    except Exception as e:
        print(f"❌ Fallback image creation failed: {e}")
        return False


# Old template functions removed - now using DALL-E API for professional image generation


def get_trends():
    """Template 2: Professional chat interface like Zomato notification ads"""
    img = Image.new('RGB', (width, height))
    draw = ImageDraw.Draw(img)

    # Create vibrant gradient background with multiple colors
    for y in range(height):
        # More vibrant pink to red gradient
        r = int(255 - (y / height) * 40)   # 255 to 215
        g = int(80 + (y / height) * 100)   # 80 to 180
        b = int(140 + (y / height) * 60)   # 140 to 200
        color = (r, g, b)
        draw.line([(0, y), (width, y)], fill=color)

    # Add professional sparkle decorations with varying sizes
    sparkle_data = [
        {'pos': (150, 200), 'size': 25, 'style': 'plus'},
        {'pos': (900, 300), 'size': 20, 'style': 'star'},
        {'pos': (200, 800), 'size': 30, 'style': 'plus'},
        {'pos': (850, 150), 'size': 15, 'style': 'star'},
        {'pos': (100, 600), 'size': 22, 'style': 'plus'},
        {'pos': (950, 700), 'size': 18, 'style': 'star'},
        {'pos': (80, 400), 'size': 28, 'style': 'plus'}
    ]

    for sparkle in sparkle_data:
        pos = sparkle['pos']
        size = sparkle['size']

        if sparkle['style'] == 'plus':
            # Plus sign sparkle with glow effect
            draw.line([pos[0] - size, pos[1], pos[0] + size, pos[1]],
                     fill=(255, 255, 255, 200), width=6)
            draw.line([pos[0], pos[1] - size, pos[0], pos[1] + size],
                     fill=(255, 255, 255, 200), width=6)
            # Inner bright line
            draw.line([pos[0] - size//2, pos[1], pos[0] + size//2, pos[1]],
                     fill=(255, 255, 255), width=3)
            draw.line([pos[0], pos[1] - size//2, pos[0], pos[1] + size//2],
                     fill=(255, 255, 255), width=3)
        else:
            # Star sparkle
            for angle in range(0, 360, 45):
                end_x = pos[0] + int(size * math.cos(math.radians(angle)))
                end_y = pos[1] + int(size * math.sin(math.radians(angle)))
                draw.line([pos[0], pos[1], end_x, end_y], fill=(255, 255, 255), width=3)

    # Professional fonts
    try:
        label_font = ImageFont.truetype("arial.ttf", 45)
        sender_font = ImageFont.truetype("arial.ttf", 40)
        message_font = ImageFont.truetype("arial.ttf", 35)
        time_font = ImageFont.truetype("arial.ttf", 28)
        brand_font = ImageFont.truetype("arial.ttf", 90)
    except:
        label_font = ImageFont.load_default()
        sender_font = ImageFont.load_default()
        message_font = ImageFont.load_default()
        time_font = ImageFont.load_default()
        brand_font = ImageFont.load_default()

    # Professional chat bubbles with realistic design
    bubble_y_positions = [220, 420, 620]
    bubble_labels = ["Attraction", "Love", "Gold digger"]
    message_times = ["11:40", "9:40", "29m ago"]

    for i, (y_pos, label, msg_time) in enumerate(zip(bubble_y_positions, bubble_labels, message_times)):
        # Label bubble with shadow and glow
        label_x, label_y = width//2 - 90, y_pos - 60
        label_width, label_height = 180, 50

        # Shadow
        draw.rounded_rectangle([label_x + 3, label_y + 3, label_x + label_width + 3, label_y + label_height + 3],
                             radius=25, fill=(0, 0, 0, 50))
        # Main label
        draw.rounded_rectangle([label_x, label_y, label_x + label_width, label_y + label_height],
                             radius=25, fill=(255, 255, 255))
        # Label text
        draw.text((width//2, y_pos - 35), label, fill=(50, 50, 50), font=label_font, anchor="mm")

        # Message bubble with realistic chat design
        bubble_x, bubble_y = width//2 - 220, y_pos
        bubble_width, bubble_height = 440, 90

        # Bubble shadow
        draw.rounded_rectangle([bubble_x + 4, bubble_y + 4, bubble_x + bubble_width + 4, bubble_y + bubble_height + 4],
                             radius=30, fill=(0, 0, 0, 30))
        # Main bubble
        draw.rounded_rectangle([bubble_x, bubble_y, bubble_x + bubble_width, bubble_y + bubble_height],
                             radius=30, fill=(250, 250, 250))

        # Chat tail (speech bubble pointer)
        tail_points = [
            (bubble_x - 15, bubble_y + 20),
            (bubble_x, bubble_y + 15),
            (bubble_x, bubble_y + 35)
        ]
        draw.polygon(tail_points, fill=(250, 250, 250))

        # Message content
        if i == 0:
            sender = "Crush"
            profile_color = (255, 100, 150)
        elif i == 1:
            sender = "Mom"
            profile_color = (100, 200, 100)
        else:
            sender = "Zomato"
            profile_color = (220, 50, 50)

        # Profile indicator (small colored circle)
        draw.ellipse([bubble_x + 15, bubble_y + 15, bubble_x + 35, bubble_y + 35], fill=profile_color)

        # Sender name
        draw.text((bubble_x + 50, bubble_y + 18), sender, fill=(50, 50, 50), font=sender_font)

        # Message text
        draw.text((bubble_x + 50, bubble_y + 50), "hey, did you eat?", fill=(120, 120, 120), font=message_font)

        # Time stamp
        draw.text((bubble_x + bubble_width - 20, bubble_y + 18), msg_time, fill=(150, 150, 150), font=time_font, anchor="ra")

    # Professional Zomato branding with glow effect
    brand_y = height - 120
    # Glow effect
    for offset in range(1, 4):
        draw.text((width//2, brand_y), "zomato", fill=(255, 255, 255, 100 - offset * 20), font=brand_font, anchor="mm")
    # Main brand text
    draw.text((width//2, brand_y), "zomato", fill=(255, 255, 255), font=brand_font, anchor="mm")

    return img


# All old template functions removed - using DALL-E API now


def get_trends():
    """
    Get viral trending topics
    """
    words = text.split()

    # Extract key phrases for better visual impact
    if "aesthetic" in text.lower():
        main_text = "Aesthetic Vibes"
        subtitle = "✨ Living the dream"
    elif "energy" in text.lower():
        main_text = "Energy Check"
        subtitle = "💫 Current mood activated"
    elif "main character" in text.lower():
        main_text = "Main Character"
        subtitle = "🌟 Energy unlocked"
    elif "manifestation" in text.lower():
        main_text = "Manifestation"
        subtitle = "✨ Actually working"
    else:
        # Smart text wrapping
        if len(words) > 4:
            main_text = " ".join(words[:3])
            subtitle = " ".join(words[3:])
        else:
            main_text = text
            subtitle = "✨ Zomato vibes"

    # Position text with professional spacing
    text_y = center_y + 180

    # Main text with shadow
    draw.text((width//2 + 2, text_y + 2), main_text, fill=(200, 200, 200),
             font=title_font, anchor="mm")
    draw.text((width//2, text_y), main_text, fill=(60, 60, 65),
             font=title_font, anchor="mm")

    # Subtitle
    if subtitle:
        subtitle_y = text_y + 80
        draw.text((width//2 + 1, subtitle_y + 1), subtitle, fill=(180, 180, 185),
                 font=main_font, anchor="mm")
        draw.text((width//2, subtitle_y), subtitle, fill=(120, 120, 125),
                 font=main_font, anchor="mm")

    # Professional Zomato branding
    brand_y = height - 120

    # Brand shadow
    draw.text((width//2 + 3, brand_y + 3), "zomato", fill=(200, 200, 200),
             font=brand_font, anchor="mm")

    # Main brand with Zomato red
    draw.text((width//2, brand_y), "zomato", fill=(220, 50, 50),
             font=brand_font, anchor="mm")

    # Add subtle brand accent line
    line_y = brand_y - 40
    draw.rectangle([width//2 - 100, line_y, width//2 + 100, line_y + 3],
                  fill=(220, 50, 50))

    return img


def generate_image_with_stable_diffusion(prompt, filename):
    """
    Generate professional images using local SDXL or enhanced fallback
    """
    print("🚀 Generating professional Zomato-style image with local SDXL...")
    return generate_sdxl_image(prompt, filename)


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
    Generate social media content with Zomato-style images
    """
    # Generate unique filenames for images
    timestamp = str(int(time.time()))

    # Generate images
    print("Generating Zomato-style images for social media posts...")
    x_image_url = generate_image_with_stable_diffusion(trending_topic, f"x_post_{timestamp}.png")
    instagram_image_url = generate_image_with_stable_diffusion(trending_topic, f"instagram_post_{timestamp}.png")

    # Create content
    content_variations = [
        {
            "post_options": [
                {
                    "platform": "X",
                    "caption_text": f"{trending_topic} 💫 But honestly, we're just here for the vibes and good food! What's your current mood meal? #ZomatoVibes #FoodMood",
                    "image_prompt": f"Zomato-style template about {trending_topic}, clean design, food-focused branding",
                    "image_url": f"/static/images/x_post_{timestamp}.png",
                    "hashtags": ["#FoodFirst", "#Zomato", "#ComfortFood", "#Trending"],
                    "reasoning": "Connects the trend to food in a relatable way, encouraging user engagement through questions"
                },
                {
                    "platform": "Instagram",
                    "caption_text": f"Current vibe: {trending_topic} ✨ But honestly, we're just here living our best life with good food and aesthetic moments 📸 What's your current mood meal? Drop it below! 👇",
                    "image_prompt": f"Zomato-style Instagram template, {trending_topic} vibes, professional branding, engaging design",
                    "image_url": f"/static/images/instagram_post_{timestamp}.png",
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
    Main endpoint for generating Zomato-style content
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
    print("🚀 Starting AI Social Media Agent (Zomato Style)...")
    print("🎨 Using Zomato-style template images...")
    print("🌐 Starting Flask server...")
    print("📍 Open http://localhost:5000 in your browser")

    app.run(debug=True, host='0.0.0.0', port=5000)
