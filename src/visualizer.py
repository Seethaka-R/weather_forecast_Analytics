"""
src/visualizer.py
──────────────────
Creates weather forecast charts using Matplotlib.
Charts saved to outputs/ folder.

Charts produced:
  1. Temperature trend (min/max/avg bar chart)
  2. Humidity trend (line chart)
  3. Rain forecast (bar chart)
  4. Combined dashboard (2×2 subplot)
"""

import os
import matplotlib
matplotlib.use("Agg")   # Non-interactive backend for saving files
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np


# Ensure outputs directory exists
os.makedirs("outputs", exist_ok=True)

# ─── Color Palette ────────────────────────────────────────────
COLORS = {
    "temp_max"  : "#FF6B6B",
    "temp_min"  : "#4ECDC4",
    "temp_avg"  : "#FFE66D",
    "humidity"  : "#45B7D1",
    "rain"      : "#96CEB4",
    "wind"      : "#DDA0DD",
    "bg"        : "#1A1A2E",
    "panel"     : "#16213E",
    "text"      : "#E0E0E0",
    "grid"      : "#2A2A4A",
}


def plot_forecast(forecast: list, city: str = "City") -> str:
    """
    Generate a 2×2 dashboard chart for the forecast.

    Args:
        forecast : List of daily forecast dicts
        city     : City name for chart title

    Returns:
        Path to saved chart image.
    """
    if not forecast:
        print("⚠️  No forecast data to plot.")
        return None

    # Extract data
    days       = [d["day_name"][:3] for d in forecast]   # Mon, Tue...
    temp_max   = [d["temp_max"]  for d in forecast]
    temp_min   = [d["temp_min"]  for d in forecast]
    temp_avg   = [d["temp_avg"]  for d in forecast]
    humidity   = [d["humidity"]  for d in forecast]
    rain       = [d["rain_mm"]   for d in forecast]
    wind       = [d["wind_speed"] for d in forecast]

    x = np.arange(len(days))
    width = 0.25

    # ── Create Figure ─────────────────────────────────────────
    fig, axes = plt.subplots(2, 2, figsize=(14, 9))
    fig.patch.set_facecolor(COLORS["bg"])
    fig.suptitle(
        f"🌦️  5-Day Weather Forecast — {city}",
        fontsize=16, fontweight="bold",
        color=COLORS["text"], y=1.01
    )

    for ax in axes.flat:
        ax.set_facecolor(COLORS["panel"])
        ax.tick_params(colors=COLORS["text"], labelsize=9)
        ax.xaxis.label.set_color(COLORS["text"])
        ax.yaxis.label.set_color(COLORS["text"])
        ax.title.set_color(COLORS["text"])
        for spine in ax.spines.values():
            spine.set_edgecolor(COLORS["grid"])
        ax.grid(color=COLORS["grid"], linestyle="--", linewidth=0.5, alpha=0.7)

    # ── Chart 1: Temperature (Grouped Bar) ────────────────────
    ax1 = axes[0, 0]
    ax1.bar(x - width, temp_max, width, label="Max °C", color=COLORS["temp_max"], alpha=0.85)
    ax1.bar(x,         temp_avg, width, label="Avg °C", color=COLORS["temp_avg"], alpha=0.85)
    ax1.bar(x + width, temp_min, width, label="Min °C", color=COLORS["temp_min"], alpha=0.85)
    ax1.set_xticks(x)
    ax1.set_xticklabels(days)
    ax1.set_ylabel("Temperature (°C)")
    ax1.set_title("🌡️  Temperature Forecast")
    ax1.legend(facecolor=COLORS["panel"], labelcolor=COLORS["text"], fontsize=8)
    # Add value labels on bars
    for i, (mx, av, mn) in enumerate(zip(temp_max, temp_avg, temp_min)):
        ax1.text(i - width, mx + 0.3, f"{mx}°", ha="center", fontsize=7, color=COLORS["text"])
        ax1.text(i + width, mn + 0.3, f"{mn}°", ha="center", fontsize=7, color=COLORS["text"])

    # ── Chart 2: Humidity (Line + Fill) ───────────────────────
    ax2 = axes[0, 1]
    ax2.plot(days, humidity, marker="o", color=COLORS["humidity"],
             linewidth=2.5, markersize=7, markerfacecolor="white")
    ax2.fill_between(days, humidity, alpha=0.3, color=COLORS["humidity"])
    ax2.axhline(85, color="#FF6B6B", linestyle="--", linewidth=1, alpha=0.7, label="Alert (85%)")
    ax2.set_ylim(0, 110)
    ax2.set_ylabel("Humidity (%)")
    ax2.set_title("💧 Humidity Forecast")
    ax2.legend(facecolor=COLORS["panel"], labelcolor=COLORS["text"], fontsize=8)
    for i, h in enumerate(humidity):
        ax2.text(i, h + 2, f"{h}%", ha="center", fontsize=8, color=COLORS["text"])

    # ── Chart 3: Rainfall (Bar) ────────────────────────────────
    ax3 = axes[1, 0]
    bar_colors = [COLORS["temp_max"] if r > 10 else COLORS["rain"] for r in rain]
    bars = ax3.bar(days, rain, color=bar_colors, alpha=0.85, edgecolor=COLORS["grid"])
    ax3.axhline(10, color="#FF6B6B", linestyle="--", linewidth=1, alpha=0.7, label="Alert (10mm)")
    ax3.set_ylabel("Rainfall (mm)")
    ax3.set_title("🌧️  Rainfall Forecast")
    ax3.legend(facecolor=COLORS["panel"], labelcolor=COLORS["text"], fontsize=8)
    for bar, r in zip(bars, rain):
        if r > 0:
            ax3.text(bar.get_x() + bar.get_width() / 2, r + 0.2,
                     f"{r}mm", ha="center", fontsize=8, color=COLORS["text"])

    # ── Chart 4: Wind Speed (Line) ────────────────────────────
    ax4 = axes[1, 1]
    ax4.plot(days, wind, marker="s", color=COLORS["wind"],
             linewidth=2.5, markersize=7, markerfacecolor="white")
    ax4.fill_between(days, wind, alpha=0.2, color=COLORS["wind"])
    ax4.axhline(13.9, color="#FF6B6B", linestyle="--", linewidth=1, alpha=0.7, label="Alert (50 km/h)")
    ax4.set_ylabel("Wind Speed (m/s)")
    ax4.set_title("💨 Wind Speed Forecast")
    ax4.legend(facecolor=COLORS["panel"], labelcolor=COLORS["text"], fontsize=8)
    for i, w in enumerate(wind):
        ax4.text(i, w + 0.2, f"{w}", ha="center", fontsize=8, color=COLORS["text"])

    plt.tight_layout()

    output_path = f"outputs/{city.replace(' ', '_')}_forecast_chart.png"
    plt.savefig(output_path, dpi=150, bbox_inches="tight",
                facecolor=COLORS["bg"])
    plt.close()

    print(f"\n📊 Chart saved → {output_path}")
    return output_path
