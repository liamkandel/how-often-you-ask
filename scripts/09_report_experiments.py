"""Report experiments for the asking-rate idea (all on the Liu et al. 2026 public release).

Asking rate = share of practice ("initial") problems where a person sent the AI at least `min_msgs` messages,
computed separately for the early and late part of practice.

Produces:
  1. Ablation        - which parts of asking rate carry the signal (transfer Exp2->Exp1 and Exp1->Exp2)
  2. Repeated runs   - 5-fold CV x 10 seeds inside each experiment (mean +- std of MAE across seeds)
  3. Sensitivity     - early/late split point, "asked" threshold, regression penalty (ridge alpha)
  4. Experiment 3    - reading comprehension: within-experiment CV + solve rate by asking-rate group
  5. Case study      - near-perfect practice scorers with low vs high asking rate (Exp 1, model built on Exp 2)
  6. Efficiency      - wall-clock time of this whole script
Usage: python scripts/09_report_experiments.py --out results/report_experiments.json --tables results/REPORT_TABLES.md
"""
import argparse, json, os, time
import numpy as np, pandas as pd
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.model_selection import KFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

T0 = time.perf_counter()
RAW = "data/raw/liu2026/data"
SPLIT = {"exp1": 6, "exp2": 5, "exp3": 2}   # frozen: last position of EARLY practice
LLM = pd.read_csv("data/derived/liu_llm_labels.csv").set_index("prompt_id").label.to_dict()
RNG_SEED, NBOOT = 0, 5000


def load(exp):
    r = pd.DataFrame(json.load(open(f"{RAW}/{exp}/experiment_data.json")))
    r["n_user"] = r.chatlog.apply(lambda c: sum(m.get("sender") == "user" for m in (c or [])))
    r["pos"] = r[r.puzzle_type == "initial"].groupby("participant_id").cumcount() + 1
    return r


def features(r, exp, early_frac=None, min_msgs=1):
    rows = []
    for pid, g in r.groupby("participant_id"):
        if g.condition.iloc[0] != "AI":
            continue
        ini = g[g.puzzle_type == "initial"]
        n = len(ini)
        k = SPLIT[exp] if early_frac is None else int(min(max(1, round(early_frac * n)), n - 1))
        asked = ini.n_user >= min_msgs
        chatted = ini[ini.n_user > 0]
        ids = [f"{exp}-{pid[-8:]}-{int(q):02d}" for q in chatted.pos]
        row = {"pid": pid,
               "practice_solved": ini.solved.mean(), "practice_skipped": ini.skipped.mean(),
               "alone_solved": g[g.puzzle_type == "final"].solved.mean(),
               "ask_rate": asked.mean(),
               "ask_early": asked[ini.pos <= k].mean(), "ask_late": asked[ini.pos > k].mean(),
               "msgs_per_asked": chatted.n_user.mean() if len(chatted) else 0.0,
               "help_type_answer": float(np.mean([LLM.get(i) == "ANSWER" for i in ids])) if ids else 0.0}
        pre = g[g.puzzle_type == "pretest"]
        if len(pre):
            row["pretest_solved"] = pre.solved.mean()
        rows.append(row)
    return pd.DataFrame(rows).set_index("pid")


BASE = ["practice_solved", "practice_skipped"]
MODELS = {
    "practice score": BASE,
    "+ type of help": BASE + ["help_type_answer"],
    "+ asking rate (overall)": BASE + ["ask_rate"],
    "+ early asking rate only": BASE + ["ask_early"],
    "+ late asking rate only": BASE + ["ask_late"],
    "+ asking rate (early + late)": BASE + ["ask_early", "ask_late"],
    "+ early + late + messages per problem": BASE + ["ask_early", "ask_late", "msgs_per_asked"],
}
MAIN = "+ asking rate (early + late)"


def est(alpha):
    return LinearRegression() if alpha is None else make_pipeline(StandardScaler(), Ridge(alpha=alpha))


def boot(x, rng):
    b = rng.choice(x, (NBOOT, len(x))).mean(1)
    return [round(float(x.mean()), 2), round(float(np.percentile(b, 2.5)), 2), round(float(np.percentile(b, 97.5)), 2)]


def transfer(tr, te, cols, alpha=None):
    y = "alone_solved"
    return np.abs(te[y] - est(alpha).fit(tr[cols], tr[y]).predict(te[cols])).values * 100


def run_transfer(tr, te, rng, models=MODELS, alpha=None):
    err = {"average score": np.abs(te.alone_solved - tr.alone_solved.mean()).values * 100}
    for m, c in models.items():
        err[m] = transfer(tr, te, c, alpha)
    out = {m: {"mae": round(float(v.mean()), 2)} for m, v in err.items()}
    for m in models:
        if m != "practice score":
            out[m]["gain_vs_practice"] = boot(err["practice score"] - err[m], rng)
    return out


