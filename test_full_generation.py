import sys
import os
sys.path.append('.')

# Import the functions from app.py
from app import generate_image_with_stable_diffusion, STABLE_DIFFUSION_AVAILABLE

def test_full_image_generation():
    print("🔍 Testing Full Image Generation Pipeline")
    print("="*50)
    
    print(f"🔧 STABLE_DIFFUSION_AVAILABLE: {STABLE_DIFFUSION_AVAILABLE}")
    
    # Test the actual function used in the web app
    test_prompt = "Aesthetic lifestyle photography, POV: You're testing the system, soft pastel colors, minimalist composition, cozy vibes, Instagram-worthy, natural lighting"
    filename = "full_test.png"
    
    print(f"🎨 Testing prompt: {test_prompt[:50]}...")
    print(f"📁 Filename: {filename}")
    
    try:
        result = generate_image_with_stable_diffusion(test_prompt, filename)
        
        if result:
            print(f"✅ SUCCESS: {result}")
            
            # Check if file actually exists
            full_path = f"static/images/{filename}"
            if os.path.exists(full_path):
                file_size = os.path.getsize(full_path)
                print(f"✅ File confirmed: {full_path} ({file_size} bytes)")
            else:
                print(f"❌ File not found: {full_path}")
        else:
            print("❌ Function returned None")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_full_image_generation()
