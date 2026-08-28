"""Generate the analytic opposing-capacity figure (no data or simulation)."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


OUT = Path(__file__).resolve().parent
z = np.linspace(0.0, 2.25, 500)
curve = np.minimum(z, 1.0)

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.labelsize": 9,
        "axes.titlesize": 10,
        "axes.linewidth": 0.8,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "legend.fontsize": 8,
        "svg.fonttype": "none",
        "pdf.fonttype": 42,
    }
)

fig, axes = plt.subplots(1, 2, figsize=(7.15, 2.55), constrained_layout=True)
colors = ("#2B6CB0", "#B24A3A")
panels = (
    ("Outcome approximation vs.\npropensity capacity", r"$a/t$", r"$O/t^2$", "O", colors[0]),
    ("Propensity approximation vs.\noutcome capacity", r"$b/s$", r"$P/s^2$", "P", colors[1]),
)

for ax, (title, xlabel, ylabel, label, color) in zip(axes, panels):
    ax.plot(z, curve, color=color, linewidth=2.4)
    ax.axvline(1.0, color="#666666", linewidth=1.0, linestyle=(0, (3, 2)))
    ax.fill_between(z[z <= 1], 0, curve[z <= 1], color=color, alpha=0.10)
    ax.fill_between(z[z >= 1], 0, curve[z >= 1], color=color, alpha=0.18)
    ax.text(0.43, 0.27, "product-limited", color=color, ha="center")
    ax.text(1.60, 0.82, "capacity-limited", color=color, ha="center")
    ax.text(1.02, 0.06, "cutoff", color="#555555", va="bottom")
    ax.set_title(title, loc="left", fontweight="bold", linespacing=1.15)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_xlim(0, 2.25)
    ax.set_ylim(0, 1.08)
    ax.set_xticks([0, 0.5, 1, 1.5, 2])
    ax.set_yticks([0, 0.5, 1])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color="#D9D9D9", linewidth=0.55)
    ax.text(0.04, 0.96, label, transform=ax.transAxes, fontweight="bold", va="top")

fig.savefig(OUT / "capacity_saturation.pdf", bbox_inches="tight")
fig.savefig(OUT / "capacity_saturation.svg", bbox_inches="tight")
fig.savefig(OUT / "capacity_saturation.png", dpi=300, bbox_inches="tight")
plt.close(fig)
