## 1. Bugs, leakage, and denominators

**The main transfer result reproduces.** Training on all 348 Exp 2 AI-arm participants and scoring all 191 in Exp 1, I get mean absolute error (MAE) of **35.00 percentage points for practice solve/skip alone and 30.52 with early breadth, late breadth, and depth**. The paired improvement is **4.48 points** (95% participant-bootstrap CI **2.37 to 6.57**). Adding just the two breadth features gives MAE **30.76**, so breadth carries most of the gain. The transfer model has **no pretest control** because Exp 1 had no pretest. The separately fitted Exp 2 coefficient model does adjust for pretest. The results slide should make that distinction. [Breadth model](/home/liamk/data_science_project/scripts/04_reliance_breadth.py)

| Audit item | Finding |
|---|---|
| Puzzle positions and joins | All **4,464** derived first prompts matched the raw participant, one-based practice position, and text. No duplicate prompt IDs. Every Exp 1 participant had 12 practice items, every Exp 2 participant had 11, and everyone had three final items. The 6/6 and 5/6 splits are correct. No participant IDs overlapped between the two AI arms. |
| Outcome leakage | RQ2 counts messages over the whole record, a fragile implementation, but **all user messages in this release occur during practice**. I found no final outcome entering the primary Liu predictors. Assisted practice success is available at prediction time. Conditioning on it raises a causal interpretation problem, discussed below. |
| RQ1 denominators | `final_wrong` is wrong attempts divided by **all final items**. Label it “share of all final items answered incorrectly.” No final item was both solved and skipped. Two Exp 2 **pretest** items had both flags, one per arm. Giving skip precedence would remove one additional AI participant from the filtered cohort. The all-released comparison is unaffected. |
| RQ2 reproducibility | The reported drift difference **−0.20** and CI **[−0.29, −0.11]** reproduce with **five** CV repeats. The script defaults to ten, which gives **−0.21 [−0.29, −0.13]**. Record the repeat count. The conclusion survives. |
| RQ2 permutation test and R² | The shuffle code uses two CV repeats per permutation while the observed statistic uses the requested repeat count. With the **same ten splits** for observed and shuffled statistics and 200 permutations, I get one-sided **p = 1.00** for a predictive gain. Also, the code squares each participant’s *average absolute error* to compute R². Averaging squared prediction errors across repeats gives Full-model **R² = 0.174**, versus **0.182** from the script. [RQ2 implementation](/home/liamk/data_science_project/scripts/03_rq2_drift.py) |
| CV uncertainty | Primary folds split participant rows correctly. The position-adjusted sensitivity estimates position means using validation participants too. Estimate those means in each training fold. The repeated-CV bootstrap also holds the predictions fixed, so its narrow intervals omit variability from refitting on overlapping training sets. Say “drift did not improve prediction.” The Exp 1 transfer interval has a clearer interpretation conditional on the frozen Exp 2 fit. |

**Two slide corrections matter more than the R² bug.** First, the Exp 1 randomized-arm solve gap is **−2.2 points [−10.5, +6.5]** across all released participants. It becomes **−15.2** after the practice-success filter drops **39/161 controls and 6/191 AI participants**. Use the all-released estimate for the randomized comparison. Second, the scissors figure shows a broad association across self-selected groups, with a visible reversal in Exp 2: the two highest-breadth bins score **53% and 59%** unaided. The dashed line is the **whole control arm’s mean**. Crossing it does not estimate what those high-breadth participants would have scored without AI. [RQ1 estimates](/home/liamk/data_science_project/results/rq1_withdrawal.csv) · [Scissors figure](/home/liamk/data_science_project/results/figures/fig_scissors.png)

## 2. Does breadth just measure ability or struggle?

**The three-item pretest does not explain away the association. Latent ability and struggle remain plausible explanations.** I ran two exploratory checks in Exp 2. Both leave assisted practice success out of the regression. At a fixed assisted solve rate, breadth can help distinguish someone who solved the items independently from someone who needed help to reach the same score. That alone could make breadth predictive, even if consulting AI had no harmful effect.

