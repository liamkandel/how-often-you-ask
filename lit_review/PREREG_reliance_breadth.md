# Frozen spec: "reliance breadth" (written 2026-11-24, BEFORE testing on Exp 1 or StudyChat)

## How this arose (honest provenance)
The pre-planned RQ2 test (drift in answer-oriented wording, rule labels) was null on Exp 2: Full vs B3 ΔMAE −0.20 pp [−0.29, −0.11] (drift slightly hurts), shuffle p=0.81; whole-session prevalence also added nothing (B2→B3 ΔMAE −0.08 [−0.24, +0.08]).
Inspecting the Exp 2 Full-model coefficients (in-sample, HC3, standardized) showed the number of early-half puzzles on which a participant consulted the AI was strongly negative (−14.3 pp per SD, p<.001), late-half count negative (−6.8, p=.015), and total messages positive (+7.3, p=.008), controlling for pretest and practice performance. **This is a post-hoc observation from Exp 2 and is treated as exploratory.** Exp 1 (except prespecified ladder MAEs already printed) and StudyChat have not been used for it.

## Frozen hypothesis H-R
Among people given AI access, consulting the AI on a larger share of practice problems — especially early, easier ones — predicts lower unaided performance, beyond prior performance; conversation depth (messages per consulted problem) does not carry the same penalty.

## Frozen features (per AI-arm participant; cohort = ALL AI-arm participants, including those who never chatted)
- `breadth_early` = share of early-half initial puzzles with ≥1 user message (Exp 2: positions 1–5; Exp 1: 1–6)
- `breadth_late`  = share of late-half initial puzzles with ≥1 user message
- `depth` = user messages per consulted puzzle (0 if none)
- Controls (B1): initial-block solve rate, initial-block skip rate, pretest solve rate (if available)

## Frozen models and test
- B1: controls only. R: B1 + breadth_early + breadth_late + depth. W: B1 + rule-based answer-oriented prevalence (0 if never chatted) — wording competitor.
- Fit on Exp 2 (no pretest column, so it transfers), score Exp 1 ONCE: MAE (pp) for B0/B1/W/R; paired ΔMAE (B1−R) and (W−R) with participant bootstrap 95% CI, seed 0, 5,000 resamples.
- Also report standardized coefficients on Exp 1 fitted separately (HC3) for direction replication.
- Success criterion: ΔMAE(B1−R) CI excludes 0 on Exp 1 AND breadth_early coefficient negative on Exp 1.
- StudyChat analogue (to be fixed after Codex's audit, before outcomes): breadth = share of assignments in the pre-exam window with any chat; depth = prompts per active assignment; outcome = next proctored exam; control = prior exam / prior assignment scores.

## Addendum A — StudyChat spec, frozen 2026-11-24 after Codex's outcome-blind audit (lit_review/codex_studychat_audit.md), before any model touched exam scores
- Unit: one row per (student, exam) for exams e1/e2/e3; windows e1←{a1,a2}, e2←{a3,a4}, e3←{a5,a6,a7}. Cohort: students with a grade row AND ≥1 dialogue row anywhere (grade-only IDs excluded: absence from the release ≠ no AI use). Primary = e2 (Codex); pooled e1–e3 with student-clustered bootstrap as secondary.
- Label mapping: Codex primary mapping (ANSWER = writing_request>* + editing_request>*); Codex alternative mapping as sensitivity.
- **Wording-drift test (Codex design):** B0 mean; B1 = semester + prior proctored exam mean (none for e1) + mean of window-and-earlier assignment grades; B2 = B1 + log(1+window prompts) + opening prompts per window assignment + mean opening length; B3 = B2 + pooled ANSWER share of window openings; Full = B3 + (late − early ANSWER share). Eligible = opening prompt on both sides.
- **Reliance-breadth test (H-R analogue):** R = B1 + breadth (share of window assignments with ≥1 prompt) + depth (prompts per active window assignment, log1p); W = B1 + ANSWER share of all window prompts (0 if none). Cohort = all students in the cohort above (no "both sides" requirement).
- Model: OLS (ridge α=1 on standardized features as sensitivity); 5-fold CV stratified by semester, 20 repeats, seed 0; paired ΔMAE (exam pp) with student bootstrap 95% CI.
- Success for H-R: ΔMAE(B1 − R) CI excludes 0 AND breadth coefficient negative.
