import datetime
import requests
from bs4 import BeautifulSoup
import random

def get_contextual_trends():
    """
    Detects real-time contextual trends: weather, seasons, events, cricket, etc.
    """
    contextual_trends = []
    
    current_date = datetime.datetime.now()
    current_month = current_date.month
    current_day = current_date.day
    
    print("🌍 Checking contextual trends (weather, seasons, events)...")
    
    # Weather and Climate Trends
    try:
        # Check for weather-related news
        weather_keywords = ['rain', 'monsoon', 'heat wave', 'cyclone', 'weather', 'temperature', 'humidity']
        
        # Try to get weather-related news from Indian sources
        news_urls = [
            'https://feeds.feedburner.com/ndtvnews-top-stories',
            'https://timesofindia.indiatimes.com/rssfeedstopstories.cms'
        ]
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        for url in news_urls:
            try:
                response = requests.get(url, headers=headers, timeout=10)
                if response.status_code == 200:
                    soup = BeautifulSoup(response.content, 'xml')
                    items = soup.find_all('item')[:10]
                    
                    for item in items:
                        title = item.find('title')
                        if title:
                            headline = title.get_text(strip=True).lower()
                            
                            # Check for weather patterns
                            if any(keyword in headline for keyword in weather_keywords):
                                if 'rain' in headline or 'monsoon' in headline:
                                    contextual_trends.append("Monsoon vibes hitting different")
                                    contextual_trends.append("Rainy day comfort food cravings")
                                elif 'heat' in headline or 'temperature' in headline:
                                    contextual_trends.append("Summer heat wave survival mode")
                                    contextual_trends.append("Cooling food trends in this heat")
                                
                                print(f"Weather trend detected: {headline[:50]}")
                                break
                                
                if contextual_trends:
                    break
                    
            except Exception as e:
                print(f"Error checking weather news: {e}")
                continue
                
    except Exception as e:
        print(f"Weather trend detection error: {e}")
    
    # Seasonal and Calendar-based Trends
    seasonal_trends = []
    
    # Monsoon Season (June-September)
    if current_month in [6, 7, 8, 9]:
        seasonal_trends.extend([
            "Monsoon mood activated",
            "Rainy day food therapy",
            "Chai and pakoda weather",
            "Indoor cozy vibes only",
            "Monsoon playlist ready"
        ])
    
    # Winter Season (December-February)
    elif current_month in [12, 1, 2]:
        seasonal_trends.extend([
            "Winter comfort food era",
            "Cozy blanket and food vibes",
            "Hot food cold weather combo",
            "Winter glow up with warm meals",
            "Seasonal depression who? We have food"
        ])
    
    # Summer Season (March-May)
    elif current_month in [3, 4, 5]:
        seasonal_trends.extend([
            "Summer heat survival guide",
            "Cool food hot weather vibes",
            "Ice cream for breakfast normalized",
            "Beating the heat one meal at a time",
            "Summer body vs summer food dilemma"
        ])
    
    # Festival and Event-based Trends
    festival_trends = []
    
    # Diwali Season (October-November)
    if current_month in [10, 11]:
        festival_trends.extend([
            "Diwali prep mode activated",
            "Festival food goals loading",
            "Sweet tooth season officially here",
            "Celebration calories don't count",
            "Traditional meets trendy vibes"
        ])
    
    # Wedding Season (November-February)
    if current_month in [11, 12, 1, 2]:
        festival_trends.extend([
            "Wedding season food FOMO",
            "Shaadi ka khana hits different",
            "Marriage season appetite activated",
            "Wedding guest food strategy",
            "Celebration food overload mode"
        ])
    
    # School/College Season
    if current_month in [6, 7]:  # School reopening
        seasonal_trends.extend([
            "Back to school food nostalgia",
            "Tiffin box memories activated",
            "Student budget meal planning",
            "Hostel food vs home food debate",
            "Academic year fuel requirements"
        ])
    elif current_month in [3, 4]:  # Exam season
        seasonal_trends.extend([
            "Exam stress eating activated",
            "Study fuel requirements urgent",
            "Midnight study session snacks",
            "Brain food recommendations needed",
            "Academic pressure comfort meals"
        ])
    
    # Cricket Season Trends
    try:
        # Check for cricket-related news
        cricket_keywords = ['cricket', 'ipl', 'world cup', 'match', 'india vs', 'rohit', 'virat', 'dhoni']
        
        for url in news_urls:
            try:
                response = requests.get(url, headers=headers, timeout=10)
                if response.status_code == 200:
                    soup = BeautifulSoup(response.content, 'xml')
                    items = soup.find_all('item')[:10]
                    
                    for item in items:
                        title = item.find('title')
                        if title:
                            headline = title.get_text(strip=True).lower()
                            
                            if any(keyword in headline for keyword in cricket_keywords):
                                festival_trends.extend([
                                    "Cricket match food ritual activated",
                                    "Match day snack preparation mode",
                                    "Team India support meal planning",
                                    "Cricket fever food cravings",
                                    "Victory celebration food ready"
                                ])
                                print(f"Cricket trend detected: {headline[:50]}")
                                break
                                
                if any("cricket" in trend.lower() for trend in festival_trends):
                    break
                    
            except Exception as e:
                continue
                
    except Exception as e:
        print(f"Cricket trend detection error: {e}")
    
    # Combine all contextual trends
    all_contextual = seasonal_trends + festival_trends
    
    # Select relevant contextual trends
    if all_contextual:
        selected_contextual = random.sample(all_contextual, min(3, len(all_contextual)))
        contextual_trends.extend(selected_contextual)
    
    # Remove duplicates and return
    unique_trends = list(dict.fromkeys(contextual_trends))
    print(f"🌍 Contextual trends found: {unique_trends[:3]}")
    
    return unique_trends[:3]  # Return top 3 contextual trends

if __name__ == "__main__":
    print("Testing Contextual Trend Detection...")
    print("="*50)
    
    trends = get_contextual_trends()
    
    print("\n" + "="*50)
    print("CONTEXTUAL TRENDS DETECTED:")
    for i, trend in enumerate(trends, 1):
        print(f"{i}. {trend}")
    
    print(f"\nCurrent Month: {datetime.datetime.now().strftime('%B')}")
    print(f"Season: {datetime.datetime.now().month}")
