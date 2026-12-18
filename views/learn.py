"""
Learn Page view for Quantum Computing Lab.
Presents all 5 core quantum concepts: Qubit, Superposition, Entanglement, Interference, Measurement.
Completely emoji-free with clean monochrome line icons.
"""

import streamlit as st
from ui.components import render_header
from ui import icons


def render_learn_page():
    """Renders the educational Learn page with all 5 core concept cards."""

    render_header(
        title="Learn Quantum Concepts",
        subtitle="Explore the fundamental building blocks of quantum computing in simple terms.",
        badge="EDUCATIONAL GUIDE",
    )

    concepts = [
        {
            "icon": icons.ICON_QUBIT,
            "name": "Qubit",
            "tagline": "The basic unit of quantum information.",
            "desc": (
                "Unlike a classical bit which is strictly 0 or 1, a quantum bit (qubit) can exist "
                "in state |0⟩, state |1⟩, or a linear combination of both states simultaneously."
            ),
            "target": None,
        },
        {
            "icon": icons.ICON_SUPERPOSITION,
            "name": "Superposition",
            "tagline": "Existing in multiple states at once.",
            "desc": (
                "Superposition allows a qubit to hold a blend of |0⟩ and |1⟩ possibilities simultaneously. "
                "Hadamard gates are commonly used to create superposition states in quantum circuits."
            ),
            "target": "Superposition",
        },
        {
            "icon": icons.ICON_ENTANGLEMENT,
            "name": "Entanglement",
            "tagline": "Special correlation between qubits.",
            "desc": (
                "When qubits become entangled, measuring one immediately dictates the outcome of the other. "
                "This quantum correlation is stronger than any classical relationship."
            ),
            "target": "Entanglement",
        },
        {
            "icon": icons.ICON_INTERFERENCE,
            "name": "Interference",
            "tagline": "Amplitudes combining or canceling.",
            "desc": (
                "Quantum states have wave-like probability amplitudes. They can interfere constructively "
                "(amplifying desired states) or destructively (canceling out unwanted outcomes)."
            ),
            "target": "Interference",
        },
        {
            "icon": icons.ICON_MEASUREMENT,
            "name": "Measurement",
            "tagline": "Extracting classical information.",
            "desc": (
                "Measuring a quantum state collapses its fragile superposition into a single classical bit (0 or 1), "
                "with probabilities determined by the square of its quantum state amplitudes."
            ),
            "target": None,
        },
    ]

    # Grid layout: 3 cards top row, 2 cards + summary card bottom row
    row1 = st.columns(3)
    for col, concept in zip(row1, concepts[:3]):
        with col:
            _render_concept_card(concept)

    st.markdown("<div style='margin-top: 1.5rem;'></div>", unsafe_allow_html=True)

    row2 = st.columns(3)
    for col, concept in zip(row2[:2], concepts[3:]):
        with col:
            _render_concept_card(concept)

    # Key Takeaway Summary Card
    with row2[2]:
        st.markdown(
            f"""
            <div class="ql-card" style="background-color: #E9EDDF; border-color: #687A45;">
                <div style="margin-bottom: 0.5rem;">{icons.ICON_LOGO}</div>
                <div style="font-weight: 700; font-size: 1rem; color: #687A45; margin-bottom: 0.4rem;">
                    Key Takeaway
                </div>
                <div style="font-size: 0.88rem; color: #292B24; line-height: 1.45;">
                    "Quantum computing harnesses quantum mechanical principles to evaluate complex information in fundamentally new ways."
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def _render_concept_card(concept: dict):
    """Helper to render a single concept card cleanly."""
    target = concept["target"]
    st.markdown(
        f"""
        <div class="ql-card">
            <div class="ql-icon-wrapper olive">{concept['icon']}</div>
            <div style="font-weight: 800; font-size: 1.15rem; color: #292B24; margin-bottom: 0.2rem;">
                {concept['name']}
            </div>
            <div style="font-weight: 600; font-size: 0.85rem; color: #687A45; margin-bottom: 0.6rem;">
                {concept['tagline']}
            </div>
            <div style="font-size: 0.88rem; color: #5C6053; line-height: 1.45; margin-bottom: 0.8rem;">
                {concept['desc']}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if target:
        if st.button(f"Try {target}", key=f"learn_btn_{target}"):
            st.session_state["nav_page"] = target
            st.rerun()
