"""
src/weather_fetcher.py
─────────────────────
Handles all API requests to OpenWeatherMap.
Two functions:
  fetch_weather()   → current weather for a city
  fetch_forecast()  → 5-day / 3-hour forecast for a city
"""

import requests


# OpenWeatherMap base URLs
BASE_URL_CURRENT  = "https://api.openweathermap.org/data/2.5/weather"
BASE_URL_FORECAST = "https://api.openweathermap.org/data/2.5/forecast"


def fetch_weather(city: str, api_key: str) -> dict | None:
    """
    Fetch current weather for a given city.

    Args:
        city    : Name of the city (e.g., "London")
        api_key : Your OpenWeatherMap API key

    Returns:
        JSON dict with weather data, or None if failed.
    """
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric",   # Celsius
        "lang": "en",
    }

    try:
        response = requests.get(BASE_URL_CURRENT, params=params, timeout=10)

        # Check for HTTP errors (404, 401, etc.)
        if response.status_code == 404:
            print(f"❌ City '{city}' not found. Please check the spelling.")
            return None
        if response.status_code == 401:
            print("❌ Invalid API key. Please check your .env file.")
            return None

        response.raise_for_status()
        return response.json()

    except requests.exceptions.ConnectionError:
        print("❌ No internet connection. Try simulation mode: --mode simulate")
        return None
    except requests.exceptions.Timeout:
        print("❌ Request timed out. Please try again.")
        return None
    except requests.exceptions.RequestException as e:
        print(f"❌ API request failed: {e}")
        return None


def fetch_forecast(city: str, api_key: str) -> dict | None:
    """
    Fetch 5-day forecast (every 3 hours) for a given city.

    Args:
        city    : Name of the city
        api_key : Your OpenWeatherMap API key

    Returns:
        JSON dict with forecast data, or None if failed.
    """
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric",
        "cnt": 40,           # 40 time points = 5 days × 8 slots/day
    }

    try:
        response = requests.get(BASE_URL_FORECAST, params=params, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        print(f"❌ Forecast fetch failed: {e}")
        return None
