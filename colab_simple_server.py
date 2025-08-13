# Simple Colab Image Generator (No ngrok needed)
# Copy this to Google Colab

!pip install diffusers transformers accelerate torch torchvision flask

import torch
from diffusers import StableDiffusionPipeline
from flask import Flask, request, jsonify
import threading
import time
from PIL import Image
import io
import base64
import json

# Initialize Flask app
app = Flask(__name__)

# Global pipeline variable
pipeline = None

def load_model():
    """Load Stable Diffusion model in Colab"""
    global pipeline
    
    print("🔥 Loading Stable Diffusion model...")
    model_id = "runwayml/stable-diffusion-v1-5"
    
    pipeline = StableDiffusionPipeline.from_pretrained(
        model_id,
        torch_dtype=torch.float16,
        safety_checker=None,
        requires_safety_checker=False
    )
    pipeline = pipeline.to("cuda")
    pipeline.enable_attention_slicing()
    
    print("✅ Model loaded successfully!")
    print("🎯 Ready to generate images!")

@app.route('/generate', methods=['POST'])
def generate_image():
    """Generate image from prompt"""
    try:
        data = request.json
        prompt = data.get('prompt', '')
        
        if not prompt:
            return jsonify({'error': 'No prompt provided'}), 400
        
        if pipeline is None:
            return jsonify({'error': 'Model not loaded yet, please wait...'}), 500
        
        print(f"🎨 Generating image for: {prompt[:50]}...")
        
        # Enhanced prompt
        enhanced_prompt = f"professional social media post, {prompt}, high quality, vibrant colors, food photography, modern design, instagram style, 4k resolution"
        
        # Generate image
        with torch.no_grad():
            image = pipeline(
                enhanced_prompt,
                num_inference_steps=25,
                guidance_scale=7.5,
                width=512,
                height=512
            ).images[0]
        
        # Resize to Instagram format
        image = image.resize((1080, 1080), Image.Resampling.LANCZOS)
        
        # Convert to base64
        buffer = io.BytesIO()
        image.save(buffer, format='PNG')
        img_str = base64.b64encode(buffer.getvalue()).decode()
        
        print("✅ Image generated successfully!")
        
        return jsonify({
            'success': True,
            'image': img_str,
            'format': 'png'
        })
        
    except Exception as e:
        print(f"❌ Error generating image: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': pipeline is not None,
        'message': 'Colab Image Generator is running!'
    })

@app.route('/', methods=['GET'])
def home():
    """Home page"""
    return """
    <h1>🎨 Colab Image Generator</h1>
    <p>✅ Server is running!</p>
    <p>📊 Model Status: """ + ("Loaded" if pipeline else "Loading...") + """</p>
    <p>🔗 Use /health to check status</p>
    <p>🎯 Use /generate (POST) to create images</p>
    """

# Load model in background
print("🚀 Starting Colab Image Generator...")
model_thread = threading.Thread(target=load_model)
model_thread.start()

# Start Flask server
print("🌐 Starting server on port 5000...")
print("📍 Server will be available at the Colab URL")

# Use Colab's built-in method to expose the server
from google.colab.output import eval_js
print("🔗 Getting Colab public URL...")

app.run(host='0.0.0.0', port=5000, debug=False)
