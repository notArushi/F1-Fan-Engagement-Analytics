"""pages/performance.py – Performance Analysis"""

import streamlit as st
import plotly.graph_objects as go
from utils.data_loader import get_master_df, load_race_results, DRIVER_COLORS, DRIVERS
from utils.chart_helpers import bar_points, bar_wins, bar_podiums, position_gain_chart, radar_driver


def render():
    df       = get_master_df()
    race_df  = load_race_results()

    st.markdown("""
    <div style='padding: 1.5rem 0 1rem;'>
        <div style='font-family: Orbitron, monospace; font-size: 0.7rem; letter-spacing: 0.3em;
                    color: #E10600;'>ANALYSIS · PAGE 2</div>
        <h2 style='font-family: Orbitron, monospace; font-size: 1.5rem; font-weight: 900;
                   color: #FFF; margin: 0.3rem 0 0;'>PERFORMANCE ANALYSIS</h2>
        <p style='font-family: Rajdhani; color: #666; font-size: 0.95rem;'>
            Championship standings, race victories, and on-track consistency metrics.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ── Season KPIs ───────────────────────────────────────────────────────
    top = df.iloc[0]
    most_wins = df.loc[df["wins"].idxmax()]
    most_pods = df.loc[df["podiums"].idxmax()]
    most_poles = df.loc[df["pole_positions"].idxmax()]

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("🥇 Champion", top["driver_name"].split()[-1], f"{top['total_points']} pts")
    with c2:
        st.metric("🏁 Most Wins", most_wins["driver_name"].split()[-1], f"{most_wins['wins']} wins")
    with c3:
        st.metric("🏆 Most Podiums", most_pods["driver_name"].split()[-1], f"{most_pods['podiums']} podiums")
    with c4:
        st.metric("⚡ Most Poles", most_poles["driver_name"].split()[-1], f"{most_poles['pole_positions']} poles")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Main charts row 1 ─────────────────────────────────────────────────
    col_l, col_r = st.columns(2)
    with col_l:
        st.plotly_chart(bar_points(df), use_container_width=True)
    with col_r:
        st.plotly_chart(bar_wins(df), use_container_width=True)

    col_l2, col_r2 = st.columns(2)
    with col_l2:
        st.plotly_chart(bar_podiums(df), use_container_width=True)
    with col_r2:
        st.plotly_chart(position_gain_chart(race_df), use_container_width=True)

    st.markdown("---")

    # ── Points accumulation over season ───────────────────────────────────
    st.markdown("""<div style='font-family: Orbitron, monospace; font-size: 0.65rem;
                    letter-spacing: 0.2em; color: #444; margin-bottom: 0.5rem;'>
                    POINTS ACCUMULATION</div>""", unsafe_allow_html=True)

    # Build cumulative points per driver
    cumulative = (race_df.sort_values("race_number")
                  .groupby(["driver_code", "race_number"])["points"]
                  .sum().reset_index())
    cumulative["cumulative_pts"] = (cumulative
                                    .groupby("driver_code")["points"]
                                    .cumsum())

    # Top 6 only for readability
    top6 = df.head(6)["driver_code"].tolist()

    fig = go.Figure()
    from utils.data_loader import RACE_EVENTS
    for code in top6:
        sub = cumulative[cumulative["driver_code"] == code]
        color = DRIVER_COLORS.get(code, "#888")
        fig.add_trace(go.Scatter(
            x=sub["race_number"],
            y=sub["cumulative_pts"],
            mode="lines+markers",
            name=DRIVERS[code]["name"],
            line=dict(color=color, width=2.5),
            marker=dict(size=5, color=color),
            hovertemplate=f"<b>{DRIVERS[code]['name']}</b><br>Race %{{x}}<br>Pts: %{{y}}<extra></extra>",
        ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Rajdhani, sans-serif", color="#CCCCCC"),
        title=dict(text="Cumulative Championship Points – Top 6 Drivers",
                   font=dict(family="Orbitron, monospace", color="#FFF", size=13)),
        xaxis=dict(title="Race Number", gridcolor="#1A1A1A", tickfont=dict(color="#888")),
        yaxis=dict(title="Cumulative Points", gridcolor="#1A1A1A", tickfont=dict(color="#888")),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
        margin=dict(l=10, r=10, t=50, b=10),
        height=400,
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ── Per-driver radar ───────────────────────────────────────────────────
    st.markdown("""<div style='font-family: Orbitron, monospace; font-size: 0.65rem;
                    letter-spacing: 0.2em; color: #444; margin-bottom: 0.5rem;'>
                    DRIVER RADAR COMPARISON</div>""", unsafe_allow_html=True)

    driver_names = {row["driver_code"]: row["driver_name"] for _, row in df.iterrows()}
    sel = st.selectbox("Select a driver", options=list(driver_names.keys()),
                       format_func=lambda x: driver_names[x])
    st.plotly_chart(radar_driver(df, sel), use_container_width=True)