def run_cv(df, rng_unused, seeds=10, use_pretest=True):
    """5-fold CV repeated over seeds; returns mean and std (across seeds) of MAE per model."""
    extra = ["pretest_solved"] if use_pretest and "pretest_solved" in df and df.pretest_solved.notna().all() else []
    models = {"average score": None, "practice score": BASE + extra,
              "+ type of help": BASE + extra + ["help_type_answer"],
              MAIN: BASE + extra + ["ask_early", "ask_late"]}
    per_seed = {m: [] for m in models}
    for s in range(seeds):
        err = {m: np.zeros(len(df)) for m in models}
        for tr, te in KFold(5, shuffle=True, random_state=s).split(df):
            a, b = df.iloc[tr], df.iloc[te]
            for m, c in models.items():
                pred = np.full(len(b), a.alone_solved.mean()) if c is None else LinearRegression().fit(a[c], a.alone_solved).predict(b[c])
                err[m][te] = np.abs(b.alone_solved.values - pred) * 100
        for m in models:
            per_seed[m].append(err[m].mean())
    return {m: {"mean": round(float(np.mean(v)), 2), "std": round(float(np.std(v, ddof=1)), 2)} for m, v in per_seed.items()}, extra


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/report_experiments.json")
    ap.add_argument("--tables", default="results/REPORT_TABLES.md")
    a = ap.parse_args()
    rng = np.random.default_rng(RNG_SEED)
    raw = {e: load(e) for e in ["exp1", "exp2", "exp3"]}
    F = {e: features(raw[e], e) for e in raw}
    res = {"n_ai": {e: len(F[e]) for e in F}}

    # 1. ablation, both transfer directions
    res["ablation_2to1"] = run_transfer(F["exp2"], F["exp1"], rng)
    res["ablation_1to2"] = run_transfer(F["exp1"], F["exp2"], rng)

    # 2. repeated runs inside each experiment
    res["cv"] = {}
    for e in ["exp1", "exp2", "exp3"]:
        r, extra = run_cv(F[e], rng)
        res["cv"][e] = {"models": r, "controls_include_pretest": bool(extra), "n": len(F[e])}

    # 3. sensitivity (transfer Exp2 -> Exp1, gain of MAIN over practice score)
    sens = {"early_fraction": {}, "min_messages": {}, "ridge_alpha": {}}
    one = {"practice score": BASE, MAIN: BASE + ["ask_early", "ask_late"]}
    for f in [0.25, 0.33, 0.5, 0.67, 0.75]:
        tr, te = features(raw["exp2"], "exp2", early_frac=f), features(raw["exp1"], "exp1", early_frac=f)
        sens["early_fraction"][str(f)] = run_transfer(tr, te, rng, one)[MAIN]["gain_vs_practice"]
    for k in [1, 2, 3]:
        tr, te = features(raw["exp2"], "exp2", min_msgs=k), features(raw["exp1"], "exp1", min_msgs=k)
        sens["min_messages"][str(k)] = run_transfer(tr, te, rng, one)[MAIN]["gain_vs_practice"]
    for al in [0.01, 0.1, 1, 10, 100, 1000]:
        sens["ridge_alpha"][str(al)] = run_transfer(F["exp2"], F["exp1"], rng, one, alpha=al)[MAIN]["gain_vs_practice"]
    res["sensitivity_2to1"] = sens

    # 4. experiment 3 (reading): solve-on-own by asking-rate group
    d3 = F["exp3"].copy()
    d3["group"] = pd.cut(d3.ask_rate, [-0.01, 0.0, 0.5, 0.99, 1.0], labels=["none", "up to half", "more than half", "every problem"])
    ctrl3 = raw["exp3"][(raw["exp3"].condition == "control") & (raw["exp3"].puzzle_type == "final")].groupby("participant_id").solved.mean()
    res["exp3_groups"] = {str(k): {"n": int(len(v)), "practice": round(float(v.practice_solved.mean() * 100), 1),
                                   "alone": round(float(v.alone_solved.mean() * 100), 1)} for k, v in d3.groupby("group", observed=False)}
    res["exp3_never_had_ai"] = round(float(ctrl3.mean() * 100), 1)

    # 5. case study: Exp 1 people with near-perfect practice (>= 11 of 12), model built on Exp 2
    tr, te = F["exp2"], F["exp1"]
    p_base = est(None).fit(tr[BASE], tr.alone_solved).predict(te[BASE])
    p_ask = est(None).fit(tr[MODELS[MAIN]], tr.alone_solved).predict(te[MODELS[MAIN]])
    te = te.assign(pred_practice=p_base * 100, pred_asking=p_ask * 100)
    top = te[te.practice_solved >= 11 / 12]
    cs = {}
    for name, m in [("asked on half or fewer", top.ask_rate <= 0.5), ("asked on every problem", top.ask_rate == 1.0)]:
        g = top[m]
        cs[name] = {"n": int(len(g)), "practice": round(float(g.practice_solved.mean() * 100), 1),
                    "actual_alone": round(float(g.alone_solved.mean() * 100), 1),
                    "predicted_by_practice_score": round(float(g.pred_practice.mean()), 1),
                    "predicted_with_asking_rate": round(float(g.pred_asking.mean()), 1)}
    res["case_study_exp1"] = cs

    res["runtime_seconds"] = round(time.perf_counter() - T0, 1)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump(res, open(a.out, "w"), indent=1)

    # markdown tables for the report
    L = ["# Report tables (generated by scripts/09_report_experiments.py)\n"]
    L += ["## Table A. Ablation: prediction error (MAE, points) when the model is built on one experiment and tested on the other\n",
          "| Model | Exp 2 → Exp 1: MAE | gain vs practice [95% CI] | Exp 1 → Exp 2: MAE | gain vs practice [95% CI] |", "|---|---|---|---|---|"]
    for m in ["average score", *MODELS]:
        x, y = res["ablation_2to1"][m], res["ablation_1to2"][m]
        g = lambda z: f"{z['gain_vs_practice'][0]:+.2f} [{z['gain_vs_practice'][1]:+.2f}, {z['gain_vs_practice'][2]:+.2f}]" if "gain_vs_practice" in z else "—"
        L.append(f"| {m} | {x['mae']:.2f} | {g(x)} | {y['mae']:.2f} | {g(y)} |")
    L += ["\n## Table B. Repeated runs: 5-fold CV × 10 seeds inside each experiment, MAE mean ± std across seeds\n",
          "| Model | Exp 1 (fractions) | Exp 2 (fractions) | Exp 3 (reading) |", "|---|---|---|---|"]
    for m in ["average score", "practice score", "+ type of help", MAIN]:
        L.append("| " + m + " | " + " | ".join(f"{res['cv'][e]['models'][m]['mean']:.2f} ± {res['cv'][e]['models'][m]['std']:.2f}" for e in ["exp1", "exp2", "exp3"]) + " |")
    L.append(f"\nn with AI: Exp 1 {res['n_ai']['exp1']}, Exp 2 {res['n_ai']['exp2']}, Exp 3 {res['n_ai']['exp3']}. Practice-score controls include the pretest where the experiment has one (Exp 2, Exp 3).\n")
    L += ["## Table C. Sensitivity: gain of asking rate over practice score, Exp 2 → Exp 1 (points, [95% CI])\n", "| Setting | Value | Gain |", "|---|---|---|"]
    for k, lab in [("early_fraction", "Early part = first X of practice"), ("min_messages", "Counts as asked at ≥ N messages"), ("ridge_alpha", "Ridge penalty α (standardized)")]:
        for v, gg in res["sensitivity_2to1"][k].items():
            L.append(f"| {lab} | {v} | {gg[0]:+.2f} [{gg[1]:+.2f}, {gg[2]:+.2f}] |")
    L += [f"\nDefault: early = problems 1–6 (Exp 1) / 1–5 (Exp 2), ≥1 message, ordinary least squares.\n",
          "## Table D. Experiment 3 (reading): % solved by asking-rate group\n", "| Asked the AI on… | n | Practice, with AI | On their own |", "|---|---|---|---|"]
    for k, v in res["exp3_groups"].items():
        L.append(f"| {k} | {v['n']} | {v['practice']}% | {v['alone']}% |")
    L.append(f"\nPeople who never had AI (Exp 3): {res['exp3_never_had_ai']}% on their own.\n")
    L += ["## Table E. Case study: Exp 1 people who solved at least 11 of 12 practice problems\n",
          "| Group | n | Practice | Actually solved on own | Predicted from practice score | Predicted with asking rate |", "|---|---|---|---|---|---|"]
    for k, v in res["case_study_exp1"].items():
        L.append(f"| {k} | {v['n']} | {v['practice']}% | {v['actual_alone']}% | {v['predicted_by_practice_score']}% | {v['predicted_with_asking_rate']}% |")
    L.append(f"\nRuntime of this whole script: {res['runtime_seconds']} s on a laptop CPU (WSL2), no GPU.\n")
    open(a.tables, "w").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
