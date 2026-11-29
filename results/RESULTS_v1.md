# Results v1 (2026-11-24) — before LLM-label sensitivity

All numbers produced by scripts/0*.py; JSON in results/. Bootstrap CIs over participants, seed 0.

## RQ1 — randomized AI access → unaided final block (scripts/02_rq1_withdrawal.py)
| exp | cohort | n AI / ctrl | solve Δ pp [95% CI] | skip Δ | wrong Δ |
|---|---|---|---|---|---|
| 1 | all released | 191/161 | −2.2 [−10.5, +6.5] | +2.5 | −0.3 |
| 1 | ≥3 initial solves (post-treatment; drops 6 AI, 39 ctrl) | 185/122 | −15.2 [−23.8, −6.5] | +7.8 | +7.4 |
| 2 | all | 348/318 | −6.3 [−11.7, −0.8] | +2.3 | +4.0 |
| 2 | ≥1 pretest solve | 309/278 | −6.5 [−12.0, −1.1] | +2.3 | +4.2 |
| 3 | all | 104/97 | −11.1 [−19.8, −2.2] | +2.8 | +8.2 |
| 3 | ≥1 pretest solve | 85/83 | −11.9 [−20.6, −3.2] | +2.3 | +9.6 |
Takeaway: effect is real in Exp 2/3; Exp 1's headline size depends on a post-treatment exclusion; in released data most of the gap is wrong answers on attempted items, not extra skips.

## RQ2 — pre-planned: wording drift (rule labels) on Exp 2 (scripts/03_rq2_drift.py; n=265; drift −/0/+ = 71/139/55)
OOF MAE (pp): B0 33.8, B1 31.7, B2 29.2, B3 29.3, Full 29.5. ΔMAE B3−Full −0.20 [−0.29,−0.11] (drift hurts); B2−B3 −0.08 [−0.24,+0.08] (prevalence adds nothing); B1−B2 +2.45 [+0.97,+3.94] (activity helps). Shuffle null p=0.81. Position-adjusted and no-pretest variants: same. Sparse (≥2/half, n=229): −0.13 [−0.29,+0.02]. Transfer to Exp 1 (n=163): B3 31.05 vs Full 31.05.
→ **Pre-planned hypothesis not supported.**

## RQ4 — exploratory→held-out: reliance breadth (spec frozen in lit_review/PREREG_reliance_breadth.md before testing)
Fit Exp 2 AI arm (n=348), test Exp 1 AI arm once (n=191). MAE: B0 36.1, B1 35.0, W (wording prevalence) 34.9, **R (breadth) 30.5**.
ΔMAE B1−R **+4.48 [+2.37, +6.57]**; W−R +4.33 [+2.30, +6.35]; B1−W +0.15 [−0.62, +0.92].
Std coefs (HC3): breadth_early Exp2 −14.6 (p<.001), Exp1 −11.7 (p=.002); breadth_late −5.1 (p=.047), −12.2 (p=.001); depth +5.1 (p=.037), +3.2 (p=.41, not replicated).
Figure results/figures/fig_scissors.png: practice solve rises with breadth (78%→97%) while unaided falls (79–86%→59% Exp 2; 73–75%→42% Exp 1), crossing below the no-AI control line.
Caveat: high-breadth users had lower pretest in Exp 2 (0.63 vs ~0.73) — adjusted for, but residual confounding possible.

## StudyChat (scripts/05_studychat.py; frozen Addendum A; 175 students with grades+dialogue)
Exam 2 primary: B1 MAE 7.14, R 7.28, W 7.15. ΔMAE B1−R −0.14 [−0.20,−0.09]; breadth β −0.16 (p=.87). Breadth ceilinged: 119/175 used chat on both window assignments. Drift ladder (n=119): B3−Full −0.06 [−0.08,−0.04].
e1/e3 and alternative mapping: same pattern; breadth β negative but n.s. (e1 −0.85 p=.38; e3 −2.32 p=.09).
→ **H-R fails to replicate in the course setting**; wording/drift null everywhere.
