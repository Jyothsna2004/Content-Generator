# =============================
# FINAL IMPROVED COLAB GENERATOR
# ✅ Real trending topics from free scraping
# ✅ Better prompts for readable text in phones
# ✅ Professional image quality
# =============================

# STEP 1: Install dependencies
# !pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
# !pip install diffusers transformers accelerate safetensors xformers requests beautifulsoup4

# STEP 2: Import libraries
import torch
from diffusers import StableDiffusionXLPipeline
from huggingface_hub import login
import os
import zipfile
import requests
from bs4 import BeautifulSoup
import random
import time
import re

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

# STEP 5: FREE trending topics scraping
def scrape_real_trends():
    """Scrape real trending topics from multiple free sources"""
    
    print("🔍 Scraping REAL trending topics...")
    all_trends = []
    
    # Scrape Reddit (most reliable)
    try:
        print("📱 Scraping Reddit...")
        url = "https://www.reddit.com/r/popular.json?limit=20"
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            data = response.json()
            
            for post in data['data']['children']:
                title = post['data']['title']
                if len(title) > 10 and len(title) < 100:
                    clean_title = re.sub(r'\[.*?\]', '', title).strip()
                    if clean_title and not clean_title.startswith(('AITA', 'ELI5', 'TIL')):
                        all_trends.append(clean_title)
        
        print(f"✅ Reddit: {len(all_trends)} trends found")
        
    except Exception as e:
        print(f"⚠️ Reddit failed: {e}")
    
    return all_trends[:10]

def convert_to_zomato_content(trends):
    """Convert real trends to Zomato-style social media content"""
    
    print("🍕 Converting to Zomato content...")
    
    zomato_content = []
    
    templates = [
        "POV: {trend} but you're ordering food delivery",
        "{trend} energy but make it late night snacks",
        "Explaining {trend} to your Zomato delivery driver",
        "Current mood: {trend} and ordering biryani",
        "{trend} plot twist: it's actually about food delivery",
        "When {trend} hits different with comfort food",
        "That {trend} era but with food delivery vibes"
    ]
    
    for trend in trends:
        template = random.choice(templates)
        zomato_topic = template.format(trend=trend[:50])  # Limit length
        
        # Categorize for image style
        style = categorize_topic(zomato_topic)
        
        zomato_content.append({
            "original": trend,
            "zomato_topic": zomato_topic,
            "style": style
        })
    
    return zomato_content

def categorize_topic(topic):
    """Smart categorization for image styles"""
    topic_lower = topic.lower()
    
    if any(word in topic_lower for word in ['food', 'biryani', 'delivery', 'snack', 'comfort food']):
        return "food"
    elif any(word in topic_lower for word in ['driver', 'explaining', 'app', 'ordering']):
        return "chat"
    elif any(word in topic_lower for word in ['pov', 'energy', 'era', 'mood', 'activated']):
        return "meme"
    else:
        return "minimal"

# STEP 6: MUCH BETTER prompts for readable text
def create_final_prompt(topic, style):
    """Create prompts that actually generate readable text"""
    
    if style == "food":
        return {
            "prompt": f"Professional Zomato food delivery social media post, topic '{topic[:40]}', delicious Indian food spread with biryani and pizza, clean white background, large bold text overlay saying '{topic[:30]}', red Zomato logo, commercial food photography, appetizing styling, high quality, detailed",
            "negative": "blurry, lowres, unappetizing food, amateur, watermark, unclear text, small text"
        }
    
    elif style == "chat":
        return {
            "prompt": f"Social media post showing iPhone screen, realistic chat conversation, visible text messages saying 'Hey did you order food?', 'Yes from Zomato!', '{topic[:25]}', bright pink gradient background, detailed phone mockup, iOS interface, white text in blue chat bubbles, notification badges, readable text, high quality",
            "negative": "blurry, lowres, distorted phone, no visible text, unclear interface, empty chat bubbles, unreadable text"
        }
    
    elif style == "meme":
        return {
            "prompt": f"Viral meme-style social media post, large bold white text saying '{topic[:35]}', dark aesthetic background, modern typography, trending meme format, Gen-Z design, split layout, readable text overlay, high contrast, professional design",
            "negative": "blurry, lowres, unreadable text, small text, poor typography, amateur design"
        }
    
    else:  # minimal
        return {
            "prompt": f"Clean minimal social media post, large readable text displaying '{topic[:30]}', red and white Zomato branding, modern typography, geometric shapes, professional layout, negative space, high quality",
            "negative": "blurry, lowres, cluttered, small text, unclear text, busy design"
        }

