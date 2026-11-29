# Experiment design v1 — Claude + Codex consensus (2026-11-24)

## Verified data findings (both of us reproduced these)
- Liu et al. public release: 1,219 participants; 5,293 user messages; 4,464 chatted initial puzzles (first prompts). Puzzle order within participant is recoverable (3,901/3,901 adjacent chatted pairs timestamp-ordered).
- **Exp 1 headline gap depends on a post-treatment exclusion.** All released: final solve 55.2% (AI) vs 57.4% (control), −2.2 pp. Requiring ≥3 initial-block solves (which AI makes easy) drops 39/161 controls but only 6/191 AI → 56.9% vs 72.1%, −15.2 pp. Exp 2 (pretest-based exclusion, pre-treatment) is robust: −6.3 pp all, −6.6 pp filtered. Exp 3 (reading): −11.1 pp solve, +2.8 pp skip, all released.
- Bastani: 518/518 chat usernames match outcomes; join on student+session matches 98.2% of user messages. Messages partly Turkish.
- Liu has no puzzle text/ID, no submission timestamp, no per-person self-report in the release → no copy-latency, no individual-level self-report validation.

## Research questions
- **RQ1 (withdrawal effect, causal, all 3 Liu experiments):** final solve & skip by randomized arm, under all-released vs authors' observable exclusion rules. Shows how much the headline depends on post-treatment selection.
- **RQ2 (primary, predictive):** among arithmetic AI-arm participants who chatted in both halves of practice (Exp 2: 348 → 306 → 292 → 265), does *change* in answer-oriented wording (late share − early share) improve prediction of final solve rate **beyond** prior performance, chat activity, and whole-session prevalence?
- **RQ3 (transfer):** freeze features + model from Exp 2, score Exp 1 once.

## Method
- Unit: first user prompt on each chatted initial puzzle (one vote per puzzle).
- Labeler (primary): frozen deterministic rules for "answer-oriented wording" (explicit result requests; bare arithmetic expressions as a variant). Published patterns. No API needed.
- Temporal feature: late-minus-early flagged share (positions 1–5 vs 6–11 in Exp 2; 1–6 vs 7–12 in Exp 1).

## Evaluation
| Model | Inputs |
|---|---|
| B0 | training mean |
| B1 | initial solve/skip rates (+ pretest in Exp 2) |
| B2 | B1 + turn count, chatted puzzles per half, mean prompt length |
| B3 | B2 + whole-session answer-oriented share (Li et al. 2026-style prevalence) |
| **Full** | B3 + late-minus-early change |
- Metric: 5-fold out-of-fold MAE (pp of final solve), paired B3−Full ΔMAE with participant bootstrap 95% CI; R² secondary; held-out Exp 1 once.
- Ablations: Full vs B3 (temporal), remove wording (→B2), remove pretest.
- Sensitivity: (1) within-person order shuffle (keeps prevalence), (2) difficulty-position adjustment, (3) rule variants and ≥2-per-half sparsity filter.

## Still under debate
1. **Labeler.** Codex: rules only (reproducible, transparent; cut multi-LLM labeling). Claude: rules primary, but add **one LLM labeler as a sensitivity check** — it's the midterm's method, rules can't read intent ("what is a common denominator?" vs "what is 3/4+1/6?"), and 4,464 first prompts is cheap. Needs an API key or a Codex batch job.
2. **Breadth vs the student's goal** ("how AI is changing the way people think and learn"). Codex: cut Bastani/StudyChat/StudentBench entirely. Claude: the core is right, but add one cheap external piece — reproduce Bastani's Base vs Tutor arm effect on the unaided exam (no chat modeling) as evidence that *the design of help* matters, which pairs with RQ2's "how people ask" finding.
3. **Null risk.** Under a broad feasibility rule, 139/265 Exp 2 trajectories are ties. Codex: a null vs prevalence is a complete answer. Claude: agree, and the RQ1 selection finding guarantees at least one solid non-null result.
