"""Split the outcome-free first messages into batches of 500 for the optional Codex (gpt-6.2-sol) labeling step.

Usage: python scripts/01b_make_llm_batches.py --prompts data/derived/liu_first_prompts.csv --outdir data/derived/llm_batches
Then:  ls data/derived/llm_batches/batch_0?.jsonl | xargs -P 3 -n 1 scripts/run_llm_labels.sh
"""
import argparse, json, os
import pandas as pd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompts", default="data/derived/liu_first_prompts.csv")
    ap.add_argument("--outdir", default="data/derived/llm_batches")
    ap.add_argument("--size", type=int, default=500)
    a = ap.parse_args()
    d = pd.read_csv(a.prompts)[["prompt_id", "exp", "text"]]
    os.makedirs(a.outdir, exist_ok=True)
    for i in range(0, len(d), a.size):
        with open(os.path.join(a.outdir, f"batch_{i // a.size:02d}.jsonl"), "w") as f:
            for r in d.iloc[i:i + a.size].itertuples():
                f.write(json.dumps({"id": r.prompt_id, "task": "reading" if r.exp == "exp3" else "fractions", "msg": r.text}) + "\n")
    print(f"{len(d)} prompts in {(len(d) + a.size - 1) // a.size} batches -> {a.outdir}")


if __name__ == "__main__":
    main()
