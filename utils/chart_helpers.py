"""chart_helpers.py – Plotly chart factory with F1 dark theme."""

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from utils.data_loader import DRIVER_COLORS, TEAM_COLORS

# ── Base layout ────────────────────────────────────────────────────────────

F1_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Rajdhani, sans-serif", color="#CCCCCC", size=12),
    title_font=dict(family="Orbitron, monospace", color="#FFFFFF", size=14),
    margin=dict(l=10, r=10, t=50, b=10),
    legend=dict(bgcolor="rgba(0,0,0,0)", borderwidth=0),
    xaxis=dict(gridcolor="#1A1A1A", zerolinecolor="#333", tickfont=dict(color="#888")),
    yaxis=dict(gridcolor="#1A1A1A", zerolinecolor="#333", tickfont=dict(color="#888")),
)


def _base(fig: go.Figure, title: str = "") -> go.Figure:
    fig.update_layout(**F1_LAYOUT, title=title)
    return fig


# ── Individual chart builders ──────────────────────────────────────────────

def bar_followers(df: pd.DataFrame) -> go.Figure:
    d = df.sort_values("social_followers_m", ascending=True)
    colors = [DRIVER_COLORS.get(c, "#888") for c in d["driver_code"]]
    fig = go.Figure(go.Bar(
        x=d["social_followers_m"], y=d["driver_name"],
        orientation="h",
        marker=dict(color=colors, line=dict(width=0)),
        text=[f"{v:.1f}M" for v in d["social_followers_m"]],
        textposition="outside",
        textfont=dict(color="#CCCCCC", size=11),
        hovertemplate="<b>%{y}</b><br>Followers: %{x:.1f}M<extra></extra>",
    ))
    fig.update_layout(**F1_LAYOUT, title="Social Media Followers (Millions)")
    fig.update_xaxes(title="Followers (M)")
    return fig


def bar_points(df: pd.DataFrame) -> go.Figure:
    d = df.sort_values("total_points", ascending=True)
    colors = [DRIVER_COLORS.get(c, "#888") for c in d["driver_code"]]
    fig = go.Figure(go.Bar(
        x=d["total_points"], y=d["driver_name"],
        orientation="h",
        marker=dict(color=colors),
        text=d["total_points"],
        textposition="outside",
        textfont=dict(color="#CCCCCC", size=11),
        hovertemplate="<b>%{y}</b><br>Points: %{x}<extra></extra>",
    ))
    fig.update_layout(**F1_LAYOUT, title="Championship Points (2023 Season)")
    fig.update_xaxes(title="Points")
    return fig


def bar_wins(df: pd.DataFrame) -> go.Figure:
    d = df.sort_values("wins", ascending=True)
    colors = [DRIVER_COLORS.get(c, "#888") for c in d["driver_code"]]
    fig = go.Figure(go.Bar(
        x=d["wins"], y=d["driver_name"],
        orientation="h",
        marker=dict(color=colors),
        text=d["wins"], textposition="outside",
        textfont=dict(color="#CCCCCC", size=11),
        hovertemplate="<b>%{y}</b><br>Wins: %{x}<extra></extra>",
    ))
    fig.update_layout(**F1_LAYOUT, title="Race Wins")
    fig.update_xaxes(title="Wins")
    return fig


def bar_podiums(df: pd.DataFrame) -> go.Figure:
    d = df.sort_values("podiums", ascending=True)
    colors = [DRIVER_COLORS.get(c, "#888") for c in d["driver_code"]]
    fig = go.Figure(go.Bar(
        x=d["podiums"], y=d["driver_name"],
        orientation="h",
        marker=dict(color=colors),
        text=d["podiums"], textposition="outside",
        textfont=dict(color="#CCCCCC", size=11),
        hovertemplate="<b>%{y}</b><br>Podiums: %{x}<extra></extra>",
    ))
    fig.update_layout(**F1_LAYOUT, title="Podium Finishes")
    fig.update_xaxes(title="Podiums")
    return fig


def bar_pop_efficiency(df: pd.DataFrame) -> go.Figure:
    d = df.sort_values("popularity_efficiency", ascending=True)
    colors = [DRIVER_COLORS.get(c, "#888") for c in d["driver_code"]]
    fig = go.Figure(go.Bar(
        x=d["popularity_efficiency"], y=d["driver_name"],
        orientation="h",
        marker=dict(color=colors),
        text=[f"{v:.3f}" for v in d["popularity_efficiency"]],
        textposition="outside",
        textfont=dict(color="#CCCCCC", size=11),
        hovertemplate="<b>%{y}</b><br>Followers/Point: %{x:.4f}M<extra></extra>",
    ))
    fig.update_layout(**F1_LAYOUT, title="Popularity Efficiency (Followers per Point)")
    fig.update_xaxes(title="Followers (M) per Championship Point")
    return fig


def bar_fan_value(df: pd.DataFrame) -> go.Figure:
    d = df.sort_values("fan_value_score", ascending=True)
    colors = [DRIVER_COLORS.get(c, "#888") for c in d["driver_code"]]
    fig = go.Figure(go.Bar(
        x=d["fan_value_score"], y=d["driver_name"],
        orientation="h",
        marker=dict(color=colors),
        text=[f"{v:.0f}" for v in d["fan_value_score"]],
        textposition="outside",
        textfont=dict(color="#CCCCCC", size=11),
        hovertemplate="<b>%{y}</b><br>Fan Value Score: %{x:.0f}<extra></extra>",
    ))
    fig.update_layout(**F1_LAYOUT, title="Fan Value Score (Points × Followers)")
    fig.update_xaxes(title="Fan Value Score")
    return fig


