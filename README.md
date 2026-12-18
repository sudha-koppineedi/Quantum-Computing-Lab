# Quantum Computing Lab

**An Interactive Simulator for Fundamental Quantum Computing Concepts**

Quantum Computing Lab is a clean, beginner-friendly educational web application built with **Python**, **Streamlit**, **Qiskit**, and **Qiskit Aer**. It enables users and students to explore foundational quantum computing principles through local quantum-circuit simulations, visual circuit diagrams, probability distributions, and structured concept guides—without requiring cloud quantum hardware or external API keys.

---

## Key Features

### 1. Home Page
- **Hero Section**: Introduces quantum computing with direct navigation to experiments (`Start Experiment`) and conceptual guides (`Learn More`), paired with an animated Bloch-sphere-inspired quantum visual centerpiece.
- **Interactive Experiment Previews**: Quick-launch cards for **Superposition**, **Entanglement**, and **Interference**.
- **Qubit & Bloch Sphere Primer**: Visual and mathematical overview of a qubit ($|\Psi\rangle = \alpha|0\rangle + \beta|1\rangle$) with a theme-adaptive Bloch sphere illustration.

### 2. Interactive Quantum Experiments (Local Qiskit Aer)

- **Superposition (`H -> Measure`)**:
  - Applies a Hadamard (`H`) gate to a single qubit initialized in $|0\rangle$ to create the equal superposition $(|0\rangle + |1\rangle)/\sqrt{2}$.
  - Configurable shot counts (`100`, `256`, `512`, `1024`, `2048`, `4096`) showing an approximate 50/50 distribution across $|0\rangle$ and $|1\rangle$.

- **Entanglement (`H -> CNOT -> Measure`)**:
  - Prepares the two-qubit Bell state $|\Phi^+\rangle = (|00\rangle + |11\rangle)/\sqrt{2}$ using a Hadamard gate on `q0` followed by a `CNOT` (`cx(0, 1)`) gate.
  - Explicitly tracks all four basis states (`00`, `01`, `10`, `11`), demonstrating correlated outcomes (`~50%` `|00⟩`, `~50%` `|11⟩`, `0%` `|01⟩`/`|10⟩`).

- **Interference Demonstration (Two-Case Comparison)**:
  - **Case 1 — Without Phase Change (`H -> H -> Measure`)**: Two consecutive Hadamard gates cause constructive interference for $|0\rangle$ and destructive interference for $|1\rangle$, returning the qubit to $|0\rangle$ (`~100%`).
  - **Case 2 — With Phase Change (`H -> Z -> H -> Measure`)**: A Pauli-`Z` gate introduces a $180^\circ$ ($\pi$ radian) relative phase flip on $|1\rangle$ between Hadamard gates, flipping interference to yield $|1\rangle$ (`~100%`).
  - Configurable shot counts (`100`, `256`, `512`, `1024`, `2048`) per case.

### 3. Results Analysis & Session Tracking
- **Experiment Summary Card**: Displays experiment name, total shots executed, and most observed state with exact percentage calculated from `count / total_counts`.
- **Visualizations & Tables**: Theme-adaptive **Matplotlib** probability bar chart and native **Streamlit** `st.table` probability breakdown.
- **CSV Export**: One-click download of simulation counts and probabilities (`state,count,probability`).
- **Session History**: Sidebar expander logging recent runs (experiment name, shot count, top state, and timestamp) with a clear-history option.

### 4. Learn Page
- Dedicated educational cards covering five foundational concepts:
  1. **Qubit**
  2. **Superposition**
  3. **Entanglement**
  4. **Interference**
  5. **Measurement**
- Includes direct links to launch the corresponding interactive experiments.

### 5. Light & Dark Theme Support
- Instant theme switching from the sidebar (`Light` / `Dark`), adapting page backgrounds, cards, tables, SVG circuit diagrams, Bloch sphere illustrations, and Matplotlib charts.

---

## Color Palette

| Role | Light Mode | Dark Mode |
| :--- | :--- | :--- |
| **Background** | `#FAF7F0` (Soft Cream) | `#171914` (Deep Olive Charcoal) |
| **Sidebar Surface** | `#FAF7F0` | `#20231C` |
| **Card Surface** | `#FFFFFF` | `#242820` |
| **Primary Olive Accent** | `#687A45` | `#8FA66A` |
| **Warm Orange Accent** | `#D97732` | `#E58A4A` |
| **Primary Text** | `#292B24` | `#F4F1E8` |
| **Border** | `#E6E0D4` | `#3A4032` |

---

## Project Structure

```text
Quantum lab/
├── app.py                  # Main Streamlit entrypoint, sidebar navigation, and theme state
├── requirements.txt        # Python package dependencies
├── README.md               # Project overview and setup guide
│
├── quantum/                # Local quantum circuit definitions & simulation engine
│   ├── __init__.py
│   └── simulator.py        # Qiskit & Qiskit Aer circuits (Superposition, Entanglement, Interference)
│
├── ui/                     # Styling, visualizations, icons, and reusable UI blocks
│   ├── __init__.py
│   ├── components.py       # Theme loader, hero animation, Bloch sphere, SVG circuits, summary & tables
│   ├── icons.py            # Base64-encoded monochrome SVG line icons
│   ├── plots.py            # Theme-aware Matplotlib probability bar chart renderer
│   └── styles.css          # Custom Light/Dark CSS styling for cards, tabs, tables, and sidebar
│
└── views/                  # Page renderers
    ├── __init__.py
    ├── home.py             # Landing page with hero visual, experiment previews, and Qubit primer
    ├── experiments.py      # Interactive Superposition, Entanglement, and 2-case Interference pages
    └── learn.py            # 5-concept educational guide (Qubit, Superposition, Entanglement, Interference, Measurement)
```

---

## Tech Stack

- **Python 3.10+** — Core runtime
- **Qiskit (`>=1.0.0`) & Qiskit Aer (`>=0.13.0`)** — Local quantum circuit construction and `AerSimulator` execution
- **Streamlit (`>=1.30.0`)** — Interactive web interface and session state management
- **Matplotlib (`>=3.7.0`)** — Probability distribution bar charts
- **Pandas** — Tabular probability formatting

---

## Getting Started (Run Locally)

### 1. Clone the Repository
```bash
git clone <your-github-repository-url>
cd "Quantum lab"
```

### 2. Create & Activate a Virtual Environment
- **Windows (PowerShell)**:
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  ```
- **Linux / macOS**:
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Launch the Application
```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`.
