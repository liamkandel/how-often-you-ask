"""Extract the first user prompt on each chatted initial-block puzzle from the Liu et al. release.

Output is OUTCOME-BLIND (no solved/skipped/condition columns) so labeling rules and
LLM labels can be frozen before any outcome is seen.
Usage: python scripts/01_extract_liu_prompts.py --raw data/raw/liu2026/data --out data/derived/liu_first_prompts.csv
"""
import argparse, csv, json, os

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default="data/raw/liu2026/data")
    ap.add_argument("--out", default="data/derived/liu_first_prompts.csv")
    a = ap.parse_args()
    rows = []
    for exp in ["exp1", "exp2", "exp3"]:
        recs = json.load(open(os.path.join(a.raw, exp, "experiment_data.json")))
        pos = {}
        for r in recs:
            if r["puzzle_type"] != "initial":
                continue
            pid = r["participant_id"]
            pos[pid] = pos.get(pid, 0) + 1          # 1-based position in the initial block (file order)
            user = [m for m in (r.get("chatlog") or []) if m.get("sender") == "user"]
            if not user:
                continue
            rows.append({
                "prompt_id": f"{exp}-{pid[-8:]}-{pos[pid]:02d}",
                "exp": exp, "participant_id": pid, "position": pos[pid],
                "n_user_msgs": len(user),
                "text": user[0]["message"].replace("\r", " ").strip(),
            })
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"wrote {len(rows)} prompts -> {a.out}")

if __name__ == "__main__":
    main()
