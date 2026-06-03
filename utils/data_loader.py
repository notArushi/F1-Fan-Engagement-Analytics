"""
data_loader.py
Builds the master analytics dataset from synthetic but realistic F1 data.
All figures are modelled on real-world 2023 season statistics.
"""

import pandas as pd
import numpy as np
import streamlit as st

# ── Raw seed data ────────────────────────────────────────────────────────────

DRIVERS = {
    "HAM": {"name": "Lewis Hamilton",    "team": "Mercedes",   "nationality": "British",    "number": 44},
    "VER": {"name": "Max Verstappen",    "team": "Red Bull",   "nationality": "Dutch",      "number": 1},
    "NOR": {"name": "Lando Norris",      "team": "McLaren",    "nationality": "British",    "number": 4},
    "LEC": {"name": "Charles Leclerc",   "team": "Ferrari",    "nationality": "Monégasque", "number": 16},
    "PIA": {"name": "Oscar Piastri",     "team": "McLaren",    "nationality": "Australian", "number": 81},
    "RUS": {"name": "George Russell",    "team": "Mercedes",   "nationality": "British",    "number": 63},
    "SAI": {"name": "Carlos Sainz",      "team": "Ferrari",    "nationality": "Spanish",    "number": 55},
    "ALO": {"name": "Fernando Alonso",   "team": "Aston Martin","nationality":"Spanish",    "number": 14},
    "PER": {"name": "Sergio Perez",      "team": "Red Bull",   "nationality": "Mexican",    "number": 11},
    "STR": {"name": "Lance Stroll",      "team": "Aston Martin","nationality":"Canadian",   "number": 18},
}

# Instagram + Twitter combined millions (estimated 2024)
SOCIAL_FOLLOWERS_M = {
    "HAM": 48.5,
    "VER": 22.1,
    "NOR": 14.6,
    "LEC": 17.3,
    "PIA":  5.2,
    "RUS":  8.9,
    "SAI": 10.4,
    "ALO": 16.8,
    "PER": 12.7,
    "STR":  3.1,
}

# 2023 season-level totals (approximate)
SEASON_POINTS = {
    "HAM": 234,
    "VER": 575,
    "NOR": 205,
    "LEC": 206,
    "PIA":  97,
    "RUS": 175,
    "SAI": 200,
    "ALO": 206,
    "PER": 240,
    "STR":  74,
}

WINS = {"HAM": 0, "VER": 19, "NOR": 1, "LEC": 0, "PIA": 0,
        "RUS": 0, "SAI": 1, "ALO": 0, "PER": 2, "STR": 0}

PODIUMS = {"HAM": 7, "VER": 21, "NOR": 7, "LEC": 5, "PIA": 4,
           "RUS": 6, "SAI": 6, "ALO": 8, "PER": 9, "STR": 2}

POLE_POSITIONS = {"HAM": 0, "VER": 12, "NOR": 2, "LEC": 5, "PIA": 0,
                  "RUS": 1, "SAI": 3, "ALO": 0, "PER": 1, "STR": 0}

FASTEST_LAPS = {"HAM": 4, "VER": 8, "NOR": 3, "LEC": 2, "PIA": 1,
                "RUS": 3, "SAI": 2, "ALO": 1, "PER": 2, "STR": 0}

# Approximate median qualifying vs finish positions (2023)
AVG_GRID   = {"HAM": 4.8, "VER": 2.1, "NOR": 6.2, "LEC": 4.5, "PIA": 10.1,
              "RUS": 5.3, "SAI": 5.8, "ALO": 5.5, "PER": 3.2, "STR": 11.4}
AVG_FINISH = {"HAM": 4.4, "VER": 2.0, "NOR": 5.9, "LEC": 5.2, "PIA":  9.3,
              "RUS": 5.8, "SAI": 5.5, "ALO": 5.2, "PER": 3.9, "STR": 12.1}

RACE_EVENTS = [
    "Bahrain", "Saudi Arabia", "Australia", "Azerbaijan", "Miami",
    "Monaco", "Spain", "Canada", "Austria", "Britain",
    "Hungary", "Belgium", "Netherlands", "Italy", "Singapore",
    "Japan", "Qatar", "USA", "Mexico", "Brazil",
    "Las Vegas", "Abu Dhabi",
]

