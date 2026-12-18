"""
Matplotlib chart generation module for Quantum Computing Lab.
Calculates probabilities strictly from total sum of simulation counts.
"""

import matplotlib.pyplot as plt


def plot_quantum_results(counts: dict[str, int], theme: str = "light") -> plt.Figure:
    """
    Renders a clean, styled bar chart matching the UI reference palette for active theme.

    - X-axis: basis states ('0', '1' or '00', '01', '10', '11')
    - Y-axis: Probability (0.0 to 1.0)
    - Labels: Percentage values shown above bars
    """
    fig, ax = plt.subplots(figsize=(6, 3.2), dpi=150)

    states = list(counts.keys())
    values = [counts.get(s, 0) for s in states]
    total_counts = sum(values) if values else 0
    probabilities = [v / total_counts if total_counts > 0 else 0.0 for v in values]

    is_dark = (theme == "dark")
    bg_color = "#242820" if is_dark else "#FFFFFF"
    text_color = "#F4F1E8" if is_dark else "#292B24"
    spine_color = "#3A4032" if is_dark else "#A0A595"
    colors = ["#E58A4A", "#8FA66A", "#E58A4A", "#8FA66A"][: len(states)] if is_dark else ["#D97732", "#687A45", "#D97732", "#687A45"][: len(states)]

    bars = ax.bar(
        states,
        probabilities,
        color=colors,
        width=0.4 if len(states) <= 2 else 0.5,
        edgecolor="none",
        zorder=3,
    )

    # Styling axes and background
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)

    # Spine removal & styling
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(spine_color)
    ax.spines["bottom"].set_color(spine_color)

    ax.set_ylabel("Probability", fontsize=9, fontweight="bold", color=text_color)
    ax.set_ylim(0, 1.15)
    ax.set_yticks([0.0, 0.5, 1.0])
    ax.tick_params(colors=text_color, labelsize=9)

    # Annotate bars with percentage
    for bar, prob in zip(bars, probabilities):
        height = bar.get_height()
        percentage = f"{prob * 100:.1f}%"
        ax.annotate(
            percentage,
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 4),  # 4 points vertical offset
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=8.5,
            fontweight="bold",
            color=text_color,
        )

    plt.tight_layout()
    return fig

