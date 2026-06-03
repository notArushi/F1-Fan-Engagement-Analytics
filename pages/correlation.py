"""pages/correlation.py – Performance vs Popularity"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from scipy import stats
from utils.data_loader import get_master_df, DRIVER_COLORS, DRIVERS
from utils.chart_helpers import scatter_perf_vs_pop, heatmap_correlation


def render():
    df = get_master_df()

    st.markdown("""
    <div style='padding: 1.5rem 0 1rem;'>
        <div style='font-family: Orbitron, monospace; font-size: 0.7rem; letter-spacing: 0.3em;
                    color: #E10600;'>ANALYSIS · PAGE 4</div>
        <h2 style='font-family: Orbitron, monospace; font-size: 1.5rem; font-weight: 900;
                   color: #FFF; margin: 0.3rem 0 0;'>PERFORMANCE vs POPULARITY</h2>
        <p style='font-family: Rajdhani; color: #666; font-size: 0.95rem;'>
            Does winning on track translate directly into winning fans? Let the data decide.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ── Correlation stats ─────────────────────────────────────────────────
    r, p = stats.pearsonr(df["total_points"], df["social_followers_m"])
    r_wins, _ = stats.pearsonr(df["wins"], df["social_followers_m"])

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("📐 Pearson r (Pts–Followers)", f"{r:.3f}",
                  "moderate positive" if r > 0.4 else "weak")
    with c2:
        st.metric("📐 r (Wins–Followers)", f"{r_wins:.3f}",
                  "p-value: {:.3f}".format(p))
    with c3:
        r2 = r ** 2
        st.metric("📊 R² (explained variance)", f"{r2:.1%}",
                  "variance in followers explained by points")
    with c4:
        outlier = df.loc[(df["social_followers_m"] - df["social_followers_m"].mean()).abs().idxmax()]
        st.metric("⚠️ Biggest Outlier", outlier["driver_name"].split()[-1],
                  f"{outlier['social_followers_m']:.1f}M followers")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Scatter + heatmap ─────────────────────────────────────────────────
    col_l, col_r = st.columns([3, 2])
    with col_l:
        st.plotly_chart(scatter_perf_vs_pop(df), use_container_width=True)
    with col_r:
        st.plotly_chart(heatmap_correlation(df), use_container_width=True)

    # ── Rank divergence chart ─────────────────────────────────────────────
    st.markdown("---")
    st.markdown("""<div style='font-family: Orbitron, monospace; font-size: 0.65rem;
                    letter-spacing: 0.2em; color: #444; margin-bottom: 0.5rem;'>
                    RANK DIVERGENCE: PERFORMANCE RANK vs POPULARITY RANK</div>""",
                unsafe_allow_html=True)

    df_sorted = df.sort_values("social_followers_m", ascending=False).reset_index(drop=True)
    df_sorted["divergence"] = df_sorted["followers_rank"] - df_sorted["points_rank"]
    df_sorted = df_sorted.sort_values("divergence")

    colors = ["#E10600" if v < 0 else "#27AE60" for v in df_sorted["divergence"]]
    fig = go.Figure(go.Bar(
        x=df_sorted["divergence"],
        y=df_sorted["driver_name"],
        orientation="h",
        marker=dict(color=colors),
        text=[f"{v:+d}" for v in df_sorted["divergence"]],
        textposition="outside",
        textfont=dict(color="#CCC", size=11),
        hovertemplate=(
            "<b>%{y}</b><br>Rank divergence: %{x}<br>"
            "(positive = more popular than performance warrants)<extra></extra>"
        ),
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Rajdhani", color="#CCC"),
        title=dict(
            text="Popularity Rank vs Performance Rank Divergence (positive = over-indexed in popularity)",
            font=dict(family="Orbitron, monospace", color="#FFF", size=12),
        ),
        xaxis=dict(title="Rank Divergence", gridcolor="#1A1A1A", tickfont=dict(color="#888")),
        yaxis=dict(tickfont=dict(color="#CCC")),
        margin=dict(l=10, r=10, t=60, b=10),
    )
    fig.add_vline(x=0, line_color="#555", line_width=1)
    st.plotly_chart(fig, use_container_width=True)

    # ── Head-to-head comparison ────────────────────────────────────────────
    st.markdown("---")
    st.markdown("""<div style='font-family: Orbitron, monospace; font-size: 0.65rem;
                    letter-spacing: 0.2em; color: #444; margin-bottom: 0.5rem;'>
                    HEAD-TO-HEAD DRIVER COMPARISON</div>""", unsafe_allow_html=True)

    driver_map = {row["driver_code"]: row["driver_name"] for _, row in df.iterrows()}
    codes = list(driver_map.keys())

    col1, col2 = st.columns(2)
    with col1:
        d1 = st.selectbox("Driver A", codes, index=0, format_func=lambda x: driver_map[x],
                          key="d1")
    with col2:
        d2 = st.selectbox("Driver B", codes, index=1, format_func=lambda x: driver_map[x],
                          key="d2")

    if d1 != d2:
        r1 = df[df["driver_code"] == d1].iloc[0]
        r2 = df[df["driver_code"] == d2].iloc[0]

        metrics = ["total_points","wins","podiums","pole_positions",
                   "social_followers_m","fan_value_score","popularity_efficiency"]
        labels  = ["Points","Wins","Podiums","Poles",
                   "Followers (M)","Fan Value","Pop. Efficiency"]

        fig2 = go.Figure()
        c1_color = DRIVER_COLORS.get(d1, "#E10600")
        c2_color = DRIVER_COLORS.get(d2, "#3671C6")

        fig2.add_trace(go.Bar(
            name=r1["driver_name"], x=labels,
            y=[r1[m] for m in metrics],
            marker=dict(color=c1_color),
            hovertemplate="%{x}: %{y:.2f}<extra>" + r1["driver_name"] + "</extra>",
        ))
        fig2.add_trace(go.Bar(
            name=r2["driver_name"], x=labels,
            y=[r2[m] for m in metrics],
            marker=dict(color=c2_color),
            hovertemplate="%{x}: %{y:.2f}<extra>" + r2["driver_name"] + "</extra>",
        ))

        fig2.update_layout(
            barmode="group",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Rajdhani", color="#CCC"),
            title=dict(
                text=f"{r1['driver_name']} vs {r2['driver_name']}",
                font=dict(family="Orbitron, monospace", color="#FFF", size=13),
            ),
            xaxis=dict(gridcolor="#1A1A1A", tickfont=dict(color="#888")),
            yaxis=dict(gridcolor="#1A1A1A", tickfont=dict(color="#888")),
            legend=dict(bgcolor="rgba(0,0,0,0)"),
            margin=dict(l=10, r=10, t=50, b=10),
        )
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("Please select two different drivers to compare.")
