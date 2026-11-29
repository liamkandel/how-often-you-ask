# How Often You Ask

**Asking AI on more practice problems predicts worse performance once the AI is gone.**

Final project for IDC4290/CIS5930 Projects in Data Science (Florida State University, Fall 2026), by Liam Kandel.

People practiced fraction problems, half of them with an AI chat helper (assigned at random). Then the AI was removed and everyone solved problems on their own. For each person we compute their **asking rate**: the share of practice problems where they sent the AI at least one message. Adding asking rate to a model that already knows the practice score cuts the error in predicting the score without AI from **35.0 to 30.8 points** when the model is built on one experiment and tested on another.

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
bash scripts/00_get_data.sh        # downloads data into data/raw/ (StudyChat needs a Hugging Face login, see the script)
```

Tested with Python 3.12 on Linux (WSL2), CPU only. Every analysis in the report runs in under 10 seconds (`09_report_experiments.py`: 5.7 s). The optional exploration script `03_rq2_drift.py` takes a few minutes.

## Data

| Dataset | Source | License | Used for |
|---|---|---|---|
| Liu et al. 2026, Experiments 1–3 (1,219 people; 539 with AI in the two fractions experiments) | github.com/graliuce/ai_assistance_experiments (commit `3a59afc`) | No license file: analyzed locally, **not redistributed here** | Main analysis |
| StudyChat (175 students with chats and grades) | huggingface.co/datasets/wmcnicho/StudyChat (revision `24d7987`) | CC BY 4.0, gated | Real-course check |

No data is committed to this repository. `data/derived/liu_llm_labels.csv` holds only message IDs and one-word labels.

## Reproduce every table and figure

Run from the repository root. All random steps use seed 0; bootstrap intervals use 5,000 resamples.

| Report item | Command | Output |
|---|---|---|
| Withdrawal effect by randomized group (data analysis) | `.venv/bin/python scripts/02_rq1_withdrawal.py` | `results/rq1_withdrawal.csv` |
| Figure 1: framework | `.venv/bin/python scripts/10_fig_framework.py` | `results/figures/fig_framework.pdf` |
| Figure 2: every-problem askers vs never-had-AI | `.venv/bin/python scripts/11_fig_bars.py` | `results/figures/fig_bars.pdf` |
| Main figure (practice vs on-their-own by asking rate) | `.venv/bin/python scripts/06_fig_scissors.py` | `results/figures/fig_scissors.pdf` |
| Figure 3: sensitivity (run `09_report_experiments.py` first) | `.venv/bin/python scripts/12_fig_sensitivity.py` | `results/figures/fig_sensitivity.pdf` |
| Main result, ablation, repeated runs, sensitivity, Experiment 3, case study, runtime | `.venv/bin/python scripts/09_report_experiments.py` | `results/report_experiments.json`, `results/REPORT_TABLES.md` |
| Check: perfect-pretest people and easy problems only | `.venv/bin/python scripts/08_breadth_confound_checks.py` | `results/breadth_confound_checks.json` |
| Real-course check (StudyChat, Exam 2) | `.venv/bin/python scripts/05_studychat.py --exam e2 --mapping primary --out results/studychat_e2_primary.json` | `results/studychat_*.json` |
| "Type of help" baseline labels: extract messages | `.venv/bin/python scripts/01_extract_liu_prompts.py` | `data/derived/liu_first_prompts.csv` (not committed) |
| "Type of help" labels: keyword rules | `scripts/rules.py` (imported by the other scripts) | — |
| "Type of help" labels: LLM check (optional, needs Codex CLI) | `ls data/derived/llm_batches/batch_0?.jsonl \| xargs -P 3 -n 1 scripts/run_llm_labels.sh` | `data/derived/llm_batches/*.labels.jsonl` |
| Label agreement and match with self-report | `.venv/bin/python scripts/07_label_agreement.py` | `results/label_agreement.json` |

The LLM labels used in the report are already included as `data/derived/liu_llm_labels.csv`, so the Codex step can be skipped. The batch files it reads contain message text and are not committed; regenerate them with `01_extract_liu_prompts.py` followed by `.venv/bin/python scripts/01b_make_llm_batches.py`. The labeling instructions given to the model are in `data/derived/llm_batches/LABEL_PROMPT.md`.

Additional analyses from the exploration phase (not central to the report): `scripts/03_rq2_drift.py` (change in type of help over practice) and `scripts/04_reliance_breadth.py` (the frozen first test of asking rate; see `lit_review/PREREG_reliance_breadth.md`).

## Repository layout

```
scripts/      analysis code (numbered in run order)
results/      every number reported (JSON/CSV/MD) and figures
lit_review/   literature review, design notes, frozen test plan, Codex reviews
slides/       final presentation source
data/derived/ liu_llm_labels.csv (IDs + labels only)
```

## Use of AI tools

Claude (Anthropic) and Codex (OpenAI, gpt-6.2-astra / gpt-6.2-sol) were used for the literature search, code drafting, an automated second labeler, and review of the analysis. All prompts and Codex responses are in `lit_review/`. The author reviewed, ran, and verified every result.
