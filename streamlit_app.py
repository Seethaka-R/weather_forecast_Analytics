"""
streamlit_app.py
─────────────────
Optional Streamlit web dashboard for the
Weather Forecast & Alert Application.

Run with:
  streamlit run streamlit_app.py

Features:
  - City selection dropdown
  - Real-time weather cards
  - Interactive forecast charts
  - Color-coded alert panel
  - Downloadable report button
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from src.simulator import SAMPLE_CITIES
from src.alert_engine import check_alerts


# ─── Page Config ──────────────────────────────────────────────
st.set_page_config(
    page_title="Weather Forecast & Alert App",
    page_icon="🌦️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───────────────────────────────────────────────
st.markdown("""
<style>
    .main { background-color: #0e1117; }
    .metric-card {
        background: linear-gradient(135deg, #1e3a5f, #16213e);
        border-radius: 12px;
        padding: 16px;
        margin: 8px 0;
        border-left: 4px solid #4fc3f7;
    }
    .alert-high   { border-left: 4px solid #ff5252 !important; background: #1a0a0a !important; }
    .alert-medium { border-left: 4px solid #ffd740 !important; background: #1a1500 !important; }
    .alert-clear  { border-left: 4px solid #69f0ae !important; background: #001a0a !important; }
    .stMetric > div { background-color: #1e3a5f; border-radius: 10px; padding: 8px; }
</style>
""", unsafe_allow_html=True)


# ─── Sidebar ──────────────────────────────────────────────────
st.sidebar.title("⚙️ Settings")
city = st.sidebar.selectbox(
    "📍 Select City",
    list(SAMPLE_CITIES.keys()),
    index=0,
)

st.sidebar.markdown("---")
st.sidebar.markdown("**Alert Thresholds**")
temp_threshold = st.sidebar.slider("🌡️ High Temp Alert (°C)", 30, 50, 38)
humidity_threshold = st.sidebar.slider("💧 High Humidity (%)", 60, 100, 85)

st.sidebar.markdown("---")
st.sidebar.info("""
**Demo Mode** — Using sample data.
To use live data, add your OpenWeatherMap
API key to `.env` and run `main.py --mode api`.
""")


# ─── Load Data ────────────────────────────────────────────────
data    = SAMPLE_CITIES[city]
current = data["current"]
forecast = data["forecast"]
alerts  = check_alerts(current, forecast)


# ─── Header ───────────────────────────────────────────────────
st.title(f"🌦️ Weather Forecast — {city}, {current['country']}")
st.caption(f"Last updated: {current['timestamp']} | Data source: OpenWeatherMap (Simulated)")

st.markdown("---")


# ─── Current Weather Metrics ──────────────────────────────────
st.subheader("📊 Current Conditions")
col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("🌡️ Temperature", f"{current['temperature']}°C", f"Feels {current['feels_like']}°C")
col2.metric("💧 Humidity",    f"{current['humidity']}%")
col3.metric("💨 Wind",        f"{current['wind_speed']} m/s")
col4.metric("👁️ Visibility",  f"{current['visibility']} km")
col5.metric("☁️ Condition",   current["condition"])

st.markdown("---")


# ─── Two-Column Layout: Charts + Alerts ───────────────────────
left_col, right_col = st.columns([2, 1])

with left_col:
    st.subheader("📅 5-Day Forecast")

    df = pd.DataFrame(forecast)

    # Temperature Chart
    fig_temp = go.Figure()
    fig_temp.add_trace(go.Bar(
        name="Max °C", x=df["day_name"], y=df["temp_max"],
        marker_color="#FF6B6B", opacity=0.85
    ))
    fig_temp.add_trace(go.Bar(
        name="Min °C", x=df["day_name"], y=df["temp_min"],
        marker_color="#4ECDC4", opacity=0.85
    ))
    fig_temp.update_layout(
        title="🌡️ Temperature Forecast",
        barmode="group",
        paper_bgcolor="#0e1117",
        plot_bgcolor="#16213e",
        font=dict(color="#e0e0e0"),
        height=300,
    )
    st.plotly_chart(fig_temp, use_container_width=True)

    # Humidity + Rain Chart
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        name="Humidity %", x=df["day_name"], y=df["humidity"],
        fill="tozeroy", fillcolor="rgba(69,183,209,0.2)",
        line=dict(color="#45B7D1", width=2.5),
        yaxis="y1"
    ))
    fig2.add_trace(go.Bar(
        name="Rain mm", x=df["day_name"], y=df["rain_mm"],
        marker_color="#96CEB4", opacity=0.7,
        yaxis="y2"
    ))
    fig2.update_layout(
        title="💧 Humidity & Rainfall",
        paper_bgcolor="#0e1117",
        plot_bgcolor="#16213e",
        font=dict(color="#e0e0e0"),
        height=300,
        yaxis=dict(title="Humidity %", range=[0, 110]),
        yaxis2=dict(title="Rain (mm)", overlaying="y", side="right"),
    )
    st.plotly_chart(fig2, use_container_width=True)

with right_col:
    st.subheader("⚠️ Active Alerts")

    for alert in alerts:
        sev = alert.get("severity", "LOW")
        css_class = "alert-high" if sev in ["HIGH", "EXTREME"] else \
                    "alert-medium" if sev == "MODERATE" else "alert-clear"

        st.markdown(f"""
        <div class="metric-card {css_class}">
            <strong>{alert['icon']} {alert['type']}</strong><br>
            <small>{alert['severity']}</small><br>
            {alert['message']}
        </div>
        """, unsafe_allow_html=True)

    # Download button
    st.markdown("---")
    df_report = pd.DataFrame([{
        "Field": k.title(), "Value": v
    } for k, v in current.items()])
    csv_data = df_report.to_csv(index=False)
    st.download_button(
        "📥 Download Report (CSV)",
        data=csv_data,
        file_name=f"{city}_weather_report.csv",
        mime="text/csv",
    )

st.markdown("---")
st.caption("🎓 Weather Forecast & Alert Application | Python Course Project | GitHub: your-username/Weather-Forecast-Alert-Application")
