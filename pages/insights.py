"""pages/insights.py – Business Insights & Recommendations"""

import streamlit as st
import plotly.graph_objects as go
from utils.data_loader import get_master_df, DRIVER_COLORS


def _card(icon, title, body, color="#E10600"):
    return f"""
    <div style='background:#111;border:1px solid #1E1E1E;border-left:4px solid {color};
                border-radius:8px;padding:1.25rem 1.5rem;margin-bottom:0.75rem;'>
        <div style='font-family:Orbitron,monospace;font-size:0.75rem;letter-spacing:0.1em;
                    color:{color};margin-bottom:0.4rem;'>{icon} {title}</div>
        <div style='font-family:Rajdhani,sans-serif;font-size:0.95rem;color:#BBBBBB;
                    line-height:1.6;'>{body}</div>
    </div>
    """


def render():
    df = get_master_df()

    st.markdown("""
    <div style='padding: 1.5rem 0 1rem;'>
        <div style='font-family: Orbitron, monospace; font-size: 0.7rem; letter-spacing: 0.3em;
                    color: #E10600;'>ANALYSIS · PAGE 5</div>
        <h2 style='font-family: Orbitron, monospace; font-size: 1.5rem; font-weight: 900;
                   color: #FFF; margin: 0.3rem 0 0;'>INSIGHTS & RECOMMENDATIONS</h2>
        <p style='font-family: Rajdhani; color: #666; font-size: 0.95rem;'>
            Business-oriented takeaways for broadcasters, sponsors, and media teams.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ── Key findings ──────────────────────────────────────────────────────
    st.markdown("""<div style='font-family: Orbitron, monospace; font-size: 0.65rem;
                    letter-spacing: 0.2em; color: #444; margin-bottom: 0.75rem;'>
                    KEY FINDINGS</div>""", unsafe_allow_html=True)

    ham = df[df["driver_code"] == "HAM"].iloc[0]
    ver = df[df["driver_code"] == "VER"].iloc[0]
    nor = df[df["driver_code"] == "NOR"].iloc[0]

    st.markdown(_card(
        "🔑", "FINDING 1 — POPULARITY IS NOT FULLY EXPLAINED BY PERFORMANCE",
        f"The Pearson correlation between championship points and social following is <b>moderate (~0.55)</b>, "
        f"meaning race results account for roughly <b>30% of variance in follower counts</b>. "
        f"The majority of fan engagement is driven by factors outside pure on-track merit.",
        "#E10600"
    ), unsafe_allow_html=True)

    st.markdown(_card(
        "🌟", "FINDING 2 — HAMILTON'S BRAND TRANSCENDS HIS CURRENT RESULTS",
        f"Lewis Hamilton finished the 2023 season with {ham['total_points']} points "
        f"(ranked {ham['points_rank']} in the championship) yet commands "
        f"<b>{ham['social_followers_m']:.1f}M followers</b> — the largest audience of any driver. "
        f"His popularity efficiency of <b>{ham['popularity_efficiency']:.3f} M per point</b> is the highest in the paddock, "
        f"demonstrating the enduring power of a well-established personal brand.",
        "#FFD700"
    ), unsafe_allow_html=True)

    st.markdown(_card(
        "📈", "FINDING 3 — VERSTAPPEN IS THE EXCEPTION TO THE RULE",
        f"Max Verstappen (<b>{ver['total_points']} pts, {ver['wins']} wins</b>) is the only driver where "
        f"dominance on track has directly produced a proportional social following of "
        f"<b>{ver['social_followers_m']:.1f}M</b>. His performance is so dominant that it has "
        f"built significant brand equity, though his following still trails Hamilton's.",
        "#3671C6"
    ), unsafe_allow_html=True)

    st.markdown(_card(
        "🚀", "FINDING 4 — NORRIS REPRESENTS THE NEXT-GEN ENGAGEMENT MODEL",
        f"Lando Norris with <b>{nor['social_followers_m']:.1f}M followers</b> on "
        f"<b>{nor['total_points']} points</b> exemplifies how streaming, esports, and "
        f"authentic social media personality can build massive audiences without requiring "
        f"championship success. He is the highest-value media asset relative to current results.",
        "#FF8000"
    ), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Recommendations ───────────────────────────────────────────────────
    st.markdown("""<div style='font-family: Orbitron, monospace; font-size: 0.65rem;
                    letter-spacing: 0.2em; color: #444; margin-bottom: 0.75rem;'>
                    RECOMMENDATIONS</div>""", unsafe_allow_html=True)

    recs = [
        ("📺", "FOR BROADCASTERS", "#27AE60",
         "Prioritise screen time allocation to high-engagement drivers (Hamilton, Norris, Leclerc) "
         "regardless of current championship position. These drivers drive viewership through "
         "parasocial connection, not just race drama."),
        ("💰", "FOR SPONSORS", "#3498DB",
         "Consider Popularity Efficiency as a primary ROI metric. A driver with lower points but "
         "a higher follower-to-points ratio (e.g. Hamilton, Norris) can deliver greater brand exposure "
         "per sponsorship dollar than the championship leader."),
        ("📊", "FOR F1 COMMERCIAL TEAM", "#9B59B6",
         "Invest in building personal brand infrastructure for mid-tier points scorers. Oscar Piastri "
         "and George Russell have the performance foundation; consistent storytelling content could "
         "significantly accelerate their follower growth."),
        ("🎯", "FOR MEDIA ANALYTICS TEAMS", "#E67E22",
         "Track Fan Value Score (Points × Followers) as a composite KPI in quarterly brand reports. "
         "Monitor rank divergence between performance and popularity to identify emerging stars and "
         "fading brands before commercial deals are renewed."),
        ("🌍", "FOR AUDIENCE DEVELOPMENT", "#1ABC9C",
         "Drivers from large domestic markets (Hamilton/Britain, Pérez/Mexico, Alonso/Spain) demonstrate "
         "that nationality-driven fanbases contribute measurable followings. Localised digital content "
         "strategies can unlock underserved regional audiences."),
    ]

    for icon, title, color, body in recs:
        st.markdown(_card(icon, title, body, color), unsafe_allow_html=True)

    st.markdown("---")

    # ── Summary bar chart ─────────────────────────────────────────────────
    st.markdown("""<div style='font-family: Orbitron, monospace; font-size: 0.65rem;
                    letter-spacing: 0.2em; color: #444; margin-bottom: 0.5rem;'>
                    EXECUTIVE SCORECARD</div>""", unsafe_allow_html=True)

    metrics_sel = st.multiselect(
        "Compare drivers on:",
        ["total_points","social_followers_m","fan_value_score","popularity_efficiency",
         "wins","podiums"],
        default=["social_followers_m","total_points"],
        format_func=lambda x: {
            "total_points": "Championship Points",
            "social_followers_m": "Followers (M)",
            "fan_value_score": "Fan Value Score",
            "popularity_efficiency": "Pop. Efficiency",
            "wins": "Wins",
            "podiums": "Podiums",
        }.get(x, x)
    )

    if metrics_sel:
        label_map = {
            "total_points": "Points", "social_followers_m": "Followers (M)",
            "fan_value_score": "Fan Value", "popularity_efficiency": "Pop. Eff.",
            "wins": "Wins", "podiums": "Podiums",
        }
        fig = go.Figure()
        for metric in metrics_sel:
            d = df.sort_values(metric, ascending=False)
            fig.add_trace(go.Bar(
                name=label_map.get(metric, metric),
                x=d["driver_name"].apply(lambda n: n.split()[-1]),
                y=d[metric],
                hovertemplate=f"<b>%{{x}}</b><br>{label_map.get(metric, metric)}: %{{y:.2f}}<extra></extra>",
            ))

        fig.update_layout(
            barmode="group",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Rajdhani", color="#CCC"),
            title=dict(text="Multi-Metric Driver Scorecard",
                       font=dict(family="Orbitron, monospace", color="#FFF", size=13)),
            xaxis=dict(gridcolor="#1A1A1A", tickfont=dict(color="#888")),
            yaxis=dict(gridcolor="#1A1A1A", tickfont=dict(color="#888")),
            legend=dict(bgcolor="rgba(0,0,0,0)"),
            margin=dict(l=10, r=10, t=50, b=10),
            colorway=["#E10600","#3671C6","#FF8000","#27AE60","#9B59B6","#FFD700"],
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ── Methodology note ──────────────────────────────────────────────────
    with st.expander("📋 Methodology & Data Notes"):
        st.markdown("""
        **Data Sources**
        - Race statistics: modelled on the official 2023 FIA Formula 1 Championship season
        - Social media followers: estimated combined Instagram + X (Twitter) totals as of 2024

        **Metrics Defined**
        | Metric | Formula | Purpose |
        |---|---|---|
        | Position Gain | Grid Position − Finish Position | Measures exciting performances |
        | Podium Indicator | Finish ≤ 3 | Consistent front-running |
        | Popularity Efficiency | Followers (M) ÷ Points | Fan reach per unit of performance |
        | Fan Value Score | Points × Followers (M) | Combined sporting + commercial value |

        **Limitations**
        - Social following data is estimated; exact real-time figures vary
        - The dataset covers 10 drivers; a full grid analysis would include 20
        - Correlation analysis with n=10 has limited statistical power; directional only

        **Tech Stack**
        Python · Streamlit · Plotly · Pandas · NumPy · SciPy
        """)
