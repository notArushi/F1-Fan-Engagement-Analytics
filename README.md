# 🏎️ Formula 1 Fan Engagement Analytics Dashboard

> **What Drives Formula 1 Fan Engagement?** — A Data-Driven Analysis of Performance, Popularity, and Media Attention

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-name.streamlit.app)
[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📌 Project Overview

This end-to-end data analytics project investigates whether F1 race performance alone drives fan popularity — or whether personal brand, media visibility, and personality play an equally important role.

Built as a **portfolio-quality project** for Data Analytics, Business Intelligence, and Media Analytics internship applications.

---

## 🎯 Business Questions Answered

| Question | Approach |
|---|---|
| Which drivers are most popular? | Social follower rankings & visualisations |
| Which drivers score the most points? | Championship standings & KPIs |
| Does performance correlate with popularity? | Scatter plots, Pearson correlation, R² |
| Which drivers over-index in popularity? | Popularity Efficiency metric |
| Which drivers generate the most fan value? | Fan Value Score composite metric |

---

## 📊 Dashboard Pages

1. **Executive Summary** — KPI cards, driver leaderboard, overview charts
2. **Performance Analysis** — Points, wins, podiums, position gain, cumulative charts, radar
3. **Popularity Analysis** — Follower rankings, efficiency, fan value, team breakdown
4. **Performance vs Popularity** — Scatter plot, correlation heatmap, rank divergence, head-to-head
5. **Insights & Recommendations** — Business-oriented findings for broadcasters, sponsors, and media teams

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.10+ | Core language |
| Streamlit | Interactive web dashboard |
| Plotly | All interactive charts |
| Pandas / NumPy | Data processing & feature engineering |
| SciPy | Correlation statistics |

---

## 📐 Feature Engineering

| Feature | Formula | Purpose |
|---|---|---|
| Position Gain | Grid − Finish | Exciting comeback metric |
| Podium Indicator | Finish ≤ 3 | Consistency at the front |
| Popularity Efficiency | Followers (M) ÷ Points | Fan reach per performance unit |
| Fan Value Score | Points × Followers (M) | Combined sporting + commercial value |

---

## 🚀 Running Locally

```bash
git clone https://github.com/yourusername/f1-fan-engagement-analytics.git
cd f1-fan-engagement-analytics
pip install -r requirements.txt
streamlit run app.py
```

---

## ☁️ Deploying to Streamlit Community Cloud

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. New app → select your repo, branch `main`, file `app.py`
4. Click **Deploy**

---

## 📁 Project Structure

```
f1-fan-engagement-analytics/
├── app.py                  # Streamlit entry point + routing
├── requirements.txt        # Python dependencies
├── README.md
├── utils/
│   ├── __init__.py
│   ├── data_loader.py      # Data generation, feature engineering, caching
│   └── chart_helpers.py    # Plotly chart factory
└── pages/
    ├── __init__.py
    ├── home.py             # Executive Summary
    ├── performance.py      # Performance Analysis
    ├── popularity.py       # Popularity Analysis
    ├── correlation.py      # Performance vs Popularity
    └── insights.py         # Insights & Recommendations
```

---

## 📎 Key Findings

- **Popularity is not fully explained by performance** — correlation r ≈ 0.55 (R² ≈ 30%)
- **Hamilton's brand transcends current results** — highest follower-to-points ratio in the paddock
- **Verstappen is the exception** — dominant performance has directly built proportional following
- **Norris exemplifies the next-gen model** — personality-driven engagement without championship success

---

## 👤 About

Built by **[Your Name]** as a portfolio project demonstrating:
- Data cleaning & transformation
- Feature engineering
- Exploratory data analysis
- KPI development
- Dashboard design
- Business storytelling

**Connect:**
- 🌐 [Portfolio / CV](https://your-resume-link.com)
- 💼 [LinkedIn](https://linkedin.com/in/yourprofile)
- 🐙 [GitHub](https://github.com/yourusername)

---

*Data modelled on the 2023 FIA Formula 1 World Championship season. Social follower estimates as of 2024.*
