# weather.py
# Handles fetching weather data from the OpenWeatherMap API

import requests
from config import API_KEY, BASE_URL

def get_weather(city: str):
    """Fetch weather data from OpenWeatherMap API."""
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    try:
        response = requests.get(BASE_URL, params=params, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        return None
