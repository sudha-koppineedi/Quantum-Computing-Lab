"""
Experiment Views module for Superposition, Entanglement, and Interference.
Integrates probability displays, experiment summaries, step explanations, reset action,
downloadable CSV results, session history recording, and expander guides.
"""

from datetime import datetime
import streamlit as st
from quantum import simulator
from ui.plots import plot_quantum_results
from ui import icons
from ui.components import (
    render_circuit_diagram,
    render_explanation_box,
    render_circuit_step_explanation,
    render_experiment_summary,
    render_probability_table,
)


def render_experiment_page(experiment_name: str):
    """
    Renders an experiment page given the experiment name:
    'Superposition', 'Entanglement', or 'Interference'
    """
    theme = st.session_state.get("theme", "light")

    if experiment_name == "Superposition":
        _render_single_experiment(
            experiment_name="Superposition",
            title="Superposition Experiment",
            subtitle="Put a qubit into superposition using a Hadamard gate and see the measurement results.",
            circuit_type="superposition",
            sim_func=simulator.run_superposition,
            what_title="What happened?",
            what_text=(
                "The Hadamard (H) gate puts the qubit into an equal superposition of |0⟩ and |1⟩. "
                "When measured over many shots, we observe outcomes 0 and 1 with approximately equal 50% probability."
            ),
            theme=theme,
        )

    elif experiment_name == "Entanglement":
        _render_single_experiment(
            experiment_name="Entanglement",
            title="Entanglement Experiment",
            subtitle="Create a pair of entangled qubits and observe their correlated measurement results.",
            circuit_type="entanglement",
            sim_func=simulator.run_entanglement,
            what_title="What happened?",
            what_text=(
                "The two qubits become entangled using a Hadamard gate and a CNOT gate. "
                "Their measurement outcomes are perfectly correlated: we observe mostly 00 and 11, "
                "and approximately 0% for 01 or 10."
            ),
            theme=theme,
        )

    else:  # Interference
        _render_interference_demonstration(theme)


def _render_single_experiment(
    experiment_name: str,
    title: str,
    subtitle: str,
    circuit_type: str,
    sim_func,
    what_title: str,
    what_text: str,
    theme: str,
):
    """Helper to render single-circuit experiment (Superposition / Entanglement)."""
    st.markdown(
        f"""
        <div style="margin-bottom: 1.5rem;">
            <h1 class="ql-title">{title}</h1>
            <p class="ql-subtitle">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_left, col_right = st.columns([1, 1.2], gap="large")
    cache_key = f"{experiment_name}_results"

    with col_left:
        st.markdown(
            """
            <div class="ql-card" style="padding: 1.25rem;">
                <div style="font-weight: 700; font-size: 1rem; margin-bottom: 0.8rem;">
                    Run Experiment
                </div>
            """,
            unsafe_allow_html=True,
        )

        shots = st.select_slider(
            "Number of shots",
            options=[100, 256, 512, 1024, 2048, 4096],
            value=1024,
            key=f"{experiment_name}_shots",
        )

        btn_col1, btn_col2 = st.columns([1.5, 1])
        with btn_col1:
            run_clicked = st.button("Run Circuit", key=f"{experiment_name}_run_btn")
        with btn_col2:
            reset_clicked = st.button("Reset", key=f"{experiment_name}_reset_btn", type="secondary")

        if reset_clicked and cache_key in st.session_state:
            del st.session_state[cache_key]
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)
        render_circuit_step_explanation(circuit_type)

    with col_right:
        render_circuit_diagram(circuit_type)
        with st.expander("How It Works Guide"):
            st.markdown(
                """
                **1. Initial State**: Qubits begin initialized in the ground state |0⟩.
                <br>**2. Quantum Gate**: Applying logic gates transforms the state vector.
                <br>**3. Measurement**: Observation forces the qubit to collapse into a classical outcome.
                <br>**4. Result Distribution**: Running multiple shots yields the empirical probability distribution.
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)

    if run_clicked:
        counts = sim_func(shots=shots)
        st.session_state[cache_key] = counts
        _record_history(experiment_name, shots, counts)
    elif cache_key in st.session_state:
        counts = st.session_state[cache_key]
    else:
        counts = None

    if counts is not None:
        _render_results_card(experiment_name, shots, counts, what_title, what_text, theme)