| Check | Change in unaided final solve rate per 25-point increase in breadth, with HC3 95% CI |
|---|---:|
| Restrict to the **140 AI participants who solved all three pretest items**. Regress final solve rate on whole-practice breadth. | **−6.33 pp [−9.37, −3.29]** |
| Use **only the first three practice items**, the experiment’s designated easy block. Regress final solve rate on easy-block breadth and pretest solve rate, across all **348** AI participants. | **−6.20 pp [−8.20, −4.21]** |

I would put the **perfect-pretest result** on the slide. It answers an obvious audience question in one sentence. The easy-block check establishes that the association was visible before the harder blocks. Controls solved **83.5%** of those early items, so “before anyone struggled” would go beyond the evidence. Both estimates are fitted slopes, and neither assigns people to consult AI. [Experiment’s easy-block definition](/home/liamk/data_science_project/data/raw/liu2026/public/views/fractions_experiment.html:394)

## 3. Was Exp 1 held out?

**Exp 1 was held out from model fitting. It had already informed the analysts about the predictive value of activity.** Before the breadth specification was frozen, the RQ2 transfer ladder had shown that adding activity reduced Exp 1 MAE from **35.19 to 31.07** among 163 participants. That activity model already contained the early and late chat counts. Within an experiment those counts are exactly proportional to the two breadth shares. The later test added genuine information by using a frozen specification, an all-AI cohort including nonusers, and a depth measure. Calling Exp 1 an “untouched holdout” would conceal how much was known. [Frozen provenance](/home/liamk/data_science_project/lit_review/PREREG_reliance_breadth.md) · [Earlier model ladder](/home/liamk/data_science_project/scripts/03_rq2_drift.py)

**Slide wording:** “We identified the breadth hypothesis in Exp 2 and froze the model before scoring all 191 Exp 1 AI participants. An earlier planned analysis had already shown that chat activity improved prediction in an Exp 1 subset.” Change the figure’s right-panel label from “held-out” to **“Exp 1 · cross-experiment transfer.”**

## 4. What StudyChat tested

**The prespecified classroom analogue failed its success criterion.** On Exam 2, adding assignment breadth and depth changed MAE from **7.14 to 7.28 exam points**. The adjusted breadth coefficient was **−0.16 exam points per SD** (HC3 95% CI **−2.06 to +1.74**). The denominator matters: among the 175 students, **8** chatted on neither window assignment, **48** on one, and **119** on both. A student who asked one clarification on each assignment gets the same breadth score as someone who consulted AI on every problem. The release also establishes assignment due-date order but lacks exam sitting times for a strict pre-exam cutoff. [StudyChat results](/home/liamk/data_science_project/results/studychat_e2_primary.json) · [Timing audit](/home/liamk/data_science_project/lit_review/codex_studychat_audit.md:120)

**I tested the ceiling explanation by coarsening Liu in the same way.** I treated its two frozen practice halves as two assignments, measured the share of halves with any chat, and defined depth as `log1p(messages per active half)`, zero for nonusers. I kept the same Exp 2 training and Exp 1 scoring participants. This deliberately coarse model still improved on baseline by **2.30 points [0.99, 3.61]**, down from **4.48**. In Exp 1, **163/191** were already at its ceiling. Coarse measurement plausibly costs signal, but it did not erase the gain in Liu. Because this diagnostic also redefines depth, it cannot attribute the attenuation to breadth alone.

I would say **“The predictive gain did not transfer to assignment-level StudyChat use.”** That reports the failed prediction and identifies the measurement boundary. Neither “classroom AI use has no effect” nor “the ceiling explains the null” follows. The frozen pooled, student-clustered secondary analysis is also absent from the results, so keep the slide anchored to primary Exam 2. [StudyChat specification](/home/liamk/data_science_project/lit_review/PREREG_reliance_breadth.md)

## 5. Headline for the talk

**Title:** *Who solves the next problem without AI?*

**One-sentence claim:** In two fractions experiments, how widely participants consulted AI during practice helped predict their unaided scores, reducing cross-experiment prediction error by **4.48 percentage points**; counting assignments with any chat yielded no predictive gain on a course exam.

**Claim to avoid:** “Asking AI on more problems causes students to learn less.” Access was randomized. Breadth was chosen.

All checks were read-only. No files were modified.