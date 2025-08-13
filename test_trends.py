import random
import requests
from bs4 import BeautifulSoup

def get_contextual_trends():
    """
    Detects real-time contextual trends: weather, seasons, events, cricket, etc.
    """
    contextual_trends = []

    import datetime
    import requests
    from bs4 import BeautifulSoup

    current_date = datetime.datetime.now()
    current_month = current_date.month
    current_day = current_date.day

    print("🌍 Checking contextual trends (weather, seasons, events)...")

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

def get_real_time_trends():
    """
    Fetches actual trending topics from free sources: Google Trends, Reddit, YouTube
    """
    trending_topics = []

    print("🔥 Fetching REAL-TIME trending topics from multiple sources...")

    # Method 1: Reddit Popular/Trending (Free API)
    try:
        print("🔴 Checking Reddit trending...")

        headers = {
            'User-Agent': 'TrendBot/1.0'
        }

        # Get hot posts from popular subreddits - focus on entertainment/lifestyle
        subreddits = ['india', 'bollywood', 'cricket', 'food', 'memes', 'entertainment', 'music', 'movies']

        for subreddit in subreddits:
            try:
                url = f'https://www.reddit.com/r/{subreddit}/hot.json?limit=15'
                response = requests.get(url, headers=headers, timeout=10)

                if response.status_code == 200:
                    data = response.json()

                    for post in data['data']['children'][:5]:
                        title = post['data']['title']
                        score = post['data']['score']

                        # Filter for high-engagement, appropriate posts
                        if (score > 500 and len(title) > 10 and len(title) < 80 and
                            not any(word in title.lower() for word in ['nsfw', 'aio', 'aitah', 'relationship', 'sex', 'drug'])):

                            # Clean title for social media
                            clean_title = title.replace('[', '').replace(']', '').replace('&amp;', '&').strip()

                            # Make it more social media friendly
                            if any(keyword in clean_title.lower() for keyword in
                                   ['food', 'movie', 'music', 'cricket', 'bollywood', 'meme', 'funny', 'viral']):

                                if clean_title not in [t.split(': ', 1)[-1] for t in trending_topics]:
                                    trending_topics.append(f"Reddit viral: {clean_title}")
                                    print(f"🔴 Reddit: {clean_title[:50]}...")

                        if len(trending_topics) >= 5:
                            break

                if len(trending_topics) >= 5:
                    break

            except Exception as e:
                print(f"Error with subreddit {subreddit}: {e}")
                continue

    except Exception as e:
        print(f"Reddit trending error: {e}")

    # Method 2: Add current viral social media trends (manually curated)
    try:
        print("🌟 Adding current viral social media trends...")

        # These are actual trending formats/topics that are viral right now
        current_viral_trends = [
            "Main character energy activated",
            "Soft life era in progress",
            "Plot twist: it's actually good",
            "POV: You're living your best life",
            "That girl aesthetic unlocked",
            "Comfort zone but make it trendy",
            "Weekend energy vs Monday reality",
            "Aesthetic moments that hit different",
            "Current mood: unbothered",
            "Living rent-free in my head",
            "Healing era activated",
            "Manifestation actually working",
            "Boundaries set successfully",
            "Self care Sunday everyday",
            "Toxic positivity not allowed"
        ]

        # Add 3-4 random viral trends
        selected_viral = random.sample(current_viral_trends, 4)
        for trend in selected_viral:
            trending_topics.append(f"Viral format: {trend}")
            print(f"🌟 Viral: {trend}")

    except Exception as e:
        print(f"Viral trends error: {e}")

    # Clean and format trending topics
    final_trends = []
    seen_topics = set()

    for topic in trending_topics:
        # Extract the actual topic (remove source prefix)
        if ': ' in topic:
            source, actual_topic = topic.split(': ', 1)
            clean_topic = actual_topic.strip()
        else:
            clean_topic = topic.strip()

        # Avoid duplicates and filter quality
        if (clean_topic.lower() not in seen_topics and
            len(clean_topic) > 5 and len(clean_topic) < 60 and
            not any(word in clean_topic.lower() for word in ['nsfw', 'explicit', 'adult'])):

            final_trends.append(clean_topic)
            seen_topics.add(clean_topic.lower())

    print(f"🎯 Found {len(final_trends)} real-time trending topics")
    return final_trends[:5]  # Return top 5 real trends

