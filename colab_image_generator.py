"""
Google Colab Image Generation Service
Run this in Google Colab to generate images and serve them via ngrok
"""

# Install required packages in Colab
# !pip install diffusers transformers accelerate torch torchvision flask pyngrok

import torch
from diffusers import StableDiffusionPipeline
from flask import Flask, request, jsonify, send_file
from pyngrok import ngrok
import os
import threading
import time
from PIL import Image
import io
import base64

# Initialize Flask app
app = Flask(__name__)

# Global pipeline variable
pipeline = None

def load_model():
    """Load Stable Diffusion model in Colab"""
    global pipeline
    
    print("Loading Stable Diffusion model...")
    model_id = "runwayml/stable-diffusion-v1-5"
    
    pipeline = StableDiffusionPipeline.from_pretrained(
        model_id,
        torch_dtype=torch.float16,
        safety_checker=None,
        requires_safety_checker=False
    )
    pipeline = pipeline.to("cuda")
    pipeline.enable_attention_slicing()
    
    print("Model loaded successfully!")

@app.route('/generate', methods=['POST'])
def generate_image():
    """Generate image from prompt"""
    try:
        data = request.json
        prompt = data.get('prompt', '')
        
        if not prompt:
            return jsonify({'error': 'No prompt provided'}), 400
        
        if pipeline is None:
            return jsonify({'error': 'Model not loaded'}), 500
        
        print(f"Generating image for: {prompt[:50]}...")
        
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
        
        return jsonify({
            'success': True,
            'image': img_str,
            'format': 'png'
        })
        
    except Exception as e:
        print(f"Error generating image: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': pipeline is not None
    })

def run_colab_server():
    """Run the Colab image generation server"""
    print("🚀 Starting Colab Image Generation Server...")

    # Set ngrok auth token (replace with your actual token)
    ngrok.set_auth_token("YOUR_NGROK_TOKEN_HERE")  # 👈 PASTE YOUR TOKEN HERE

    # Load model in background
    model_thread = threading.Thread(target=load_model)
    model_thread.start()

    # Start ngrok tunnel
    public_url = ngrok.connect(5000)
    print(f"🌐 Public URL: {public_url}")
    print("📋 Copy this URL to use in your local app!")

    # Start Flask server
    app.run(host='0.0.0.0', port=5000)

if __name__ == '__main__':
    run_colab_server()

# Instructions for Colab:
"""
1. Run this cell in Google Colab
2. Copy the ngrok URL that appears
3. Use that URL in your local app's configuration
4. Your local app will send image generation requests to Colab
"""
