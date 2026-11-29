# Report outline: How Often You Ask

ACM sigconf two-column template (Overleaf, from Canvas). Single author: **8+ pages of content**, references and appendix not counted. Due **Dec 10, 2026**.
Write every section in your own words. This outline gives the points, the numbers, and where each number comes from.

**Working title:** *How Often You Ask: Predicting Performance Without AI from How Often Learners Asked It During Practice*

**The one idea:** the share of practice problems where someone asked the AI (their *asking rate*) predicts how they do once the AI is removed, beyond their practice score.

---

## 0. Abstract (150–250 words, five sentences, no citations)

1. **Problem:** AI helpers raise practice scores, but recent experiments show people do worse once the help is removed.
2. **Gap:** existing studies compare having AI vs not having it, or look at what kind of help people ask for. Practice scores themselves are inflated by the AI, so they don't show who will struggle.
3. **Key idea:** measure each person's *asking rate*, the share of practice problems where they messaged the AI.
4. **Method:** add asking rate to a linear model with practice score. Build it on one randomized experiment and test it on another.
5. **Result with numbers:** prediction error falls from 35.0 to 30.8 points (Exp 2 → Exp 1) and from 35.0 to 29.2 (Exp 1 → Exp 2). Among people who solved nearly every practice problem, those who asked on every problem solved 43% on their own vs 85% for those who asked on half or fewer.

## 1. Introduction (~1.2 pages): P · S · O · C · M, then 3 contributions

- **P (Problem):** students practice with AI chat helpers. Instructors see practice scores, but those can hide who is learning.
- **S (State of the art):**
  - Randomized studies show losses once AI is removed (Liu et al. 2026: −6 to −11 points in Exp 2–3; Bastani et al. 2025: −17% exam grades).
  - Chat-log studies link asking for solutions to lower later scores (Li et al. 2026; Chen et al. 2026).
  - All of these compare having AI vs not having it, or classify message content.
- **O (Opportunity):** a simpler signal, *how often* a learner reaches for the AI, needs no message labeling and can be logged by any course or app.
- **C (Challenges):**
  - **C1:** practice scores are inflated by the AI, so they can't separate learners. (People who asked on every problem: 97% in practice, 59% on their own.)
  - **C2:** learners choose how often to ask, so weaker learners might simply ask more.
  - **C3:** a signal found in one group of people has to work on new people.
- **M (Method):**
  - To address C1, we measure asking rate per person, early and late in practice.
  - To address C2, we control for practice score and check a perfect-pretest subgroup.
  - To address C3, we build on one experiment and test on another, plus a reading task and a real course.
- **Contributions (3 bullets):**
  - *Conceptually:* asking rate as a label-free warning sign.
  - *Technically:* a simple, reproducible prediction setup with cross-experiment testing.
  - *Experimentally:* 539 learners in two randomized experiments, a reading-task check, and a real-course check (StudyChat), with an honest account of where it did not transfer.

## 2. Related Work (~0.8 page): three groups, each ending with its gap

Source: `lit_review/LITERATURE_REVIEW.md`.

1. **Does AI help hurt performance without AI?** Covers Liu 2026, Bastani 2025, Contractor & Reyes 2026, Shen & Tamkin 2026, Fan et al. 2025, LearnLM/Eedi 2026, Kestin 2025. *Gap:* AI use is treated as yes/no, so these can't say which learners are at risk.
2. **Reading chat logs.** Covers Li et al. 2026, Chen et al. 2026, StudyChat (McNichols et al. 2026), Valle Torre et al. 2026, Chang Liu et al. CHI 2026. *Gap:* they classify message content, which needs labeling. None tests how often learners asked as a predictor on new people.
3. **Cognitive offloading.** Covers Risko & Gilbert 2016, Lee et al. CHI 2025, Gerlich 2025, Kosmyna et al. 2025, Rismanchian et al. 2026. *Gap:* mostly surveys or platform trends without per-learner behavior.

