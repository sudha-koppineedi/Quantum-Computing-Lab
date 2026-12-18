"""
Reusable UI component helpers for Quantum Computing Lab.
All SVG graphics use Base64 Data URI images or isolated HTML component rendering to guarantee zero raw markup text escaping.
Zero emojis used.
"""

from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
from ui import icons


def load_css():
    """Inject custom styles.css into Streamlit and apply theme class."""
    css_path = Path(__file__).parent / "styles.css"
    if css_path.exists():
        with open(css_path, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    is_dark = st.session_state.get("theme") == "dark"
    if is_dark:
        st.markdown(
            """
            <script>
                var app = window.parent.document.querySelector('.stApp');
                if (app) app.classList.add('dark-theme');
            </script>
            <style>
                .stApp { background-color: #171914 !important; color: #F4F1E8 !important; }
                section[data-testid="stSidebar"] { background-color: #20231C !important; border-right: 1px solid #3A4032 !important; }
                .ql-card { background-color: #242820 !important; border-color: #3A4032 !important; color: #F4F1E8 !important; }
                .ql-title { color: #F4F1E8 !important; }
                .ql-subtitle { color: #C7C9BE !important; }
                .ql-explanation-box { background-color: #2C3524 !important; border-left-color: #8FA66A !important; }
                .ql-explanation-title { color: #8FA66A !important; }
                .ql-explanation-text { color: #F4F1E8 !important; }
                .ql-summary-box { background-color: #3D291B !important; border-color: #E58A4A !important; }
                div[data-testid="stTable"], div[data-testid="stTable"] table { background-color: #242820 !important; color: #F4F1E8 !important; border-color: #3A4032 !important; }
                div[data-testid="stTable"] table thead tr th { background-color: #2C3524 !important; color: #8FA66A !important; border-color: #3A4032 !important; }
                div[data-testid="stTable"] table tbody tr td { background-color: #242820 !important; color: #F4F1E8 !important; border-color: #3A4032 !important; }
                div[data-testid="stTable"] table tbody tr td:last-child { color: #8FA66A !important; }
                div.stButton > button[kind="secondary"] { background-color: #242820 !important; color: #F4F1E8 !important; border-color: #3A4032 !important; }
            </style>
            """,
            unsafe_allow_html=True,
        )


def render_header(title: str, subtitle: str, badge: str = None):
    """Render page title header."""
    badge_html = f'<div class="ql-badge">{badge}</div>' if badge else ""
    html = f"""
    <div style="margin-bottom: 1.5rem;">
        {badge_html}
        <h1 class="ql-title">{title}</h1>
        <p class="ql-subtitle">{subtitle}</p>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)


def render_animated_hero_visual():
    """
    Renders a prominent, elegant, slow-moving CSS/SVG quantum visual centerpiece
    on the Home Page hero section using st.components.v1.html iframe.
    Guarantees 100% graphical rendering with ZERO raw code text output.
    """
    is_dark = st.session_state.get("theme") == "dark"
    bg_color = "#171914" if is_dark else "#FAF7F0"
    text_color = "#F4F1E8" if is_dark else "#292B24"
    core_bg = "radial-gradient(circle at 35% 35%, #242820 0%, #1A2016 65%, #2C3524 100%)" if is_dark else "radial-gradient(circle at 35% 35%, #FFFFFF 0%, #E9EDDF 65%, #C5DBBA 100%)"
    ring_color = "#8FA66A" if is_dark else "#687A45"

    html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    body {{ background-color: {bg_color}; overflow: hidden; font-family: 'Plus Jakarta Sans', -apple-system, sans-serif; }}
    
    .hero-wrapper {{
        width: 100%;
        height: 380px;
        display: flex;
        align-items: center;
        justify-content: center;
        position: relative;
    }}

    .quantum-stage {{
        width: 360px;
        height: 360px;
        position: relative;
        display: flex;
        align-items: center;
        justify-content: center;
    }}

    /* Wave Ripples */
    .ripple-ring {{
        position: absolute;
        border-radius: 50%;
        transform: translate(-50%, -50%);
        top: 50%;
        left: 50%;
    }}
    .r1 {{ width: 160px; height: 160px; border: 1.5px dashed #A0B584; animation: wavePulse 9s ease-in-out infinite; }}
    .r2 {{ width: 250px; height: 250px; border: 1.5px dashed {ring_color}; opacity: 0.4; animation: wavePulse 9s ease-in-out infinite 3s; }}
    .r3 {{ width: 330px; height: 330px; border: 1px dashed #D97732; opacity: 0.3; animation: wavePulse 9s ease-in-out infinite 6s; }}

    @keyframes wavePulse {{
        0% {{ transform: translate(-50%, -50%) scale(0.85); opacity: 0.2; }}
        50% {{ transform: translate(-50%, -50%) scale(1.04); opacity: 0.5; }}
        100% {{ transform: translate(-50%, -50%) scale(0.85); opacity: 0.2; }}
    }}

    /* Central Bloch Sphere Core */
    .bloch-sphere-center {{
        position: absolute;
        width: 140px;
        height: 140px;
        border-radius: 50%;
        background: {core_bg};
        border: 2px solid {ring_color};
        box-shadow: 0 10px 25px rgba(104, 122, 69, 0.18);
        display: flex;
        align-items: center;
        justify-content: center;
    }}

    .axis-z {{
        position: absolute;
        width: 2px;
        height: 165px;
        background: {ring_color};
        opacity: 0.7;
    }}

    .axis-equator {{
        position: absolute;
        width: 140px;
        height: 48px;
        border: 1.5px dashed {ring_color};
        border-radius: 50%;
        opacity: 0.65;
    }}

    /* Vector Arrow */
    .vector-line {{
        position: absolute;
        width: 60px;
        height: 3px;
        background: #D97732;
        top: 50%;
        left: 50%;
        transform-origin: 0% 50%;
        transform: rotate(-35deg);
        border-radius: 2px;
        animation: vectorPrecession 14s ease-in-out infinite alternate;
    }}

    .vector-line::after {{
        content: '';
        position: absolute;
        right: -5px;
        top: -4px;
        width: 11px;
        height: 11px;
        background: #D97732;
        border-radius: 50%;
    }}

    @keyframes vectorPrecession {{
        0% {{ transform: rotate(-50deg); }}
        50% {{ transform: rotate(-20deg); }}
        100% {{ transform: rotate(-60deg); }}
    }}

    /* 3D Orbiting Particle Rings */
    .orbit-plane {{
        position: absolute;
        border-radius: 50%;
        top: 50%;
        left: 50%;
    }}

    .op1 {{
        width: 230px;
        height: 90px;
        border: 1.5px solid rgba(104, 122, 69, 0.45);
        transform: translate(-50%, -50%) rotateX(65deg) rotateY(-25deg);
        animation: spinPlane1 24s linear infinite;
    }}

    .op2 {{
        width: 270px;
        height: 105px;
        border: 1.5px solid rgba(217, 119, 50, 0.45);
        transform: translate(-50%, -50%) rotateX(55deg) rotateY(35deg);
        animation: spinPlane2 30s linear infinite reverse;
    }}

    @keyframes spinPlane1 {{
        from {{ transform: translate(-50%, -50%) rotateX(65deg) rotateY(-25deg) rotateZ(0deg); }}
        to {{ transform: translate(-50%, -50%) rotateX(65deg) rotateY(-25deg) rotateZ(360deg); }}
    }}

    @keyframes spinPlane2 {{
        from {{ transform: translate(-50%, -50%) rotateX(55deg) rotateY(35deg) rotateZ(0deg); }}
        to {{ transform: translate(-50%, -50%) rotateX(55deg) rotateY(35deg) rotateZ(360deg); }}
    }}

    /* Orbiting Particles */
    .dot-particle {{
        position: absolute;
        border-radius: 50%;
    }}
    .dp1 {{ width: 12px; height: 12px; background: #D97732; top: -6px; left: 50%; }}
    .dp2 {{ width: 10px; height: 10px; background: #687A45; top: 50%; right: -5px; }}
    .dp3 {{ width: 9px; height: 9px; background: {text_color}; bottom: -4px; left: 25%; }}

    /* State Labels */
    .ket-top {{
        position: absolute;
        top: 20px;
        left: 50%;
        transform: translateX(-50%);
        font-weight: 800;
        font-size: 15px;
        color: {text_color};
    }}
    .ket-bottom {{
        position: absolute;
        bottom: 20px;
        left: 50%;
        transform: translateX(-50%);
        font-weight: 800;
        font-size: 15px;
        color: {text_color};
    }}
</style>
</head>
<body>
    <div class="hero-wrapper">
        <div class="quantum-stage">
            <div class="ripple-ring r1"></div>
            <div class="ripple-ring r2"></div>
            <div class="ripple-ring r3"></div>

            <div class="axis-z"></div>
            <div class="ket-top">|0⟩</div>
            <div class="ket-bottom">|1⟩</div>

            <div class="orbit-plane op1">
                <div class="dot-particle dp1"></div>
                <div class="dot-particle dp3"></div>
            </div>

            <div class="orbit-plane op2">
                <div class="dot-particle dp2"></div>
            </div>

            <div class="bloch-sphere-center">
                <div class="axis-equator"></div>
                <div class="vector-line"></div>
            </div>
        </div>
    </div>
</body>
</html>"""
    components.html(html_content, height=380, scrolling=False)


def render_bloch_illustration():
    """
    Renders static SVG Bloch Sphere representation as a Base64 image.
    Guarantees 0 raw SVG code text escaping.
    """
    is_dark = st.session_state.get("theme") == "dark"
    text_color = "#F4F1E8" if is_dark else "#292B24"
    stroke_color = "#8FA66A" if is_dark else "#687A45"
    bg_stop1 = "#242820" if is_dark else "#FFFFFF"
    bg_stop2 = "#2C3524" if is_dark else "#E4EDDB"

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 220" width="280" height="220">
    <defs>
        <radialGradient id="blochGrad" cx="40%" cy="40%" r="60%">
            <stop offset="0%" stop-color="{bg_stop1}" stop-opacity="0.95"/>
            <stop offset="70%" stop-color="{bg_stop2}" stop-opacity="0.7"/>
            <stop offset="100%" stop-color="#3A4032" stop-opacity="0.5"/>
        </radialGradient>
    </defs>
    <circle cx="140" cy="110" r="80" fill="url(#blochGrad)" stroke="{stroke_color}" stroke-width="2"/>
    <ellipse cx="140" cy="110" rx="80" ry="26" fill="none" stroke="{stroke_color}" stroke-width="1.5" stroke-dasharray="4,4"/>
    <line x1="140" y1="20" x2="140" y2="200" stroke="{stroke_color}" stroke-width="1.5"/>
    <line x1="140" y1="110" x2="190" y2="65" stroke="#D97732" stroke-width="3" stroke-linecap="round"/>
    <circle cx="190" cy="65" r="5" fill="#D97732"/>
    <line x1="140" y1="110" x2="190" y2="65" stroke="{stroke_color}" stroke-width="1" stroke-dasharray="2,2"/>
    <text x="140" y="15" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="14" fill="{text_color}">|0⟩</text>
    <text x="140" y="215" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="14" fill="{text_color}">|1⟩</text>
    <text x="192" y="155" font-family="Plus Jakarta Sans, sans-serif" font-style="italic" font-weight="700" font-size="11" fill="#D97732">|Ψ⟩ = α|0⟩ + β|1⟩</text>
    </svg>"""

    b64_img = icons.svg_to_img(svg_content, width=280, height=220, alt="Bloch Sphere")
    st.markdown(
        f'<div style="text-align:center; padding: 0.5rem;">{b64_img}</div>',
        unsafe_allow_html=True,
    )



def render_circuit_diagram(circuit_type: str):
    """
    Renders accurate, clean quantum circuit diagrams using Base64 Data URI images.
    Guarantees 0 raw SVG code text escaping in the browser under all circumstances.
    """
    is_dark = st.session_state.get("theme") == "dark"
    stroke_color = "#F4F1E8" if is_dark else "#292B24"
    bg_meas = "#242820" if is_dark else "#FFFFFF"

    if circuit_type == "superposition":
        svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 80" width="360" height="80">
        <line x1="40" y1="40" x2="320" y2="40" stroke="{stroke_color}" stroke-width="2"/>
        <text x="18" y="45" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="15" fill="{stroke_color}">q0</text>
        <rect x="110" y="20" width="40" height="40" rx="8" fill="#7C69C9" />
        <text x="130" y="46" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="18" fill="#FFFFFF" text-anchor="middle">H</text>
        <rect x="220" y="20" width="44" height="40" rx="8" fill="{bg_meas}" stroke="{stroke_color}" stroke-width="2"/>
        <path d="M 232 48 A 12 12 0 0 1 252 48" fill="none" stroke="{stroke_color}" stroke-width="2"/>
        <line x1="242" y1="48" x2="250" y2="33" stroke="#D97732" stroke-width="2"/>
        </svg>"""
        img_height = 80

    elif circuit_type == "entanglement":
        svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 130" width="360" height="130">
        <line x1="40" y1="35" x2="320" y2="35" stroke="{stroke_color}" stroke-width="2"/>
        <text x="18" y="40" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="15" fill="{stroke_color}">q0</text>
        <line x1="40" y1="95" x2="320" y2="95" stroke="{stroke_color}" stroke-width="2"/>
        <text x="18" y="100" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="15" fill="{stroke_color}">q1</text>
        <rect x="95" y="15" width="40" height="40" rx="8" fill="#7C69C9" />
        <text x="115" y="41" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="18" fill="#FFFFFF" text-anchor="middle">H</text>
        <line x1="175" y1="35" x2="175" y2="95" stroke="{stroke_color}" stroke-width="2.5"/>
        <circle cx="175" cy="35" r="6" fill="{stroke_color}"/>
        <circle cx="175" cy="95" r="13" fill="{bg_meas}" stroke="{stroke_color}" stroke-width="2"/>
        <line x1="175" y1="84" x2="175" y2="106" stroke="{stroke_color}" stroke-width="2"/>
        <line x1="164" y1="95" x2="186" y2="95" stroke="{stroke_color}" stroke-width="2"/>
        <rect x="245" y="15" width="44" height="40" rx="8" fill="{bg_meas}" stroke="{stroke_color}" stroke-width="2"/>
        <path d="M 257 43 A 12 12 0 0 1 277 43" fill="none" stroke="{stroke_color}" stroke-width="2"/>
        <line x1="267" y1="43" x2="275" y2="28" stroke="#D97732" stroke-width="2"/>
        <rect x="245" y="75" width="44" height="40" rx="8" fill="{bg_meas}" stroke="{stroke_color}" stroke-width="2"/>
        <path d="M 257 103 A 12 12 0 0 1 277 103" fill="none" stroke="{stroke_color}" stroke-width="2"/>
        <line x1="267" y1="103" x2="275" y2="88" stroke="#D97732" stroke-width="2"/>
        </svg>"""
        img_height = 130

    elif circuit_type in ["interference", "interference_no_phase"]:
        svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 80" width="360" height="80">
        <line x1="40" y1="40" x2="320" y2="40" stroke="{stroke_color}" stroke-width="2"/>
        <text x="18" y="45" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="15" fill="{stroke_color}">q0</text>
        <rect x="85" y="20" width="40" height="40" rx="8" fill="#7C69C9" />
        <text x="105" y="46" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="18" fill="#FFFFFF" text-anchor="middle">H</text>
        <rect x="165" y="20" width="40" height="40" rx="8" fill="#7C69C9" />
        <text x="185" y="46" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="18" fill="#FFFFFF" text-anchor="middle">H</text>
        <rect x="245" y="20" width="44" height="40" rx="8" fill="{bg_meas}" stroke="{stroke_color}" stroke-width="2"/>
        <path d="M 257 48 A 12 12 0 0 1 277 48" fill="none" stroke="{stroke_color}" stroke-width="2"/>
        <line x1="267" y1="48" x2="250" y2="33" stroke="#D97732" stroke-width="2"/>
        </svg>"""
        img_height = 80

    else:  # interference_phase (Case 2: H -> Z -> H)
        svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 80" width="360" height="80">
        <line x1="30" y1="40" x2="330" y2="40" stroke="{stroke_color}" stroke-width="2"/>
        <text x="12" y="45" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="15" fill="{stroke_color}">q0</text>
        <rect x="65" y="20" width="40" height="40" rx="8" fill="#7C69C9" />
        <text x="85" y="46" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="18" fill="#FFFFFF" text-anchor="middle">H</text>
        <rect x="135" y="20" width="40" height="40" rx="8" fill="#687A45" />
        <text x="155" y="46" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="18" fill="#FFFFFF" text-anchor="middle">Z</text>
        <rect x="205" y="20" width="40" height="40" rx="8" fill="#7C69C9" />
        <text x="225" y="46" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="18" fill="#FFFFFF" text-anchor="middle">H</text>
        <rect x="275" y="20" width="44" height="40" rx="8" fill="{bg_meas}" stroke="{stroke_color}" stroke-width="2"/>
        <path d="M 287 48 A 12 12 0 0 1 307 48" fill="none" stroke="{stroke_color}" stroke-width="2"/>
        <line x1="297" y1="48" x2="280" y2="33" stroke="#D97732" stroke-width="2"/>
        </svg>"""
        img_height = 80

    b64_img = icons.svg_to_img(svg_content, width=340, height=img_height, alt="Quantum Circuit")
    html = f"""
    <div class="ql-circuit-card">
        <div class="ql-circuit-title">Quantum Circuit</div>
        <div style="text-align: center; padding: 0.5rem 0;">{b64_img}</div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)


