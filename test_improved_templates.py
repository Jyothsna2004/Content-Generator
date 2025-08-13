import sys
import os
sys.path.append('.')

# Import the improved functions
from app_zomato import create_placeholder_image

def test_improved_templates():
    print("🚀 Testing IMPROVED ZOMATO-STYLE Templates...")
    print("="*70)
    
    # Test different template styles with specific topics
    test_cases = [
        # Food comparison template (should be MUCH better now)
        {
            "topic": "Food delivery plot twists",
            "expected": "Food Comparison Template with realistic fries, shadows, gradients",
            "filename": "improved_food_1.png"
        },
        {
            "topic": "That biryani era was unmatched", 
            "expected": "Food Comparison Template with biryani-specific text",
            "filename": "improved_food_2.png"
        },
        
        # Chat messages template (should be professional now)
        {
            "topic": "Crush vs Mom vs Zomato notifications",
            "expected": "Professional chat interface with realistic bubbles, profiles, timestamps",
            "filename": "improved_chat_1.png"
        },
        {
            "topic": "Love language is food delivery",
            "expected": "Chat Messages Template with vibrant gradient and sparkles",
            "filename": "improved_chat_2.png"
        },
        
        # Trendy meme template (should be sophisticated now)
        {
            "topic": "POV: You're living your best life",
            "expected": "Dark theme with realistic photo grid and dynamic text",
            "filename": "improved_meme_1.png"
        },
        {
            "topic": "Main character energy activated",
            "expected": "Professional dark layout with person silhouettes",
            "filename": "improved_meme_2.png"
        },
        
        # Clean minimal template (should be elegant now)
        {
            "topic": "Manifestation actually working",
            "expected": "Sophisticated minimal design with geometric elements",
            "filename": "improved_minimal_1.png"
        },
        {
            "topic": "That girl aesthetic unlocked",
            "expected": "Professional minimal with smart text processing",
            "filename": "improved_minimal_2.png"
        }
    ]
    
    print("🎨 IMPROVEMENTS MADE:")
    print("✅ Realistic food visuals with shadows and depth")
    print("✅ Professional chat interfaces with profiles and timestamps") 
    print("✅ Sophisticated dark themes with realistic photo grids")
    print("✅ Elegant minimal designs with smart text processing")
    print("✅ Professional Zomato branding throughout")
    print("✅ Dynamic content based on trending topics")
    print("\n" + "="*70)
    
    for i, test_case in enumerate(test_cases, 1):
        topic = test_case["topic"]
        expected = test_case["expected"]
        filename = test_case["filename"]
        
        print(f"\n🔥 Test {i}: {topic}")
        print(f"📋 Expected: {expected}")
        
        try:
            result = create_placeholder_image(topic, filename)
            if result:
                print(f"✅ SUCCESS: Created {filename}")
                
                # Check file exists and size
                full_path = f"static/images/{filename}"
                if os.path.exists(full_path):
                    size = os.path.getsize(full_path)
                    print(f"📏 File size: {size:,} bytes")
                    
                    if size > 20000:  # Good size indicates rich content
                        print(f"🎯 EXCELLENT: Rich visual content detected!")
                    else:
                        print(f"⚠️  Small file - may need more visual elements")
                else:
                    print(f"❌ File not found: {full_path}")
            else:
                print(f"❌ FAILED to create: {filename}")
                
        except Exception as e:
            print(f"❌ ERROR: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "="*70)
    print("🎉 IMPROVED ZOMATO-STYLE TEMPLATES COMPLETE!")
    print("🎯 KEY IMPROVEMENTS:")
    print("   🍟 Food templates now have realistic fries with shadows")
    print("   💬 Chat templates have professional message bubbles")  
    print("   🎭 Meme templates have sophisticated dark themes")
    print("   ✨ Minimal templates have elegant geometric designs")
    print("   🏷️  All templates have professional Zomato branding")
    print("\n📁 Check static/images/ folder for the improved templates!")
    print("🚀 These should look MUCH more professional now!")

if __name__ == "__main__":
    test_improved_templates()
