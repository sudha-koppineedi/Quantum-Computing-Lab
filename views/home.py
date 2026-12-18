"""
Home Page view for Quantum Computing Lab.
Emoji-free with clean monochrome line icons and Home Experiment Previews.
"""

import streamlit as st
from ui.components import render_animated_hero_visual, render_bloch_illustration
from ui import icons


def render_home_page():
    """Renders the Home Page with prominent moving hero visual centerpiece."""

    st.markdown('<div class="ql-badge">EXPLORE • LEARN • EXPERIMENT</div>', unsafe_allow_html=True)

    # Hero section: Left Text & Action Buttons | Right Prominent Moving Visual
    col1, col2 = st.columns([1.05, 0.95], gap="large")

    with col1:
        st.markdown(
            """
            <h1 class="ql-title">Quantum<br>Computing Lab</h1>
            <p class="ql-subtitle">
                An interactive educational platform to visualize, simulate, and understand 
                the fundamental principles of quantum computing.
            </p>
            """,
            unsafe_allow_html=True,
        )

        # Action buttons (clean text)
        btn_col1, btn_col2, _ = st.columns([1.2, 1.1, 0.4])
        with btn_col1:
            if st.button("Start Experiment", key="home_start_exp"):
                st.session_state["nav_page"] = "Superposition"
                st.rerun()
        with btn_col2:
            if st.button("Learn More", key="home_learn_more", type="secondary"):
                st.session_state["nav_page"] = "Learn"
                st.rerun()

    with col2:
        # Prominent moving quantum visual centerpiece
        render_animated_hero_visual()

    st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)

    # Home Experiment Preview Section
    st.markdown(
        """
        <div style="font-weight: 800; font-size: 1.3rem; color: #292B24; margin-bottom: 1rem;">
            Interactive Experiments
        </div>
        """,
        unsafe_allow_html=True,
    )

    exp_col1, exp_col2, exp_col3 = st.columns(3)

    with exp_col1:
        st.markdown(
            f"""
            <div class="ql-card">
                <div class="ql-icon-wrapper olive">{icons.ICON_SUPERPOSITION}</div>
                <div style="font-weight: 700; font-size: 1.05rem; color: #292B24; margin-bottom: 0.4rem;">Superposition</div>
                <div style="font-size: 0.85rem; color: #5C6053; line-height: 1.4; margin-bottom: 1rem;">
                    Explore how a Hadamard gate creates a balanced probability distribution across states.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Open Experiment", key="preview_super"):
            st.session_state["nav_page"] = "Superposition"
            st.rerun()

    with exp_col2:
        st.markdown(
            f"""
            <div class="ql-card">
                <div class="ql-icon-wrapper olive">{icons.ICON_ENTANGLEMENT}</div>
                <div style="font-weight: 700; font-size: 1.05rem; color: #292B24; margin-bottom: 0.4rem;">Entanglement</div>
                <div style="font-size: 0.85rem; color: #5C6053; line-height: 1.4; margin-bottom: 1rem;">
                    Observe correlated measurement results from two entangled qubits.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Open Experiment", key="preview_entangle"):
            st.session_state["nav_page"] = "Entanglement"
            st.rerun()

    with exp_col3:
        st.markdown(
            f"""
            <div class="ql-card">
                <div class="ql-icon-wrapper olive">{icons.ICON_INTERFERENCE}</div>
                <div style="font-weight: 700; font-size: 1.05rem; color: #292B24; margin-bottom: 0.4rem;">Interference</div>
                <div style="font-size: 0.85rem; color: #5C6053; line-height: 1.4; margin-bottom: 1rem;">
                    See how applying two Hadamard gates returns the qubit to its initial state.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Open Experiment", key="preview_interf"):
            st.session_state["nav_page"] = "Interference"
            st.rerun()

    st.markdown("<div style='margin-top: 2.5rem;'></div>", unsafe_allow_html=True)

    # What is a Qubit Educational Card (Text Left, Static Bloch Sphere Right)
    st.markdown(
        f"""
        <div class="ql-card" style="margin-bottom: 1.5rem;">
            <div style="font-weight: 800; font-size: 1.2rem; color: #292B24; margin-bottom: 0.5rem; display: flex; align-items: center; gap: 0.6rem;">
                {icons.ICON_QUBIT} <span>What is a Qubit?</span>
            </div>
            <div style="font-size: 0.95rem; color: #292B24; line-height: 1.6;">
                Unlike a classical bit which is strictly <b>0</b> or <b>1</b>, a quantum bit (<b>qubit</b>) is the fundamental unit of quantum information.
                <br><br>
                Before observation, a qubit can exist in a <b>superposition</b> of both |0⟩ and |1⟩ states simultaneously. 
                Measuring the qubit collapses its state into a definite classical 0 or 1 outcome.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    bloch_col1, bloch_col2 = st.columns([1.1, 0.9])
    with bloch_col1:
        st.markdown(
            """
            <div class="ql-card" style="height: 100%; display: flex; flex-direction: column; justify-content: center;">
                <div style="font-weight: 700; font-size: 1.05rem; color: #687A45; margin-bottom: 0.5rem;">
                    Bloch Sphere Representation
                </div>
                <div style="font-size: 0.88rem; color: #5C6053; line-height: 1.5;">
                    The Bloch sphere is a geometrical representation of the pure state space of a two-level quantum system (qubit). 
                    The north pole represents state <b>|0⟩</b> and the south pole represents state <b>|1⟩</b>.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with bloch_col2:
        render_bloch_illustration()