**Closing gap paragraph:** "None of these measures how often each learner reached for the AI during practice and tests whether that predicts performance once the AI is gone, on a different group of learners."

## 3. Problem Formulation (~0.5 page)

- **Definition 1 (Practice session):** learner *i* sees practice problems *p = 1..P* with an AI helper available. *m_ip* is the number of messages *i* sent the AI on problem *p*.
- **Definition 2 (Asking rate):** *a_i = (1/P) Σ_p 1[m_ip ≥ 1]*. Early and late versions use *p ≤ k* and *p > k*. (Exp 1: *k*=6 of 12; Exp 2: *k*=5 of 11.)
- **Definition 3 (Practice score):** *s_i* = share of practice problems solved; *q_i* = share skipped.
- **Definition 4 (Performance on own):** *y_i* = share of the 3 final problems solved after the AI is removed.
- **Problem statement (boxed):**
  - **Given** practice behavior (*s_i, q_i, a_i*) for learners in one experiment,
  - **find** a predictor *f*,
  - **such that** *f* minimizes the mean absolute error of *y* for learners in a *different* experiment.
- Fewer than 8 symbols, so no notation table is needed.

## 4. Data and Analysis (~0.8 page)

- **Table 1 (statistics):** Liu Exp 1 / Exp 2 / Exp 3 and StudyChat. Columns: people, people with AI, practice problems, messages, outcome. Numbers: 352 (191) / 666 (348) / 201 (104); 1,877 / 3,008 / 408 messages; StudyChat 175 students, 14,713 messages.
- **Preprocessing:** count messages per practice problem. A problem counts as "asked" at ≥1 message.
- **Observation 1 → C1** (new bar figure, see the to-do list below). People who asked on every problem (128 of 348 in Exp 2) scored 97% in practice and 59% on their own, below the 73% of people who never had AI. *Design:* practice score alone is misleading, so measure asking rate.
- **Observation 2 → C2:** heavy askers had slightly lower pretests (0.63 vs ~0.73). *Design:* control for practice score and pretest, and check a perfect-pretest subgroup.
- **Observation 3 → C1 definition:** 87–89% of asked problems had exactly one message. *Design:* count asking at all (≥1 message), not conversation length.
- **Side note (one paragraph):** Exp 1's randomized gap depends on an exclusion rule based on practice solves. On all released data it is −2.2 points (n.s.); Exp 2 is −6.3 and Exp 3 is −11.1. We use all released participants. Source: `results/rq1_withdrawal.csv`.
- **Data ethics:** Liu's release has no license (analyzed, not redistributed). StudyChat is CC BY 4.0 and gated. The repo contains no data.

## 5. Methodology (~2 pages)

- **Overview + Figure 1** (`results/figures/fig_framework.pdf`). Caption idea: "Framework. Each learner's practice session (1) yields an asking rate and a practice score (2), which a linear model (3) uses to predict the share of new problems solved after the AI is removed (4). C1–C3 mark the challenge each part addresses; the evaluation builds on one experiment and tests on another."
- **5.1 Asking rate (C1):** definition, early/late split, why ≥1 message. Example: 7 of 11 = 64%.
- **5.2 Controls and model (C2):** linear regression, *y = β0 + β1·s + β2·q + β3·a_early + β4·a_late*. Why linear: transparent, few parameters, fit on ~350 people.
- **5.3 Cross-experiment protocol (C3):** fit on Exp 2, test once on Exp 1, and the reverse. Within-experiment 5-fold CV × 10 seeds.
- **Baseline 3 construction ("type of help"):** share of first messages asking for the answer. Labeled by frozen keyword rules and an independent LLM labeler (Codex gpt-6.2-sol), with no hand labels. The two agree at κ = 0.74. Both match Liu's self-report split (60–61 / 27–28 / 12% vs 61 / 27 / 12%). Source: `results/label_agreement.json`.
- **Complexity (one paragraph):** features are O(number of messages). Fitting is a tiny least-squares problem. The full pipeline runs in 5.7 s on a laptop CPU.

