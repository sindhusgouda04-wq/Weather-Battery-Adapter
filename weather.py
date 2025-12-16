import requests
from config import API_KEY, CITY, BASE_URL

def get_weather_data():
    try:
        params = {
            "q": CITY,
            "appid": API_KEY,
            "units": "metric"
        }
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        # Check if keys exist
        if "main" not in data or "clouds" not in data or "weather" not in data:
            print("❌ Unexpected API response:", data)
            return {
                "temperature": 0,
                "cloudiness": 0,
                "humidity": 0,
                "weather": "unknown"
            }

        return {
            "temperature": data["main"]["temp"],
            "cloudiness": data["clouds"]["all"],
            "humidity": data["main"]["humidity"],
            "weather": data["weather"][0]["description"]
        }

    except Exception as e:
        print("❌ Error fetching weather data:", e)
        return {
            "temperature": 0,
            "cloudiness": 0,
            "humidity": 0,
            "weather": "unknown"
        }