def scatter_perf_vs_pop(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    for _, row in df.iterrows():
        color = DRIVER_COLORS.get(row["driver_code"], "#888")
        fig.add_trace(go.Scatter(
            x=[row["total_points"]], y=[row["social_followers_m"]],
            mode="markers+text",
            marker=dict(size=14, color=color, line=dict(width=1.5, color="#FFFFFF")),
            text=[row["driver_name"].split()[-1]],
            textposition="top center",
            textfont=dict(color="#CCCCCC", size=10),
            name=row["driver_name"],
            hovertemplate=(
                f"<b>{row['driver_name']}</b><br>"
                f"Points: {row['total_points']}<br>"
                f"Followers: {row['social_followers_m']:.1f}M<br>"
                f"Team: {row['team']}<extra></extra>"
            ),
            showlegend=False,
        ))

    # Trend line
    import numpy as np
    x = df["total_points"].values
    y = df["social_followers_m"].values
    z = np.polyfit(x, y, 1)
    p = np.poly1d(z)
    xs = sorted(x)
    fig.add_trace(go.Scatter(
        x=xs, y=p(xs),
        mode="lines",
        line=dict(color="#E10600", dash="dash", width=1.5),
        name="Trend",
        hoverinfo="skip",
    ))

    fig.update_layout(**F1_LAYOUT, title="Race Performance vs Fan Following")
    fig.update_xaxes(title="Championship Points")
    fig.update_yaxes(title="Social Followers (M)")
    return fig


def heatmap_correlation(df: pd.DataFrame) -> go.Figure:
    cols = ["total_points", "wins", "podiums", "pole_positions",
            "fastest_laps", "social_followers_m", "fan_value_score", "popularity_efficiency"]
    labels = ["Points", "Wins", "Podiums", "Poles",
              "Fast Laps", "Followers", "Fan Value", "Pop Efficiency"]
    corr = df[cols].corr().round(2)

    fig = go.Figure(go.Heatmap(
        z=corr.values,
        x=labels, y=labels,
        colorscale=[[0, "#0D1B2A"], [0.5, "#1A3A5C"], [1, "#E10600"]],
        zmin=-1, zmax=1,
        text=corr.values,
        texttemplate="%{text}",
        textfont=dict(size=11, color="#FFFFFF"),
        hovertemplate="%{x} vs %{y}: %{z:.2f}<extra></extra>",
    ))
    fig.update_layout(**F1_LAYOUT, title="Correlation Heatmap")
    fig.update_xaxes(tickfont=dict(size=10))
    fig.update_yaxes(tickfont=dict(size=10))
    return fig


def radar_driver(df: pd.DataFrame, driver_code: str) -> go.Figure:
    row = df[df["driver_code"] == driver_code].iloc[0]
    max_vals = df[["total_points","wins","podiums","pole_positions","social_followers_m"]].max()

    categories = ["Points","Wins","Podiums","Pole Pos","Followers"]
    vals = [
        row["total_points"]        / max_vals["total_points"],
        row["wins"]                / (max_vals["wins"] or 1),
        row["podiums"]             / (max_vals["podiums"] or 1),
        row["pole_positions"]      / (max_vals["pole_positions"] or 1),
        row["social_followers_m"]  / max_vals["social_followers_m"],
    ]
    vals += [vals[0]]   # close polygon
    categories += [categories[0]]

    color = DRIVER_COLORS.get(driver_code, "#E10600")
    # Convert hex to rgba for fill
    hex_c = color.lstrip("#")
    r_int, g_int, b_int = int(hex_c[0:2],16), int(hex_c[2:4],16), int(hex_c[4:6],16)
    fill_color = f"rgba({r_int},{g_int},{b_int},0.25)"
    fig = go.Figure(go.Scatterpolar(
        r=vals, theta=categories,
        fill="toself",
        fillcolor=fill_color,
        line=dict(color=color, width=2),
        name=row["driver_name"],
    ))
    fig.update_layout(
        **F1_LAYOUT,
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, range=[0, 1], gridcolor="#222", tickfont=dict(color="#555")),
            angularaxis=dict(gridcolor="#222", tickfont=dict(color="#AAAAAA", size=11)),
        ),
        title=f"{row['driver_name']} – Performance Radar",
    )
    return fig


def position_gain_chart(race_df: pd.DataFrame) -> go.Figure:
    summary = (race_df.groupby(["driver_code","driver_name","team"])
               ["position_gain"].mean().reset_index()
               .sort_values("position_gain", ascending=True))
    colors = ["#27AE60" if v >= 0 else "#E10600" for v in summary["position_gain"]]
    fig = go.Figure(go.Bar(
        x=summary["position_gain"],
        y=summary["driver_name"],
        orientation="h",
        marker=dict(color=colors),
        text=[f"{v:+.1f}" for v in summary["position_gain"]],
        textposition="outside",
        textfont=dict(color="#CCCCCC", size=11),
        hovertemplate="<b>%{y}</b><br>Avg Position Gain: %{x:.2f}<extra></extra>",
    ))
    fig.update_layout(**F1_LAYOUT, title="Average Position Gain per Race (Grid → Finish)")
    fig.update_xaxes(title="Avg Positions Gained (+) / Lost (−)")
    fig.add_vline(x=0, line_color="#555", line_width=1)
    return fig
