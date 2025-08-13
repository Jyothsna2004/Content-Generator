import sys
import os
sys.path.append('.')

# Import the function from app.py
from app import create_placeholder_image

def test_image_generation():
    print("Testing direct image generation...")
    
    # Test creating a placeholder image
    test_text = "POV: You're testing image generation"
    filename = "direct_test.png"
    
    try:
        result = create_placeholder_image(test_text, filename)
        if result:
            print(f"✅ Success! Image created: {result}")
            
            # Check if file actually exists
            full_path = f"static/images/{filename}"
            if os.path.exists(full_path):
                print(f"✅ File confirmed to exist: {full_path}")
                file_size = os.path.getsize(full_path)
                print(f"📏 File size: {file_size} bytes")
            else:
                print(f"❌ File not found: {full_path}")
        else:
            print("❌ Function returned None")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_image_generation()
