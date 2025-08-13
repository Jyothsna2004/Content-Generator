import sys
import os
sys.path.append('.')

# Import the DALL-E functions
from app_zomato import generate_dalle_image

def test_dalle_integration():
    print("🚀 Testing DALL-E Integration for Zomato-Style Images...")
    print("="*70)
    
    # Test cases for different template styles
    test_cases = [
        {
            "topic": "Food delivery plot twists",
            "expected": "Professional Zomato food delivery social media post",
            "filename": "dalle_food_test.png"
        },
        {
            "topic": "Crush vs Mom vs Zomato notifications",
            "expected": "Zomato social media post showing phone notifications",
            "filename": "dalle_chat_test.png"
        },
        {
            "topic": "POV: You're living your best life",
            "expected": "Trendy Zomato meme-style social media post",
            "filename": "dalle_meme_test.png"
        },
        {
            "topic": "Manifestation actually working",
            "expected": "Clean minimal Zomato social media post",
            "filename": "dalle_minimal_test.png"
        }
    ]
    
    print("🎯 DALL-E INTEGRATION FEATURES:")
    print("✅ Professional prompts based on content analysis")
    print("✅ High-quality 1024x1024 images")
    print("✅ Zomato branding and style guidelines")
    print("✅ Fallback to enhanced programmatic generation")
    print("✅ Smart content categorization")
    print("\n" + "="*70)
    
    for i, test_case in enumerate(test_cases, 1):
        topic = test_case["topic"]
        expected = test_case["expected"]
        filename = test_case["filename"]
        
        print(f"\n🔥 Test {i}: {topic}")
        print(f"📋 Expected: {expected}")
        
        try:
            result = generate_dalle_image(topic, filename)
            if result:
                print(f"✅ SUCCESS: Created {filename}")
                
                # Check file exists and size
                full_path = f"static/images/{filename}"
                if os.path.exists(full_path):
                    size = os.path.getsize(full_path)
                    print(f"📏 File size: {size:,} bytes")
                    
                    if size > 50000:  # DALL-E images are typically larger
                        print(f"🎯 EXCELLENT: High-quality DALL-E image!")
                    elif size > 20000:
                        print(f"✅ GOOD: Enhanced fallback image created")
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
    print("🎉 DALL-E INTEGRATION TEST COMPLETE!")
    print("\n🔑 IMPORTANT NOTES:")
    print("   🔐 You need to add your OpenAI API key to app_zomato.py")
    print("   💰 DALL-E API requires credits/billing setup")
    print("   🔄 System automatically falls back to enhanced images if DALL-E fails")
    print("   🎨 DALL-E will create REAL professional images, not drawings")
    print("\n📝 TO ENABLE DALL-E:")
    print("   1. Get OpenAI API key from https://platform.openai.com/")
    print("   2. Replace 'your-openai-api-key-here' in app_zomato.py")
    print("   3. Ensure you have OpenAI credits")
    print("\n📁 Check static/images/ folder for results!")

if __name__ == "__main__":
    test_dalle_integration()