def render_explanation_box(what_title: str, what_text: str):
    """Render concise 'What happened?' explanation box for experiment results."""
    html = f"""
    <div class="ql-explanation-box">
        <div class="ql-explanation-title">Explanation: {what_title}</div>
        <div class="ql-explanation-text">{what_text}</div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)


def render_circuit_step_explanation(circuit_type: str):
    """
    Renders 'How the circuit works' section with step-by-step breakdown.
    Simple and beginner-friendly for college viva.
    """
    if circuit_type == "superposition":
        flow = "Initial State |0⟩  →  Hadamard Gate (H)  →  Measurement"
        steps = [
            "1. The qubit starts in the ground state |0⟩.",
            "2. Applying the Hadamard gate (H) creates an equal superposition (|0⟩ + |1⟩)/√2.",
            "3. Measurement collapses the state, yielding 0 or 1 with ~50% probability.",
        ]
    elif circuit_type == "entanglement":
        flow = "Initial State |00⟩  →  Hadamard on q0  →  CNOT Gate  →  Measurement"
        steps = [
            "1. Both qubits start in ground state |00⟩.",
            "2. Hadamard gate puts q0 into superposition (|0⟩ + |1⟩)/√2.",
            "3. CNOT gate entangles q1 with q0, creating the Bell State (|00⟩ + |11⟩)/√2.",
            "4. Measuring both qubits yields identical outcomes (mostly 00 or 11).",
        ]
    elif circuit_type in ["interference", "interference_no_phase"]:
        flow = "Initial State |0⟩  →  Hadamard (H)  →  Hadamard (H)  →  Measurement"
        steps = [
            "1. The qubit starts in state |0⟩.",
            "2. First Hadamard gate creates equal superposition (|0⟩ + |1⟩)/√2.",
            "3. Second Hadamard gate causes constructive interference for |0⟩ and destructive interference for |1⟩.",
            "4. The qubit returns back to state |0⟩ with ~100% probability.",
        ]
    else:  # interference_phase (Case 2)
        flow = "Initial State |0⟩  →  Hadamard (H)  →  Z Gate  →  Hadamard (H)  →  Measurement"
        steps = [
            "1. The qubit starts in state |0⟩.",
            "2. First Hadamard gate creates equal superposition (|0⟩ + |1⟩)/√2.",
            "3. Z gate flips the phase of |1⟩ by 180° (π radians).",
            "4. Final Hadamard gate causes destructive interference for |0⟩ and constructive interference for |1⟩.",
            "5. The qubit collapses to state |1⟩ with ~100% probability.",
        ]

    steps_html = "".join([f"<li style='margin-bottom:0.3rem;'>{step}</li>" for step in steps])
    html = f"""
    <div class="ql-card" style="margin-top: 1rem;">
        <div style="font-weight: 700; font-size: 0.95rem; color: #687A45; margin-bottom: 0.5rem;">
            How the Circuit Works
        </div>
        <div style="font-size: 0.85rem; font-weight: 700; color: #D97732; background: #F8E4D3; padding: 0.4rem 0.8rem; border-radius: 6px; margin-bottom: 0.8rem; display: inline-block;">
            {flow}
        </div>
        <ul style="padding-left: 1.2rem; line-height: 1.5; margin: 0;">
            {steps_html}
        </ul>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)



