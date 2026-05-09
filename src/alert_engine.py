"""
src/alert_engine.py
────────────────────
Core alert logic for the Weather Forecast & Alert Application.

Alert types supported:
  🌡️  High Temperature Alert  (> 38°C)
  🥶  Low Temperature Alert   (< 5°C)
  💧  High Humidity Alert     (> 85%)
  🌧️  Heavy Rain Alert        (rain > 10mm)
  💨  Strong Wind Alert       (wind > 50 km/h)
  ⛈️  Storm Alert             (condition: Thunderstorm)
  🌫️  Low Visibility Alert    (visibility < 1 km)
  🌪️  Extreme Weather Alert   (multiple bad conditions)
"""

# ─── Configurable Thresholds ──────────────────────────────────
THRESHOLDS = {
    "temp_high"       : 38.0,    # °C — triggers heat alert
    "temp_low"        : 5.0,     # °C — triggers cold alert
    "humidity_high"   : 85,      # %  — triggers humidity alert
    "rain_heavy"      : 10.0,    # mm — triggers rain alert
    "wind_strong"     : 50.0,    # km/h (≈13.9 m/s)
    "visibility_low"  : 1,       # km
}

# Emoji map for display
ALERT_ICONS = {
    "HEAT"        : "🌡️ ",
    "COLD"        : "🥶",
    "HUMIDITY"    : "💧",
    "RAIN"        : "🌧️ ",
    "WIND"        : "💨",
    "STORM"       : "⛈️ ",
    "FOG"         : "🌫️ ",
    "EXTREME"     : "🚨",
    "CLEAR"       : "✅",
}

SEVERITY = {
    "LOW"      : "⚪ LOW",
    "MODERATE" : "🟡 MODERATE",
    "HIGH"     : "🔴 HIGH",
    "EXTREME"  : "🚨 EXTREME",
}


def check_alerts(current: dict, forecast: list) -> list:
    """
    Analyze current weather and forecast data.
    Return a list of alert dicts sorted by severity.

    Args:
        current  : Parsed current weather dict
        forecast : List of parsed daily forecast dicts

    Returns:
        List of alert dicts with keys: type, icon, message, severity
    """
    alerts = []

    # ── Current Weather Checks ────────────────────────────────

    # 1. High Temperature
    temp = current.get("temperature", 0)
    if temp > THRESHOLDS["temp_high"]:
        alerts.append({
            "type"     : "HEAT",
            "icon"     : ALERT_ICONS["HEAT"],
            "message"  : f"High temperature alert: {temp}°C (threshold: {THRESHOLDS['temp_high']}°C). "
                         f"Stay hydrated, avoid outdoor exposure.",
            "severity" : "EXTREME" if temp > 42 else "HIGH",
            "value"    : temp,
        })

    # 2. Low Temperature
    elif temp < THRESHOLDS["temp_low"]:
        alerts.append({
            "type"     : "COLD",
            "icon"     : ALERT_ICONS["COLD"],
            "message"  : f"Low temperature alert: {temp}°C (threshold: {THRESHOLDS['temp_low']}°C). "
                         f"Risk of frost. Wear warm clothing.",
            "severity" : "HIGH" if temp < 0 else "MODERATE",
            "value"    : temp,
        })

    # 3. Humidity
    humidity = current.get("humidity", 0)
    if humidity > THRESHOLDS["humidity_high"]:
        alerts.append({
            "type"     : "HUMIDITY",
            "icon"     : ALERT_ICONS["HUMIDITY"],
            "message"  : f"High humidity alert: {humidity}% (threshold: {THRESHOLDS['humidity_high']}%). "
                         f"Discomfort likely. Stay in cooler areas.",
            "severity" : "MODERATE",
            "value"    : humidity,
        })

    # 4. Rain
    rain_1h = current.get("rain_1h", 0)
    if rain_1h > THRESHOLDS["rain_heavy"]:
        alerts.append({
            "type"     : "RAIN",
            "icon"     : ALERT_ICONS["RAIN"],
            "message"  : f"Heavy rain alert: {rain_1h}mm/hr (threshold: {THRESHOLDS['rain_heavy']}mm). "
                         f"Flooding possible. Avoid low-lying areas.",
            "severity" : "HIGH",
            "value"    : rain_1h,
        })

    # 5. Wind
    wind_speed_kmh = current.get("wind_speed", 0) * 3.6   # m/s → km/h
    if wind_speed_kmh > THRESHOLDS["wind_strong"]:
        alerts.append({
            "type"     : "WIND",
            "icon"     : ALERT_ICONS["WIND"],
            "message"  : f"Strong wind alert: {wind_speed_kmh:.1f} km/h (threshold: {THRESHOLDS['wind_strong']} km/h). "
                         f"Secure outdoor objects. Avoid driving.",
            "severity" : "EXTREME" if wind_speed_kmh > 90 else "HIGH",
            "value"    : wind_speed_kmh,
        })

    # 6. Storm
    condition = current.get("condition", "")
    if condition in ["Thunderstorm", "Squall", "Tornado"]:
        alerts.append({
            "type"     : "STORM",
            "icon"     : ALERT_ICONS["STORM"],
            "message"  : f"Severe weather alert: {condition} detected. "
                         f"Stay indoors. Avoid travel.",
            "severity" : "EXTREME",
            "value"    : condition,
        })

    # 7. Low Visibility
    visibility = current.get("visibility", 10)
    if visibility < THRESHOLDS["visibility_low"]:
        alerts.append({
            "type"     : "FOG",
            "icon"     : ALERT_ICONS["FOG"],
            "message"  : f"Low visibility alert: {visibility} km (threshold: {THRESHOLDS['visibility_low']} km). "
                         f"Drive slowly. Use fog lights.",
            "severity" : "MODERATE",
            "value"    : visibility,
        })

    # ── Forecast Checks ───────────────────────────────────────

    # Check upcoming rain in forecast
    rainy_days = [
        d["day_name"] for d in forecast
        if d.get("rain_mm", 0) > 5 or d.get("condition") in ["Rain", "Drizzle", "Thunderstorm"]
    ]
    if rainy_days:
        day_list = ", ".join(rainy_days)
        alerts.append({
            "type"     : "RAIN",
            "icon"     : ALERT_ICONS["RAIN"],
            "message"  : f"Rain expected on: {day_list}. Carry an umbrella.",
            "severity" : "LOW",
            "value"    : rainy_days,
        })

    # Check upcoming heat wave
    hot_days = [
        d["day_name"] for d in forecast
        if d.get("temp_max", 0) > THRESHOLDS["temp_high"]
    ]
    if hot_days:
        day_list = ", ".join(hot_days)
        alerts.append({
            "type"     : "HEAT",
            "icon"     : ALERT_ICONS["HEAT"],
            "message"  : f"Heat wave expected on: {day_list}. Plan outdoor activities early morning.",
            "severity" : "MODERATE",
            "value"    : hot_days,
        })

    # No alerts case
    if not alerts:
        alerts.append({
            "type"     : "CLEAR",
            "icon"     : ALERT_ICONS["CLEAR"],
            "message"  : "All clear! Weather conditions are safe. No active alerts.",
            "severity" : "LOW",
            "value"    : None,
        })

    return alerts
