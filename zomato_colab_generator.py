# =============================
# ZOMATO IMAGE GENERATOR FOR GOOGLE COLAB
# Copy this entire code to Google Colab and run it
# =============================

# STEP 1: Install dependencies in Colab
# !pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
# !pip install diffusers transformers accelerate safetensors xformers

# STEP 2: Import libraries
import torch
from diffusers import StableDiffusionXLPipeline
from huggingface_hub import login
import os

# STEP 3: Login to Hugging Face (get token from https://huggingface.co/settings/tokens)
# Accept licenses at:
# https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
# https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
login(token="YOUR_HF_TOKEN_HERE")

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

# STEP 5: Zomato-style image generation functions
def generate_zomato_image(topic, style="food"):
    """Generate Zomato-style social media images"""
    
    # Create prompts based on style
    if style == "food":
        prompt = f"Professional Zomato food delivery social media post about '{topic}', clean white background, realistic food photography, modern typography, red Zomato branding, Instagram square format, commercial quality, high detail"
        negative_prompt = "blurry, lowres, bad anatomy, text overlay, watermark, amateur, poor quality"
        
    elif style == "chat":
        prompt = f"Zomato social media post showing smartphone notifications about '{topic}', bright gradient background, realistic phone interface, chat bubbles, modern UI design, Instagram square format, high quality"
        negative_prompt = "blurry, lowres, distorted phone, unclear interface, poor quality"
        
    elif style == "meme":
        prompt = f"Trendy Zomato meme-style social media post about '{topic}', dark modern background, aesthetic typography, Gen-Z design, Instagram square format, professional, cinematic"
        negative_prompt = "blurry, lowres, amateur, poorly designed, unprofessional"
        
    else:  # minimal
        prompt = f"Clean minimal Zomato social media post about '{topic}', professional design, modern typography, red and white branding, Instagram square format, commercial quality"
        negative_prompt = "blurry, lowres, cluttered, unprofessional, busy design"
    
    print(f"🎨 Generating {style} style image for: {topic}")
    print(f"📝 Prompt: {prompt[:80]}...")
    
    # Generate with base model
    image_base = base(
        prompt=prompt,
        negative_prompt=negative_prompt,
        num_inference_steps=40,
        guidance_scale=8.0,
        width=1024,
        height=1024,
        output_type="latent"
    ).images

    # Refine with refiner model
    image = refiner(
        prompt=prompt,
        negative_prompt=negative_prompt,
        num_inference_steps=20,
        guidance_scale=8.0,
        image=image_base[0]
    ).images[0]
    
    # Save image
    filename = f"zomato_{style}_{topic.replace(' ', '_').replace(':', '').lower()}.png"
    image.save(filename)
    print(f"✅ Saved: {filename}")
    
    return image, filename

# STEP 6: Generate images for trending topics
trending_topics = [
    {"topic": "Food delivery plot twists", "style": "food"},
    {"topic": "That biryani era was unmatched", "style": "food"},
    {"topic": "Crush vs Mom vs Zomato notifications", "style": "chat"},
    {"topic": "Love language is food delivery", "style": "chat"},
    {"topic": "POV: You're living your best life", "style": "meme"},
    {"topic": "Main character energy activated", "style": "meme"},
    {"topic": "Manifestation actually working", "style": "minimal"},
    {"topic": "That girl aesthetic unlocked", "style": "minimal"},
    {"topic": "Weekend energy vs Monday reality", "style": "meme"},
    {"topic": "Healing era activated", "style": "minimal"}
]

print("🚀 Starting Zomato image generation...")
generated_files = []

for item in trending_topics:
    try:
        image, filename = generate_zomato_image(item["topic"], item["style"])
        generated_files.append(filename)
        print(f"✅ Generated: {filename}")
    except Exception as e:
        print(f"❌ Failed to generate {item['topic']}: {e}")

print(f"\n🎉 Generated {len(generated_files)} Zomato-style images!")

# STEP 7: Create zip file for download
import zipfile

zip_filename = "zomato_images.zip"
with zipfile.ZipFile(zip_filename, 'w') as zipf:
    for filename in generated_files:
        if os.path.exists(filename):
            zipf.write(filename)
            print(f"📦 Added {filename} to zip")

print(f"✅ Created {zip_filename}")

# STEP 8: Download the zip file
from google.colab import files
files.download(zip_filename)

print("🎉 COMPLETE! Download the zip file and extract to your VS Code project's static/images/ folder")
print("📁 Then run your Flask app in VS Code!")

# STEP 9: Display sample images
print("\n🖼️ Sample generated images:")
for i, filename in enumerate(generated_files[:3]):
    if os.path.exists(filename):
        from IPython.display import Image as IPImage, display
        display(IPImage(filename))
        if i >= 2:  # Show only first 3 images
            break
