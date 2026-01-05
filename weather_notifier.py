import requests
import time
import os
from plyer import notification

# Constants
API_KEY = os.getenv("OPENWEATHER_API_KEY")
CITY = "New Delhi"
URL = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

def get_weather():
    if not API_KEY:
        print("Error: OPENWEATHER_API_KEY environment variable not set.")
        return

    try:
        response = requests.get(URL)
        data = response.json()
        
        if data.get("cod") == 200:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            
            # Trigger System Notification
            notification.notify(
                title=f"Weather Update: {CITY}",
                message=f"Temp: {temp}°C\nCondition: {desc.capitalize()}",
                app_icon=None,
                timeout=10
            )
            print(f"Notification sent for {CITY}: {temp}°C, {desc}")
        else:
            print(f"Error fetching weather: {data.get('message', 'Unknown error')}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    get_weather()