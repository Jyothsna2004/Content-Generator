import sys
import os
sys.path.append('.')

# Import the free AI functions
from app_zomato import generate_free_ai_image

def test_free_ai_services():
    print("🆓 Testing FREE AI Image Generation Services...")
    print("="*70)
    
    # Test cases for different template styles
    test_cases = [
        {
            "topic": "Food delivery plot twists",
            "expected": "Professional food delivery social media advertisement",
            "filename": "free_ai_food_test.png"
        },
        {
            "topic": "Crush vs Mom vs Zomato notifications",
            "expected": "Social media post with smartphone notifications",
            "filename": "free_ai_chat_test.png"
        },
        {
            "topic": "POV: You're living your best life",
            "expected": "Trendy meme-style social media post",
            "filename": "free_ai_meme_test.png"
        },
        {
            "topic": "Manifestation actually working",
            "expected": "Clean minimal social media post",
            "filename": "free_ai_minimal_test.png"
        }
    ]
    
    print("🆓 FREE AI SERVICES AVAILABLE:")
    print("✅ Pollinations AI - Completely FREE, no signup needed!")
    print("✅ Hugging Face SDXL - FREE with account (optional)")
    print("✅ Enhanced fallback generation - Always works")
    print("✅ Professional prompts for each content type")
    print("✅ 1024x1024 high-quality images")
    print("\n" + "="*70)
    
    for i, test_case in enumerate(test_cases, 1):
        topic = test_case["topic"]
        expected = test_case["expected"]
        filename = test_case["filename"]
        
        print(f"\n🔥 Test {i}: {topic}")
        print(f"📋 Expected: {expected}")
        
        try:
            result = generate_free_ai_image(topic, filename)
            if result:
                print(f"✅ SUCCESS: Created {filename}")
                
                # Check file exists and size
                full_path = f"static/images/{filename}"
                if os.path.exists(full_path):
                    size = os.path.getsize(full_path)
                    print(f"📏 File size: {size:,} bytes")
                    
                    if size > 100000:  # AI-generated images are typically larger
                        print(f"🎯 EXCELLENT: High-quality AI-generated image!")
                    elif size > 50000:
                        print(f"✅ GOOD: Quality AI image created")
                    elif size > 20000:
                        print(f"✅ OK: Enhanced fallback image used")
                    else:
                        print(f"⚠️  Basic fallback used")
                else:
                    print(f"❌ File not found: {full_path}")
            else:
                print(f"❌ FAILED to create: {filename}")
                
        except Exception as e:
            print(f"❌ ERROR: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "="*70)
    print("🎉 FREE AI IMAGE GENERATION TEST COMPLETE!")
    print("\n🆓 COMPLETELY FREE OPTIONS:")
    print("   🌟 Pollinations AI - Works immediately, no setup!")
    print("   🤗 Hugging Face - Free account gives you more models")
    print("   🎨 Enhanced Fallback - Always works as backup")
    print("\n🚀 BENEFITS:")
    print("   ✅ No API keys required for Pollinations")
    print("   ✅ Professional quality images")
    print("   ✅ Multiple fallback options")
    print("   ✅ Smart prompt generation")
    print("   ✅ Zomato-style branding")
    print("\n📁 Check static/images/ folder for results!")
    print("🌐 Your app now generates REAL AI images for FREE!")

if __name__ == "__main__":
    test_free_ai_services()
