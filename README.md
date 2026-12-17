<div align="center">
  <img src="assets/fullradar-logo.png" alt="FullRadar Logo" width="180" />

  <h1>FullRadar v1.0.1</h1>
  <p><strong>Smart weather forecast application (CLI &amp; Web)</strong></p>

  <p>
    <img src="https://img.shields.io/badge/version-1.0.1-blue?style=flat-square" alt="Version 1.0.1" />
    <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3" />
    <img src="https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white" alt="HTML5" />
    <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" alt="JavaScript" />
    <img src="https://img.shields.io/badge/INMET-Brazil%20Only-009C3B?style=flat-square" alt="INMET Brazil Only" />
    <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="MIT License" />
  </p>
</div>

---

## 💻 About the Project

**FullRadar** is a weather forecast application designed to go beyond basic temperature readings. Built from scratch with a robust **Python** backend, it processes real-time meteorological data to deliver smart health and safety insights, daily activity recommendations, severe weather alerts, and persistent user preferences.

While traditional weather apps focus primarily on raw numbers, FullRadar interprets the climate for your daily routine—evaluating whether conditions are safe for outdoor running, gym workouts, or if specific precautions are needed against rain, wind, heat stress, or low humidity.

### Development Philosophy & Creator Journey

- **Independent Backend Engineering:** I designed, architected, and built the **entire backend** independently in Python—focusing on clean control flow, API integration, defensive error handling (`FileNotFoundError`, `json.JSONDecodeError`, `OSError`), timezone-aware forecasting, and local JSON data persistence.
- **AI-Assisted Frontend Development:** The **entire frontend** (`FullRadar 1.0.1.html`) was built by **Claude AI** to bring a modern, responsive web interface to life while I continue expanding my skills in backend engineering and cybersecurity.
- **Open Source Commitment:** Released publicly on GitHub under the MIT License so the project can continue evolving through ongoing updates and learning milestones.

---

## 🆕 What's New in `v1.0.1`

- **INMET Weather Warnings (Brazil Only):** Fetches and displays active severe weather alerts from Brazil's National Institute of Meteorology (**INMET**) for Brazilian locations.
- **Next-24-Hour Rain Outlook:** Tracks expected rainfall over the upcoming 24 hours aligned directly to the user's local timezone.
- **Persistent User Settings (`FullRadarSettings.json`):** Stores user preferences (such as name and language) across sessions so you only go through onboarding once.
- **Time-Aware Greetings:** Greets the user by name (formatted with `.capitalize()`) using clean, non-overlapping time-of-day intervals.
- **UTF-8 & Accent Support:** Reads and writes JSON using `encoding="utf-8"` and `ensure_ascii=False` so accented names, cities, and Portuguese alerts stay readable.
- **Defensive Config Handling:** Merges default settings with loaded JSON (`{**defaults, **data}`) to prevent `KeyError` crashes and safely catches `FileNotFoundError`, `json.JSONDecodeError`, and `OSError`.

---

## ✨ Key Features

### 🧠 Smart Weather Insights & Alerts
FullRadar automatically analyzes incoming data and triggers contextual warnings:
- **Rain Detection:** Immediate precipitation alerts and 24-hour rain outlooks aligned to your timezone.
- **INMET Alerts (Brazil Only):** Official severe weather warnings for supported Brazilian locations.
- **Wind Speed Monitoring:** High-wind warnings when speeds exceed safe thresholds for outdoor activities.
- **Heat Stress & Humidity Alerts:** Warns when feels-like temperature exceeds actual air temperature or when humidity drops into dry/uncomfortable ranges.

### 🏃 Daily Activity Recommendations
Using a rule-based evaluation engine, FullRadar advises on daily physical activities:
- **Outdoor Running:** Evaluates temperature extremes, low humidity, strong winds, and active precipitation.
- **Gym Workouts:** Assesses heat stress, comfort levels, and extreme weather conditions.

### 🌐 Multi-Language & Unit Flexibility
- **Bilingual Support:** Switch between English (`EN`) and Portuguese (`PT`), with preferences saved locally.
- **Unit Conversion:** Toggle between Celsius (`°C`) and Fahrenheit (`°F`) without altering underlying safety thresholds.

### ⭐ Persistent Favorites & 7-Day Forecast
- **City Management:** Save, load, view all, and remove favorite cities with automatic local storage.
- **Extended Outlook:** 7-day forecast featuring daily minimum/maximum temperatures and precipitation tracking.

---

## 📁 Repository Structure

```text
FullRadar/
├── assets/
│   ├── .gitkeep              # Keeps the assets directory tracked in Git
│   └── fullradar-logo.png    # FullRadar official brand logo
├── FullRadar.py              # Core Python backend & interactive CLI application
├── FullRadar 1.0.1.html      # Responsive web interface (built with Claude AI)
├── README.md                 # Project documentation
├── LICENSE                   # MIT License
└── .gitignore                # Ignores local user JSON databases and Python cache
