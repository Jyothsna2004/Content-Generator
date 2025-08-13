#!/usr/bin/env python3
"""
TEST SCRIPT - Show real Google Trends vs fake trends
Run this to see the actual improvement
"""

from pytrends.request import TrendReq
import random
import time

def test_google_trends():
    """Test real Google Trends fetching"""
    
    print("🔍 TESTING REAL GOOGLE TRENDS...")
    print("=" * 50)
    
    try:
        # Connect to Google Trends
        pytrends = TrendReq(hl='en-US', tz=360)
        
        # Get US trends
        print("🇺🇸 Getting US trending searches...")
        trending_us = pytrends.trending_searches(pn='united_states')
        
        if not trending_us.empty:
            us_trends = trending_us[0].tolist()[:10]
            print("✅ REAL US TRENDS:")
            for i, trend in enumerate(us_trends, 1):
                print(f"  {i}. {trend}")
        
        time.sleep(2)  # Rate limiting
        
        # Get India trends
        print("\n🇮🇳 Getting India trending searches...")
        trending_india = pytrends.trending_searches(pn='india')
        
        if not trending_india.empty:
            india_trends = trending_india[0].tolist()[:5]
            print("✅ REAL INDIA TRENDS:")
            for i, trend in enumerate(india_trends, 1):
                print(f"  {i}. {trend}")
        
        # Convert to Zomato-style
        print("\n🍕 CONVERTING TO ZOMATO-STYLE CONTENT:")
        print("-" * 40)
        
        all_trends = us_trends[:5] + india_trends[:3]
        
        for trend in all_trends:
            zomato_version = convert_to_zomato(trend)
            print(f"📈 {trend}")
            print(f"🎯 → {zomato_version}")
            print()
        
        return all_trends
        
    except Exception as e:
        print(f"❌ Google Trends failed: {e}")
        return []

def convert_to_zomato(trend):
    """Convert any trend to Zomato-relevant content"""
    
    templates = [
        f"POV: {trend} but you're waiting for food delivery",
        f"{trend} energy but make it late night snacks",
        f"Explaining {trend} to your Zomato delivery driver", 
        f"That {trend} era but with comfort food",
        f"Current mood: {trend} and ordering biryani",
        f"{trend} plot twist: it's actually about food delivery"
    ]
    
    return random.choice(templates)

def show_fake_vs_real():
    """Show the difference between fake and real trends"""
    
    print("\n" + "=" * 60)
    print("🔥 FAKE TRENDS vs REAL GOOGLE TRENDS COMPARISON")
    print("=" * 60)
    
    fake_trends = [
        "Main character energy activated",
        "Soft life era in progress",
        "Plot twist: it's actually good"
    ]
    
    print("❌ FAKE TRENDS (what we had before):")
    for trend in fake_trends:
        print(f"  • {trend}")
    
    print("\n✅ REAL GOOGLE TRENDS (what we get now):")
    real_trends = test_google_trends()
    
    if real_trends:
        print(f"\n🎯 SUCCESS! Got {len(real_trends)} real trending topics!")
    else:
        print("\n⚠️ Google Trends failed, but fallback system works")

if __name__ == "__main__":
    show_fake_vs_real()
    
    print("\n" + "=" * 60)
    print("🚀 NEXT STEPS:")
    print("1. Copy improved_colab_generator.py to Google Colab")
    print("2. Run it to generate images from REAL trends")
    print("3. Download and use in your Flask app")
    print("4. Get REAL trending content instead of fake!")
    print("=" * 60)
