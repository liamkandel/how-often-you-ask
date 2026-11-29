"""Figure 3: sensitivity of the asking-rate gain (Exp 2 -> Exp 1) to three settings, from results/report_experiments.json.
Run scripts/09_report_experiments.py first.

Usage: python scripts/12_fig_sensitivity.py --res results/report_experiments.json --outdir results/figures
"""
import argparse, json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, SOFT, LINE, BLUE = "#111A2E", "#46536A", "#C9D0DA", "#2560C6"
PANELS = [("early_fraction", "Early part = first share of practice", None, False),
          ("min_messages", "Counts as “asked” at ≥ N messages", 1, False),
          ("ridge_alpha", "Ridge penalty α (log scale)", None, True)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--res", default="results/report_experiments.json")
    ap.add_argument("--outdir", default="results/figures")
    a = ap.parse_args()
    sens = json.load(open(a.res))["sensitivity_2to1"]
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.1), sharey=True)
    for ax, (key, title, default, logx) in zip(axes, PANELS):
        xs = [float(k) for k in sens[key]]
        g = [sens[key][k] for k in sens[key]]
        m = [v[0] for v in g]; lo = [v[1] for v in g]; hi = [v[2] for v in g]
        ax.fill_between(xs, lo, hi, color=BLUE, alpha=0.12, lw=0)
        ax.plot(xs, m, color=BLUE, lw=1.6, marker="o", ms=4, mec="white", mew=0.8, zorder=3)
        ax.axhline(0, color=SOFT, lw=0.7)
        if default is not None:
            ax.axvline(default, color=SOFT, lw=0.7, ls=(0, (3, 2)))
            ax.text(default, 7.3, " default", fontsize=6.5, color=SOFT, va="top")
        if logx:
            ax.set_xscale("log")
            ax.minorticks_off()
        if key == "min_messages":
            ax.set_xticks([1, 2, 3])
        ax.set_title(title, fontsize=7.5, color=INK, loc="left")
        ax.tick_params(labelsize=7, colors=SOFT, length=0)
        ax.grid(axis="y", color="#E6E9EE", lw=0.6)
        for s in ["top", "right", "left"]:
            ax.spines[s].set_visible(False)
        ax.spines["bottom"].set_color(LINE)
    axes[0].set_ylabel("Error reduction vs\npractice score (points)", fontsize=7.5, color=SOFT)
    axes[0].set_ylim(-1.5, 7.5)
    fig.tight_layout()
    os.makedirs(a.outdir, exist_ok=True)
    for ext in ["pdf", "png"]:
        fig.savefig(os.path.join(a.outdir, f"fig_sensitivity.{ext}"), dpi=220, bbox_inches="tight")
    print("saved", a.outdir)


if __name__ == "__main__":
    main()
