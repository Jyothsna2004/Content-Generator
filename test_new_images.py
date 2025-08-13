import sys
import os
sys.path.append('.')

# Import the updated function
from app import create_placeholder_image

def test_new_image_generation():
    print("🎨 Testing NEW Themed Image Generation...")
    print("="*60)
    
    # Test different trending topics to see themed visuals
    test_topics = [
        "That girl aesthetic unlocked",
        "Food delivery plot twists", 
        "Weekend energy vs Monday reality",
        "POV: You're living your best life",
        "That biryani era was unmatched"
    ]
    
    for i, topic in enumerate(test_topics, 1):
        print(f"\n🔥 Testing: {topic}")
        filename = f"new_themed_{i}.png"
        
        try:
            result = create_placeholder_image(topic, filename)
            if result:
                print(f"✅ Created themed image: {filename}")
                
                # Check file exists and size
                full_path = f"static/images/{filename}"
                if os.path.exists(full_path):
                    size = os.path.getsize(full_path)
                    print(f"📏 File size: {size} bytes")
                else:
                    print(f"❌ File not found: {full_path}")
            else:
                print(f"❌ Failed to create: {filename}")
                
        except Exception as e:
            print(f"❌ Error: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "="*60)
    print("🎯 NEW FEATURES:")
    print("✅ Food topics → Food-themed visuals (plates, food items)")
    print("✅ Aesthetic topics → Stars, sparkles, aesthetic elements") 
    print("✅ Lifestyle topics → Coffee cups, plants, cozy elements")
    print("✅ Trendy topics → Geometric shapes, modern elements")
    print("✅ Better text positioning and styling")
    print("✅ Themed color palettes")
    print("\n📁 Check static/images/ folder for the new themed images!")

if __name__ == "__main__":
    test_new_image_generation()
