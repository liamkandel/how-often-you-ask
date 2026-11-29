"""StudyChat replication (frozen spec: lit_review/PREREG_reliance_breadth.md, Addendum A).

Tests on real course data (UMass intro-AI course, F24+S25, proctored no-AI exams):
  (1) wording drift ladder B0..Full  (Codex design)  -- eligible: opening prompt on both sides of window
  (2) reliance breadth R vs B1 vs W  (H-R analogue)  -- all students with grades and >=1 dialogue row
Usage: python scripts/05_studychat.py --mapping primary --exam e2 --out results/studychat_e2_primary.json
"""
import argparse, json, os
import numpy as np, pandas as pd
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
import statsmodels.api as sm

RAW = "data/raw/studychat"
WINDOWS = {"e1": (["a1"], ["a2"]), "e2": (["a3"], ["a4"]), "e3": (["a5"], ["a6", "a7"])}
PRIOR_ASSIGN = {"e1": ["a1", "a2"], "e2": ["a1", "a2", "a3", "a4"], "e3": ["a1", "a2", "a3", "a4", "a5", "a6", "a7"]}
PRIOR_EXAM = {"e1": [], "e2": ["e1"], "e3": ["e1", "e2"]}
ALT = {"contextual_questions>Interpret Output": "VERIFY", "contextual_questions>Other": "PROCESS",
       "editing_request>Edit Code": "VERIFY", "editing_request>Edit English": "VERIFY", "editing_request>Other": "OTHER",
       "provide_context>Error Message": "VERIFY", "writing_request>Summarize": "PROCESS"}


def map_label(lab, mapping):
    if mapping == "alternative" and lab in ALT:
        return ALT[lab]
    top = lab.split(">")[0]
    return {"writing_request": "ANSWER", "editing_request": "ANSWER", "verification": "VERIFY",
            "conceptual_questions": "PROCESS"}.get(top, "PROCESS" if lab in (
                "contextual_questions>Assignment Clarification", "contextual_questions>Code Explanation",
                "contextual_questions>Interpret Output") else "OTHER")


def load_turns(mapping):
    rows = []
    for sem in ["f24", "s25"]:
        with open(f"{RAW}/dialogues/{sem}_labeled_dialogues.jsonl") as f:
            for line in f:
                r = json.loads(line)
                rows.append({"sem": sem, "userId": r["userId"], "chatId": r["chatId"], "topic": r["topic"],
                             "turn": r["interactionCount"], "len": len(r["prompt"] or ""),
                             "cat": map_label((r.get("llm_label") or {}).get("label", "misc>error"), mapping)})
    t = pd.DataFrame(rows)
    t["ans"] = (t.cat == "ANSWER").astype(int)
    return t


def load_grades():
    g = []
    for sem in ["f24", "s25"]:
        d = pd.read_csv(f"{RAW}/scores/{sem}_grades_released_normalized.csv"); d["sem"] = sem; g.append(d)
    return pd.concat(g).set_index(["sem", "userId"])


def build(turns, grades, exam):
    early, late = WINDOWS[exam]
    win = early + late
    users = turns.groupby(["sem", "userId"]).size().index.intersection(grades.index)
    rows = []
    for key in users:
        sem, uid = key
        g = grades.loc[key]
        tt = turns[(turns["sem"] == sem) & (turns.userId == uid) & turns.topic.isin(win)]
        op = tt[tt.turn == 0]
        oe, ol = op[op.topic.isin(early)], op[op.topic.isin(late)]
        active = tt.topic.nunique()
        r = {"sem": sem, "uid": uid, "y": g[exam] * 100, "s25": int(sem == "s25"),
             "prior_assign": g[PRIOR_ASSIGN[exam]].mean() * 100,
             "log_prompts": np.log1p(len(tt)),
             "openings_per_assign": len(op) / len(win),
             "open_len": np.log1p(op.len).mean() if len(op) else 0.0,
             "ans_share_open": op.ans.mean() if len(op) else 0.0,
             "drift": (ol.ans.mean() - oe.ans.mean()) if (len(oe) and len(ol)) else np.nan,
             "both_sides": int(len(oe) > 0 and len(ol) > 0),
             "breadth": active / len(win),
             "depth": np.log1p(len(tt) / active) if active else 0.0,
             "ans_share_all": tt.ans.mean() if len(tt) else 0.0}
        if PRIOR_EXAM[exam]:
            r["prior_exam"] = g[PRIOR_EXAM[exam]].mean() * 100
        rows.append(r)
    return pd.DataFrame(rows)


