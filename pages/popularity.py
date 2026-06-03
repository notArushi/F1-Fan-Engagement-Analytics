"""pages/popularity.py – Popularity Analysis"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from utils.data_loader import get_master_df, DRIVER_COLORS, TEAM_COLORS
from utils.chart_helpers import bar_followers, bar_pop_efficiency, bar_fan_value


def render():
    df = get_master_df()

    st.markdown("""
    <div style='padding: 1.5rem 0 1rem;'>
        <div style='font-family: Orbitron, monospace; font-size: 0.7rem; letter-spacing: 0.3em;
                    color: #E10600;'>ANALYSIS · PAGE 3</div>
        <h2 style='font-family: Orbitron, monospace; font-size: 1.5rem; font-weight: 900;
                   color: #FFF; margin: 0.3rem 0 0;'>POPULARITY ANALYSIS</h2>
        <p style='font-family: Rajdhani; color: #666; font-size: 0.95rem;'>
            Social following, brand efficiency, and fan value metrics for each driver.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ── KPIs ──────────────────────────────────────────────────────────────
    top_fol   = df.loc[df["social_followers_m"].idxmax()]
    top_eff   = df.loc[df["popularity_efficiency"].idxmax()]
    top_fv    = df.loc[df["fan_value_score"].idxmax()]
    total_fol = df["social_followers_m"].sum()

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("👥 Most Followed", top_fol["driver_name"].split()[-1],
                  f"{top_fol['social_followers_m']:.1f}M")
    with c2:
        st.metric("📊 Pop. Efficiency", top_eff["driver_name"].split()[-1],
                  f"{top_eff['popularity_efficiency']:.3f} M/pt")
    with c3:
        st.metric("💎 Fan Value", top_fv["driver_name"].split()[-1],
                  f"{top_fv['fan_value_score']:.0f}")
    with c4:
        st.metric("🌍 Total Grid Following", f"{total_fol:.1f}M", "combined followers")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Charts row 1 ──────────────────────────────────────────────────────
    col_l, col_r = st.columns(2)
    with col_l:
        st.plotly_chart(bar_followers(df), use_container_width=True)
    with col_r:
        st.plotly_chart(bar_pop_efficiency(df), use_container_width=True)

    # ── Fan value full-width ───────────────────────────────────────────────
    st.plotly_chart(bar_fan_value(df), use_container_width=True)

    st.markdown("---")

    # ── Bubble chart: followers vs points, sized by fan value ─────────────
    st.markdown("""<div style='font-family: Orbitron, monospace; font-size: 0.65rem;
                    letter-spacing: 0.2em; color: #444; margin-bottom: 0.5rem;'>
                    FOLLOWER VS POINTS BUBBLE CHART</div>""", unsafe_allow_html=True)

    fig = go.Figure()
    for _, row in df.iterrows():
        color = DRIVER_COLORS.get(row["driver_code"], "#888")
        size  = max(row["fan_value_score"] / 100, 10)
        fig.add_trace(go.Scatter(
            x=[row["total_points"]],
            y=[row["social_followers_m"]],
            mode="markers+text",
            marker=dict(size=min(size, 80), color=color, opacity=0.8,
                        line=dict(color="#fff", width=1)),
            text=[row["driver_name"].split()[-1]],
            textposition="top center",
            textfont=dict(color="#ccc", size=10),
            name=row["driver_name"],
            showlegend=False,
            hovertemplate=(
                f"<b>{row['driver_name']}</b><br>"
                f"Points: {row['total_points']}<br>"
                f"Followers: {row['social_followers_m']:.1f}M<br>"
                f"Fan Value: {row['fan_value_score']:.0f}<extra></extra>"
            ),
        ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Rajdhani, sans-serif", color="#CCC"),
        title=dict(text="Followers vs Points — Bubble size = Fan Value Score",
                   font=dict(family="Orbitron, monospace", color="#FFF", size=13)),
        xaxis=dict(title="Championship Points", gridcolor="#1A1A1A", tickfont=dict(color="#888")),
        yaxis=dict(title="Social Followers (M)", gridcolor="#1A1A1A", tickfont=dict(color="#888")),
        margin=dict(l=10, r=10, t=50, b=10),
        height=450,
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ── Team breakdown ─────────────────────────────────────────────────────
    st.markdown("""<div style='font-family: Orbitron, monospace; font-size: 0.65rem;
                    letter-spacing: 0.2em; color: #444; margin-bottom: 0.5rem;'>
                    TEAM-LEVEL FOLLOWING</div>""", unsafe_allow_html=True)

    team_df = (df.groupby("team")["social_followers_m"].sum()
               .reset_index().sort_values("social_followers_m", ascending=True))
    team_colors = [TEAM_COLORS.get(t, "#888") for t in team_df["team"]]

    fig2 = go.Figure(go.Bar(
        x=team_df["social_followers_m"],
        y=team_df["team"],
        orientation="h",
        marker=dict(color=team_colors),
        text=[f"{v:.1f}M" for v in team_df["social_followers_m"]],
        textposition="outside",
        textfont=dict(color="#CCC", size=11),
        hovertemplate="<b>%{y}</b><br>Total Followers: %{x:.1f}M<extra></extra>",
    ))
    fig2.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Rajdhani", color="#CCC"),
        title=dict(text="Combined Driver Following by Team",
                   font=dict(family="Orbitron, monospace", color="#FFF", size=13)),
        xaxis=dict(title="Followers (M)", gridcolor="#1A1A1A", tickfont=dict(color="#888")),
        yaxis=dict(tickfont=dict(color="#CCCCCC")),
        margin=dict(l=10, r=10, t=50, b=10),
    )
    st.plotly_chart(fig2, use_container_width=True)
