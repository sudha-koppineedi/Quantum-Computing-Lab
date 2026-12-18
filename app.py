"""
Quantum Computing Lab - Streamlit Web Application Entrypoint.
Uses Streamlit native sidebar navigation for 100% reliable rendering.
"""

import streamlit as st

# Configure page layout and title before importing UI modules
st.set_page_config(
    page_title="Quantum Computing Lab",
    page_icon="http://data:image/svg+xml;base64,PHN2Zz48L3N2Zz4=",
    layout="wide",
    initial_sidebar_state="expanded",
)

from ui.components import load_css
from views.home import render_home_page
from views.experiments import render_experiment_page
from views.learn import render_learn_page

# Load custom CSS styles
load_css()

# Initialize session state variables
if "nav_page" not in st.session_state:
    st.session_state["nav_page"] = "Home"

if "theme" not in st.session_state:
    st.session_state["theme"] = "light"

if "history" not in st.session_state:
    st.session_state["history"] = []

current_page = st.session_state.get("nav_page", "Home")

# ============================================================
# NATIVE STREAMLIT SIDEBAR NAVIGATION
# ============================================================

with st.sidebar:
    # Branding Banner
    st.markdown(
        """
        <div class="ql-sidebar-brand">
            <div class="brand-logo-icon"></div>
            <div>
                <div class="ql-brand-title">QuantumLab</div>
                <div style="font-size: 0.75rem; color: #687A45; font-weight: 600;">Interactive Simulator</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Category 1: HOME
    st.markdown(
        "<div style='font-size: 0.72rem; font-weight: 800; color: #687A45; margin-top: 0.5rem; letter-spacing: 0.08em; text-transform: uppercase;'>HOME</div>",
        unsafe_allow_html=True,
    )

    if st.button("Home", key="nav_home_btn", type="primary" if current_page == "Home" else "secondary"):
        st.session_state["nav_page"] = "Home"
        st.rerun()

    # Category 2: EXPERIMENTS
    st.markdown(
        "<div style='font-size: 0.72rem; font-weight: 800; color: #687A45; margin-top: 1rem; letter-spacing: 0.08em; text-transform: uppercase;'>EXPERIMENTS</div>",
        unsafe_allow_html=True,
    )

    if st.button("Superposition", key="nav_super_btn", type="primary" if current_page == "Superposition" else "secondary"):
        st.session_state["nav_page"] = "Superposition"
        st.rerun()

    if st.button("Entanglement", key="nav_entangle_btn", type="primary" if current_page == "Entanglement" else "secondary"):
        st.session_state["nav_page"] = "Entanglement"
        st.rerun()

    if st.button("Interference", key="nav_interf_btn", type="primary" if current_page == "Interference" else "secondary"):
        st.session_state["nav_page"] = "Interference"
        st.rerun()

    # Category 3: LEARN
    st.markdown(
        "<div style='font-size: 0.72rem; font-weight: 800; color: #687A45; margin-top: 1rem; letter-spacing: 0.08em; text-transform: uppercase;'>LEARN</div>",
        unsafe_allow_html=True,
    )

    if st.button("Learn", key="nav_learn_btn", type="primary" if current_page == "Learn" else "secondary"):
        st.session_state["nav_page"] = "Learn"
        st.rerun()

    # Category 4: THEME
    st.markdown(
        "<div style='font-size: 0.72rem; font-weight: 800; color: #687A45; margin-top: 1rem; letter-spacing: 0.08em; text-transform: uppercase;'>THEME</div>",
        unsafe_allow_html=True,
    )
    theme_choice = st.radio(
        "Select Theme",
        options=["Light", "Dark"],
        index=0 if st.session_state["theme"] == "light" else 1,
        key="theme_radio_selector",
        label_visibility="collapsed",
    )
    new_theme = theme_choice.lower()
    if new_theme != st.session_state["theme"]:
        st.session_state["theme"] = new_theme
        st.rerun()

    # Session Experiment History Expander
    st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)
    with st.expander("Session History", expanded=False):
        history = st.session_state.get("history", [])
        if history:
            for item in reversed(history[-5:]):
                st.markdown(
                    f"""
                    <div style="font-size: 0.78rem; border-bottom: 1px solid #E6E0D4; padding: 0.3rem 0;">
                        <b>{item['experiment']}</b> • {item['shots']} shots
                        <br><span style="color: #687A45; font-weight: 700;">Top: {item['top_state']}</span> ({item['timestamp']})
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            if st.button("Clear History", key="clear_hist_btn", type="secondary"):
                st.session_state["history"] = []
                st.rerun()
        else:
            st.markdown(
                '<div style="font-size: 0.78rem;">No experiments run yet in this session.</div>',
                unsafe_allow_html=True,
            )

    # Footer Info Card
    st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)
    st.markdown(
        """
        <div style="border: 1px solid #E6E0D4; border-radius: 10px; padding: 0.8rem; font-size: 0.78rem;">
            <div style="font-weight: 700; margin-bottom: 0.2rem;">College Project</div>
            <div style="color: #5C6053;">Quantum Computing Simulator</div>
            <div style="color: #687A45; font-size: 0.72rem; margin-top: 0.3rem;">Qiskit Aer Engine • Local</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# Render main page view
if current_page == "Home":
    render_home_page()
elif current_page in ["Superposition", "Entanglement", "Interference"]:
    render_experiment_page(current_page)
elif current_page == "Learn":
    render_learn_page()