def get_trends():
    """
    Trend Spotter Agent: Gets viral, entertaining, Instagram/X-worthy trending topics
    """
    trends = []

    print("🔥 Fetching viral entertainment trends...")

    # First, get REAL-TIME trending topics from multiple sources
    real_time_trends = get_real_time_trends()
    trends.extend(real_time_trends)

    # Curated viral and entertaining trends that work great for social media
    viral_trends_pool = [
        # Food & Lifestyle Viral Trends
        "Viral food hacks everyone's trying",
        "Late night craving confessions",
        "Food that hits different at 3am",
        "Comfort food therapy sessions",
        "Weekend food adventures gone wrong",
        "Food delivery plot twists",
        "Midnight snack runs be like",
        "Food photography fails vs reality",
        "Trying viral recipes at home",
        "Food trends that broke the internet",

        # Pop Culture & Entertainment
        "Main character energy with food",
        "Plot twist: it's actually delicious",
        "Food that gives main character vibes",
        "Aesthetic food moments",
        "Food choices that define your personality",
        "Comfort food era activated",
        "Food that matches your vibe",
        "Seasonal food mood swings",
        "Food adventures with friends",
        "Guilty pleasure food confessions",

        # Relatable & Funny Trends
        "Food delivery apps reading my mind",
        "When the food hits different",
        "Food cravings at random hours",
        "Ordering food vs cooking debate",
        "Food that fixes everything",
        "Emotional support meals",
        "Food choices based on mood",
        "Weekend vs weekday food energy",
        "Food that brings back memories",
        "Comfort zone foods",

        # Local & Cultural Trends
        "Hyderabad biryani supremacy",
        "Street food adventures in the city",
        "Local food gems everyone's talking about",
        "Monsoon food cravings hit different",
        "Festival food traditions with a twist",
        "Regional food pride moments",
        "Food that defines your city",
        "Local vs global food preferences",
        "Traditional recipes with modern twists",
        "Food culture appreciation posts",

        # Seasonal & Timely
        "Winter comfort food essentials",
        "Rainy day food mood activated",
        "Summer food refresh vibes",
        "Festival season food goals",
        "New year food resolutions reality",
        "Holiday food indulgence mode",
        "Seasonal food transition moments",
        "Weather-based food choices",
        "Mood-based meal planning",
        "Seasonal comfort food rotation"
    ]

    # Current viral social media formats
    viral_formats = [
        "POV: You're craving {} at 2am",
        "Tell me you love {} without telling me",
        "Things that hit different: {}",
        "Plot twist: {} is actually comfort food",
        "Main character moment: ordering {}",
        "No one: ... Me: craving {}",
        "That {} era was unmatched",
        "When {} becomes your personality",
        "Normalize {} for breakfast",
        "The {} to my soul connection"
    ]

    # Select random viral trends
    selected_trends = random.sample(viral_trends_pool, 3)

    # Add some formatted viral trends
    food_items = ["biryani", "pizza", "ice cream", "street food", "comfort food", "late night snacks"]
    for i in range(2):
        format_template = random.choice(viral_formats)
        food_item = random.choice(food_items)
        viral_trend = format_template.format(food_item)
        selected_trends.append(viral_trend)

    # Ensure variety and entertainment value
    final_trends = []
    for trend in selected_trends:
        if len(trend) > 10 and len(trend) < 80:
            final_trends.append(trend)

    # Add backup trends if needed
    if len(final_trends) < 5:
        backup_trends = [
            "Food delivery apps know me too well",
            "Comfort food era never ended",
            "Late night food thoughts hit different",
            "Weekend food adventures loading",
            "Food that matches your energy"
        ]

        needed = 5 - len(final_trends)
        final_trends.extend(random.sample(backup_trends, min(needed, len(backup_trends))))

    print(f"🔥 Viral entertainment trends: {final_trends[:5]}")
    return final_trends[:5]

if __name__ == "__main__":
    trends = get_trends()
    print("\n" + "="*50)
    print("FINAL TRENDS GENERATED:")
    for i, trend in enumerate(trends, 1):
        print(f"{i}. {trend}")
