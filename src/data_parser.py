"""
src/data_parser.py
──────────────────
Parses raw JSON responses from OpenWeatherMap API
into clean Python dictionaries for easy use.
"""

from datetime import datetime


def parse_current_weather(raw: dict) -> dict:
    """
    Extract relevant fields from current weather API response.

    Args:
        raw : Raw JSON dict from OpenWeatherMap /weather endpoint

    Returns:
        Clean dict with formatted weather fields.
    """
    try:
        # Safely extract nested values using .get() to avoid KeyError
        weather = {
            "city"        : raw.get("name", "Unknown"),
            "country"     : raw.get("sys", {}).get("country", "N/A"),
            "temperature" : round(raw.get("main", {}).get("temp", 0), 1),
            "feels_like"  : round(raw.get("main", {}).get("feels_like", 0), 1),
            "temp_min"    : round(raw.get("main", {}).get("temp_min", 0), 1),
            "temp_max"    : round(raw.get("main", {}).get("temp_max", 0), 1),
            "humidity"    : raw.get("main", {}).get("humidity", 0),
            "pressure"    : raw.get("main", {}).get("pressure", 0),
            "wind_speed"  : round(raw.get("wind", {}).get("speed", 0), 1),
            "wind_degree" : raw.get("wind", {}).get("deg", 0),
            "visibility"  : raw.get("visibility", 0) // 1000,  # Convert m → km
            "condition"   : raw.get("weather", [{}])[0].get("main", "N/A"),
            "description" : raw.get("weather", [{}])[0].get("description", "N/A").title(),
            "clouds"      : raw.get("clouds", {}).get("all", 0),
            "rain_1h"     : raw.get("rain", {}).get("1h", 0),   # mm in last hour
            "timestamp"   : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        return weather

    except Exception as e:
        print(f"⚠️  Error parsing current weather: {e}")
        return {}


def parse_forecast(raw: dict) -> list:
    """
    Extract daily forecast summaries from forecast API response.
    Groups 3-hour intervals into day-level summaries.

    Args:
        raw : Raw JSON dict from OpenWeatherMap /forecast endpoint

    Returns:
        List of dicts, one per day (up to 5 days).
    """
    forecast_list = raw.get("list", [])
    daily = {}

    for item in forecast_list:
        # Convert Unix timestamp to readable date
        dt = datetime.fromtimestamp(item["dt"])
        date_str = dt.strftime("%Y-%m-%d")
        day_name = dt.strftime("%A")  # Monday, Tuesday, etc.

        if date_str not in daily:
            daily[date_str] = {
                "date"        : date_str,
                "day_name"    : day_name,
                "temps"       : [],
                "humidity"    : [],
                "wind_speeds" : [],
                "conditions"  : [],
                "rain"        : 0,
            }

        daily[date_str]["temps"].append(item["main"]["temp"])
        daily[date_str]["humidity"].append(item["main"]["humidity"])
        daily[date_str]["wind_speeds"].append(item["wind"]["speed"])
        daily[date_str]["conditions"].append(item["weather"][0]["main"])
        daily[date_str]["rain"] += item.get("rain", {}).get("3h", 0)

    # Summarize each day
    result = []
    for date_str, day in daily.items():
        result.append({
            "date"       : date_str,
            "day_name"   : day["day_name"],
            "temp_min"   : round(min(day["temps"]), 1),
            "temp_max"   : round(max(day["temps"]), 1),
            "temp_avg"   : round(sum(day["temps"]) / len(day["temps"]), 1),
            "humidity"   : round(sum(day["humidity"]) / len(day["humidity"]), 1),
            "wind_speed" : round(sum(day["wind_speeds"]) / len(day["wind_speeds"]), 1),
            "condition"  : max(set(day["conditions"]), key=day["conditions"].count),
            "rain_mm"    : round(day["rain"], 2),
        })

    return result[:5]  # Return max 5 days
