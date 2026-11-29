"""Is reliance breadth just a proxy for ability? Two checks on Liu Exp 2 AI arm (suggested by Codex's review).

(a) Ceiling-ability subgroup: participants who solved all 3 pretest items; regress final solve rate on
    whole-practice breadth (no practice-success control, since AI inflates it).
(b) Easy block only: breadth on the first 3 practice items (the task's designated easy block),
    controlling for pretest, all AI-arm participants.
Reported as change in final solve rate (pp) per +25 pp breadth, HC3 95% CI.
Usage: python scripts/08_breadth_confound_checks.py --out results/breadth_confound_checks.json
"""
import argparse, json, os
import numpy as np, pandas as pd
import statsmodels.formula.api as smf


def table():
    r = pd.DataFrame(json.load(open("data/raw/liu2026/data/exp2/experiment_data.json")))
    r = r[r.condition == "AI"].copy()
    r["pos"] = r[r.puzzle_type == "initial"].groupby("participant_id").cumcount() + 1
    r["asked"] = r.chatlog.apply(lambda c: any(m.get("sender") == "user" for m in (c or [])))
    g = r.groupby("participant_id")
    ini = r[r.puzzle_type == "initial"].groupby("participant_id")
    easy = r[(r.puzzle_type == "initial") & (r.pos <= 3)].groupby("participant_id")
    return pd.DataFrame({
        "final": r[r.puzzle_type == "final"].groupby("participant_id").solved.mean() * 100,
        "pretest": r[r.puzzle_type == "pretest"].groupby("participant_id").solved.mean(),
        "breadth": ini.asked.mean() * 100,
        "breadth_easy": easy.asked.mean() * 100,
    })


def per25(fit, var):
    b = fit.params[var] * 25; lo, hi = fit.conf_int().loc[var] * 25
    return [round(float(b), 2), round(float(lo), 2), round(float(hi), 2), float(fit.pvalues[var])]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default="results/breadth_confound_checks.json"); a = ap.parse_args()
    d = table()
    top = d[d.pretest == 1.0]
    fa = smf.ols("final ~ breadth", top).fit(cov_type="HC3")
    fb = smf.ols("final ~ breadth_easy + pretest", d).fit(cov_type="HC3")
    res = {"a_perfect_pretest": {"n": len(top), "per25pp": per25(fa, "breadth")},
           "b_easy_block": {"n": len(d), "per25pp": per25(fb, "breadth_easy")}}
    print(json.dumps(res, indent=1))
    os.makedirs(os.path.dirname(a.out), exist_ok=True); json.dump(res, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
