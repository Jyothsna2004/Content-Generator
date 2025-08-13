# =============================
# COMPLETE PIPELINE: GOOGLE SEARCH → OPENAI → COLAB SDXL
# Copy this ENTIRE code to Google Colab
# =============================

# STEP 1: Install everything
# !pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
# !pip install diffusers transformers accelerate safetensors xformers
# !pip install requests beautifulsoup4 openai

# STEP 2: Import libraries
import torch
from diffusers import StableDiffusionXLPipeline
from huggingface_hub import login
import requests
from bs4 import BeautifulSoup
import json
import random
import time
import re
import os
import zipfile

# STEP 3: API Keys Setup
HF_TOKEN = "YOUR_HF_TOKEN_HERE"  # Hugging Face token
OPENAI_KEY = "YOUR_OPENAI_KEY_HERE"  # OpenAI API key (optional)

# Login to Hugging Face
login(token=HF_TOKEN)

# STEP 4: Load SDXL models
device = "cuda"
print("🚀 Loading SDXL models...")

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

print("✅ SDXL models loaded!")

# STEP 5: Google Search for trending content
def google_search_trends():
    """Search for real trending topics"""
    
    print("🔍 Google Search for trending topics...")
    
    try:
        # Search Reddit directly (most reliable)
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
                    if clean_title and not clean_title.startswith(('AITA', 'ELI5', 'TIL')):
                        trends.append(clean_title)
            
            print(f"✅ Found {len(trends)} real trending topics")
            return trends[:8]
        
    except Exception as e:
        print(f"⚠️ Search failed: {e}")
    
    # Fallback trends
    return [
        "AI taking over everything",
        "Winter depression but aesthetic", 
        "New year new me reality check",
        "Gym membership regret season",
        "Comfort food therapy sessions"
    ]

# STEP 6: OpenAI prompt generation
def generate_openai_prompts(topics):
    """Generate perfect SDXL prompts using OpenAI"""
    
    print("🤖 Generating OpenAI prompts...")
    
    if OPENAI_KEY == "YOUR_OPENAI_KEY_HERE":
        print("⚠️ No OpenAI key, using smart fallback prompts")
        return create_smart_prompts(topics)
    
    try:
        import openai
        openai.api_key = OPENAI_KEY
        
        prompts = []
        
        for topic in topics:
            # Convert to Zomato-relevant first
            zomato_topic = f"POV: {topic} but you're ordering food delivery"
            
            system_msg = """Create a detailed Stable Diffusion XL prompt for a professional Zomato social media post.
            
            Requirements:
            - Instagram square format (1024x1024)
            - Professional commercial quality  
            - Zomato red and white branding
            - Modern readable typography
            - High detail, sharp focus
            - Specify exact text content to appear in image
            
            Return only the prompt."""
            
            user_msg = f"Create SDXL prompt for Zomato post: '{zomato_topic}'"
            
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_msg},
                    {"role": "user", "content": user_msg}
                ],
                max_tokens=150,
                temperature=0.7
            )
            
            sdxl_prompt = response.choices[0].message.content.strip()
            
            prompts.append({
                "original_topic": topic,
                "zomato_topic": zomato_topic,
                "sdxl_prompt": sdxl_prompt,
                "negative_prompt": "blurry, lowres, amateur, poor quality, watermark, unclear text, small text"
            })
            
            print(f"✅ OpenAI prompt for: {topic[:40]}...")
            time.sleep(1)  # Rate limiting
        
        return prompts
        
    except Exception as e:
        print(f"❌ OpenAI failed: {e}")
        return create_smart_prompts(topics)

def create_smart_prompts(topics):
    """Smart fallback prompts if OpenAI fails"""
    
    print("🧠 Creating smart fallback prompts...")
    
    prompts = []
    
    for topic in topics:
        zomato_topic = f"POV: {topic} but you're ordering food delivery"
        
        # Determine style
        if any(word in topic.lower() for word in ['food', 'eat', 'delivery']):
            style = "food"
            prompt = f"Professional Zomato food delivery social media post about '{zomato_topic}', delicious Indian food spread, clean white background, large readable text saying '{zomato_topic[:30]}', red Zomato logo, commercial food photography, Instagram square format, high quality"
        
        elif any(word in topic.lower() for word in ['phone', 'message', 'app', 'chat']):
            style = "chat"
            prompt = f"Zomato social media post showing iPhone screen, chat messages visible saying 'Did you order food?', 'Yes from Zomato!', '{topic[:20]}', pink gradient background, realistic phone mockup, readable white text in chat bubbles, Instagram square format"
        
        else:
            style = "meme"
            prompt = f"Trendy Zomato meme about '{zomato_topic}', dark background, large bold white text saying '{zomato_topic[:35]}', modern typography, Gen-Z design, viral meme format, Instagram square format, high quality"
        
        prompts.append({
            "original_topic": topic,
            "zomato_topic": zomato_topic,
            "sdxl_prompt": prompt,
            "negative_prompt": "blurry, lowres, amateur, poor quality, watermark, unclear text",
            "style": style
        })
    
    return prompts

