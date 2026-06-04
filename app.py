import streamlit as st

st.set_page_config(
    page_title="F1 Fan Engagement Analytics",
    page_icon="🏎️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;600;700&display=swap');

:root {
    --f1-red: #E10600;
    --f1-dark: #0A0A0A;
    --f1-card: #111111;
    --f1-border: #222222;
    --f1-gold: #FFD700;
    --f1-silver: #C0C0C0;
    --f1-accent: #FF6B35;
    --text-primary: #FFFFFF;
    --text-secondary: #999999;
}

html, body, [class*="css"] {
    font-family: 'Rajdhani', sans-serif;
    background-color: var(--f1-dark);
    color: var(--text-primary);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0D0D0D;
    border-right: 1px solid var(--f1-border);
}
[data-testid="stSidebar"] .block-container { padding-top: 1rem; }

/* Hide default Streamlit header */
#MainMenu, footer, header { visibility: hidden; }

/* Metric cards */
[data-testid="stMetric"] {
    background: var(--f1-card);
    border: 1px solid var(--f1-border);
    border-radius: 8px;
    padding: 1rem;
    border-left: 3px solid var(--f1-red);
}
[data-testid="stMetricLabel"] { color: var(--text-secondary) !important; font-family: 'Rajdhani', sans-serif; }
[data-testid="stMetricValue"] { color: var(--text-primary) !important; font-family: 'Orbitron', monospace; font-size: 1.4rem !important; }

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #111;
    border-bottom: 1px solid var(--f1-border);
    gap: 0;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'Orbitron', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.05em;
    color: var(--text-secondary);
    border-bottom: 2px solid transparent;
    padding: 0.75rem 1.25rem;
}
.stTabs [aria-selected="true"] {
    color: var(--f1-red) !important;
    border-bottom: 2px solid var(--f1-red) !important;
    background: transparent !important;
}

/* Dividers */
hr { border-color: var(--f1-border) !important; }

/* DataFrames */
[data-testid="stDataFrame"] { border: 1px solid var(--f1-border); border-radius: 6px; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1rem 0 1.5rem;'>
        <div style='font-family: Orbitron, monospace; font-size: 1.1rem; font-weight: 900;
                    color: #E10600; letter-spacing: 0.1em;'>🏎️ F1 ANALYTICS</div>
        <div style='font-family: Rajdhani, sans-serif; font-size: 0.8rem;
                    color: #666; margin-top: 4px; letter-spacing: 0.15em;'>FAN ENGAGEMENT DASHBOARD</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    pages = {
        "🏠 Executive Summary": "home",
        "📊 Performance Analysis": "performance",
        "❤️ Popularity Analysis": "popularity",
        "🔗 Performance vs Popularity": "correlation",
        "💡 Insights & Recommendations": "insights",
    }

    if "page" not in st.session_state:
        st.session_state.page = "home"

    for label, key in pages.items():
        active = st.session_state.page == key
        btn_style = f"""
        <div onclick="void(0)" style='
            padding: 0.6rem 1rem;
            margin: 2px 0;
            border-radius: 6px;
            font-family: Rajdhani, sans-serif;
            font-weight: {"700" if active else "400"};
            font-size: 0.9rem;
            color: {"#FFFFFF" if active else "#888888"};
            background: {"#1A1A1A" if active else "transparent"};
            border-left: {"3px solid #E10600" if active else "3px solid transparent"};
            cursor: pointer;
        '>{label}</div>
        """
        if st.button(label, key=f"nav_{key}", use_container_width=True):
            st.session_state.page = key
            st.rerun()

    st.markdown("---")

    # ── Profile links ──────────────────────────────────────────────────────
    st.markdown("""
    <div style='padding: 0.5rem 0;'>
        <div style='font-family: Orbitron, monospace; font-size: 0.65rem;
                    color: #444; letter-spacing: 0.15em; margin-bottom: 0.75rem;'>ANALYST PROFILE</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.link_button("📄 CV", "https://your-resume-link.com", use_container_width=True)
    with col2:
        st.link_button("🐙 Git", "https://github.com/yourusername", use_container_width=True)
    with col3:
        st.link_button("💼 LI", "https://www.linkedin.com/in/arushidwivedi05/", use_container_width=True)

    st.markdown("""
    <div style='font-family: Rajdhani, sans-serif; font-size: 0.7rem; color: #333;
                text-align: center; margin-top: 1.5rem;'>
        Data: Ergast API / Kaggle<br>Built with Streamlit · 2024
    </div>
    """, unsafe_allow_html=True)

# ── Page routing ─────────────────────────────────────────────────────────────
page = st.session_state.page

if page == "home":
    from pages import home
    home.render()
elif page == "performance":
    from pages import performance
    performance.render()
elif page == "popularity":
    from pages import popularity
    popularity.render()
elif page == "correlation":
    from pages import correlation
    correlation.render()
elif page == "insights":
    from pages import insights
    insights.render()