# STEP 7: Generate images with better settings
def generate_final_image(content_item):
    """Generate high-quality image with readable text"""
    
    topic = content_item["zomato_topic"]
    style = content_item["style"]
    
    prompts = create_final_prompt(topic, style)
    
    print(f"🎨 Generating {style} image: {topic[:50]}...")
    
    # Generate with optimized settings for text readability
    image_base = base(
        prompt=prompts['prompt'],
        negative_prompt=prompts['negative'],
        num_inference_steps=60,  # Higher for better quality
        guidance_scale=10.0,     # Higher for better prompt following
        width=1024,
        height=1024,
        output_type="latent"
    ).images

    # Refine for final quality
    image = refiner(
        prompt=prompts['prompt'],
        negative_prompt=prompts['negative'],
        num_inference_steps=30,  # Higher refinement
        guidance_scale=10.0,
        image=image_base[0]
    ).images[0]
    
    # Save with descriptive name
    safe_name = topic.replace(' ', '_').replace(':', '').replace(',', '')[:50]
    filename = f"final_{style}_{safe_name}.png"
    image.save(filename)
    
    print(f"✅ Generated: {filename}")
    return image, filename

# STEP 8: Main execution
print("🚀 Starting FINAL improved generation...")

# Get real trending topics
real_trends = scrape_real_trends()

if real_trends:
    print(f"✅ Found {len(real_trends)} real trends")
    
    # Convert to Zomato content
    zomato_content = convert_to_zomato_content(real_trends)
    
    print(f"🎯 Generated {len(zomato_content)} Zomato-style topics")
    
    # Generate images
    generated_files = []
    
    for i, content in enumerate(zomato_content, 1):
        try:
            print(f"\n🔥 [{i}/{len(zomato_content)}] Processing...")
            print(f"📈 Original: {content['original']}")
            print(f"🎯 Zomato: {content['zomato_topic']}")
            print(f"🎨 Style: {content['style']}")
            
            image, filename = generate_final_image(content)
            generated_files.append(filename)
            
            # Prevent overheating
            time.sleep(3)
            
        except Exception as e:
            print(f"❌ Failed: {e}")
    
    print(f"\n🎉 Generated {len(generated_files)} FINAL improved images!")
    
    # Create zip file
    zip_filename = "final_improved_zomato_images.zip"
    with zipfile.ZipFile(zip_filename, 'w') as zipf:
        for filename in generated_files:
            if os.path.exists(filename):
                zipf.write(filename)
        
        # Add summary
        with open('final_summary.txt', 'w') as f:
            f.write("FINAL IMPROVED ZOMATO AI IMAGES\n")
            f.write("=" * 40 + "\n\n")
            f.write("IMPROVEMENTS:\n")
            f.write("✅ Real trending topics from Reddit scraping\n")
            f.write("✅ Better prompts for readable text in phones\n")
            f.write("✅ Higher quality settings (60 steps)\n")
            f.write("✅ Optimized for text visibility\n\n")
            f.write("GENERATED CONTENT:\n")
            for i, content in enumerate(zomato_content, 1):
                f.write(f"{i}. {content['zomato_topic']} ({content['style']})\n")
        
        zipf.write('final_summary.txt')
    
    # Download
    from google.colab import files
    files.download(zip_filename)
    
    print("🎉 FINAL IMPROVED IMAGES READY!")
    print("✅ Real trending topics")
    print("✅ Better text readability") 
    print("✅ Professional quality")

else:
    print("❌ No trends found - check internet connection")

print("\n🚀 Copy this code to Google Colab and run it!")
print("📁 Download the zip and replace your static/images/ folder")
print("✨ Get MUCH better images with readable text!")
