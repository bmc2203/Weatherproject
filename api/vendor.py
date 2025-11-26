import requests
import os
from cachetools import TTLCache
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
if not API_KEY:
    raise Exception("OPENWEATHER_API_KEY not found in .env")

# Cache setup: max 200 entries, 10 minutes TTL
CACHE_MAXSIZE = int(os.getenv("CACHE_MAXSIZE", 200))
CACHE_TTL = int(os.getenv("CACHE_TTL_SECONDS", 600))
cache = TTLCache(maxsize=CACHE_MAXSIZE, ttl=CACHE_TTL)


def fetch_current_weather(city: str):
    """
    Fetch current weather from OpenWeather API.
    Returns (data_dict, source), where source = 'cache' or 'vendor'
    """
    city_key = city.strip().lower()
    
    # Check cache first
    if city_key in cache:
        return cache[city_key], 'cache'

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
    except requests.RequestException as e:
        raise Exception(f"HTTP request failed: {str(e)}")

    # If vendor returns an error
    if int(data.get("cod", 500)) != 200:
        return data, 'vendor'

    # Save to cache
    cache[city_key] = data

    return data, 'vendor'