## 6. Evaluation (~2.1 pages): framed by research questions

**Setup:**
- Datasets as in Table 1.
- Metric: MAE in points of % solved on own (↓).
- Baselines: average score, practice score, practice score + type of help.
- Bootstrap 95% CIs (5,000 resamples, seed 0).
- Hardware: laptop CPU, WSL2.

| RQ | Question | Table / figure | Source |
|---|---|---|---|
| RQ1 | Main comparison: does asking rate improve prediction on new people? | **Table 2**: baselines vs ours, both transfer directions + CV mean ± std (Tables A, B) | `results/REPORT_TABLES.md` |
| RQ2 | Ablation: which part carries the signal? | **Table 3**: overall / early only / late only / early + late / + messages per problem | Table A |
| RQ3 | Sensitivity: early/late split, "asked" threshold, ridge penalty | **Figure 3**: line chart (to make) | Table C |
| RQ4 | Is it just weaker learners? | Perfect-pretest: −6.3 pts per +25% asking rate [−9.4, −3.3]; easy problems only: −6.2 [−8.2, −4.2] | `results/breadth_confound_checks.json` |
| RQ5 | Case study and failure cases | **Table 4**: near-perfect practice scorers, low vs every-problem askers (85% vs 43% actual; practice score predicts ~71% for both). Failures: reading task (gain only ~1 point) and StudyChat (no gain; 119 of 175 asked on both assignments) | Tables D, E; `results/studychat_e2_primary.json` |
| RQ6 | Efficiency | 5.7 s end to end, CPU only | Table E footer |

**Key numbers for the text:**
- Exp 2 → Exp 1: 35.00 → 30.76 (gain 4.25 [2.25, 6.23]).
- Exp 1 → Exp 2: 35.02 → 29.15 (5.87 [4.08, 7.73]).
- CV: Exp 1 36.05 ± 0.24 → 30.67 ± 0.19; Exp 2 29.75 ± 0.11 → 26.06 ± 0.13; Exp 3 26.74 ± 0.26 → 25.63 ± 0.31.
- Type of help adds about 1 point; asking rate adds 4–6.

**Explain the losses:**
- Reading (Exp 3): only 5 practice problems, and 57 of 104 asked on every one.
- StudyChat: asking rate is per assignment, not per problem, and most students used the chatbot on both assignments.
- "≥2 messages" removes the effect because 87–89% of asks were a single message.

## 7. Conclusion (~0.3 page)

- **One sentence:** how often learners reach for AI during practice predicts how they do once it's gone, beyond their practice score.
- **Design in phrases:** a per-problem asking rate (early and late), a linear model with practice score, cross-experiment testing.
- **Results with numbers:** 4.2–5.9 points lower error. Near-perfect practice scorers: 85% vs 43%.
- **Limitations (graded, one honest paragraph):** shows a pattern, not a cause, since learners chose how often to ask. A short online math task. Weaker in reading. Not seen in StudyChat, where asking could only be counted per assignment.
- **Future work:**
  - Randomize a "try first, then ask" rule in a class.
  - Log per-problem AI use in real courses.
  - Test with Bastani et al.'s high-school chat logs.

---

## Still to do

