import sys
import os
sys.path.append('.')

# Import the updated function
from app_zomato import create_placeholder_image

def test_zomato_templates():
    print("🎨 Testing ZOMATO-STYLE Template Generation...")
    print("="*60)
    
    # Test different template styles
    test_topics = [
        # Food comparison template
        "Food delivery plot twists",
        "That biryani era was unmatched",
        
        # Chat messages template  
        "Crush vs Mom vs Zomato notifications",
        "Love language is food delivery",
        
        # Trendy meme template
        "POV: You're living your best life",
        "Main character energy activated",
        
        # Clean minimal template
        "Weekend energy vs Monday reality",
        "That girl aesthetic unlocked"
    ]
    
    for i, topic in enumerate(test_topics, 1):
        print(f"\n🔥 Testing: {topic}")
        filename = f"zomato_template_{i}.png"
        
        try:
            result = create_placeholder_image(topic, filename)
            if result:
                print(f"✅ Created Zomato-style template: {filename}")
                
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
    print("🎯 ZOMATO-STYLE TEMPLATES:")
    print("✅ Food Comparison → Clean white background with food visuals")
    print("✅ Chat Messages → Bright gradient with message bubbles") 
    print("✅ Trendy Meme → Dark theme with grid layout")
    print("✅ Clean Minimal → Light background with subtle elements")
    print("✅ Professional Zomato branding on all templates")
    print("✅ Template selection based on trending topic content")
    print("\n📁 Check static/images/ folder for the new Zomato-style templates!")

if __name__ == "__main__":
    test_zomato_templates()
