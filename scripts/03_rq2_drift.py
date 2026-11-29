"""RQ2/RQ3: does CHANGE in answer-oriented prompting (late - early) add predictive value for unaided
final-block performance beyond prior performance, chat activity, and whole-session prevalence?

Labels come from a CSV with columns prompt_id,label (label in ANSWER/PASTE/EXPR/PROCESS/VERIFY/OTHER).
  --labeler rule          : scripts/rules.py, primary mapping (ANSWER|PASTE)
  --labeler rule_variant  : rules incl. bare expressions (ANSWER|PASTE|EXPR)
  --labeler llm           : Codex gpt-6.2-sol labels (ANSWER)
Usage:
  python scripts/03_rq2_drift.py --labeler rule --outcome final_solved --seeds 10 --shuffles 200 --out results/rq2_rule.json
"""
import argparse, json, os, sys
import numpy as np, pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold
import statsmodels.api as sm

sys.path.insert(0, os.path.dirname(__file__))
from rules import classify  # noqa: E402

SPLIT = {"exp1": 6, "exp2": 5}  # last position of the EARLY half (exp1: 1-6 | 7-12; exp2: 1-5 | 6-11)


def load_labels(labeler, prompts):
    if labeler.startswith("rule"):
        lab = [classify(t, e) for t, e in zip(prompts.text, prompts.exp)]
        keep = {"ANSWER", "PASTE"} | ({"EXPR"} if labeler == "rule_variant" else set())
        return pd.Series([int(x in keep) for x in lab], index=prompts.prompt_id)
    llm = pd.read_csv("data/derived/liu_llm_labels.csv").set_index("prompt_id").label
    return (llm.reindex(prompts.prompt_id) == "ANSWER").astype(int)


def person_outcomes(exp):
    recs = pd.DataFrame(json.load(open(f"data/raw/liu2026/data/{exp}/experiment_data.json")))
    r = recs.groupby(["participant_id", "puzzle_type"])[["solved", "skipped"]].mean().unstack("puzzle_type")
    r.columns = [f"{t}_{k}" for k, t in r.columns]
    r["condition"] = recs.groupby("participant_id").condition.first()
    r["n_user_msgs"] = recs.apply(lambda x: sum(m.get("sender") == "user" for m in (x.chatlog or [])), axis=1) \
        .groupby(recs.participant_id).sum()
    return r


def build(exp, flags, prompts, adjust_position=False, shuffle_rng=None):
    p = prompts[prompts.exp == exp].copy()
    p["flag"] = flags.reindex(p.prompt_id).values.astype(float)
    if adjust_position:  # subtract the population flag rate at each puzzle position (labels only, no outcomes -> no outcome leakage; transductive over participants)
        p["flag"] = p.flag - p.groupby("position").flag.transform("mean")
    if shuffle_rng is not None:  # permute flags across a person's own chatted positions
        p["flag"] = p.groupby("participant_id").flag.transform(lambda s: shuffle_rng.permutation(s.values))
    p["late"] = p.position > SPLIT[exp]
    g = p.groupby("participant_id")
    f = pd.DataFrame({
        "chat_early": g.apply(lambda d: (~d.late).sum()),
        "chat_late": g.apply(lambda d: d.late.sum()),
        "len_mean": g.text.apply(lambda s: np.log1p(s.str.len()).mean()),
        "prevalence": g.flag.mean(),
        "drift": g.apply(lambda d: d.loc[d.late, "flag"].mean() - d.loc[~d.late, "flag"].mean()),
    })
    o = person_outcomes(exp)
    df = f.join(o, how="inner")
    df = df[(df.condition == "AI") & (df.chat_early >= 1) & (df.chat_late >= 1)]
    return df


LADDER = {
    "B1": ["initial_solved", "initial_skipped", "pretest_solved"],
    "B2": ["initial_solved", "initial_skipped", "pretest_solved", "n_user_msgs", "chat_early", "chat_late", "len_mean"],
    "B3": ["initial_solved", "initial_skipped", "pretest_solved", "n_user_msgs", "chat_early", "chat_late", "len_mean", "prevalence"],
    "Full": ["initial_solved", "initial_skipped", "pretest_solved", "n_user_msgs", "chat_early", "chat_late", "len_mean", "prevalence", "drift"],
}


def cols(model, df):
    return [c for c in LADDER[model] if c in df.columns and df[c].notna().all()]


def oof_errors(df, y, seeds, return_sq=False):
    """Out-of-fold absolute errors (pp) per participant, averaged over repeated 5-fold splits.
    With return_sq=True also returns per-participant squared errors averaged over repeats (for R^2)."""
    errs = {m: np.zeros(len(df)) for m in ["B0", *LADDER]}
    sq = {m: np.zeros(len(df)) for m in errs}
    for s in range(seeds):
        for tr, te in KFold(5, shuffle=True, random_state=s).split(df):
            r = (df[y].iloc[te] - df[y].iloc[tr].mean()).values * 100
            errs["B0"][te] += np.abs(r) / seeds; sq["B0"][te] += r ** 2 / seeds
            for m in LADDER:
                c = cols(m, df)
                lr = LinearRegression().fit(df.iloc[tr][c], df[y].iloc[tr])
                r = (df[y].iloc[te] - lr.predict(df.iloc[te][c])).values * 100
                errs[m][te] += np.abs(r) / seeds; sq[m][te] += r ** 2 / seeds
    return (errs, sq) if return_sq else errs


