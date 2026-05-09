"""
src/display.py
───────────────
Handles all terminal output formatting.
Makes the output look clean and professional.
"""


def print_banner():
    """Print the application banner."""
    print("\n")
    print("╔══════════════════════════════════════════════════════════╗")
    print("║     🌦️   WEATHER FORECAST & ALERT APPLICATION  🌦️       ║")
    print("║         Python Course Project | GitHub Proof Work        ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()


def print_weather(weather: dict):
    """Print current weather in a formatted box."""
    city    = weather.get("city", "N/A")
    country = weather.get("country", "N/A")

    print(f"┌─── 🌍 CURRENT WEATHER — {city}, {country} {'─'*20}")
    print(f"│")
    print(f"│  🌡️  Temperature  : {weather.get('temperature')}°C  "
          f"(Feels like {weather.get('feels_like')}°C)")
    print(f"│  📊 Range        : {weather.get('temp_min')}°C — {weather.get('temp_max')}°C")
    print(f"│  ☁️  Condition    : {weather.get('description')}")
    print(f"│  💧 Humidity     : {weather.get('humidity')}%")
    print(f"│  💨 Wind Speed   : {weather.get('wind_speed')} m/s  "
          f"({weather.get('wind_speed', 0) * 3.6:.1f} km/h)")
    print(f"│  👁️  Visibility   : {weather.get('visibility')} km")
    print(f"│  🔵 Pressure     : {weather.get('pressure')} hPa")
    print(f"│  🌧️  Rain (1hr)   : {weather.get('rain_1h', 0)} mm")
    print(f"│  ⏱️  As of        : {weather.get('timestamp')}")
    print(f"└{'─'*55}")
    print()


def print_forecast(forecast: list):
    """Print 5-day forecast as a formatted table."""
    if not forecast:
        print("⚠️  No forecast data available.\n")
        return

    print("┌─── 📅 5-DAY FORECAST " + "─" * 35)
    print(f"│  {'Day':<10} {'Date':<12} {'Min':>5} {'Max':>5} {'Hum':>5} "
          f"{'Rain':>7} {'Wind':>8}  Condition")
    print("│  " + "─" * 60)

    for day in forecast:
        cond_emoji = {
            "Rain"        : "🌧️",
            "Thunderstorm": "⛈️",
            "Drizzle"     : "🌦️",
            "Clear"       : "☀️",
            "Clouds"      : "☁️",
            "Snow"        : "❄️",
            "Haze"        : "🌫️",
            "Mist"        : "🌫️",
        }.get(day.get("condition", ""), "🌡️")

        print(
            f"│  {day['day_name']:<10} {day['date']:<12} "
            f"{day['temp_min']:>4}° {day['temp_max']:>4}°  "
            f"{day['humidity']:>4}%  "
            f"{day['rain_mm']:>5}mm  "
            f"{day['wind_speed']:>5}m/s  "
            f"{cond_emoji} {day['condition']}"
        )

    print(f"└{'─'*55}")
    print()


def print_alerts(alerts: list):
    """Print alerts with color-coded severity."""
    SEVERITY_COLORS = {
        "LOW"      : "\033[92m",   # Green
        "MODERATE" : "\033[93m",   # Yellow
        "HIGH"     : "\033[91m",   # Red
        "EXTREME"  : "\033[95m",   # Magenta
    }
    RESET = "\033[0m"

    print("┌─── ⚠️  WEATHER ALERTS " + "─" * 35)

    if not alerts:
        print("│  ✅ No active alerts. Weather is safe.")
    else:
        for alert in alerts:
            sev   = alert.get("severity", "LOW")
            color = SEVERITY_COLORS.get(sev, "")
            icon  = alert.get("icon", "•")
            msg   = alert.get("message", "")

            print(f"│")
            print(f"│  {color}[{sev}]{RESET}")
            print(f"│  {icon} {msg}")

    print(f"└{'─'*55}")
    print()
