# 🌦️ Weather Forecast & Alert Application

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://python.org)
[![API](https://img.shields.io/badge/API-OpenWeatherMap-orange)](https://openweathermap.org)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen)]()
[![Mode](https://img.shields.io/badge/Mode-API%20%7C%20Simulation-purple)]()

> A production-quality Python application that fetches live weather data, analyzes forecast trends, and generates intelligent alerts for temperature extremes, heavy rain, humidity spikes, and severe storms.

---

## 📋 Table of Contents
- [Problem Statement](#-problem-statement)
- [Industry Relevance](#-industry-relevance)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Architecture](#-project-architecture)
- [Folder Structure](#-folder-structure)
- [API Setup](#-api-setup)
- [Installation](#-installation)
- [How to Run](#-how-to-run)
- [Sample Output](#-sample-output)
- [Screenshots](#-screenshots)
- [Learning Outcomes](#-learning-outcomes)

---

## 🔴 Problem Statement

Weather-related disruptions cost billions of dollars globally. Farmers lose crops, airlines face delays, logistics companies reroute shipments, and outdoor event planners cancel events — all due to unpredictable weather. A smart, automated weather alert system that monitors conditions and sends early warnings can reduce these losses significantly.

This project solves that problem using publicly available weather APIs.

---

## 🏭 Industry Relevance

| Sector | Use Case |
|---|---|
| 🌾 **Agriculture** | Alert farmers before frost, drought, or flood events |
| ✈️ **Aviation / Logistics** | Route optimization based on storm alerts |
| 🎪 **Event Planning** | Pre-event weather risk analysis |
| 🚜 **Disaster Management** | Early warning systems for extreme weather |
| 🏗️ **Construction** | Pause outdoor work before rain/wind events |
| 🧭 **Tourism / Travel** | Personalized weather briefings for travelers |

---

## ✨ Features

- ✅ **Live API Mode** — Fetches real weather data from OpenWeatherMap
- ✅ **Simulation Mode** — Full demo with no API key needed
- ✅ **5-Day Forecast** — Day-wise temperature, humidity, rain, wind
- ✅ **Intelligent Alerts** — 7 alert types with severity levels
- ✅ **Matplotlib Charts** — 4-panel forecast dashboard saved as PNG
- ✅ **Automated Reports** — CSV + TXT report with every run
- ✅ **Streamlit Dashboard** — Optional interactive web UI
- ✅ **Error Handling** — Graceful handling of API failures
- ✅ **Modular Code** — Clean separation of concerns across modules
- ✅ **GitHub Ready** — Proper .gitignore, .env protection, docs

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.10+ |
| API | OpenWeatherMap (Free Tier) |
| HTTP Requests | `requests` |
| Data Processing | `pandas`, `json`, `datetime` |
| Visualization | `matplotlib`, `plotly` |
| Dashboard | `streamlit` (optional) |
| Environment | `python-dotenv` |
| Version Control | Git + GitHub |

---

## 🏗️ Project Architecture

```
                    ┌──────────────────────┐
                    │   USER INPUT          │
                    │   (city name / mode)  │
                    └──────────┬───────────┘
                               │
                    ┌──────────▼───────────┐
                    │   WEATHER FETCHER     │
                    │   (API Request/       │
                    │    Simulation)        │
                    └──────────┬───────────┘
                               │ Raw JSON
                    ┌──────────▼───────────┐
                    │   DATA PARSER         │
                    │   (parse_current,     │
                    │    parse_forecast)    │
                    └──────────┬───────────┘
                               │ Clean Dict/List
              ┌────────────────┼────────────────┐
              │                │                │
   ┌──────────▼──┐   ┌─────────▼───┐   ┌───────▼──────┐
   │  ALERT      │   │  VISUALIZER │   │   REPORT     │
   │  ENGINE     │   │  (Charts)   │   │  GENERATOR   │
   │  (7 alerts) │   │             │   │  (CSV + TXT) │
   └──────────┬──┘   └─────────┬───┘   └───────┬──────┘
              │                │               │
              └────────────────▼───────────────┘
                    ┌──────────────────────┐
                    │   DISPLAY OUTPUT      │
                    │   (Terminal + Files)  │
                    └──────────────────────┘
```

---

## 📁 Folder Structure

```
Weather-Forecast-Alert-Application/
│
├── 📄 main.py                  ← Entry point (run this)
├── 📄 streamlit_app.py         ← Optional web dashboard
├── 📄 requirements.txt         ← All dependencies
├── 📄 .env.example             ← API key template (safe to commit)
├── 📄 .gitignore               ← Protects .env from upload
├── 📄 README.md                ← This file
│
├── 📂 src/                     ← All application modules
│   ├── __init__.py
│   ├── weather_fetcher.py      ← API calls to OpenWeatherMap
│   ├── data_parser.py          ← JSON parsing logic
│   ├── alert_engine.py         ← Alert threshold logic
│   ├── visualizer.py           ← Matplotlib chart generation
│   ├── report_generator.py     ← CSV and TXT report saving
│   ├── simulator.py            ← Sample data simulation
│   └── display.py              ← Terminal output formatting
│
├── 📂 data/                    ← Sample JSON data files
├── 📂 outputs/                 ← Generated chart images (PNG)
├── 📂 reports/                 ← Generated reports (CSV, TXT)
├── 📂 images/                  ← Screenshots for README
└── 📂 docs/                    ← Documentation
```

---

## 🔑 API Setup

1. Go to [https://openweathermap.org/api](https://openweathermap.org/api)
2. Create a **free account**
3. Go to **API Keys** tab → copy your key
4. In the project folder:

```bash
cp .env.example .env
```

5. Edit `.env`:
```
OPENWEATHER_API_KEY=paste_your_key_here
```

> ⚠️ **NEVER commit your `.env` file to GitHub.** It is protected by `.gitignore`.

---

## 💻 Installation

### Step 1: Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/Weather-Forecast-Alert-Application.git
cd Weather-Forecast-Alert-Application
```

### Step 2: Create virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install dependencies
```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

### 🧪 Simulation Mode (No API key needed — start here!)
```bash
python main.py --mode simulate
```

### 🌐 Live API Mode
```bash
python main.py --mode api --city London
python main.py --mode api --city Mumbai
python main.py --mode api           # Will prompt for city
```

### 📊 Streamlit Dashboard
```bash
streamlit run streamlit_app.py
```
Then open: `http://localhost:8501`

---

## 📸 Sample Output

### Terminal Output
```
╔══════════════════════════════════════════════════════════╗
║     🌦️   WEATHER FORECAST & ALERT APPLICATION  🌦️       ║
╚══════════════════════════════════════════════════════════╝

┌─── 🌍 CURRENT WEATHER — Mumbai, IN ────────────────────
│  🌡️  Temperature  : 34.5°C  (Feels like 41.2°C)
│  💧 Humidity     : 88%
│  💨 Wind Speed   : 7.2 m/s
│  🌧️  Rain (1hr)   : 14.5 mm
└───────────────────────────────────────────────────────

⚠️  ALERTS:
  [HIGH]     🌧️ Heavy rain alert: 14.5mm/hr — Flooding possible
  [MODERATE] 💧 High humidity alert: 88%
```

### Generated Files
- `outputs/Mumbai_forecast_chart.png` — 4-panel visualization
- `reports/Mumbai_report_TIMESTAMP.csv` — Full data report
- `reports/Mumbai_summary_TIMESTAMP.txt` — Human-readable summary

---

## 📸 Screenshots

> *(Add your own screenshots to the `images/` folder and link them here)*

| Terminal Output | Forecast Chart |
|---|---|
| ![terminal](images/terminal_output.png) | ![chart](images/forecast_chart.png) |

| Alert Output | Streamlit Dashboard |
|---|---|
| ![alerts](images/alert_output.png) | ![dashboard](images/streamlit_dashboard.png) |

---

## 🎓 Learning Outcomes

After completing this project, you will understand:

- How to integrate REST APIs using Python `requests`
- How to parse complex nested JSON responses
- How to build rule-based alert systems with configurable thresholds
- How to create data visualizations with Matplotlib
- How to build interactive dashboards with Streamlit
- How to manage API keys securely using `.env` files
- How to structure a professional Python project for GitHub
- How to use `argparse` for CLI applications
- How to write modular, reusable Python code
- How to handle errors and edge cases gracefully

---

## 🗺️ Workflow Diagram

```
User Input → API/Simulation → JSON Parsing → Data Analysis
     ↓
Alert Engine → Severity Classification → Display Alerts
     ↓
Matplotlib Charts → PNG Output
     ↓
CSV + TXT Report → reports/ folder
```

---

## 📅 Development Timeline

| Day | Task | Status |
|---|---|---|
| Day 1 | Project setup, virtual env, folder structure | ✅ |
| Day 2 | API integration, JSON fetching | ✅ |
| Day 3 | Data parsing, current + forecast | ✅ |
| Day 4 | Alert engine, all 7 alert types | ✅ |
| Day 5 | Visualization, report generation | ✅ |
| Day 6 | GitHub documentation, README | ✅ |

---

## 👨‍💻 Author

**Your Name**  
Python Developer | Data Analyst | API Integration  
🔗 [LinkedIn](https://linkedin.com/in/yourname) | 🐙 [GitHub](https://github.com/yourusername)

---

## 📜 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

*Built as a Python course project demonstrating real-world API integration, data processing, and alert system design.*
