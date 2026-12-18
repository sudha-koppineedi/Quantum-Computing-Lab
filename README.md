# Quantum Computing Lab

**An Interactive Simulator for Fundamental Quantum Computing Concepts**

Explore the fundamentals of quantum computing through interactive experiments, simulated quantum circuits, and visual probability analysis.

Quantum Computing Lab is an educational web application built using **Python, Streamlit, Qiskit, and Qiskit Aer**. It provides a hands-on environment for understanding core quantum computing principles through local circuit simulations, visual circuit representations, probability distributions, and structured learning modules.

> No quantum hardware or external API keys required. All experiments run locally using Qiskit Aer.

## Live Demo

**Live Application:** (https://quantum-computing-lab.streamlit.app/)

**GitHub Repository:** https://github.com/sudha-koppineedi/Quantum-Computing-Lab

---

## Features

### 1. Interactive Dashboard

- Clean, responsive interface with a dedicated landing page.
- Animated Bloch-sphere-inspired visual centerpiece.
- Quick navigation to Superposition, Entanglement, and Interference experiments.
- Introductory explanation of qubits and their mathematical representation.

### 2. Quantum Experiments

**Superposition — Hadamard Gate**

- Initializes a single qubit in the computational basis state |0⟩.
- Applies a Hadamard (H) gate to create an equal superposition.
- Measures the qubit to observe approximately 50% probability for each outcome.
- Supports configurable shot counts from 100 to 4096.

**Entanglement — Bell State Preparation**

- Constructs the Bell state |Φ⁺⟩ = (|00⟩ + |11⟩)/√2.
- Applies a Hadamard gate followed by a CNOT gate.
- Demonstrates quantum correlations through measurement.
- Displays all four computational basis states, including outcomes with zero counts.

**Quantum Interference — Phase Comparison**

Two circuit configurations demonstrate the effect of relative phase on measurement outcomes:

| Configuration | Circuit | Expected Outcome |
|---|---|---|
| Without phase change | H → H → Measure | |0⟩ |
| With phase change | H → Z → H → Measure | |1⟩ |

- Demonstrates constructive and destructive interference.
- Compares measurement distributions across both configurations.
- Supports configurable shot counts from 100 to 2048 per case.

### 3. Simulation Results & Analysis

- **Experiment Summary:** Displays the experiment name, total shots, and most frequently observed state.
- **Probability Analysis:** Calculates outcome probabilities from measurement counts.
- **Visual Results:** Displays probability distributions through Matplotlib bar charts.
- **Probability Tables:** Presents state-wise counts and probabilities using Streamlit tables.
- **CSV Export:** Allows users to download simulation results for further analysis.
- **Session History:** Maintains recent experiment records, including experiment name, shot count, dominant state, and timestamp.

### 4. Interactive Learning Module

A dedicated learning section introduces five foundational concepts:

1. Qubit
2. Superposition
3. Entanglement
4. Interference
5. Measurement

Each concept includes an explanation and links to relevant interactive experiments.

### 5. Light & Dark Themes

The application supports two visual themes with adaptive styling across:

- Backgrounds and interface cards.
- Navigation and sidebar components.
- Quantum circuit diagrams and Bloch sphere illustrations.
- Probability tables and Matplotlib charts.

---

## Application Preview

Add screenshots of your application here to showcase the interface and experiments.

Suggested screenshots:

- Home dashboard
- Superposition experiment results
- Entanglement circuit and probability distribution
- Interference comparison
- Learn page

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive web application |
| Qiskit | Quantum circuit construction |
| Qiskit Aer | Local quantum circuit simulation |
| Matplotlib | Probability visualization |
| Pandas | Tabular data processing |

---

## Project Architecture

```text
Quantum-Computing-Lab/
│
├── app.py
├── requirements.txt
├── README.md
│
├── quantum/
│   ├── __init__.py
│   └── simulator.py
│
├── ui/
│   ├── __init__.py
│   ├── components.py
│   ├── icons.py
│   ├── plots.py
│   └── styles.css
│
└── views/
    ├── __init__.py
    ├── home.py
    ├── experiments.py
    └── learn.py
```

### Architecture Overview

- **app.py:** Application entry point, navigation, theme management, and session state.
- **quantum/:** Quantum circuit definitions and simulation logic.
- **ui/:** Reusable interface components, styling, icons, and visualizations.
- **views/:** Individual application pages and experiment interfaces.

---

## Color Palette

| Design Element | Light Theme | Dark Theme |
|---|---|---|
| Background | `#FAF7F0` | `#171914` |
| Sidebar | `#FAF7F0` | `#20231C` |
| Card Surface | `#FFFFFF` | `#242820` |
| Primary Accent | `#687A45` | `#8FA66A` |
| Secondary Accent | `#D97732` | `#E58A4A` |
| Primary Text | `#292B24` | `#F4F1E8` |
| Border | `#E6E0D4` | `#3A4032` |

---

## Getting Started

### Prerequisites

- Python 3.10 or a compatible supported Python version.
- Git.
- pip package manager.

### 1. Clone the Repository

```bash
git clone https://github.com/sudha-koppineedi/Quantum-Computing-Lab.git
cd Quantum-Computing-Lab
```

### 2. Create a Virtual Environment

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Application

```bash
python -m streamlit run app.py
```

Open your browser and navigate to:

```text
http://localhost:8501
```

---

## Deployment

The application is deployed using **Streamlit Community Cloud**.

To deploy your own instance:

1. Fork or upload this repository to GitHub.
2. Sign in to Streamlit Community Cloud using GitHub.
3. Select the repository and `main` branch.
4. Set the main file path to `app.py`.
5. Deploy the application.

---

## Future Enhancements

Potential improvements include:

- Additional quantum gates and circuit configurations.
- Interactive Bloch sphere manipulation.
- More quantum algorithms and circuit demonstrations.
- Advanced probability and state-vector visualizations.
- Experiment comparison and downloadable reports.

---

## Learning Outcomes

Through this project, users can explore:

- Fundamental quantum computing principles.
- Quantum circuit construction and gate operations.
- Quantum state measurement and probability distributions.
- Simulation using Qiskit Aer.
- Building interactive scientific applications using Python and Streamlit.

---

## License

This project is available for educational and learning purposes. Add a LICENSE file to specify the terms under which others may use, modify, and distribute the code.
