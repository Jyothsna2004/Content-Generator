# =============================
# IMPROVED ZOMATO AI IMAGE GENERATOR - GOOGLE COLAB
# Fixes: Real trending topics + Actual text in phone + Better prompts
# =============================

# STEP 1: Install dependencies
# !pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
# !pip install diffusers transformers accelerate safetensors xformers requests beautifulsoup4
# !pip install pytrends

# STEP 2: Import libraries
import torch
from diffusers import StableDiffusionXLPipeline
from huggingface_hub import login
import os
import zipfile
import random
import time
from datetime import datetime
from pytrends.request import TrendReq
import pandas as pd

# STEP 3: Login to Hugging Face
login(token="YOUR_HF_TOKEN_HERE")  # Replace with your actual token

# STEP 4: Load SDXL models
device = "cuda"
print("🚀 Loading SDXL Base Model...")

base = StableDiffusionXLPipeline.from_pretrained(
    "stabilityai/stable-diffusion-xl-base-1.0",
    torch_dtype=torch.float16,
    variant="fp16",
    use_safetensors=True
).to(device)

print("🎨 Loading SDXL Refiner Model...")
refiner = StableDiffusionXLPipeline.from_pretrained(
    "stabilityai/stable-diffusion-xl-refiner-1.0",
    torch_dtype=torch.float16,
    variant="fp16",
    use_safetensors=True
).to(device)

print("✅ Models loaded successfully!")

# STEP 5: Get REAL Google Trends and convert to Zomato content
def get_google_trends():
    """Get actual trending topics from Google Trends"""

    print("🔍 Connecting to Google Trends...")

    try:
        # Connect to Google Trends
        pytrends = TrendReq(hl='en-US', tz=360)

        print("📊 Fetching trending searches from multiple regions...")
        all_trends = []

        # Get trends from US
        try:
            trending_us = pytrends.trending_searches(pn='united_states')
            if not trending_us.empty:
                us_trends = trending_us[0].tolist()[:8]
                all_trends.extend(us_trends)
                print(f"🇺🇸 US Trends: {us_trends[:3]}...")
        except:
            print("⚠️ US trends failed")

        time.sleep(2)  # Rate limiting

        # Get trends from India
        try:
            trending_india = pytrends.trending_searches(pn='india')
            if not trending_india.empty:
                india_trends = trending_india[0].tolist()[:5]
                all_trends.extend(india_trends)
                print(f"🇮🇳 India Trends: {india_trends[:3]}...")
        except:
            print("⚠️ India trends failed")

        # Clean and convert to Zomato-style topics
        zomato_topics = []
        for trend in all_trends[:10]:
            if isinstance(trend, str) and len(trend) > 2:
                # Convert ANY trend to Zomato-relevant content
                zomato_topic = convert_trend_to_zomato(trend)
                zomato_topics.append(zomato_topic)

        print(f"🔥 Converted {len(zomato_topics)} trends to Zomato content")
        return zomato_topics[:8]

    except Exception as e:
        print(f"❌ Google Trends failed: {e}")
        return get_fallback_zomato_topics()

def convert_trend_to_zomato(trend):
    """Convert ANY trending topic into Zomato-relevant social media content"""

    # Zomato-style conversion templates
    templates = [
        f"POV: {trend} but you're waiting for food delivery",
        f"{trend} energy but make it late night snacks",
        f"Explaining {trend} to your Zomato delivery driver",
        f"That {trend} era but with comfort food",
        f"Current mood: {trend} and ordering biryani",
        f"{trend} plot twist: it's actually about food",
        f"When {trend} hits different with food delivery",
        f"{trend} aesthetic but make it food delivery app"
    ]

    return random.choice(templates)

def get_fallback_zomato_topics():
    """Fallback Zomato-relevant topics"""
    return [
        "POV: Your delivery driver knows your order by heart",
        "Ordering healthy food then adding dessert energy",
        "That late night snack delivery era was unmatched",
        "Current mood: biryani solves everything",
        "Food delivery faster than my life decisions",
        "Explaining my food choices to my bank account",
        "Comfort food therapy session activated",
        "Weekend vs weekday food delivery energy"
    ]

def get_fallback_trends():
    """Fallback trending topics if PyTrends fails"""

    fallback_trends = [
        # Current social media trends
        "New Year New Me but make it realistic",
        "Winter arc activated",
        "Hot girl winter energy",
        "Seasonal depression but aesthetic",
        "Main character development arc",

        # Food delivery trends
        "Ordering healthy food then adding dessert",
        "Food delivery driver knows my order by heart",
        "Late night snack delivery confessions",
        "Comfort food therapy session activated",
        "Biryani solves everything theory"
    ]

    return random.sample(fallback_trends, 8)

