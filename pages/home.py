"""pages/home.py – Executive Summary Dashboard"""

import streamlit as st
from utils.data_loader import get_master_df
from utils.chart_helpers import bar_followers, bar_points, bar_fan_value


def render():
    df = get_master_df()

    # ── Hero header ───────────────────────────────────────────────────────
    st.markdown("""
    <div style='padding: 2rem 0 1.5rem;'>
        <div style='font-family: Orbitron, monospace; font-size: 0.75rem; letter-spacing: 0.3em;
                    color: #E10600; margin-bottom: 0.5rem;'>FORMULA 1 · 2023 SEASON</div>
        <h1 style='font-family: Orbitron, monospace; font-size: 2rem; font-weight: 900;
                   color: #FFFFFF; margin: 0; line-height: 1.1;'>
            FAN ENGAGEMENT<br>ANALYTICS
        </h1>
        <p style='font-family: Rajdhani, sans-serif; font-size: 1rem; color: #777;
                  margin-top: 0.75rem; max-width: 600px;'>
            An end-to-end media analytics investigation into what drives Formula 1 fan engagement —
            race performance, personal brand, or something in between.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ── KPI Cards ─────────────────────────────────────────────────────────
    st.markdown("""<div style='font-family: Orbitron, monospace; font-size: 0.65rem;
                    letter-spacing: 0.2em; color: #444; margin-bottom: 1rem;'>KEY METRICS</div>""",
                unsafe_allow_html=True)

    top_followers = df.loc[df["social_followers_m"].idxmax()]
    top_points    = df.loc[df["total_points"].idxmax()]
    top_fanval    = df.loc[df["fan_value_score"].idxmax()]
    top_popeff    = df.loc[df["popularity_efficiency"].idxmax()]

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("🏆 Most Popular Driver",
                  top_followers["driver_name"].split()[-1],
                  f"{top_followers['social_followers_m']:.1f}M followers")
    with c2:
        st.metric("⚡ Top Points Scorer",
                  top_points["driver_name"].split()[-1],
                  f"{top_points['total_points']} pts")
    with c3:
        st.metric("💎 Highest Fan Value",
                  top_fanval["driver_name"].split()[-1],
                  f"Score: {top_fanval['fan_value_score']:.0f}")
    with c4:
        st.metric("📈 Pop. Efficiency Leader",
                  top_popeff["driver_name"].split()[-1],
                  f"{top_popeff['popularity_efficiency']:.3f} M/pt")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Summary charts ────────────────────────────────────────────────────
    col_l, col_r = st.columns(2)
    with col_l:
        st.plotly_chart(bar_followers(df), use_container_width=True)
    with col_r:
        st.plotly_chart(bar_points(df), use_container_width=True)

    # ── Leaderboard table ─────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("""<div style='font-family: Orbitron, monospace; font-size: 0.65rem;
                    letter-spacing: 0.2em; color: #444; margin-bottom: 0.75rem;'>
                    DRIVER RANKINGS OVERVIEW</div>""", unsafe_allow_html=True)

    display = df[[
        "driver_name","team","total_points","wins","podiums",
        "social_followers_m","fan_value_score","popularity_efficiency"
    ]].rename(columns={
        "driver_name":            "Driver",
        "team":                   "Team",
        "total_points":           "Points",
        "wins":                   "Wins",
        "podiums":                "Podiums",
        "social_followers_m":     "Followers (M)",
        "fan_value_score":        "Fan Value Score",
        "popularity_efficiency":  "Pop. Efficiency",
    })
    display.index = range(1, len(display) + 1)

    st.dataframe(
        display.style
            .background_gradient(subset=["Points"], cmap="YlOrRd")
            .background_gradient(subset=["Followers (M)"], cmap="Blues")
            .format({"Followers (M)": "{:.1f}", "Fan Value Score": "{:.0f}",
                     "Pop. Efficiency": "{:.4f}"}),
        use_container_width=True,
        height=400,
    )

    # ── About section ─────────────────────────────────────────────────────
    st.markdown("---")
    with st.expander("📋 About this project"):
        st.markdown("""
        **What Drives Formula 1 Fan Engagement?**

        This project investigates whether race performance alone drives fan popularity —
        or whether personality, brand, and media visibility play an equally important role.

        **Data sources**
        - Race statistics modelled on the 2023 FIA Formula 1 World Championship season
        - Social media follower estimates (Instagram + Twitter combined, 2024)

        **Methodology**
        - Feature engineering: Position Gain, Podium Indicator, Popularity Efficiency, Fan Value Score
        - Correlation analysis to quantify the performance–popularity relationship
        - Business-oriented KPIs aligned with broadcast and sponsorship decision-making

        **Navigate** using the sidebar to explore Performance, Popularity, and Correlation analyses.
        """)
