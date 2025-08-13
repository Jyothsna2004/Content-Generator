#!/usr/bin/env python3
"""
Setup script for AI Social Media Content Generator
"""

import os
import subprocess
import sys

def create_directories():
    """Create necessary directories"""
    directories = [
        'static/images',
        'templates',
        'logs'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Created directory: {directory}")

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False
    
    return True

def create_placeholder_image():
    """Create a placeholder image"""
    try:
        from PIL import Image, ImageDraw, ImageFont
        
        # Create placeholder image
        img = Image.new('RGB', (1024, 1024), color='lightgray')
        draw = ImageDraw.Draw(img)
        
        # Add text
        try:
            font = ImageFont.truetype("arial.ttf", 48)
        except:
            font = ImageFont.load_default()
        
        draw.text((512, 512), "Placeholder Image", font=font, fill='black', anchor='mm')
        
        # Save
        img.save('static/images/placeholder.png')
        print("✅ Created placeholder image")
        
    except Exception as e:
        print(f"⚠️ Could not create placeholder image: {e}")

def main():
    """Main setup function"""
    print("🚀 Setting up AI Social Media Content Generator...")
    print("=" * 50)
    
    # Create directories
    create_directories()
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Setup failed!")
        return
    
    # Create placeholder image
    create_placeholder_image()
    
    print("\n" + "=" * 50)
    print("✅ Setup completed successfully!")
    print("\n🚀 Next steps:")
    print("1. Run: python app_simple.py")
    print("2. Open: http://localhost:5000")
    print("3. Click 'Generate Content' to test")
    print("\n📖 For advanced features, see:")
    print("- COLAB_AUTO_SETUP.md (Professional SDXL images)")
    print("- DIRECT_SETUP.md (Direct integration guide)")

if __name__ == "__main__":
    main()