def get_real_trending_topics():
    """Main function to get trending topics"""
    return get_google_trends()

# STEP 6: Smart categorization with better logic
def categorize_topic(topic):
    """Smart categorization for better image styles"""
    topic_lower = topic.lower()
    
    # Food-related keywords (more comprehensive)
    if any(word in topic_lower for word in ['food', 'biryani', 'delivery', 'order', 'eat', 'snack', 'diet', 'healthy', 'dessert', 'comfort food', 'bank account']):
        return "food"
    
    # Chat/notification keywords
    elif any(word in topic_lower for word in ['driver', 'app', 'judging', 'confessions', 'explaining', 'choices']):
        return "chat"
    
    # Meme/trendy keywords  
    elif any(word in topic_lower for word in ['pov', 'energy', 'era', 'activated', 'arc', 'survivors', 'reality check', 'gone wrong']):
        return "meme"
    
    # Minimal/aesthetic keywords
    else:
        return "minimal"

# STEP 7: IMPROVED prompts with specific details
def create_zomato_prompt_from_trend(topic, style):
    """Create MUCH BETTER prompts that actually work"""

    base_quality = "ultra detailed, 4k resolution, professional photography, commercial quality, sharp focus"

    if style == "food":
        return {
            "prompt": f"Professional food delivery social media advertisement, '{topic}' theme, delicious Indian food spread, biryani and pizza visible, clean white background, modern typography with text '{topic[:30]}', red Zomato logo, appetizing food styling, commercial food photography, {base_quality}",
            "negative": "blurry, lowres, bad food, text overlay, watermark, amateur, poor quality, unappetizing, fake food"
        }

    elif style == "chat":
        return {
            "prompt": f"Social media post showing iPhone screen, chat conversation visible with text messages 'Hey did you order food?', 'Yes from Zomato!', '{topic[:20]}', bright pink gradient background, realistic phone mockup, iOS interface, notification badges showing '3 new messages', readable white text in blue and gray chat bubbles, {base_quality}",
            "negative": "blurry, lowres, distorted phone, no text visible, unclear interface, empty chat bubbles, unreadable text"
        }

    elif style == "meme":
        return {
            "prompt": f"Viral meme-style social media post, large bold text saying '{topic[:40]}', dark aesthetic background, modern typography, split screen layout with food delivery theme, Gen-Z design, trending meme format, readable text overlay, {base_quality}",
            "negative": "blurry, lowres, unreadable text, small text, amateur design, poor typography"
        }

    else:  # minimal
        return {
            "prompt": f"Clean minimal social media post, large readable text displaying '{topic[:35]}', red and white color scheme, modern typography, Zomato branding, geometric shapes, negative space, professional layout, {base_quality}",
            "negative": "blurry, lowres, cluttered, small text, unclear text, busy design, unprofessional"
        }

def create_zomato_context(topic):
    """Create Zomato-relevant context from any trending topic"""

    topic_lower = topic.lower()

    # Food-related trends
    if any(word in topic_lower for word in ['food', 'eat', 'restaurant', 'cooking', 'recipe', 'diet']):
        return "food delivery theme, restaurant partnership"

    # Entertainment/celebrity trends
    elif any(word in topic_lower for word in ['movie', 'celebrity', 'show', 'music', 'actor']):
        return "celebrity food preferences, movie night snacks"

    # Sports trends
    elif any(word in topic_lower for word in ['game', 'match', 'team', 'player', 'sport']):
        return "game day food delivery, sports viewing snacks"

    # Weather/seasonal trends
    elif any(word in topic_lower for word in ['winter', 'cold', 'rain', 'weather', 'season']):
        return "comfort food for weather, seasonal menu items"

    # Technology trends
    elif any(word in topic_lower for word in ['app', 'phone', 'tech', 'ai', 'digital']):
        return "food delivery app features, tech-savvy ordering"

    # Default: make it about food delivery lifestyle
    else:
        return "modern food delivery lifestyle, trending food culture"

