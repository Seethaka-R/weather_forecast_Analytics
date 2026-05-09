"""
╔══════════════════════════════════════════════════════════════╗
║        Weather Forecast & Alert Application                  ║
║        Author  : Your Name                                   ║
║        Version : 1.0.0                                       ║
║        Mode    : API Mode + Simulation Mode                  ║
╚══════════════════════════════════════════════════════════════╝
"""

import os
import sys
import argparse
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Import our custom modules
from src.weather_fetcher import fetch_weather, fetch_forecast
from src.data_parser import parse_current_weather, parse_forecast
from src.alert_engine import check_alerts
from src.visualizer import plot_forecast
from src.report_generator import save_report
from src.simulator import run_simulation
from src.display import print_banner, print_weather, print_forecast, print_alerts


def main():
    """
    Main entry point for the Weather Forecast & Alert Application.
    Supports two modes:
      --mode api        → Fetches live data from OpenWeatherMap API
      --mode simulate   → Uses sample data (no API key needed)
    """
    print_banner()

    # ─── Argument Parser ───────────────────────────────────────
    parser = argparse.ArgumentParser(
        description="🌦️  Weather Forecast & Alert Application"
    )
    parser.add_argument(
        "--mode",
        choices=["api", "simulate"],
        default="simulate",
        help="Run mode: 'api' for live data, 'simulate' for demo mode (default: simulate)",
    )
    parser.add_argument(
        "--city",
        type=str,
        default=None,
        help="City name (e.g., --city London)",
    )
    args = parser.parse_args()

    # ─── Simulation Mode ───────────────────────────────────────
    if args.mode == "simulate":
        print("\n🧪 Running in SIMULATION MODE (no API key needed)\n")
        run_simulation()
        return

    # ─── API Mode ──────────────────────────────────────────────
    print("\n🌐 Running in LIVE API MODE\n")

    # Get API key from .env file
    API_KEY = os.getenv("OPENWEATHER_API_KEY")
    if not API_KEY:
        print("❌  ERROR: API key not found.")
        print("   Please create a .env file with: OPENWEATHER_API_KEY=your_key_here")
        print("   Or run simulation mode: python main.py --mode simulate")
        sys.exit(1)

    # Get city name
    city = args.city
    if not city:
        city = input("📍 Enter city name: ").strip()
        if not city:
            print("❌ City name cannot be empty.")
            sys.exit(1)

    print(f"\n🔍 Fetching weather data for: {city}\n")

    # ─── Step 1: Fetch Data ────────────────────────────────────
    current_raw = fetch_weather(city, API_KEY)
    forecast_raw = fetch_forecast(city, API_KEY)

    if not current_raw or not forecast_raw:
        print("❌ Failed to fetch weather data. Check city name or API key.")
        sys.exit(1)

    # ─── Step 2: Parse Data ────────────────────────────────────
    current_weather = parse_current_weather(current_raw)
    forecast_data = parse_forecast(forecast_raw)

    # ─── Step 3: Display Current Weather ──────────────────────
    print_weather(current_weather)

    # ─── Step 4: Display Forecast ──────────────────────────────
    print_forecast(forecast_data)

    # ─── Step 5: Check Alerts ──────────────────────────────────
    alerts = check_alerts(current_weather, forecast_data)
    print_alerts(alerts)

    # ─── Step 6: Visualize ─────────────────────────────────────
    plot_forecast(forecast_data, city)

    # ─── Step 7: Save Report ───────────────────────────────────
    save_report(current_weather, forecast_data, alerts, city)

    print("\n✅ Done! Check the 'outputs/' and 'reports/' folders.\n")


if __name__ == "__main__":
    main()