def boot_ci(x, rng, n=5000):
    b = rng.choice(x, (n, len(x))).mean(1)
    return float(np.mean(x)), float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--labeler", default="rule", choices=["rule", "rule_variant", "llm"])
    ap.add_argument("--outcome", default="final_solved", choices=["final_solved", "final_skipped"])
    ap.add_argument("--seeds", type=int, default=10)
    ap.add_argument("--shuffles", type=int, default=200)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    rng = np.random.default_rng(0)
    prompts = pd.read_csv("data/derived/liu_first_prompts.csv")
    flags = load_labels(a.labeler, prompts)
    res = {"labeler": a.labeler, "outcome": a.outcome}

    # ---- RQ2: Exp 2, cross-validated ladder ----
    d2 = build("exp2", flags, prompts)
    res["n_exp2"] = len(d2)
    res["drift_dist"] = {"neg": int((d2.drift < 0).sum()), "zero": int((d2.drift == 0).sum()), "pos": int((d2.drift > 0).sum())}
    e, sq = oof_errors(d2, a.outcome, a.seeds, return_sq=True)
    res["cv_repeats"] = a.seeds
    res["mae_exp2"] = {m: float(v.mean()) for m, v in e.items()}
    res["r2_exp2"] = {m: float(1 - v.sum() / (((d2[a.outcome] - d2[a.outcome].mean()) * 100) ** 2).sum()) for m, v in sq.items()}
    res["dmae_B3_minus_Full"] = boot_ci(e["B3"] - e["Full"], rng)
    res["dmae_B2_minus_B3"] = boot_ci(e["B2"] - e["B3"], rng)
    res["dmae_B1_minus_B2"] = boot_ci(e["B1"] - e["B2"], rng)
    # interpretable in-sample coefficient (HC3), per +25 pp drift
    c = cols("Full", d2)
    X = (d2[c] - d2[c].mean()) / d2[c].std(); X = sm.add_constant(X)
    fit = sm.OLS(d2[a.outcome] * 100, X).fit(cov_type="HC3")
    per25 = 0.25 / d2.drift.std()
    res["drift_coef_per25pp"] = [float(fit.params["drift"] * per25), *(float(v * per25) for v in fit.conf_int().loc["drift"]), float(fit.pvalues["drift"])]
    res["prev_coef_per25pp"] = [float(fit.params["prevalence"] * 0.25 / d2.prevalence.std()), float(fit.pvalues["prevalence"])]

    # ---- ablation: drop pretest ----
    d2np = d2.drop(columns=["pretest_solved"])
    enp = oof_errors(d2np, a.outcome, a.seeds)
    res["dmae_B3_minus_Full_nopretest"] = boot_ci(enp["B3"] - enp["Full"], rng)

    # ---- sensitivity: difficulty/position adjustment ----
    d2a = build("exp2", flags, prompts, adjust_position=True)
    ea = oof_errors(d2a, a.outcome, a.seeds)
    res["dmae_B3_minus_Full_posadj"] = boot_ci(ea["B3"] - ea["Full"], rng)

    # ---- sensitivity: within-person order shuffle (null for "order matters") ----
    obs = float((e["B3"] - e["Full"]).mean())
    null = []
    for i in range(a.shuffles):
        ds = build("exp2", flags, prompts, shuffle_rng=np.random.default_rng(1000 + i))
        es = oof_errors(ds, a.outcome, a.seeds)  # same splits as the observed statistic
        null.append(float((es["B3"] - es["Full"]).mean()))
    res["shuffle_null"] = {"obs": obs, "null_mean": float(np.mean(null)), "null_p95": float(np.percentile(null, 95)),
                           "p_value": float((1 + sum(n >= obs for n in null)) / (1 + len(null)))}

    # ---- sensitivity: sparsity (>=2 chatted puzzles in each half) ----
    d2s = d2[(d2.chat_early >= 2) & (d2.chat_late >= 2)]
    es2 = oof_errors(d2s, a.outcome, a.seeds)
    res["sparse2"] = {"n": len(d2s), "dmae_B3_minus_Full": boot_ci(es2["B3"] - es2["Full"], rng)}

    # ---- RQ3: freeze on Exp 2 (no pretest; Exp 1 has none), score Exp 1 once ----
    d1 = build("exp1", flags, prompts)
    res["n_exp1"] = len(d1)
    tr = d2.drop(columns=["pretest_solved"])
    te = {}
    for m in ["B1", "B2", "B3", "Full"]:
        c = cols(m, tr)
        lr = LinearRegression().fit(tr[c], tr[a.outcome])
        te[m] = np.abs(d1[a.outcome] - lr.predict(d1[c])).values * 100
    te["B0"] = np.abs(d1[a.outcome] - tr[a.outcome].mean()).values * 100
    res["mae_exp1_transfer"] = {m: float(v.mean()) for m, v in te.items()}
    res["dmae_exp1_B3_minus_Full"] = boot_ci(te["B3"] - te["Full"], rng)

    print(json.dumps(res, indent=1))
    if a.out:
        os.makedirs(os.path.dirname(a.out), exist_ok=True)
        json.dump(res, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
