"""Figure: practice (AI available) vs unaided final solve rate by reliance breadth, Liu Exp 2 and Exp 1.

Usage: python scripts/06_fig_scissors.py --outdir results/figures
"""
import argparse, json, os, sys
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(__file__))
import importlib  # noqa: E402
rb = importlib.import_module("04_reliance_breadth")

BLUE, ORANGE, GRAY, INK, INK2 = "#2a78d6", "#eb6834", "#8a8985", "#0b0b0b", "#52514e"
BINS = [-0.01, 0.0, 0.34, 0.67, 0.99, 1.0]
LABELS = ["none", "a few", "about half", "most", "every\nproblem"]
N_INIT = {"exp1": 12, "exp2": 11}


def ci(x, rng, n=4000):
    x = np.asarray(x); b = rng.choice(x, (n, len(x))).mean(1)
    return np.percentile(b, 2.5), np.percentile(b, 97.5)


def panel(ax, exp, rng, title):
    d = rb.features(exp); s = rb.SPLIT[exp]; n = N_INIT[exp]
    d["breadth"] = (d.breadth_early * s + d.breadth_late * (n - s)) / n
    d["bin"] = pd.cut(d.breadth, BINS, labels=LABELS)
    recs = pd.DataFrame(json.load(open(f"data/raw/liu2026/data/{exp}/experiment_data.json")))
    ctrl = recs[(recs.condition == "control") & (recs.puzzle_type == "final")].groupby("participant_id").solved.mean()
    x = np.arange(len(LABELS))
    for col, color, name in [("initial_solved", ORANGE, "During practice (AI available)"), ("final_solved", BLUE, "On their own (AI removed)")]:
        g = d.groupby("bin", observed=False)[col]
        m = g.mean().values * 100
        lo, hi = zip(*[ci(v.values * 100, rng) for _, v in g])
        ax.fill_between(x, lo, hi, color=color, alpha=0.10, lw=0)
        ax.plot(x, m, color=color, lw=2, marker="o", ms=7, mec="white", mew=1.5, label=name, zorder=3)
        ax.annotate(f"{m[-1]:.0f}%", (x[-1], m[-1]), xytext=(8, 0), textcoords="offset points", va="center", fontsize=10, color=INK)
    ax.axhline(ctrl.mean() * 100, color=GRAY, lw=1.5, ls=(0, (4, 3)), zorder=1)
    ax.text(-0.15, ctrl.mean() * 100 + 1.5, f"People who never had AI: {ctrl.mean()*100:.0f}%", fontsize=9, color=INK2)
    counts = d.groupby("bin", observed=False).size().values
    ax.set_xticks(x, [f"{l}\nn={c}" for l, c in zip(LABELS, counts)], fontsize=9, color=INK2)
    ax.set_ylim(30, 102); ax.set_xlim(-0.3, len(LABELS) - 0.4)
    ax.set_title(title, loc="left", fontsize=11, color=INK, pad=8)
    ax.grid(axis="y", color="#e4e3df", lw=0.8); ax.set_axisbelow(True)
    for sp in ["top", "right", "left"]:
        ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color("#c9c8c3"); ax.tick_params(axis="y", colors=INK2, length=0, labelsize=9)
    ax.set_xlabel("Share of practice problems where they asked the AI", fontsize=9, color=INK2)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--outdir", default="results/figures"); a = ap.parse_args()
    rng = np.random.default_rng(0)
    os.makedirs(a.outdir, exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), sharey=True)
    panel(axes[0], "exp2", rng, "Experiment 2 (348 people with AI)")
    panel(axes[1], "exp1", rng, "Experiment 1 (191 people with AI)")
    axes[0].set_ylabel("Problems solved correctly (%)", fontsize=10, color=INK2)
    axes[0].legend(loc="lower left", frameon=False, fontsize=9)
    fig.tight_layout()
    for ext in ["pdf", "png"]:
        fig.savefig(os.path.join(a.outdir, f"fig_scissors.{ext}"), dpi=200, bbox_inches="tight")
    print("saved", a.outdir)


if __name__ == "__main__":
    main()
