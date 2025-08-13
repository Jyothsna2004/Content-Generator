# =============================
# FREE TRENDING TOPICS SCRAPER
# No API keys, completely free scraping
# =============================

import requests
from bs4 import BeautifulSoup
import json
import random
import time
import re

def scrape_reddit_trending():
    """Scrape Reddit popular posts (completely free)"""
    
    print("🔍 Scraping Reddit trending...")
    
    try:
        # Reddit's public JSON endpoint (no login needed)
        url = "https://www.reddit.com/r/popular.json?limit=25"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            trends = []
            
            for post in data['data']['children']:
                title = post['data']['title']
                # Clean and filter titles
                if len(title) > 10 and len(title) < 100:
                    # Remove Reddit-specific formatting
                    clean_title = re.sub(r'\[.*?\]', '', title).strip()
                    if clean_title and not clean_title.startswith(('AITA', 'ELI5', 'TIL')):
                        trends.append(clean_title)
            
            print(f"✅ Reddit: Found {len(trends)} trending topics")
            return trends[:8]
        
    except Exception as e:
        print(f"⚠️ Reddit scraping failed: {e}")
    
    return []

def scrape_twitter_trends():
    """Scrape Twitter trending topics from Trends24"""
    
    print("🔍 Scraping Twitter trends...")
    
    try:
        # Trends24 - free Twitter trends
        url = "https://trends24.in/united-states/"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            trends = []
            
            # Look for trending hashtags and topics
            trend_elements = soup.find_all(['a', 'span'], class_=re.compile(r'trend|hashtag', re.I))
            
            for element in trend_elements:
                text = element.get_text().strip()
                if text and len(text) > 2 and len(text) < 50:
                    # Clean hashtags
                    clean_text = text.replace('#', '').strip()
                    if clean_text and not clean_text.isdigit():
                        trends.append(clean_text)
            
            # Remove duplicates
            unique_trends = list(set(trends))
            print(f"✅ Twitter: Found {len(unique_trends)} trending topics")
            return unique_trends[:8]
        
    except Exception as e:
        print(f"⚠️ Twitter scraping failed: {e}")
    
    return []

def scrape_google_news_trending():
    """Scrape Google News trending topics"""
    
    print("🔍 Scraping Google News...")
    
    try:
        url = "https://news.google.com/topstories?hl=en-US&gl=US&ceid=US:en"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            trends = []
            
            # Look for article headlines
            headlines = soup.find_all(['h3', 'h4'], class_=re.compile(r'headline|title', re.I))
            
            for headline in headlines:
                text = headline.get_text().strip()
                if text and len(text) > 10 and len(text) < 80:
                    # Extract key topics from headlines
                    key_topics = extract_key_topics(text)
                    trends.extend(key_topics)
            
            unique_trends = list(set(trends))
            print(f"✅ Google News: Found {len(unique_trends)} trending topics")
            return unique_trends[:6]
        
    except Exception as e:
        print(f"⚠️ Google News scraping failed: {e}")
    
    return []

def extract_key_topics(headline):
    """Extract key trending topics from news headlines"""
    
    # Common trending topic patterns
    patterns = [
        r'(\w+(?:\s+\w+){0,2})\s+(?:trend|viral|popular|breaking)',
        r'(?:new|latest|breaking)\s+(\w+(?:\s+\w+){0,2})',
        r'(\w+(?:\s+\w+){0,2})\s+(?:controversy|scandal|news)',
    ]
    
    topics = []
    for pattern in patterns:
        matches = re.findall(pattern, headline, re.IGNORECASE)
        topics.extend(matches)
    
    # Also extract proper nouns (likely to be trending)
    proper_nouns = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', headline)
    topics.extend(proper_nouns)
    
    return topics[:3]  # Return top 3 topics per headline

