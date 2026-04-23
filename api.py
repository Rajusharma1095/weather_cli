"""
API Client for interacting with OpenWeatherMap.
"""
import requests
from config import API_KEY, API_BASE_URL

def get_current(city):
    """Fetch current weather data for a specific city."""
    url = f"{API_BASE_URL}/weather"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()

def get_forecast(city):
    """Fetch 5-day weather forecast data for a specific city."""
    url = f"{API_BASE_URL}/forecast"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "cnt": 40
    }
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()

def get_air_quality(lat, lon):
    """Fetch air quality data for specific coordinates."""
    url = f"{API_BASE_URL}/air_pollution"
    params = {
        "lat": lat,
        "lon": lon,
        "appid": API_KEY
    }
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()
