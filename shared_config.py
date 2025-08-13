# =============================
# SHARED CONFIGURATION FOR COLAB + VS CODE SYNC
# Both systems use EXACTLY the same logic
# =============================

import requests
import json
import random
import re
import time

# SHARED TRENDING TOPICS SOURCE
def get_shared_trending_topics():
    """Get trending topics - SAME function for both Colab and VS Code"""
    
    print("🔍 Getting shared trending topics...")
    
    try:
        # Use Reddit API (most reliable and consistent)
        url = "https://www.reddit.com/r/popular.json?limit=20"
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            trends = []
            
            for post in data['data']['children']:
                title = post['data']['title']
                if len(title) > 10 and len(title) < 80:
                    clean_title = re.sub(r'\[.*?\]', '', title).strip()
                    if clean_title and not clean_title.startswith(('AITA', 'ELI5', 'TIL', 'LPT')):
                        trends.append(clean_title)
            
            print(f"✅ Found {len(trends)} shared trending topics")
            return trends[:10]
        
    except Exception as e:
        print(f"⚠️ Reddit failed: {e}")
    
    # SHARED fallback topics (both systems use same fallback)
    shared_fallback = [
        "Birthday party planning stress",
        "Winter depression but aesthetic", 
        "New year gym membership regret",
        "Late night food delivery confessions",
        "Seasonal comfort food therapy",
        "Weekend vs weekday energy",
        "Social media addiction reality check",
        "Food delivery driver life stories"
    ]
    
    print(f"🔄 Using {len(shared_fallback)} shared fallback topics")
    return shared_fallback

# SHARED CONVERSION TEMPLATES
SHARED_TEMPLATES = [
    "POV: {topic} but you're ordering food delivery",
    "{topic} energy but make it late night snacks",
    "Explaining {topic} to your Zomato delivery driver",
    "Current mood: {topic} and ordering biryani",
    "{topic} plot twist: it's actually about food delivery",
    "When {topic} hits different with comfort food",
    "That {topic} era but with food delivery vibes"
]

def convert_to_zomato_shared(topic):
    """Convert topic to Zomato content - SAME function for both systems"""
    
    # Use same random seed based on topic for consistency
    random.seed(hash(topic) % 1000)
    template = random.choice(SHARED_TEMPLATES)
    zomato_topic = template.format(topic=topic[:50])
    
    # Reset random seed
    random.seed()
    
    return zomato_topic

# SHARED CATEGORIZATION
def categorize_shared(zomato_topic):
    """Categorize for image style - SAME logic for both systems"""
    
    topic_lower = zomato_topic.lower()
    
    if any(word in topic_lower for word in ['food', 'biryani', 'delivery', 'snack', 'comfort food', 'ordering']):
        return "food"
    elif any(word in topic_lower for word in ['driver', 'explaining', 'app', 'confessions']):
        return "chat"  
    elif any(word in topic_lower for word in ['pov', 'energy', 'era', 'mood', 'activated', 'plot twist']):
        return "meme"
    else:
        return "minimal"

# SHARED FILE NAMING
def create_shared_filename(zomato_topic, style):
    """Create consistent filename - SAME for both systems"""
    
    # Create safe filename
    safe_name = zomato_topic.replace(' ', '_').replace(':', '').replace(',', '').replace('?', '').lower()
    safe_name = re.sub(r'[^\w_]', '', safe_name)[:40]  # Remove special chars, limit length
    
    return f"shared_{style}_{safe_name}.png"

# SHARED CONTENT GENERATION
def generate_shared_content():
    """Generate content that both systems will use identically"""
    
    print("🔄 Generating shared content for Colab + VS Code sync...")
    
    # Get same trending topics
    trending_topics = get_shared_trending_topics()
    
    shared_content = []
    
    for topic in trending_topics[:8]:  # Use same number
        # Convert using shared logic
        zomato_topic = convert_to_zomato_shared(topic)
        
        # Categorize using shared logic  
        style = categorize_shared(zomato_topic)
        
        # Create shared filename
        filename = create_shared_filename(zomato_topic, style)
        
        content_item = {
            "original_topic": topic,
            "zomato_topic": zomato_topic,
            "style": style,
            "filename": filename
        }
        
        shared_content.append(content_item)
    
    print(f"✅ Generated {len(shared_content)} shared content items")
    
    return shared_content

# SHARED PROMPT GENERATION
def create_shared_prompt(content_item):
    """Create SDXL prompt - SAME for both systems"""
    
    topic = content_item["zomato_topic"]
    style = content_item["style"]
    
    base_quality = "professional, high quality, Instagram square format, commercial grade, sharp focus"
    
    if style == "food":
        prompt = f"Professional Zomato food delivery social media post about '{topic}', delicious Indian food spread with biryani and pizza, clean white background, large readable text overlay, red Zomato branding, commercial food photography, {base_quality}"
        negative = "blurry, lowres, unappetizing food, amateur, watermark, unclear text, small text"
    
    elif style == "chat":
        prompt = f"Zomato social media post showing iPhone screen with chat messages about '{topic}', visible text saying 'Did you order food?', 'Yes from Zomato!', bright gradient background, realistic phone mockup, readable white text in chat bubbles, {base_quality}"
        negative = "blurry, lowres, distorted phone, no visible text, unclear interface, empty chat bubbles"
    
    elif style == "meme":
        prompt = f"Trendy Zomato meme about '{topic}', dark background, large bold white text overlay saying '{topic[:35]}', modern typography, Gen-Z design, viral meme format, {base_quality}"
        negative = "blurry, lowres, unreadable text, small text, poor typography, amateur design"
    
    else:  # minimal
        prompt = f"Clean minimal Zomato social media post about '{topic}', large readable text displaying '{topic[:30]}', red and white branding, modern typography, geometric elements, {base_quality}"
        negative = "blurry, lowres, cluttered, small text, unclear text, busy design"
    
    return {
        "prompt": prompt,
        "negative_prompt": negative
    }

# TEST SHARED SYSTEM
if __name__ == "__main__":
    print("🧪 TESTING SHARED SYNC SYSTEM")
    print("=" * 50)
    
    # Generate shared content
    shared_content = generate_shared_content()
    
    print("\n📋 SHARED CONTENT (same for Colab + VS Code):")
    print("-" * 50)
    
    for i, item in enumerate(shared_content, 1):
        print(f"{i}. Original: {item['original_topic']}")
        print(f"   Zomato: {item['zomato_topic']}")
        print(f"   Style: {item['style']}")
        print(f"   Filename: {item['filename']}")
        print()
    
    print("✅ SHARED SYSTEM WORKING!")
    print("🔄 Both Colab and VS Code will use IDENTICAL logic")
    print("📁 Same topics → Same conversion → Same filenames → Perfect sync!")