def render_experiment_summary(experiment_name: str, shots: int, counts: dict[str, int]):
    """
    Renders a compact summary card displaying Experiment, Shots, and Most Observed State.
    Values are computed strictly from the sum of actual simulation counts.
    """
    total_counts = sum(counts.values()) if counts else 0
    most_observed = max(counts, key=counts.get) if counts else "N/A"
    most_count = counts.get(most_observed, 0)
    percentage = (most_count / total_counts * 100) if total_counts > 0 else 0.0

    html = f"""
    <div class="ql-summary-box">
        <div style="font-weight: 700; font-size: 0.9rem; color: #D97732; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.5rem;">
            Experiment Summary
        </div>
        <div style="display: flex; justify-content: space-between; gap: 1rem; flex-wrap: wrap;">
            <div>
                <div style="font-size: 0.75rem; color: #5C6053;">Experiment</div>
                <div style="font-weight: 700; font-size: 1rem; color: #292B24;">{experiment_name}</div>
            </div>
            <div>
                <div style="font-size: 0.75rem; color: #5C6053;">Shots Executed</div>
                <div style="font-weight: 700; font-size: 1rem; color: #292B24;">{shots}</div>
            </div>
            <div>
                <div style="font-size: 0.75rem; color: #5C6053;">Most Observed State</div>
                <div style="font-weight: 800; font-size: 1.05rem; color: #687A45;">|{most_observed}⟩ ({percentage:.1f}%)</div>
            </div>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)


def render_probability_table(counts: dict[str, int]):
    """
    Renders Measurement Counts AND Calculated Probabilities table using Streamlit st.table.
    Calculated dynamically from sum of actual simulation counts.
    Zero raw HTML string injection.
    """
    total_counts = sum(counts.values()) if counts else 0
    df_data = []
    for state, count in counts.items():
        prob = (count / total_counts * 100) if total_counts > 0 else 0.0
        df_data.append(
            {
                "State": f"|{state}⟩",
                "Counts": count,
                "Probability": f"{prob:.1f}%",
            }
        )
    df = pd.DataFrame(df_data).set_index("State")

    st.markdown(
        "<div style='font-weight: 700; font-size: 0.95rem; color: #292B24; margin-bottom: 0.4rem;'>Probability Distribution</div>",
        unsafe_allow_html=True,
    )
    st.table(df)