- [x] **Figure 1** `results/figures/fig_framework.pdf` (`scripts/10_fig_framework.py`). Use full width (`figure*`).
- [x] **Figure 2** `results/figures/fig_bars.pdf` (`scripts/11_fig_bars.py`). Single column. Caption idea: "Learners who asked the AI on every practice problem in Experiment 2 (n = 128) solved 97% of practice problems but 59% of new problems once the AI was removed, below the 73% of learners who never had AI (n = 318). Error bars: bootstrap 95% intervals."
- [x] **Figure 3** `results/figures/fig_sensitivity.pdf` (`scripts/12_fig_sensitivity.py`). Full width. Caption idea: "Reduction in prediction error from adding asking rate (Experiment 2 → Experiment 1; higher is better; shaded: 95% intervals). Left: where early practice ends (default: problems 1–6 of 12 and 1–5 of 11). Middle: messages needed to count a problem as asked; 87–89% of asked problems had a single message, so requiring 2+ removes the signal. Right: ridge penalty on standardized features; small values match ordinary least squares."
- [x] **Main-results figure** for RQ1 or the case study: `results/figures/fig_scissors.pdf` (`scripts/06_fig_scissors.py`). Full width.
- [ ] **Tables 1–4** in LaTeX (numbers above).
- [x] **BibTeX**: `report/references.bib`, 22 entries, all verified. Fetched from Crossref (by DOI) and arXiv, using published versions where they exist. Three entries are hand-written and marked `HAND`. Before submitting, open the LearnLM/Eedi report PDF and confirm its exact title.
- [ ] Footnote on page 1: https://github.com/liamkandel/how-often-you-ask
- [ ] A sentence on AI-tool use (Claude, Codex), matching the README.

### References (`report/references.bib`): cite with `\cite{key}`

| Key | Paper | Venue |
|---|---|---|
| `liu2026assistance` | Liu, Christian, Dumbalska, Bakker, Dubey. AI Assistance Reduces Persistence and Hurts Independent Performance | COLM 2026 |
| `bastani2025guardrails` | Bastani et al. Generative AI without guardrails can harm learning | PNAS 2025 |
| `contractor2026learning` | Contractor & Reyes. Experimental Evidence on the Learning Impact of Generative AI | IZA DP 18792 |
| `li2026conversational` | Li, Bianchi, Zou, Zhou. Human-AI Conversational Behaviors Predict Unassisted Task Performance | arXiv 2026 |
| `chen2026chatbased` | Chen et al. Chat-Based Support Alone May Not Be Enough | AIED 2026 (LNCS) |
| `mcnichols2026studychat` | McNichols, Ikram, Lan. The StudyChat Dataset | LAK 2026 |
| `rismanchian2026faster` | Rismanchian et al. Faster Completion, Less Learning | arXiv 2026 |
| `shen2026skill` | Shen & Tamkin. How AI Impacts Skill Formation | arXiv 2026 |
| `liu2026tutoring` | Jing Liu et al. Course-integrated AI Tutoring RCT | IZA DP 18989 |
| `learnlm2026tutoring` | LearnLM Team & Eedi. Measuring the impact of AI tutoring | Tech report 2026 |
| `fan2025metacognitive` | Fan et al. Beware of metacognitive laziness | BJET 2025 |
| `kestin2025tutoring` | Kestin et al. AI tutoring outperforms in-class active learning | Sci. Rep. 2025 |
| `pardos2024chatgpt` | Pardos & Bhandari. ChatGPT-generated help… | PLOS ONE 2024 |
| `nie2025gpt` | Nie et al. The GPT Surprise | L@S 2025 |
| `lee2025critical` | Lee et al. Impact of Generative AI on Critical Thinking | CHI 2025 |
| `gerlich2025offloading` | Gerlich. AI Tools in Society | Societies 2025 |
| `kosmyna2025brain` | Kosmyna et al. Your Brain on ChatGPT | arXiv 2025 |
| `risko2016offloading` | Risko & Gilbert. Cognitive Offloading | Trends Cogn. Sci. 2016 |
| `liu2026overreliance` | Chang Liu et al. Behavioral Indicators of Overreliance | CHI 2026 |
| `valletorre2026chatbots` | Valle Torre, Specht, Oertel. LLM Chatbots in High School Programming | SAC 2026 |
| `teo2026overassist` | Teo et al. AI Assistants Overassist | arXiv 2026 |
| `melumad2025search` | Melumad & Yun. LLMs vs web search on depth of learning | PNAS Nexus 2025 |
