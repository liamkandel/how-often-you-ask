"""RQ1: effect of randomized AI access on unaided final-block performance, by cohort rule.

For each Liu experiment and arm: mean per-participant final solve / skip / wrong (attempted but incorrect)
rates, AI-minus-control differences with participant-bootstrap 95% CIs, under
  - 'all'      : every released participant
  - 'paper'    : the authors' observable eligibility rule (exp1: >=3 initial-block solves [post-treatment];
                 exp2: >=1 pretest solve [pre-treatment]; exp3: >=1 pretest solve [pre-treatment])
Usage: python scripts/02_rq1_withdrawal.py --raw data/raw/liu2026/data --out results/rq1_withdrawal.csv --seed 0 --boot 5000
"""
import argparse, json, os
import numpy as np, pandas as pd


def participant_table(path):
    recs = pd.DataFrame(json.load(open(path)))
    g = recs.groupby(["participant_id", "puzzle_type"])
    rates = g[["solved", "skipped"]].mean().unstack("puzzle_type")
    rates.columns = [f"{t}_{k}" for k, t in rates.columns]
    counts = recs.groupby(["participant_id", "puzzle_type"]).solved.sum().unstack("puzzle_type")
    counts.columns = [f"{t}_nsolved" for t in counts.columns]
    cond = recs.groupby("participant_id").condition.first()
    df = rates.join(counts).join(cond)
    df["final_wrong"] = 1 - df.final_solved - df.final_skipped
    return df


def boot_diff(a, b, n, rng):
    a, b = np.asarray(a), np.asarray(b)
    d = rng.choice(a, (n, len(a))).mean(1) - rng.choice(b, (n, len(b))).mean(1)
    return a.mean() - b.mean(), np.percentile(d, 2.5), np.percentile(d, 97.5)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default="data/raw/liu2026/data")
    ap.add_argument("--out", default="results/rq1_withdrawal.csv")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--boot", type=int, default=5000)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    rows = []
    for exp in ["exp1", "exp2", "exp3"]:
        df = participant_table(os.path.join(a.raw, exp, "experiment_data.json"))
        if exp == "exp1":
            paper = df.initial_nsolved >= 3
            rule = ">=3 initial solves (post-treatment)"
        else:
            paper = df.pretest_nsolved >= 1
            rule = ">=1 pretest solve (pre-treatment)"
        for cohort, mask in [("all", pd.Series(True, index=df.index)), ("paper", paper)]:
            sub = df[mask]
            ai, ct = sub[sub.condition == "AI"], sub[sub.condition == "control"]
            row = {"exp": exp, "cohort": cohort, "rule": rule if cohort == "paper" else "none",
                   "n_ai": len(ai), "n_control": len(ct),
                   "excluded_ai": int((df.condition == "AI").sum() - len(ai)),
                   "excluded_control": int((df.condition == "control").sum() - len(ct))}
            for k in ["final_solved", "final_skipped", "final_wrong"]:
                est, lo, hi = boot_diff(ai[k], ct[k], a.boot, rng)
                row.update({f"{k}_ai": ai[k].mean(), f"{k}_control": ct[k].mean(),
                            f"{k}_diff": est, f"{k}_lo": lo, f"{k}_hi": hi})
            rows.append(row)
    out = pd.DataFrame(rows)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    out.to_csv(a.out, index=False)
    pd.set_option("display.width", 200)
    show = out[["exp", "cohort", "n_ai", "n_control", "excluded_ai", "excluded_control"]].copy()
    for k in ["final_solved", "final_skipped", "final_wrong"]:
        show[k] = out.apply(lambda r: f"{100*r[k+'_diff']:+.1f} [{100*r[k+'_lo']:+.1f},{100*r[k+'_hi']:+.1f}]", axis=1)
    print(show.to_string(index=False))


if __name__ == "__main__":
    main()