def ladder(df):
    b1 = ["s25", "prior_assign"] + (["prior_exam"] if "prior_exam" in df else [])
    b2 = b1 + ["log_prompts", "openings_per_assign", "open_len"]
    return {"B1": b1, "B2": b2, "B3": b2 + ["ans_share_open"], "Full": b2 + ["ans_share_open", "drift"],
            "W": b1 + ["ans_share_all"], "R": b1 + ["breadth", "depth"]}


def oof(df, models, repeats, ridge):
    err = {m: np.zeros(len(df)) for m in ["B0", *models]}
    for s in range(repeats):
        for tr, te in StratifiedKFold(5, shuffle=True, random_state=s).split(df, df["sem"]):
            err["B0"][te] += np.abs(df.y.iloc[te] - df.y.iloc[tr].mean()) / repeats
            for m, c in models.items():
                est = make_pipeline(StandardScaler(), Ridge(1.0)) if ridge else LinearRegression()
                est.fit(df.iloc[tr][c], df.y.iloc[tr])
                err[m][te] += np.abs(df.y.iloc[te] - est.predict(df.iloc[te][c])) / repeats
    return err


def boot(x, rng, n=5000):
    b = rng.choice(x, (n, len(x))).mean(1)
    return [float(x.mean()), float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mapping", default="primary", choices=["primary", "alternative"])
    ap.add_argument("--exam", default="e2", choices=["e1", "e2", "e3"])
    ap.add_argument("--repeats", type=int, default=20)
    ap.add_argument("--ridge", action="store_true")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    rng = np.random.default_rng(0)
    df = build(load_turns(a.mapping), load_grades(), a.exam)
    L = ladder(df)
    res = {"exam": a.exam, "mapping": a.mapping, "ridge": a.ridge, "n_all": len(df)}
    # (2) reliance breadth on everyone
    e = oof(df, {k: L[k] for k in ["B1", "W", "R"]}, a.repeats, a.ridge)
    res["breadth"] = {"mae": {m: float(v.mean()) for m, v in e.items()},
                      "dmae_B1_minus_R": boot(e["B1"] - e["R"], rng), "dmae_W_minus_R": boot(e["W"] - e["R"], rng),
                      "dmae_B1_minus_W": boot(e["B1"] - e["W"], rng),
                      "breadth_dist": df.breadth.round(2).value_counts().sort_index().to_dict()}
    X = sm.add_constant((df[L["R"]] - df[L["R"]].mean()) / df[L["R"]].std())
    f = sm.OLS(df.y, X).fit(cov_type="HC3")
    res["breadth"]["coef_std"] = {k: [round(float(f.params[k]), 2), round(float(f.pvalues[k]), 4)] for k in L["R"]}
    # (1) wording drift on eligible
    d = df[df.both_sides == 1].reset_index(drop=True)
    e = oof(d, {k: L[k] for k in ["B1", "B2", "B3", "Full"]}, a.repeats, a.ridge)
    res["drift"] = {"n": len(d), "nonzero_drift": int((d.drift != 0).sum()),
                    "mae": {m: float(v.mean()) for m, v in e.items()},
                    "dmae_B3_minus_Full": boot(e["B3"] - e["Full"], rng),
                    "dmae_B2_minus_B3": boot(e["B2"] - e["B3"], rng),
                    "dmae_B1_minus_B2": boot(e["B1"] - e["B2"], rng)}
    print(json.dumps(res, indent=1))
    if a.out:
        os.makedirs(os.path.dirname(a.out), exist_ok=True); json.dump(res, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
