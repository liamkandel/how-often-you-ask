"""Figure 2: learners who asked the AI on every practice problem (Liu Exp 2) - % solved during practice vs on their own,
next to learners who never had AI.

Usage: python scripts/11_fig_bars.py --outdir results/figures
"""
import argparse, importlib, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(__file__))
rep = importlib.import_module("09_report_experiments")

INK, SOFT, LINE = "#111A2E", "#46536A", "#C9D0DA"
ORANGE, BLUE, GRAY = "#DD5F27", "#2560C6", "#AEB6C2"


def ci(x, rng, n=5000):
    b = rng.choice(np.asarray(x), (n, len(x))).mean(1)
    return np.percentile(b, 2.5), np.percentile(b, 97.5)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--outdir", default="results/figures"); a = ap.parse_args()
    rng = np.random.default_rng(0)
    raw = rep.load("exp2")
    f = rep.features(raw, "exp2")
    every = f[f.ask_rate == 1.0]
    ctrl = raw[(raw.condition == "control") & (raw.puzzle_type == "final")].groupby("participant_id").solved.mean()
    groups = [("During practice\n(AI available)", every.practice_solved * 100, ORANGE),
              ("On their own\n(AI removed)", every.alone_solved * 100, BLUE),
              ("People who\nnever had AI", ctrl * 100, GRAY)]

    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(3.4, 2.4))
    for i, (lab, v, c) in enumerate(groups):
        m = v.mean(); lo, hi = ci(v.values, rng)
        ax.bar(i, m, width=0.6, color=c, zorder=2)
        ax.errorbar(i, m, yerr=[[m - lo], [hi - m]], color=INK, lw=0.9, capsize=3, zorder=3)
        ax.text(i, hi + 2.5, f"{m:.0f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=INK)
    ax.set_xticks(range(3), [g[0] for g in groups], fontsize=7, color=SOFT)
    ax.set_ylim(0, 110); ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_ylabel("Problems solved (%)", fontsize=7.5, color=SOFT)
    ax.tick_params(axis="y", labelsize=7, colors=SOFT, length=0); ax.tick_params(axis="x", length=0)
    ax.grid(axis="y", color="#E6E9EE", lw=0.6, zorder=0)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(LINE)
    ax.set_title(f"{len(every)} learners who asked the AI on every practice problem\n(Experiment 2) vs {len(ctrl)} who never had AI",
                 fontsize=7.5, color=INK, loc="left")
    fig.tight_layout()
    os.makedirs(a.outdir, exist_ok=True)
    for ext in ["pdf", "png"]:
        fig.savefig(os.path.join(a.outdir, f"fig_bars.{ext}"), dpi=220, bbox_inches="tight")
    print("every-problem askers:", len(every), "practice", round(every.practice_solved.mean() * 100, 1),
          "alone", round(every.alone_solved.mean() * 100, 1), "| never had AI:", len(ctrl), round(ctrl.mean() * 100, 1))


if __name__ == "__main__":
    main()
