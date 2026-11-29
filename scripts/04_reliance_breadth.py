"""Held-out test of the frozen 'reliance breadth' hypothesis (lit_review/PREREG_reliance_breadth.md).

Fit on Liu Exp 2 AI arm, score Liu Exp 1 AI arm once.
Usage: python scripts/04_reliance_breadth.py --out results/rq4_reliance_breadth.json
"""
import argparse, json, os, sys
import numpy as np, pandas as pd
from sklearn.linear_model import LinearRegression
import statsmodels.api as sm

sys.path.insert(0, os.path.dirname(__file__))
from rules import classify, answer_oriented  # noqa: E402

SPLIT = {"exp1": 6, "exp2": 5}


def features(exp, wording="rule"):
    recs = pd.DataFrame(json.load(open(f"data/raw/liu2026/data/{exp}/experiment_data.json")))
    recs["pos"] = recs[recs.puzzle_type == "initial"].groupby("participant_id").cumcount() + 1
    recs["n_user"] = recs.chatlog.apply(lambda c: sum(m.get("sender") == "user" for m in (c or [])))
    recs["first"] = recs.chatlog.apply(lambda c: next((m["message"] for m in (c or []) if m.get("sender") == "user"), None))
    rows = []
    for pid, g in recs.groupby("participant_id"):
        if g.condition.iloc[0] != "AI":
            continue
        ini = g[g.puzzle_type == "initial"]
        early, late = ini[ini.pos <= SPLIT[exp]], ini[ini.pos > SPLIT[exp]]
        chatted = ini[ini.n_user > 0]
        if wording == "llm":
            ids = [f"{exp}-{pid[-8:]}-{int(q):02d}" for q in chatted.pos]
            flags = [int(LLM.get(i) == "ANSWER") for i in ids]
        else:
            flags = [answer_oriented(classify(t, exp), variant=(wording == "rule_variant")) for t in chatted["first"]]
        r = {"pid": pid,
             "initial_solved": ini.solved.mean(), "initial_skipped": ini.skipped.mean(),
             "final_solved": g[g.puzzle_type == "final"].solved.mean(),
             "final_skipped": g[g.puzzle_type == "final"].skipped.mean(),
             "breadth_early": (early.n_user > 0).mean(), "breadth_late": (late.n_user > 0).mean(),
             "depth": chatted.n_user.mean() if len(chatted) else 0.0,
             "wording_prev": float(np.mean(flags)) if flags else 0.0}
        pre = g[g.puzzle_type == "pretest"]
        if len(pre):
            r["pretest_solved"] = pre.solved.mean()
        rows.append(r)
    return pd.DataFrame(rows).set_index("pid")


LLM = pd.read_csv("data/derived/liu_llm_labels.csv").set_index("prompt_id").label.to_dict() \
    if os.path.exists("data/derived/liu_llm_labels.csv") else {}

B1 = ["initial_solved", "initial_skipped"]
MODELS = {"B1": B1, "W": B1 + ["wording_prev"], "R": B1 + ["breadth_early", "breadth_late", "depth"],
          "RW": B1 + ["breadth_early", "breadth_late", "depth", "wording_prev"]}


def boot(x, rng, n=5000):
    b = rng.choice(x, (n, len(x))).mean(1)
    return [float(x.mean()), float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default="results/rq4_reliance_breadth.json")
    ap.add_argument("--outcome", default="final_solved")
    ap.add_argument("--wording", default="rule", choices=["rule", "rule_variant", "llm"]); a = ap.parse_args()
    rng = np.random.default_rng(0)
    tr, te = features("exp2", a.wording), features("exp1", a.wording)
    y = a.outcome
    err = {"B0": np.abs(te[y] - tr[y].mean()).values * 100}
    for m, c in MODELS.items():
        err[m] = np.abs(te[y] - LinearRegression().fit(tr[c], tr[y]).predict(te[c])).values * 100
    res = {"outcome": y, "wording": a.wording, "n_train_exp2": len(tr), "n_test_exp1": len(te),
           "mae_exp1": {m: float(v.mean()) for m, v in err.items()},
           "dmae_B1_minus_R": boot(err["B1"] - err["R"], rng),
           "dmae_W_minus_R": boot(err["W"] - err["R"], rng),
           "dmae_B1_minus_W": boot(err["B1"] - err["W"], rng),
           "dmae_R_minus_RW": boot(err["R"] - err["RW"], rng)}
    for name, d in [("exp2", tr), ("exp1", te)]:
        c = MODELS["R"] + (["pretest_solved"] if "pretest_solved" in d and d.pretest_solved.notna().all() else [])
        X = sm.add_constant((d[c] - d[c].mean()) / d[c].std())
        f = sm.OLS(d[y] * 100, X).fit(cov_type="HC3")
        res[f"coef_std_{name}"] = {k: [round(float(f.params[k]), 2), round(float(f.pvalues[k]), 4)] for k in c}
    print(json.dumps(res, indent=1))
    os.makedirs(os.path.dirname(a.out), exist_ok=True); json.dump(res, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
