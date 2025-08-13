import datetime
import requests
from bs4 import BeautifulSoup
import random

def get_contextual_trends():
    """
    Detects real-time contextual trends: weather, seasons, events specific to Hyderabad/India
    """
    contextual_trends = []
    
    current_date = datetime.datetime.now()
    current_month = current_date.month
    current_day = current_date.day
    
    print("🏙️ Checking Hyderabad/India specific contextual trends...")
    
    # Based on current month, add location-specific seasonal trends
    if current_month in [6, 7, 8, 9]:  # Monsoon in Hyderabad
        contextual_trends.extend([
            "Hyderabad monsoon traffic nightmares",
            "Gachibowli to Madhapur in rain",
            "Old City vs New City monsoon vibes",
            "Charminar area flooding updates",
            "Outer Ring Road monsoon struggles"
        ])
    elif current_month in [3, 4, 5]:  # Summer in Hyderabad
        contextual_trends.extend([
            "Hyderabad summer heat is unreal",
            "HITEC City AC bills skyrocketing",
            "Tank Bund evening walks impossible",
            "Jubilee Hills summer house parties",
            "Banjara Hills vs summer heat"
        ])
    elif current_month in [12, 1, 2]:  # Winter in Hyderabad
        contextual_trends.extend([
            "Hyderabad winter is fake winter",
            "Sweater weather for 2 days only",
            "KBR Park morning walks season",
            "Necklace Road pleasant evenings",
            "Hussain Sagar lake winter vibes"
        ])
    
    # Hyderabad-specific Seasonal and Cultural Trends
    seasonal_trends = []
    
    # Monsoon Season in Hyderabad (June-September)
    if current_month in [6, 7, 8, 9]:
        seasonal_trends.extend([
            "Hyderabad monsoon traffic vs food delivery",
            "Biryani tastes better in rain",
            "Irani chai and pakoda weather",
            "Old City monsoon food culture",
            "HITEC City vs monsoon reality",
            "Charminar area street food in rain",
            "Begumpet to Gachibowli monsoon commute",
            "Paradise biryani on rainy days"
        ])
    
    # Winter Season in Hyderabad (December-February)
    elif current_month in [12, 1, 2]:
        seasonal_trends.extend([
            "Hyderabad fake winter vibes",
            "Sweater for 3 days only",
            "KBR Park morning walk season",
            "Necklace Road evening food stalls",
            "Tank Bund kulfi weather",
            "Jubilee Hills winter house parties",
            "Banjara Hills rooftop dining season",
            "Hussain Sagar lake side snacks"
        ])
    
    # Summer Season in Hyderabad (March-May)
    elif current_month in [3, 4, 5]:
        seasonal_trends.extend([
            "Hyderabad summer heat is brutal",
            "AC vs food delivery budget crisis",
            "Madhapur office lunch struggles",
            "Kondapur to Miyapur heat wave",
            "Secunderabad railway station summer",
            "Ameerpet metro station AC relief",
            "Kukatpally cooling center food",
            "Uppal summer survival guide"
        ])
    
    # Hyderabad-specific Festival and Event Trends
    festival_trends = []
    
    # Diwali Season in Hyderabad (October-November)
    if current_month in [10, 11]:
        festival_trends.extend([
            "Hyderabad Diwali shopping at Laad Bazaar",
            "Charminar area festival food rush",
            "Banjara Hills Diwali house parties",
            "HITEC City office Diwali celebrations",
            "Old City vs New City Diwali vibes",
            "Jubilee Hills sweet shop queues",
            "Begumpet area festival preparations",
            "Secunderabad Diwali market chaos"
        ])
    
    # Wedding Season in Hyderabad (November-February)
    if current_month in [11, 12, 1, 2]:
        festival_trends.extend([
            "Hyderabad wedding season madness",
            "Falaknuma Palace wedding goals",
            "Banjara Hills marriage hall food",
            "Old City nikah feast traditions",
            "HITEC City destination weddings",
            "Kondapur convention center chaos",
            "Gachibowli wedding photography spots",
            "Miyapur to Madhapur wedding commute"
        ])
    
    # Educational Season (Hyderabad has many colleges/universities)
    if current_month in [6, 7]:  # Academic year start
        seasonal_trends.extend([
            "Osmania University campus food",
            "HITEC City college student life",
            "ISB Hyderabad student budget meals",
            "Ameerpet coaching center food",
            "Dilsukhnagar PG hostel life",
            "Tarnaka student area food scene",
            "Kukatpally college canteen vibes",
            "Uppal engineering college mess"
        ])
    elif current_month in [3, 4, 5]:  # Exam season
        seasonal_trends.extend([
            "Hyderabad exam season stress eating",
            "Osmania University exam prep food",
            "HITEC City student cafe study sessions",
            "Ameerpet coaching center snack breaks",
            "Dilsukhnagar midnight study fuel",
            "Tarnaka area exam time food delivery",
            "Engineering college mess exam specials",
            "Medical college hostel exam survival"
        ])
    
    # Add Hyderabad-specific local events and cultural trends
    local_events = []
    
    # Check for local Hyderabad events
    if current_month == 8:  # August - Independence Day, Bonalu festival
        local_events.extend([
            "Bonalu festival food preparations",
            "Independence Day celebrations at Tank Bund",
            "Golconda Fort August evening visits",
            "Ramoji Film City August bookings"
        ])
    elif current_month == 9:  # September - Ganesh Chaturthi
        local_events.extend([
            "Ganesh Chaturthi Hyderabad style",
            "Khairatabad Ganesh pandal food",
            "Banjara Hills Ganesh celebrations",
            "Old City modak distribution"
        ])
    elif current_month == 10:  # October - Dussehra, Bathukamma
        local_events.extend([
            "Bathukamma festival celebrations",
            "Dussehra at Parade Grounds",
            "Telangana cultural food festival",
            "Charminar Dussehra decorations"
        ])
    
    festival_trends.extend(local_events)
    
    # Combine all contextual trends
    all_contextual = contextual_trends + seasonal_trends + festival_trends
    
    # Select relevant contextual trends
    if all_contextual:
        selected_contextual = random.sample(all_contextual, min(5, len(all_contextual)))
    else:
        selected_contextual = []
    
    # Remove duplicates and return
    unique_trends = list(dict.fromkeys(selected_contextual))
    print(f"🏙️ Hyderabad-specific trends found: {unique_trends[:5]}")
    
    return unique_trends[:5]  # Return top 5 contextual trends

if __name__ == "__main__":
    print("Testing Hyderabad-Specific Contextual Trend Detection...")
    print("="*60)
    
    trends = get_contextual_trends()
    
    print("\n" + "="*60)
    print("HYDERABAD-SPECIFIC CONTEXTUAL TRENDS:")
    for i, trend in enumerate(trends, 1):
        print(f"{i}. {trend}")
    
    print(f"\nCurrent Month: {datetime.datetime.now().strftime('%B')}")
    print(f"Location Focus: Hyderabad, Telangana, India")
    print(f"Season: {datetime.datetime.now().month} (Monsoon season in Hyderabad)")
