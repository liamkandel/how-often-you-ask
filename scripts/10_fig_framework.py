"""Framework figure for the report: practice session -> features -> model -> prediction, plus the evaluation protocol.
Challenges C1-C3 are tagged on the component that answers each one.

Usage: python scripts/10_fig_framework.py --outdir results/figures
"""
import argparse, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

INK, SOFT, MUTED, LINE = "#111A2E", "#46536A", "#677287", "#C9D0DA"
ORANGE, BLUE, GRAY = "#DD5F27", "#2560C6", "#8E97A5"
ORANGE_BG, BLUE_BG, GRAY_BG, PANEL = "#FCEDE5", "#E7EEFA", "#F1F3F6", "#FAFBFC"


def box(ax, x, y, w, h, edge, face, lw=1.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.06", lw=lw, ec=edge, fc=face))


def arrow(ax, x0, y0, x1, y1, color=GRAY):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=10, lw=1.2, color=color))


def tag(ax, x, y, text, color):
    ax.text(x, y, text, fontsize=7, fontweight="bold", color="white", ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.25", fc=color, ec="none"))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--outdir", default="results/figures"); a = ap.parse_args()
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(7.0, 2.75))
    ax.set_xlim(0, 10); ax.set_ylim(0, 3.93); ax.axis("off")

    # 1. practice session
    box(ax, 0.05, 1.55, 2.35, 2.2, LINE, PANEL)
    ax.text(0.2, 3.55, "1  Practice session", fontsize=8.5, fontweight="bold", color=INK, va="center")
    ax.text(0.2, 3.25, "11–12 fraction problems,\nAI chat helper available", fontsize=7, color=SOFT, va="top")
    asked = [1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0]
    for i, on in enumerate(asked):
        x = 0.2 + (i % 6) * 0.36; y = 2.22 if i < 6 else 1.86
        ax.add_patch(Rectangle((x, y), 0.28, 0.28, fc=ORANGE if on else "white", ec=ORANGE if on else GRAY, lw=1))
        ax.text(x + 0.14, y + 0.14, str(i + 1), fontsize=5.5, ha="center", va="center", color="white" if on else MUTED)
    ax.add_patch(Rectangle((0.2, 1.64), 0.14, 0.14, fc=ORANGE, ec=ORANGE)); ax.text(0.39, 1.71, "asked the AI", fontsize=6.3, color=SOFT, va="center")
    ax.add_patch(Rectangle((1.42, 1.64), 0.14, 0.14, fc="white", ec=GRAY)); ax.text(1.61, 1.71, "did it alone", fontsize=6.3, color=SOFT, va="center")

    # 2. features
    arrow(ax, 2.45, 2.65, 2.85, 3.1); arrow(ax, 2.45, 2.45, 2.85, 2.0)
    ax.text(2.9, 3.85, "2  Per-person features", fontsize=8.5, fontweight="bold", color=INK, va="center")
    box(ax, 2.9, 2.6, 2.85, 1.05, ORANGE, ORANGE_BG, lw=1.6)
    ax.text(3.05, 3.42, "Asking rate", fontsize=8, fontweight="bold", color=ORANGE, va="center")
    ax.text(3.05, 3.22, "share of practice problems with\n≥1 message to the AI, counted\nfor early and late practice", fontsize=6.5, color=SOFT, va="top")
    tag(ax, 5.47, 3.42, "C1", ORANGE)
    box(ax, 2.9, 1.55, 2.85, 0.9, GRAY, GRAY_BG)
    ax.text(3.05, 2.23, "Practice score", fontsize=8, fontweight="bold", color=INK, va="center")
    ax.text(3.05, 2.02, "share solved and skipped\nwith the AI available", fontsize=6.6, color=SOFT, va="top")
    tag(ax, 5.47, 2.23, "C2", GRAY)

    # 3. model
    arrow(ax, 5.8, 3.1, 6.15, 2.8); arrow(ax, 5.8, 2.0, 6.15, 2.35)
    box(ax, 6.2, 1.95, 1.45, 1.25, LINE, PANEL)
    ax.text(6.32, 2.98, "3  Model", fontsize=8.5, fontweight="bold", color=INK, va="center")
    ax.text(6.32, 2.72, "linear\nregression", fontsize=7, color=SOFT, va="top")

    # 4. prediction
    arrow(ax, 7.7, 2.57, 8.0, 2.57, BLUE)
    box(ax, 8.05, 1.85, 1.9, 1.45, BLUE, BLUE_BG, lw=1.6)
    ax.text(8.17, 3.08, "4  Prediction", fontsize=8.5, fontweight="bold", color=BLUE, va="center")
    ax.text(8.17, 2.82, "% of 3 new problems\nsolved on their own\n(AI removed)", fontsize=6.5, color=SOFT, va="top")

    # evaluation band
    box(ax, 0.05, 0.05, 9.9, 1.25, LINE, "white")
    ax.text(0.2, 1.08, "Evaluation", fontsize=8.5, fontweight="bold", color=INK, va="center")
    tag(ax, 1.9, 1.08, "C3", BLUE)
    ax.text(0.2, 0.78, "Build on Experiment 2 (348 people with AI)  →  test on Experiment 1 (191 different people), and the reverse",
            fontsize=7, color=SOFT, va="center")
    ax.text(0.2, 0.5, "Baselines: average score · practice score · practice score + type of help asked for",
            fontsize=7, color=SOFT, va="center")
    ax.text(0.2, 0.22, "Checks: perfect-pretest subgroup (C2) · reading task, Experiment 3 · real course, StudyChat",
            fontsize=7, color=SOFT, va="center")

    os.makedirs(a.outdir, exist_ok=True)
    for ext in ["pdf", "png"]:
        fig.savefig(os.path.join(a.outdir, f"fig_framework.{ext}"), dpi=220, bbox_inches="tight", pad_inches=0.02)
    print("saved", a.outdir)


if __name__ == "__main__":
    main()
