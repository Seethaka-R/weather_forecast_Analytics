"""
src/simulator.py
─────────────────
Simulates the complete weather alert workflow
WITHOUT requiring any API key.

Uses hardcoded sample data for multiple cities.
Perfect for:
  - Demos and testing
  - Students without API key
  - Offline presentations
  - GitHub proof of work
"""

from src.alert_engine import check_alerts
from src.visualizer import plot_forecast
from src.report_generator import save_report
from src.display import print_weather, print_forecast, print_alerts


# ─── Sample City Data ─────────────────────────────────────────
SAMPLE_CITIES = {
    "Mumbai": {
        "current": {
            "city"        : "Mumbai",
            "country"     : "IN",
            "temperature" : 34.5,
            "feels_like"  : 41.2,
            "temp_min"    : 29.0,
            "temp_max"    : 36.8,
            "humidity"    : 88,
            "pressure"    : 1006,
            "wind_speed"  : 7.2,
            "wind_degree" : 220,
            "visibility"  : 3,
            "condition"   : "Rain",
            "description" : "Heavy Intensity Rain",
            "clouds"      : 90,
            "rain_1h"     : 14.5,
            "timestamp"   : "2025-06-15 14:30:00",
        },
        "forecast": [
            {"date": "2025-06-15", "day_name": "Sunday",    "temp_min": 28, "temp_max": 36, "temp_avg": 32, "humidity": 88, "wind_speed": 7.2, "condition": "Rain",          "rain_mm": 14.5},
            {"date": "2025-06-16", "day_name": "Monday",    "temp_min": 27, "temp_max": 33, "temp_avg": 30, "humidity": 91, "wind_speed": 8.1, "condition": "Thunderstorm",   "rain_mm": 22.0},
            {"date": "2025-06-17", "day_name": "Tuesday",   "temp_min": 26, "temp_max": 30, "temp_avg": 28, "humidity": 85, "wind_speed": 6.5, "condition": "Drizzle",        "rain_mm": 8.2},
            {"date": "2025-06-18", "day_name": "Wednesday", "temp_min": 28, "temp_max": 34, "temp_avg": 31, "humidity": 80, "wind_speed": 5.8, "condition": "Clouds",         "rain_mm": 2.0},
            {"date": "2025-06-19", "day_name": "Thursday",  "temp_min": 29, "temp_max": 37, "temp_avg": 33, "humidity": 82, "wind_speed": 6.0, "condition": "Rain",           "rain_mm": 6.8},
        ],
    },
    "Delhi": {
        "current": {
            "city"        : "Delhi",
            "country"     : "IN",
            "temperature" : 42.8,
            "feels_like"  : 46.5,
            "temp_min"    : 38.0,
            "temp_max"    : 44.2,
            "humidity"    : 22,
            "pressure"    : 994,
            "wind_speed"  : 12.5,
            "wind_degree" : 290,
            "visibility"  : 4,
            "condition"   : "Haze",
            "description" : "Haze With Dust",
            "clouds"      : 10,
            "rain_1h"     : 0,
            "timestamp"   : "2025-06-15 14:30:00",
        },
        "forecast": [
            {"date": "2025-06-15", "day_name": "Sunday",    "temp_min": 38, "temp_max": 44, "temp_avg": 41, "humidity": 22, "wind_speed": 12.5, "condition": "Haze",   "rain_mm": 0},
            {"date": "2025-06-16", "day_name": "Monday",    "temp_min": 37, "temp_max": 45, "temp_avg": 41, "humidity": 18, "wind_speed": 15.0, "condition": "Clear",  "rain_mm": 0},
            {"date": "2025-06-17", "day_name": "Tuesday",   "temp_min": 35, "temp_max": 43, "temp_avg": 39, "humidity": 30, "wind_speed": 10.2, "condition": "Clouds", "rain_mm": 1.0},
            {"date": "2025-06-18", "day_name": "Wednesday", "temp_min": 33, "temp_max": 40, "temp_avg": 37, "humidity": 45, "wind_speed": 8.0,  "condition": "Rain",   "rain_mm": 5.5},
            {"date": "2025-06-19", "day_name": "Thursday",  "temp_min": 32, "temp_max": 39, "temp_avg": 35, "humidity": 55, "wind_speed": 7.5,  "condition": "Rain",   "rain_mm": 10.0},
        ],
    },
    "London": {
        "current": {
            "city"        : "London",
            "country"     : "GB",
            "temperature" : 12.3,
            "feels_like"  : 9.8,
            "temp_min"    : 9.0,
            "temp_max"    : 14.5,
            "humidity"    : 76,
            "pressure"    : 1013,
            "wind_speed"  : 5.1,
            "wind_degree" : 180,
            "visibility"  : 8,
            "condition"   : "Clouds",
            "description" : "Overcast Clouds",
            "clouds"      : 95,
            "rain_1h"     : 0.5,
            "timestamp"   : "2025-06-15 10:00:00",
        },
        "forecast": [
            {"date": "2025-06-15", "day_name": "Sunday",    "temp_min": 9,  "temp_max": 14, "temp_avg": 12, "humidity": 76, "wind_speed": 5.1, "condition": "Clouds", "rain_mm": 0.5},
            {"date": "2025-06-16", "day_name": "Monday",    "temp_min": 8,  "temp_max": 13, "temp_avg": 10, "humidity": 82, "wind_speed": 6.5, "condition": "Rain",   "rain_mm": 4.0},
            {"date": "2025-06-17", "day_name": "Tuesday",   "temp_min": 7,  "temp_max": 12, "temp_avg": 10, "humidity": 80, "wind_speed": 7.0, "condition": "Rain",   "rain_mm": 6.5},
            {"date": "2025-06-18", "day_name": "Wednesday", "temp_min": 10, "temp_max": 15, "temp_avg": 13, "humidity": 70, "wind_speed": 4.5, "condition": "Clouds", "rain_mm": 0.0},
            {"date": "2025-06-19", "day_name": "Thursday",  "temp_min": 11, "temp_max": 16, "temp_avg": 14, "humidity": 65, "wind_speed": 4.0, "condition": "Clear",  "rain_mm": 0.0},
        ],
    },
}


def run_simulation():
    """
    Run a complete demo of the weather alert system
    using sample data for Mumbai, Delhi, and London.
    """
    print("=" * 60)
    print("  🌍 WEATHER ALERT SYSTEM — SIMULATION MODE")
    print("  Simulating cities: Mumbai | Delhi | London")
    print("=" * 60)

    for city_name, city_data in SAMPLE_CITIES.items():
        print(f"\n{'─'*60}")
        print(f"  📍 Processing: {city_name}")
        print(f"{'─'*60}\n")

        current  = city_data["current"]
        forecast = city_data["forecast"]

        # Step 1: Display current weather
        print_weather(current)

        # Step 2: Display forecast
        print_forecast(forecast)

        # Step 3: Check and display alerts
        alerts = check_alerts(current, forecast)
        print_alerts(alerts)

        # Step 4: Generate visualization
        plot_forecast(forecast, city_name)

        # Step 5: Save report
        save_report(current, forecast, alerts, city_name)

        print(f"\n✅ {city_name} — Complete\n")

    print("\n" + "=" * 60)
    print("  🎉 SIMULATION COMPLETE")
    print("  Check outputs/ for charts and reports/ for CSV files")
    print("=" * 60 + "\n")