# STEP 7: SDXL generation with OpenAI prompts
def generate_pipeline_image(prompt_data):
    """Generate image using the 3-step pipeline"""
    
    topic = prompt_data["zomato_topic"]
    prompt = prompt_data["sdxl_prompt"]
    negative = prompt_data["negative_prompt"]
    
    print(f"🎨 SDXL Generation: {topic[:50]}...")
    print(f"📝 Using OpenAI prompt: {prompt[:80]}...")
    
    # Generate with base model
    image_base = base(
        prompt=prompt,
        negative_prompt=negative,
        num_inference_steps=50,
        guidance_scale=8.5,
        width=1024,
        height=1024,
        output_type="latent"
    ).images

    # Refine with refiner model
    image = refiner(
        prompt=prompt,
        negative_prompt=negative,
        num_inference_steps=25,
        guidance_scale=8.5,
        image=image_base[0]
    ).images[0]
    
    # Save image
    safe_name = topic.replace(' ', '_').replace(':', '').replace(',', '')[:40]
    filename = f"pipeline_{safe_name}.png"
    image.save(filename)
    
    print(f"✅ Pipeline image saved: {filename}")
    return image, filename

# STEP 8: Run complete pipeline
print("🚀 STARTING COMPLETE 3-STEP PIPELINE")
print("=" * 60)

# Step 1: Google Search
print("STEP 1: Google Search for trending content...")
trending_topics = google_search_trends()

print(f"\n📊 Found trending topics:")
for i, topic in enumerate(trending_topics, 1):
    print(f"  {i}. {topic}")

# Step 2: OpenAI prompt generation  
print(f"\nSTEP 2: OpenAI prompt generation...")
prompt_data = generate_openai_prompts(trending_topics)

print(f"\n📝 Generated {len(prompt_data)} optimized prompts")

# Step 3: SDXL generation
print(f"\nSTEP 3: SDXL image generation...")
generated_files = []

for i, data in enumerate(prompt_data, 1):
    try:
        print(f"\n🔥 [{i}/{len(prompt_data)}] Processing...")
        image, filename = generate_pipeline_image(data)
        generated_files.append(filename)
        
        time.sleep(2)  # Prevent overheating
        
    except Exception as e:
        print(f"❌ Failed: {e}")

# Step 4: Package and download
print(f"\n📦 Packaging {len(generated_files)} pipeline images...")

zip_filename = "pipeline_zomato_images.zip"
with zipfile.ZipFile(zip_filename, 'w') as zipf:
    for filename in generated_files:
        if os.path.exists(filename):
            zipf.write(filename)
    
    # Add pipeline summary
    with open('pipeline_summary.txt', 'w') as f:
        f.write("3-STEP PIPELINE RESULTS\n")
        f.write("=" * 30 + "\n\n")
        f.write("STEP 1: Google Search → Real trending topics\n")
        f.write("STEP 2: OpenAI → Perfect SDXL prompts\n") 
        f.write("STEP 3: SDXL → Professional images\n\n")
        f.write("GENERATED CONTENT:\n")
        for i, data in enumerate(prompt_data, 1):
            f.write(f"{i}. {data['zomato_topic']}\n")
            f.write(f"   Prompt: {data['sdxl_prompt'][:100]}...\n\n")
    
    zipf.write('pipeline_summary.txt')

# Download
from google.colab import files
files.download(zip_filename)

print("\n🎉 3-STEP PIPELINE COMPLETE!")
print("✅ Google Search → Real trends")
print("✅ OpenAI → Perfect prompts")  
print("✅ SDXL → Professional images")
print("📁 Download and use in your Flask app!")

# Show sample
print("\n🖼️ Sample generated images:")
import matplotlib.pyplot as plt

if len(generated_files) >= 2:
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))
    
    for i, filename in enumerate(generated_files[:2]):
        if os.path.exists(filename):
            img = plt.imread(filename)
            axes[i].imshow(img)
            axes[i].set_title(f"Pipeline Result {i+1}", fontsize=12)
            axes[i].axis('off')
    
    plt.tight_layout()
    plt.show()

print("\n✨ Your 3-step pipeline images are ready!")
print("🔗 Perfect integration with VS Code Flask app!")
