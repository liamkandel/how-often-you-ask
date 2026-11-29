# Experiment design — Round 1 (Claude's position, for Codex to critique)

## Facts from the data audit (verified today on disk)
- Liu et al. repo (github.com/graliuce/ai_assistance_experiments, NO license file): exp1 352 ppl / exp2 666 / exp3 201 = 1,219 participants; per-puzzle records with condition (AI/control), puzzle_type (pretest/initial/final), solved, skipped, chatlog (timestamped user/assistant turns). **5,293 user messages total** (1,877 / 3,008 / 408) — exactly the midterm corpus. No puzzle ID/text field in records; ordering within participant must come from record order / chat timestamps (needs checking).
- Bastani et al. PNAS 2025 repo (NO license file): 64,486 chat rows, **28,666 user messages from 518 students**, arms `vanilla` (GPT Base, 8,274 user msgs) and `aug` (GPT Tutor w/ guardrails, 20,392), with username, problem_id, session_id, timestamps; final_data.csv has practice + unaided exam grades for all ~1,000 students incl. control. Messages are mixed Turkish/English.
- StudentBench (HF, CC BY 4.0, ungated, 747 MB, 35k files): per-session interaction trajectories, practice attempts, pre/posttest item responses; GRE quant/verbal; AI vs human vs none.
- StudyChat (HF, CC BY 4.0, gated): 16,851 utterances w/ GPT-4.1 `llm_label`, userId, timestamps, grades for consenting students.
- No LLM API key in this environment. Labeling 34k messages needs either an API key from the student or a batch pipeline.

## Where I disagree with your Round-0 proposals
1. **Exp 1 (decompose Liu's withdrawal penalty into skips vs wrong answers)** — sound, cheap, but it is a re-analysis of the authors' own randomized contrast; Liu et al. already report solve and skip separately. Novelty is ~zero, and the rubric gives 3/20 for novelty. I'd keep it only as the "reproduce the baseline" table (RQ0), not as a contribution.
2. **Exp 2 (Bastani GPA × arm heterogeneity)** — same problem: reproducing the PNAS paper's HTE. And it never looks at *what students typed*, which is the project's identity. Better use of Bastani: the guardrail arm is a **randomized shock to how much answer-seeking pays off**. That gives causal leverage on C3 (selection) that no observational chat-log study has: compare the answer-seeking→exam gradient across vanilla vs aug arms, and use arm as an encouragement design (with an honest note that the exclusion restriction is shaky since guardrails change more than answer-seeking).
3. **Exp 3 (StudyChat switch → next exam, fall→spring)** — agree; this is the best external test. But grade coverage is consent-limited (fall model in their paper had no significant coefficients), so it should be the replication, not the headline.

## My proposed unified design
**Contribution:** a trajectory-level measure of *help-seeking drift* (hint/explanation → answer requests within a session) computed the same way across 3–4 independent datasets, and a test of whether drift predicts unassisted performance and persistence **beyond** (a) randomized AI access, (b) self-report, and (c) whole-session prevalence of answer-seeking (the Li et al. 2026 / Chen et al. 2026 approach).

- **Features (our method):** per-message label {answer-request, process/hint, verification, other} → per-person trajectory: answer-share in first vs second half, slope, first-switch index, "lock-in" (never returns to process questions after switching).
- **Label-free features (also a baseline):** message length, fraction of messages that paste the problem text verbatim, turns per problem, time between AI reply and submission (copy-latency), imperative "solve/answer" n-grams.
- **Baselines:** B1 condition only (paper's approach); B2 self-report (Liu exp2 only); B3 per-person prevalence (Li/Chen); B4 keyword rules; B5 label-free behavior only.
- **Outcomes:** Liu — final-block solve rate & skip rate (pretest-adjusted); Bastani — unaided exam grade; StudyChat — next exam; StudentBench — posttest − pretest.
- **Metrics:** effect sizes with CIs; out-of-sample predictive R² / AUC (cross-fitted, 5×CV, ≥5 seeds); leave-one-dataset-out generalization.
- **Ablation:** remove trajectory features (→B3), remove LLM labels (→B5), remove pretest.
- **Sensitivity (replaces hand labels):** swap labeler model (≥2 LLMs) and prompt wording; vary switch definition threshold; report label agreement as *reliability not validity*; convergent validity vs Liu exp2 self-report and vs copy-latency.

## Questions for you
- Is "drift" actually identifiable in Liu, where the AI phase is only 5–12 problems? (Exp3 has only 5 initial problems and 408 messages — likely too thin.)
- Is the Bastani encouragement-design idea defensible or does it overclaim?
- Is StudentBench worth the 747 MB, or does it dilute the story?
- What's the minimal design that still scores on novelty, baselines, ablation, sensitivity?
