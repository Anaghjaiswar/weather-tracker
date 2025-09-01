import requests
from weather_module import Weather
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY=os.getenv("WEATHER_API_KEY")
BASE_URL = "http://api.weatherapi.com/v1/current.json"

def fetch_weather(city : str) -> Weather:
    try:
        params = {
            "key" : API_KEY,
            "q": city
        }
        
        # get response from the api
        response = requests.get(BASE_URL, params=params, timeout=5)
        
        response.raise_for_status()

        # convert reponse to json
        data = response.json()

        if "error" in data:
            raise ValueError(data["error"]["message"])
        
        current = data["current"]
        location = data["location"]

        weather = Weather(
            city=location["name"],
            temperature=current["temp_c"],
            condition=current["condition"]["text"],
            humidity=current["humidity"],
            wind_speed=current["wind_kph"],
            last_updated=current["last_updated"]
        )

        return weather

    except Exception as e:
        print(f"Error fetching weather for {city}: {e}")
        return None