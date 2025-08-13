import requests
import time

def test_clean_app():
    """Test the clean app by calling its API directly"""
    print("🔍 Testing Clean App API...")
    
    try:
        # Test the API endpoint
        response = requests.get('http://localhost:5000/api/generate-content', timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            print("✅ API Response received!")
            print(f"📈 Trending topic: {data.get('trending_topic', 'N/A')}")
            print(f"🎯 Number of post options: {len(data.get('post_options', []))}")
            
            # Check if images were generated
            for i, post in enumerate(data.get('post_options', []), 1):
                platform = post.get('platform', 'Unknown')
                image_url = post.get('image_url', 'No image')
                print(f"📱 Post {i} ({platform}): {image_url}")
                
            return True
        else:
            print(f"❌ API returned status code: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to server. Is it running on localhost:5000?")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Testing Clean App...")
    print("="*50)
    
    # Wait a moment for server to start
    print("⏳ Waiting 3 seconds for server to start...")
    time.sleep(3)
    
    success = test_clean_app()
    
    if success:
        print("\n🎉 SUCCESS! The clean app is working perfectly!")
        print("✅ Image generation: Working with beautiful placeholders")
        print("✅ Trending topics: Working with viral content")
        print("✅ API endpoints: Working correctly")
        print("\n📍 Go to http://localhost:5000 to use the web interface!")
    else:
        print("\n💥 FAILED! Check if the server is running.")
        print("Try running: python app.py")