# ── Build datasets ───────────────────────────────────────────────────────────

@st.cache_data
def load_drivers_df() -> pd.DataFrame:
    rows = []
    for code, d in DRIVERS.items():
        rows.append({
            "driver_code": code,
            "driver_name": d["name"],
            "team": d["team"],
            "nationality": d["nationality"],
            "car_number": d["number"],
            "social_followers_m": SOCIAL_FOLLOWERS_M[code],
        })
    return pd.DataFrame(rows)


@st.cache_data
def load_season_summary() -> pd.DataFrame:
    rows = []
    for code in DRIVERS:
        pts  = SEASON_POINTS[code]
        fol  = SOCIAL_FOLLOWERS_M[code]
        pos_gain = round(AVG_GRID[code] - AVG_FINISH[code], 2)

        pop_eff   = round(fol / pts, 4) if pts > 0 else 0
        fan_value = round(pts * fol, 2)

        rows.append({
            "driver_code":         code,
            "driver_name":         DRIVERS[code]["name"],
            "team":                DRIVERS[code]["team"],
            "nationality":         DRIVERS[code]["nationality"],
            "total_points":        pts,
            "wins":                WINS[code],
            "podiums":             PODIUMS[code],
            "pole_positions":      POLE_POSITIONS[code],
            "fastest_laps":        FASTEST_LAPS[code],
            "avg_grid_position":   AVG_GRID[code],
            "avg_finish_position": AVG_FINISH[code],
            "avg_position_gain":   pos_gain,
            "social_followers_m":  fol,
            "popularity_efficiency": pop_eff,
            "fan_value_score":     fan_value,
        })
    df = pd.DataFrame(rows).sort_values("total_points", ascending=False).reset_index(drop=True)
    df["points_rank"]     = df["total_points"].rank(ascending=False).astype(int)
    df["followers_rank"]  = df["social_followers_m"].rank(ascending=False).astype(int)
    df["fan_value_rank"]  = df["fan_value_score"].rank(ascending=False).astype(int)
    df["pop_eff_rank"]    = df["popularity_efficiency"].rank(ascending=False).astype(int)
    return df


@st.cache_data
def load_race_results() -> pd.DataFrame:
    """Synthetic race-by-race results for 22-race 2023 season."""
    np.random.seed(42)
    rows = []
    for race_no, race in enumerate(RACE_EVENTS, 1):
        for code in DRIVERS:
            base_grid   = max(1, int(np.random.normal(AVG_GRID[code],   2.5)))
            base_finish = max(1, int(np.random.normal(AVG_FINISH[code], 2.5)))
            base_grid   = min(base_grid,   20)
            base_finish = min(base_finish, 20)

            pos_to_pts = {1:25,2:18,3:15,4:12,5:10,6:8,7:6,8:4,9:2,10:1}
            pts = pos_to_pts.get(base_finish, 0)

            rows.append({
                "race_number":   race_no,
                "race_name":     race,
                "driver_code":   code,
                "driver_name":   DRIVERS[code]["name"],
                "team":          DRIVERS[code]["team"],
                "grid_position": base_grid,
                "finish_position": base_finish,
                "points":        pts,
                "podium":        base_finish <= 3,
                "race_winner":   base_finish == 1,
                "position_gain": base_grid - base_finish,
            })
    return pd.DataFrame(rows)


@st.cache_data
def get_master_df():
    return load_season_summary()

# ── Team colours ─────────────────────────────────────────────────────────────

TEAM_COLORS = {
    "Red Bull":     "#3671C6",
    "Mercedes":     "#27F4D2",
    "Ferrari":      "#E8002D",
    "McLaren":      "#FF8000",
    "Aston Martin": "#358C75",
    "Alpine":       "#FF87BC",
    "Williams":     "#64C4FF",
    "AlphaTauri":   "#5E8FAA",
    "Alfa Romeo":   "#C92D4B",
    "Haas":         "#B6BABD",
}

DRIVER_COLORS = {code: TEAM_COLORS.get(DRIVERS[code]["team"], "#888888") for code in DRIVERS}
