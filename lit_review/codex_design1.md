**Make Liu Experiment 2 the main study and Experiment 1 the held-out arithmetic test.** Ask whether the *timing* of answer-oriented prompts improves prediction of unaided performance once you already know how often someone used that wording, how much they chatted, and how well they did during practice. That gives the project a novel question, a strong baseline that could plausibly win, and a meaningful result even if timing adds nothing. I would cut the four-dataset design before cutting that comparison.

## 1. Feasibility facts checked

I ran read-only Python checks on the released JSON and CSV files. The Liu counts below use **distinct initial puzzles with at least one user message**. An assistant greeting does not count as student activity.

| Liu experiment | Released participants | AI arm | Pretest / initial / final puzzles | User messages | Chatted on ≥1 initial puzzle | On ≥2 | In both halves of initial block |
|---|---:|---:|---|---:|---:|---:|---:|
| 1 · arithmetic | 352 | 191 | 0 / 12 / 3 | 1,877 | 176 | 173 | 163 |
| 2 · arithmetic | 666 | 348 | 3 / 11 / 3 | 3,008 | 306 | 292 | 265 |
| 3 · reading | 201 | 104 | 1 / 5 / 3 | 408 | 81 | 73 | 70 |

- **Puzzle order is usable.** Every participant occupies one contiguous run of rows, and every run has the expected block sequence. Across **3,901** adjacent pairs of chatted puzzles, the last user timestamp on the earlier puzzle strictly precedes the first on the later puzzle in every case. That directly verifies order for the chatted puzzles. Positions of silent puzzles rely on file order. For the table, an odd-length block puts the extra puzzle in the second half. [Liu release schema](/home/liamk/data_science_project/data/raw/liu2026/README.md)
- **There is measurable variation, but “shift toward answers” is already too strong a premise.** As an outcome-blind feasibility probe, I flagged first user messages containing wording such as “what is,” “solve,” or “calculate.” Among Exp 2’s 265 both-half chatters, the flagged share **rose for 40, fell for 86, and tied for 139**. Exp 1 gave **17 / 60 / 86**. This broad rule counts some conceptual questions and misses bare expressions. The figures establish that order can change the measured feature and that ties are common. They do not establish anyone’s intent.
- **The released cohort materially changes the withdrawal benchmark.** In Exp 1, mean final solve rates over all released participants are **55.15% AI vs 57.35% control**, a **−2.20 percentage-point** gap. Applying the paper’s observable cutoff of ≥3 initial solves gives **56.94% vs 72.13%** among **185 AI and 122 controls**, a **−15.19 pp** gap. The paper reports 185 and 120 after its exclusions. In Exp 2, the all-release rates are **67.05% vs 73.38%**. Requiring ≥1 pretest solve gives **70.55% vs 77.10%** among 309 and 278. The released schema lacks the attention-check response. Exp 1’s cutoff also depends on performance *after* AI became available. This cohort comparison deserves a slide. [Liu paper, §§2–3](https://arxiv.org/html/2604.04721v6)
- **Several proposed variables are unavailable.** Liu has no participant-level self-report, submission timestamp, or puzzle ID/text in its trial records. A reply-to-submission latency therefore cannot be calculated, and exact copying would require a separate reliable item mapping. Across all three releases, zero final rows are both solved and skipped, so “solved / explicitly skipped / neither” is feasible. [Released fields](/home/liamk/data_science_project/data/raw/liu2026/README.md)
- **Bastani joins well at the correct grain.** The outcome CSV contains **943 students and 3,255 unique student–session rows**. The actual header is `Student ID`. All **518/518** distinct user-message `username`s match a student. Joining on **both** student and session matches **1,735/1,771 chat student–sessions (98.0%)** and **28,158/28,666 user messages (98.2%)**. All 1,735 matched sessions have an exam score and consistent arm labels. In the reverse direction, **1,735/2,085 AI-arm outcome sessions (83.2%)** have a matched user message. The remaining 350 have no matched user message in this release. Joining on student alone would incorrectly attach chats to other exams. [Outcome data](/home/liamk/data_science_project/data/raw/bastani2025/main_regressions/final_data.csv) · [Timestamped chat data](/home/liamk/data_science_project/data/raw/bastani2025/text_analysis/data/raw/valid_student_data_w_time_stamp.csv)

## 2. Point-by-point response to Claude

1. **Liu decomposition — agree on its role, disagree that it adds almost nothing.** Solve and skip are already published. A third outcome obtained by subtraction earns little novelty. What earns its place is the empirical finding that the Exp 1 solve gap moves from **−2.2 to −15.2 pp** under one observable cohort rule. Show both denominators and explain the selection problem. That is a stronger baseline analysis than simply reproducing the headline.
2. **Bastani GPA heterogeneity — agree to cut it. Disagree with replacing it with an encouragement estimate.** A tutor can change explanations, feedback, and practice success even when the student types exactly the same request. The exclusion restriction has a concrete competing pathway built into the intervention. Also, restricting to students who chat conditions on behavior the assignment can change. A Base–Tutor comparison can estimate the effect of offering the bundled tutor under the original design. An arm-by-request gradient among chatters is descriptive and does not resolve selection into request style. The original analysis also clusters inference by class. [Bastani analysis code](/home/liamk/data_science_project/data/raw/bastani2025/main_regressions/main_analysis.R)
3. **StudyChat — agree it is a better conceptual replication than StudentBench. Disagree that it belongs on the four-day critical path.** A change across assignments before a course exam operates on a different timescale from a change across eleven puzzles before three immediate test items. Grade consent, semester alignment, and the dialogue-label mapping each add decisions. Exp 1 already supplies a distinct cohort with the same task family and endpoint.
4. **Unified design — keep the comparison with whole-session prevalence.** Li et al. explicitly calculate dialogue-act prevalence per participant and compare it with later performance. The defensible extension is to ask whether order carries *incremental held-out information*. A slope, first switch, lock-in index, two labelers, multiple prompts, and four datasets would give one student many ways to obtain a favorable result and little time to determine which choices mattered. [Li et al., §§4–5](https://arxiv.org/html/2610.09547v1)

## 3. Answers to Claude’s four questions

| Question | Answer |
|---|---|
| Is drift identifiable in Liu? | **A change in observable wording is measurable.** Exp 2 has 265 people with coverage in both halves, and Exp 1 has 163. A latent transition from “trying to learn” to “offloading” is a stronger interpretation than these logs support. Reading has 70 eligible people and a distinct prompt format. Keep it descriptive. |
| Is Bastani an encouragement design for answer-seeking? | **No credible causal estimate of answer-seeking follows from that instrument.** Use assignment for the bundled tutor effect. Even a large, precisely estimated first stage would leave the direct instructional pathway intact. |
| Is StudentBench worth adding? | **No for this deadline.** Its download size is incidental. The expensive work is defining a comparable practice window, unit of analysis, and transfer outcome. It would displace the harder and more relevant test against prevalence. |
| What is the minimum that meets the rubric? | **Two arithmetic cohorts, one temporal feature, four nested baselines, one primary metric, one held-out test, and an order-shuffle check.** Add the released-cohort audit and a difficulty sensitivity. No hand labels, API key, or new dataset access are required. |

## 4. Recommended final design

**RQ1.** How do final solve and explicit-skip rates differ by assigned arm in each released Liu experiment, and how sensitive are those differences to the authors’ observable eligibility rules?

**RQ2, primary.** Among arithmetic participants who chatted in both halves of practice, does change in answer-oriented wording improve prediction of the fraction of the three unaided final puzzles solved, beyond prior performance, chat activity, and whole-session wording prevalence?

**RQ3.** Does any improvement carry from Exp 2 to Exp 1 when the feature definition and model are frozen? Final skip rate is a secondary endpoint. With three final items per person, show the distribution at 0, ⅓, ⅔, and 1.

### Features and comparison

Use the **first user prompt on each chatted puzzle**. That gives each puzzle one vote and avoids letting a long exchange dominate a person’s profile. Freeze a deterministic rule before fitting outcomes. Publish the literal patterns for explicit result requests and arithmetic-expression-only prompts, including how the parser handles fractions and parentheses. Call the variable **answer-oriented wording**. Leave silent puzzles missing and model chat coverage separately. If the original Jev labels can be recovered and aligned by participant, puzzle, and turn, use them as a sensitivity analysis. The released JSON contains no such labels.

Define the primary feature as **late flagged share minus early flagged share**, using positions 1–5 vs 6–11 in Exp 2 and 1–6 vs 7–12 in Exp 1. Keep the signed value, including zero. An unchanged pattern and a change toward less answer-oriented wording are both informative.

Fit the same simple regression family on the **same participants and folds** at every step. One row per person is sufficient.

| Model | Inputs | What it tests |
|---|---|---|
| B0 | Training-set mean | Minimum prediction benchmark |
| B1 | Initial solve and skip rates, plus pretest solve rate in Exp 2 | How much performance alone predicts |
| B2 | B1 + user-turn count, chatted-puzzle count by half, mean first-prompt length | Whether amount and timing of participation explain the signal |
| B3 | B2 + whole-session share of flagged first prompts | Closest order-insensitive competitor |
| Full | B3 + late-minus-early flagged share | Incremental value of prompt order |

Condition is constant in the chat cohort, so it belongs in RQ1. **Full versus B3** is the decisive ablation. Also remove all wording features to recover B2, and remove pretest from both B3 and Full in Exp 2. For transfer, fit these last two common-feature models in Exp 2, freeze them, and score Exp 1 once.

**Evaluation.** Use participant-level five-fold out-of-fold predictions in Exp 2. Report **MAE in final-solve percentage points**, with the paired B3-minus-Full MAE difference and a participant-bootstrap 95% interval. Report out-of-sample \(R^2\) as secondary, including negative values. On held-out Exp 1, use the same paired comparison and bootstrap test participants. Report the adjusted prediction difference for a 25 pp increase in the temporal feature so the reader can judge magnitude. Repeated folds can check split sensitivity, but fold scores are not independent observations.

**Three sensitivities worth the time.**

1. **Order shuffle.** Within each person, permute flagged prompts across their observed chatted positions, preserving their exact prevalence and silent positions. Recompute the feature and rerun the comparison. This shows how much apparent predictive gain can arise from arbitrary order.
2. **Difficulty progression.** The arithmetic tasks move from one-step to multi-step problems. Estimate the typical flag rate at each puzzle position using training participants only, subtract that rate, then recompute each person’s early–late difference. A gain that disappears here is evidence that the common difficulty schedule matters. Individual difficulty can still influence both requests and outcomes. [Liu task sequence](https://arxiv.org/html/2604.04721v6)
3. **Measurement and sparsity.** Compare the explicit-request-only rule with the rule that also counts bare arithmetic expressions. Repeat with ≥2 chatted puzzles in each half and report the surviving N and fraction of ties. Show all prespecified variants together.

**Four-day scope.** Day 1 produces the cohort table, raw and filtered arm contrasts, and frozen wording rules. Day 2 produces feature distributions and the Exp 2 baseline ladder. Day 3 produces the order shuffle, sensitivities, and frozen Exp 1 test. Day 4 goes to checking denominators and making slides. The ACM report can use the same cohort-flow table, arm-contrast figure, wording-change distribution, and paired prediction table. Cut Bastani modeling, StudentBench, StudyChat, multi-LLM labeling, lock-in, first-switch searches, and pooled cross-domain metrics.

## 5. Biggest reviewer objections

- **“Later puzzles are harder. You rediscovered the task schedule.”** Show the flag rate and chat coverage by position before presenting any prediction result. Put the difficulty-adjusted sensitivity next to the primary estimate.
- **“Your rules miss students who simply paste an expression, and ‘what is’ can introduce a conceptual question.”** Both are real failure modes. Publish the rules, quantify how many classifications and participant trajectories change when bare expressions are included, and limit the conclusion to observable wording. Agreement with an automated labeler would measure consistency. The aggregate self-report percentages cannot establish individual accuracy.
- **“You selected frequent chatters and generalized to everyone.”** Print the primary cohort flow **348 assigned AI → 306 ever chatted → 292 chatted on ≥2 puzzles → 265 chatted in both halves**. Compare pretest and final outcomes of the 265 with the other 83 descriptively. Reserve claims about assignment for the all-arm analysis.
- **“Any effect could reflect ability or struggle.”** Include pretest and practice performance in the prediction comparator. Describe the temporal coefficient as predictive. The design cannot identify what would happen if a student were induced to change wording.
- **“There is no meaningful improvement over prevalence.”** That is a complete answer to the primary question. Report the paired estimate and interval, whether it transfers, and how large a benefit the data still permit. With 139 ties out of 265 under even the broad feasibility rule, promising a detectable switch effect before modeling would be unjustified.

The most important decision is to give **whole-session prevalence plus performance and activity** a fair chance to win. If order survives that comparison, the project has a specific contribution. If it does not, the student can show exactly how much the temporal interpretation added, in two cohorts, without relying on hand labels.