def get_all_trending_topics():
    """Get trending topics from all free sources"""
    
    print("🚀 Starting FREE trending topics collection...")
    print("=" * 50)
    
    all_trends = []
    
    # Scrape Reddit (most reliable)
    reddit_trends = scrape_reddit_trending()
    all_trends.extend(reddit_trends)
    time.sleep(2)  # Avoid rate limiting
    
    # Scrape Twitter trends
    twitter_trends = scrape_twitter_trends()
    all_trends.extend(twitter_trends)
    time.sleep(2)
    
    # Scrape Google News
    news_trends = scrape_google_news_trending()
    all_trends.extend(news_trends)
    
    # Remove duplicates and clean
    unique_trends = []
    seen = set()
    
    for trend in all_trends:
        clean_trend = trend.lower().strip()
        if clean_trend not in seen and len(trend) > 3:
            unique_trends.append(trend)
            seen.add(clean_trend)
    
    print(f"\n🔥 TOTAL UNIQUE TRENDS FOUND: {len(unique_trends)}")
    
    return unique_trends[:15]

def convert_trends_to_zomato(trends):
    """Convert any trending topic to Zomato-relevant social media content"""
    
    print("\n🍕 Converting trends to Zomato-style content...")
    
    zomato_content = []
    
    templates = [
        "POV: {trend} but you're ordering food delivery",
        "{trend} energy but make it late night snacks",
        "Explaining {trend} to your Zomato delivery driver",
        "That {trend} era but with comfort food delivery",
        "Current mood: {trend} and ordering biryani", 
        "{trend} plot twist: it's actually about food",
        "When {trend} hits different with food delivery",
        "{trend} aesthetic but make it food delivery app",
        "Me during {trend} vs me ordering food",
        "{trend} era activated through comfort food"
    ]
    
    for trend in trends:
        template = random.choice(templates)
        zomato_topic = template.format(trend=trend)
        
        # Categorize for image style
        style = categorize_for_image(zomato_topic)
        
        zomato_content.append({
            "original_trend": trend,
            "zomato_topic": zomato_topic,
            "image_style": style
        })
    
    return zomato_content

def categorize_for_image(topic):
    """Categorize topic for appropriate image style"""
    
    topic_lower = topic.lower()
    
    if any(word in topic_lower for word in ['food', 'biryani', 'delivery', 'snack', 'order', 'comfort food']):
        return "food"
    elif any(word in topic_lower for word in ['driver', 'explaining', 'app', 'ordering', 'me during', 'me vs']):
        return "chat"
    elif any(word in topic_lower for word in ['pov', 'energy', 'era', 'mood', 'aesthetic', 'activated']):
        return "meme"
    else:
        return "minimal"

def test_complete_system():
    """Test the complete trending topics system"""
    
    print("🚀 TESTING COMPLETE FREE TRENDING SYSTEM")
    print("=" * 60)
    
    # Get real trends
    real_trends = get_all_trending_topics()
    
    if real_trends:
        print(f"\n✅ SUCCESS! Found {len(real_trends)} real trending topics")
        
        # Convert to Zomato content
        zomato_content = convert_trends_to_zomato(real_trends[:8])
        
        print(f"\n🎯 ZOMATO-STYLE CONTENT GENERATED:")
        print("-" * 40)
        
        for i, content in enumerate(zomato_content, 1):
            print(f"{i}. Original: {content['original_trend']}")
            print(f"   Zomato: {content['zomato_topic']}")
            print(f"   Style: {content['image_style']}")
            print()
        
        return zomato_content
    
    else:
        print("❌ No trends found - check internet connection")
        return []

if __name__ == "__main__":
    # Test the system
    results = test_complete_system()
    
    if results:
        print("🎉 FREE TRENDING SYSTEM WORKING!")
        print("✅ Real trends from Reddit, Twitter, Google News")
        print("✅ Converted to Zomato-relevant content")
        print("✅ Categorized for appropriate image styles")
        print("\n🚀 Ready to integrate with your Flask app!")
    else:
        print("❌ System needs debugging")