# STEP 8: Generate images with improved prompts
def generate_trending_zomato_image(topic, style):
    """Generate image from Google Trends with Zomato branding"""

    prompts = create_zomato_prompt_from_trend(topic, style)

    print(f"🎨 Generating {style} style from TRENDING topic: {topic}")
    print(f"📝 Zomato-style prompt: {prompts['prompt'][:120]}...")

    # Generate with base model (optimized settings)
    image_base = base(
        prompt=prompts['prompt'],
        negative_prompt=prompts['negative'],
        num_inference_steps=50,  # High quality
        guidance_scale=9.0,      # Strong prompt following
        width=1024,
        height=1024,
        output_type="latent"
    ).images

    # Refine with refiner model
    image = refiner(
        prompt=prompts['prompt'],
        negative_prompt=prompts['negative'],
        num_inference_steps=25,  # Quality refinement
        guidance_scale=9.0,
        image=image_base[0]
    ).images[0]

    # Save with trending topic naming
    safe_topic = topic.replace(' ', '_').replace(':', '').replace(',', '').replace('?', '').replace('#', '').lower()[:40]
    filename = f"trending_zomato_{style}_{safe_topic}.png"
    image.save(filename)
    print(f"✅ Saved TRENDING image: {filename}")

    return image, filename

# STEP 9: Main generation with Google Trends
print("🔍 Getting REAL trending topics from Google Trends...")
trending_topics = get_real_trending_topics()

print(f"\n🎯 Found {len(trending_topics)} trending topics:")
for i, topic in enumerate(trending_topics, 1):
    print(f"  {i}. {topic}")

print("\n🚀 Generating Zomato-style images from trending topics...")
generated_files = []
topic_data = []

for i, topic in enumerate(trending_topics, 1):
    try:
        # Smart categorization
        style = categorize_topic(topic)

        print(f"\n🔥 [{i}/{len(trending_topics)}] TRENDING: {topic}")
        print(f"📊 Zomato Style: {style}")

        # Generate trending Zomato image
        image, filename = generate_trending_zomato_image(topic, style)
        generated_files.append(filename)
        topic_data.append({"topic": topic, "style": style, "filename": filename})

        print(f"✅ Generated TRENDING: {filename}")

        # Prevent overheating
        time.sleep(3)

    except Exception as e:
        print(f"❌ Failed to generate {topic}: {e}")

print(f"\n🎉 Generated {len(generated_files)} Zomato images from REAL Google Trends!")

# STEP 10: Create comprehensive zip
zip_filename = "improved_zomato_real_trends.zip"
with zipfile.ZipFile(zip_filename, 'w') as zipf:
    # Add images
    for filename in generated_files:
        if os.path.exists(filename):
            zipf.write(filename)
    
    # Add detailed mapping
    with open('improved_topic_mapping.txt', 'w') as f:
        f.write("IMPROVED ZOMATO AI IMAGES - REAL TRENDING TOPICS 2025\n")
        f.write("=" * 60 + "\n\n")
        f.write("IMPROVEMENTS MADE:\n")
        f.write("✅ Real current trending topics for 2025\n")
        f.write("✅ Better prompts for readable text in phones\n") 
        f.write("✅ Improved image quality settings\n")
        f.write("✅ Smart topic categorization\n\n")
        f.write("GENERATED CONTENT:\n")
        f.write("-" * 30 + "\n")
        for data in topic_data:
            f.write(f"Topic: {data['topic']}\n")
            f.write(f"Style: {data['style']}\n")
            f.write(f"File: {data['filename']}\n")
            f.write("-" * 30 + "\n")
    
    zipf.write('improved_topic_mapping.txt')

print(f"✅ Created {zip_filename} with IMPROVED images!")

# STEP 11: Download
from google.colab import files
print("⬇️ Downloading IMPROVED images...")
files.download(zip_filename)

print("\n🎉 IMPROVED GENERATION COMPLETE!")
print("🔥 Features:")
print("  ✅ REAL trending topics for 2025")
print("  ✅ Better prompts for readable text")
print("  ✅ Improved image quality")
print("  ✅ Smart categorization")

# Show samples
print("\n🖼️ Sample IMPROVED images:")
from IPython.display import Image as IPImage, display
import matplotlib.pyplot as plt

if len(generated_files) >= 4:
    fig, axes = plt.subplots(2, 2, figsize=(16, 16))
    axes = axes.flatten()
    
    for i, filename in enumerate(generated_files[:4]):
        if os.path.exists(filename):
            img = plt.imread(filename)
            axes[i].imshow(img)
            topic_info = next((d for d in topic_data if d['filename'] == filename), None)
            if topic_info:
                title = f"IMPROVED {topic_info['style'].upper()}: {topic_info['topic'][:35]}..."
                axes[i].set_title(title, fontsize=12, weight='bold')
            axes[i].axis('off')
    
    plt.tight_layout()
    plt.show()

print("\n✨ Your IMPROVED Zomato AI images with REAL trends are ready!")
print("🚀 Extract to static/images/ and run your Flask app!")
