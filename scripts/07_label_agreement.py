"""Merge Codex gpt-6.2-sol labels, measure rule-vs-LLM agreement, and check convergent validity
against Liu et al.'s published Exp 2 self-report split (61% answers / 27% hints / 12% no use).

No hand labels: agreement between two independent automated labelers is reported as RELIABILITY,
and the published self-report aggregate as an external (aggregate-level) criterion.
Usage: python scripts/07_label_agreement.py --batches data/derived/llm_batches --out results/label_agreement.json
"""
import argparse, glob, json, os, sys
import numpy as np, pandas as pd
from sklearn.metrics import cohen_kappa_score, confusion_matrix

sys.path.insert(0, os.path.dirname(__file__))
from rules import classify  # noqa: E402

TO4 = {"ANSWER": "ANSWER", "PASTE": "ANSWER", "EXPR": "ANSWER", "PROCESS": "PROCESS", "VERIFY": "VERIFY", "OTHER": "OTHER"}


def merge(batch_dir):
    rows = []
    for f in sorted(glob.glob(os.path.join(batch_dir, "batch_*.labels.jsonl"))):
        for line in open(f):
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    d = pd.DataFrame(rows).rename(columns={"id": "prompt_id"}).drop_duplicates("prompt_id")
    d.to_csv("data/derived/liu_llm_labels.csv", index=False)
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batches", default="data/derived/llm_batches")
    ap.add_argument("--out", default="results/label_agreement.json")
    a = ap.parse_args()
    llm = merge(a.batches)
    p = pd.read_csv("data/derived/liu_first_prompts.csv").merge(llm, on="prompt_id", how="left")
    p["rule6"] = [classify(t, e) for t, e in zip(p.text, p.exp)]
    p["rule4"] = p.rule6.map(TO4)
    res = {"n_prompts": len(p), "n_llm_labeled": int(p.label.notna().sum())}
    q = p.dropna(subset=["label"])
    labs = ["ANSWER", "PROCESS", "VERIFY", "OTHER"]
    res["llm_dist"] = q.label.value_counts().to_dict()
    res["rule4_dist"] = q.rule4.value_counts().to_dict()
    res["agree_4class"] = float((q.rule4 == q.label).mean())
    res["kappa_4class"] = float(cohen_kappa_score(q.rule4, q.label, labels=labs))
    res["kappa_binary_answer"] = float(cohen_kappa_score(q.rule4 == "ANSWER", q.label == "ANSWER"))
    res["kappa_binary_primary_vs_llm"] = float(cohen_kappa_score(q.rule6.isin(["ANSWER", "PASTE"]), q.label == "ANSWER"))
    res["confusion_rows_rule_cols_llm"] = pd.DataFrame(confusion_matrix(q.rule4, q.label, labels=labs), index=labs, columns=labs).to_dict()
    res["by_exp_kappa4"] = {e: float(cohen_kappa_score(g.rule4, g.label, labels=labs)) for e, g in q.groupby("exp")}
    res["rule6_by_llm"] = pd.crosstab(q.rule6, q.label).to_dict()

    # convergent validity vs published Exp 2 self-report (aggregate only)
    recs = pd.DataFrame(json.load(open("data/raw/liu2026/data/exp2/experiment_data.json")))
    ai = recs[recs.condition == "AI"].participant_id.unique()
    e2 = q[q.exp == "exp2"]
    split = {}
    for name, col in [("llm", e2.label), ("rules", e2.rule4)]:
        share = (col == "ANSWER").groupby(e2.participant_id).mean()
        mostly = int((share > 0.5).sum()); other = int((share <= 0.5).sum()); none = len(ai) - mostly - other
        split[name] = {"mostly_answers": mostly / len(ai), "hints_or_other": other / len(ai), "no_use": none / len(ai)}
    split["paper_self_report"] = {"mostly_answers": 0.61, "hints_or_other": 0.27, "no_use": 0.12}
    split["midterm_jev"] = {"mostly_answers": 0.66, "hints_or_other": 0.22, "no_use": 0.12}
    res["exp2_person_split"] = split
    # disagreement examples for the report
    dis = q[q.rule4 != q.label].sample(min(25, (q.rule4 != q.label).sum()), random_state=0)
    res["disagreement_examples"] = [{"text": t[:120], "rule": r, "llm": l} for t, r, l in zip(dis.text, dis.rule6, dis.label)]
    print(json.dumps({k: v for k, v in res.items() if k != "disagreement_examples"}, indent=1))
    for x in res["disagreement_examples"]:
        print(f"  rule={x['rule']:8s} llm={x['llm']:8s} {x['text']!r}")
    res.pop("disagreement_examples")  # printed above only: message text is not redistributed
    os.makedirs(os.path.dirname(a.out), exist_ok=True); json.dump(res, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
