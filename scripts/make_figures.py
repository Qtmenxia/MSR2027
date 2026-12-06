#!/usr/bin/env python3
"""Generate the conceptual framework figure (Fig. 1).

The figure is *conceptual*: it illustrates the four responsibility classes and
the four evidence levels defined in docs/03_conceptual_framework.md. It contains
no data, so it is safe to include before any measurement exists.

Outputs:
    paper/figures/fig1_framework.pdf
    paper/figures/fig1_framework.png   (preview for the repository)

Usage:
    python scripts/make_figures.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "paper" / "figures"

CLASSES = [
    ("Harness-native", "HN", "the runtime must\nensure it", "#e8f0fe"),
    ("Skill-native", "SK", "transferable task\nknowledge", "#e6f4ea"),
    ("Tool / Action", "TL", "deterministic\ninterface usage", "#fef7e0"),
    ("Project Context", "PC", "one project's facts\nand conventions", "#f3e8fd"),
]

LEVELS = [
    ("MEN", "mention", "names a mechanism"),
    ("INS", "instruction", "asks the model"),
    ("MEC", "mechanism", "ships executable code"),
    ("REQ", "requirement", "runtime must guarantee"),
]


def draw() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.serif": ["DejaVu Serif"],
            "font.size": 7,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )
    fig = plt.figure(figsize=(3.45, 2.32))
    gs = fig.add_gridspec(
        1, 2, width_ratios=[1.32, 1.0], wspace=0.14,
        left=0.015, right=0.985, top=0.885, bottom=0.01,
    )

    # --- left panel: four classes, separated by enforcement locus -----------
    ax = fig.add_subplot(gs[0, 0])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.set_title("who must guarantee it", fontsize=6.5, pad=2)

    boxes = [(0.02, 0.52), (0.52, 0.52), (0.02, 0.02), (0.52, 0.02)]
    for (label, code, desc, color), (x, y) in zip(CLASSES, boxes):
        ax.add_patch(
            mpatches.FancyBboxPatch(
                (x, y), 0.44, 0.42,
                boxstyle="round,pad=0.012,rounding_size=0.02",
                linewidth=0.6, edgecolor="#5f6368", facecolor=color,
            )
        )
        ax.text(x + 0.22, y + 0.325, code, ha="center", va="center",
                fontsize=8.6, fontweight="bold")
        ax.text(x + 0.22, y + 0.235, label, ha="center", va="center",
                fontsize=6.0)
        ax.text(x + 0.22, y + 0.105, desc, ha="center", va="center",
                fontsize=4.9, color="#3c4043", linespacing=1.15)

    # --- right panel: the evidence ladder ----------------------------------
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.axis("off")
    ax2.set_title("how strongly ensured", fontsize=6.5, pad=2)

    ys = [0.03, 0.27, 0.51, 0.75]
    for (code, name, desc), y in zip(LEVELS, ys):
        ax2.add_patch(
            mpatches.FancyBboxPatch(
                (0.03, y), 0.94, 0.155,
                boxstyle="round,pad=0.008,rounding_size=0.015",
                linewidth=0.5, edgecolor="#5f6368", facecolor="#fafafa",
            )
        )
        ax2.text(0.09, y + 0.095, code, ha="left", va="center",
                 fontsize=6.2, fontweight="bold")
        ax2.text(0.31, y + 0.095, name, ha="left", va="center", fontsize=5.4)
        ax2.text(0.09, y + 0.038, desc, ha="left", va="center", fontsize=4.7,
                 color="#3c4043")

    for y0, y1 in zip(ys[:-1], ys[1:]):
        ax2.annotate(
            "",
            xy=(0.50, y1 - 0.006),
            xytext=(0.50, y0 + 0.163),
            arrowprops=dict(arrowstyle="-|>", lw=0.6, color="#5f6368",
                            shrinkA=0, shrinkB=0),
        )

    # Deterministic output: drop the timestamp/version metadata so that
    # re-running the script produces byte-identical files (checked by git).
    fig.savefig(
        OUT / "fig1_framework.pdf",
        metadata={"CreationDate": None, "ModDate": None, "Producer": None, "Creator": None},
    )
    fig.savefig(OUT / "fig1_framework.png", dpi=300, metadata={"Software": None})
    plt.close(fig)
    print(f"wrote {OUT / 'fig1_framework.pdf'}")
    print(f"wrote {OUT / 'fig1_framework.png'}")


if __name__ == "__main__":
    draw()