def _render_interference_demonstration(theme: str):
    """Renders the two-case Interference Demonstration (Without Phase vs With Phase)."""
    st.markdown(
        """
        <div style="margin-bottom: 1.5rem;">
            <h1 class="ql-title">Interference Demonstration</h1>
            <p class="ql-subtitle">
                Demonstrating how quantum probability amplitudes interfere constructively and destructively, 
                and how a relative phase gate (Z) changes the final outcome.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tab1, tab2 = st.tabs(["Case 1: Without Phase Change (H → H)", "Case 2: With Phase Change (H → Z → H)"])

    # Case 1: Without Phase Change
    with tab1:
        st.markdown("<h3 style='font-size: 1.15rem; font-weight: 700; margin-bottom: 0.5rem;'>Case 1: Without Phase Change (H → H)</h3>", unsafe_allow_html=True)
        c1_left, c1_right = st.columns([1, 1.2], gap="large")
        cache_key1 = "Interference_case1_results"

        with c1_left:
            st.markdown('<div class="ql-card" style="padding: 1.25rem;">', unsafe_allow_html=True)
            shots1 = st.select_slider("Shots for Case 1", options=[100, 256, 512, 1024, 2048], value=1024, key="c1_shots")
            bcol1, bcol2 = st.columns([1.5, 1])
            with bcol1:
                run1 = st.button("Run Case 1", key="c1_run_btn")
            with bcol2:
                reset1 = st.button("Reset Case 1", key="c1_reset_btn", type="secondary")
            
            if reset1 and cache_key1 in st.session_state:
                del st.session_state[cache_key1]
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)
            render_circuit_step_explanation("interference_no_phase")

        with c1_right:
            render_circuit_diagram("interference_no_phase")

        if run1:
            counts1 = simulator.run_interference_without_phase(shots=shots1)
            st.session_state[cache_key1] = counts1
            _record_history("Interference (H-H)", shots1, counts1)
        elif cache_key1 in st.session_state:
            counts1 = st.session_state[cache_key1]
        else:
            counts1 = None

        if counts1 is not None:
            st.markdown("<div style='margin-top: 1.5rem;'></div>", unsafe_allow_html=True)
            _render_results_card(
                "Interference Case 1",
                shots1,
                counts1,
                "Constructive Interference for |0⟩",
                "Applying two Hadamard gates back-to-back causes probability amplitudes to interfere constructively for |0⟩ and destructively for |1⟩, returning the qubit to |0⟩ with ~100% probability.",
                theme,
            )

    # Case 2: With Phase Change
    with tab2:
        st.markdown("<h3 style='font-size: 1.15rem; font-weight: 700; margin-bottom: 0.5rem;'>Case 2: With Phase Change (H → Z → H)</h3>", unsafe_allow_html=True)
        c2_left, c2_right = st.columns([1, 1.2], gap="large")
        cache_key2 = "Interference_case2_results"

        with c2_left:
            st.markdown('<div class="ql-card" style="padding: 1.25rem;">', unsafe_allow_html=True)
            shots2 = st.select_slider("Shots for Case 2", options=[100, 256, 512, 1024, 2048], value=1024, key="c2_shots")
            bcol1, bcol2 = st.columns([1.5, 1])
            with bcol1:
                run2 = st.button("Run Case 2", key="c2_run_btn")
            with bcol2:
                reset2 = st.button("Reset Case 2", key="c2_reset_btn", type="secondary")

            if reset2 and cache_key2 in st.session_state:
                del st.session_state[cache_key2]
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)
            render_circuit_step_explanation("interference_phase")

        with c2_right:
            render_circuit_diagram("interference_phase")

        if run2:
            counts2 = simulator.run_interference_with_phase(shots=shots2)
            st.session_state[cache_key2] = counts2
            _record_history("Interference (H-Z-H)", shots2, counts2)
        elif cache_key2 in st.session_state:
            counts2 = st.session_state[cache_key2]
        else:
            counts2 = None

        if counts2 is not None:
            st.markdown("<div style='margin-top: 1.5rem;'></div>", unsafe_allow_html=True)
            _render_results_card(
                "Interference Case 2",
                shots2,
                counts2,
                "Constructive Interference for |1⟩",
                "The Hadamard creates superposition. The Z gate introduces a 180° (π) phase shift to the |1⟩ amplitude. The final Hadamard gate then causes destructive interference for |0⟩ and constructive interference for |1⟩, yielding state |1⟩ with ~100% probability.",
                theme,
            )


def _render_results_card(exp_name: str, shots: int, counts: dict[str, int], what_title: str, what_text: str, theme: str):
    """Renders measurement results section."""
    st.markdown(
        """
        <div style="font-weight: 800; font-size: 1.25rem; margin-bottom: 1rem;">
            Measurement Results
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_experiment_summary(exp_name, shots, counts)
    res_col1, res_col2 = st.columns([1.1, 0.9], gap="large")

    with res_col1:
        st.markdown('<div class="ql-card">', unsafe_allow_html=True)

        fig = plot_quantum_results(counts, theme=theme)
        st.pyplot(fig, use_container_width=True)

        total_counts = sum(counts.values()) if counts else 1
        states_sorted = sorted(counts.keys(), key=lambda k: counts[k], reverse=True)
        top_state = states_sorted[0]
        other_state = states_sorted[1] if len(states_sorted) > 1 else states_sorted[0]
        top_p = (counts.get(top_state, 0) / total_counts * 100) if total_counts > 0 else 50.0
        other_p = (counts.get(other_state, 0) / total_counts * 100) if total_counts > 0 else 50.0

        st.markdown(
            f"""
            <div style="font-size: 0.8rem; font-style: italic; margin-top: 0.5rem; margin-bottom: 1rem; text-align: center;">
                Shots executed: {shots} finite sample measurement count.
            </div>
            """,
            unsafe_allow_html=True,
        )

        render_probability_table(counts)

        csv_lines = ["state,count,probability"]
        for state, count in counts.items():
            prob = count / total_counts if total_counts > 0 else 0.0
            csv_lines.append(f"{state},{count},{prob:.4f}")
        csv_data = "\n".join(csv_lines)

        st.download_button(
            label="Download Results (CSV)",
            data=csv_data,
            file_name=f"{exp_name.lower().replace(' ', '_')}_results.csv",
            mime="text/csv",
            key=f"{exp_name.lower().replace(' ', '_')}_dl_csv",
        )

        st.markdown("</div>", unsafe_allow_html=True)

    with res_col2:
        render_explanation_box(what_title, what_text)


def _record_history(exp_name: str, shots: int, counts: dict[str, int]):
    """Records experiment run in session history."""
    if "history" not in st.session_state:
        st.session_state["history"] = []

    most_observed = max(counts, key=counts.get) if counts else "N/A"
    timestamp = datetime.now().strftime("%H:%M:%S")

    st.session_state["history"].append(
        {
            "experiment": exp_name,
            "shots": shots,
            "top_state": f"|{most_observed}⟩",
            "timestamp": timestamp,
        }
    )

