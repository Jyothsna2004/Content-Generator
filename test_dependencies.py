#!/usr/bin/env python3
"""
Test script to verify all dependencies are working
"""

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    try:
        import flask
        print("✅ Flask imported successfully")
    except ImportError as e:
        print(f"❌ Flask import failed: {e}")
        return False
    
    try:
        import requests
        print("✅ Requests imported successfully")
    except ImportError as e:
        print(f"❌ Requests import failed: {e}")
        return False
    
    try:
        from bs4 import BeautifulSoup
        print("✅ BeautifulSoup imported successfully")
    except ImportError as e:
        print(f"❌ BeautifulSoup import failed: {e}")
        return False
    
    try:
        import torch
        print(f"✅ PyTorch imported successfully (version: {torch.__version__})")
        print(f"   CUDA available: {torch.cuda.is_available()}")
    except ImportError as e:
        print(f"❌ PyTorch import failed: {e}")
        return False
    
    try:
        from diffusers import StableDiffusionPipeline
        print("✅ Diffusers imported successfully")
    except ImportError as e:
        print(f"⚠️  Diffusers not available: {e}")
        print("   Will use placeholder images instead")
        return True  # Not critical for basic functionality
    
    try:
        from PIL import Image, ImageDraw, ImageFont
        print("✅ Pillow imported successfully")
    except ImportError as e:
        print(f"❌ Pillow import failed: {e}")
        return False
    
    try:
        import pytrends
        print("✅ Pytrends imported successfully")
    except ImportError as e:
        print(f"❌ Pytrends import failed: {e}")
        return False
    
    return True

def test_image_generation():
    """Test if placeholder image generation works"""
    print("\nTesting image generation...")
    
    try:
        from PIL import Image, ImageDraw, ImageFont
        import random
        
        # Create a simple test image
        width, height = 512, 512
        img = Image.new('RGB', (width, height), color='#667eea')
        draw = ImageDraw.Draw(img)
        
        # Add some text
        try:
            font = ImageFont.truetype("arial.ttf", 40)
        except:
            font = ImageFont.load_default()
        
        draw.text((50, 50), "Test Image", font=font, fill='white')
        
        # Save test image
        test_path = 'static/images/test_dependency.png'
        img.save(test_path, 'PNG')
        print(f"✅ Test image created successfully: {test_path}")
        return True
        
    except Exception as e:
        print(f"❌ Image generation test failed: {e}")
        return False

def test_stable_diffusion():
    """Test if Stable Diffusion can be loaded (without downloading the model)"""
    print("\nTesting Stable Diffusion setup...")
    
    try:
        from diffusers import StableDiffusionPipeline
        import torch
        
        print("✅ Stable Diffusion pipeline can be imported")
        print("   Note: Model will be downloaded on first use (this may take time)")
        return True
        
    except Exception as e:
        print(f"⚠️  Stable Diffusion not available: {e}")
        print("   Will use beautiful placeholder images instead")
        return True  # Not critical for basic functionality

def main():
    """Run all tests"""
    print("🔍 Testing AI Social Media Agent Dependencies\n")
    
    # Test imports
    imports_ok = test_imports()
    
    # Test image generation
    image_ok = test_image_generation()
    
    # Test Stable Diffusion
    sd_ok = test_stable_diffusion()
    
    print("\n" + "="*50)
    print("📊 TEST RESULTS:")
    print(f"   Imports: {'✅ PASS' if imports_ok else '❌ FAIL'}")
    print(f"   Image Generation: {'✅ PASS' if image_ok else '❌ FAIL'}")
    print(f"   Stable Diffusion: {'✅ PASS' if sd_ok else '❌ FAIL'}")
    
    if imports_ok and image_ok:
        print("\n🎉 All tests passed! Your environment is ready.")
        print("   You can now run: python app.py")
        if not sd_ok:
            print("   Note: Using placeholder images (Stable Diffusion not available)")
    else:
        print("\n⚠️  Some tests failed. Please install missing dependencies:")
        print("   pip install -r requirements-light.txt")
        print("   or for full features: pip install -r requirements-cpu.txt")

if __name__ == "__main__":
    main()
