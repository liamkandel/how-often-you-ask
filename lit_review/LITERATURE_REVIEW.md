# Literature Review — AI Use, Thinking, and Learning (merged Claude + Codex, 2026-11-24)

Source notes: `claude_litsearch.md`, `codex_litsearch.md`. Every entry below was checked against a primary source by at least one of us unless marked *(secondary only)*. Before citing, pull BibTeX from ACM DL / DBLP / Google Scholar and cite the published version where one exists.

## Corrections to the midterm (fix before the final)
1. **"1,222 people … 57% vs 73%" conflates two things.** 57% vs 73–74% is **Liu Exp 1 only** (fractions, N=305 analyzed). Across experiments: Exp 2 (fractions + pretest) 71% vs 77%; Exp 3 (reading) 76% vs 89%. The 1,222 total spans all three. (The paper reports 0.74 for Exp 1 control; the project site rounds to 73% — use the paper's number.)
2. **The public release has 1,219 participants** (352/666/201) vs the paper's analyzed/recruited counts; say "public release" and use the release's denominators.
3. **Rismanchian's 25% is a drop in the *odds* of a correct answer** on proctored items, not 25 percentage points; it's a preprint.
4. **Contractor & Reyes**: AI access improved *both* immediate (+7.2 pp) and 1-week (+3.9 pp) unaided scores — it's a counterexample to a blanket "AI hurts," not support for it. Gains concentrated in "augmentation" users.

---

## Group 1 — Does AI help cause worse unaided performance? (randomized evidence)
| Paper | Design, N | Key result | 
|---|---|---|
| Liu, Christian, Dumbalska, Bakker, Dubey. *AI Assistance Reduces Persistence and Hurts Independent Performance.* COLM 2026, arXiv:2604.04721 | 3 online RCTs, 1,222 recruited; ~10 min with GPT-5 sidebar then AI removed | Exp1 solve .57 vs .74, skip .20 vs .11; Exp2 .71 vs .77 (direct-answer users .65); Exp3 reading .76 vs .89, skip .08 vs .01 |
| Bastani et al. *Generative AI without guardrails can harm learning.* PNAS 2025, doi:10.1073/pnas.2422633122 | Field RCT, ~1,000 Turkish high-schoolers; GPT Base vs GPT Tutor (guardrails) vs control | Practice +48% (Base) / +127% (Tutor); unaided exam −17% for Base; guardrails largely remove the loss |
| Contractor & Reyes. *Experimental Evidence on the Learning Impact of Generative AI.* IZA DP 18792 / arXiv:2607.08849 (2026) | RCT, 211 undergrads, proctored unaided tests immediate + 1 week | +7.2 pp immediate, +3.9 pp at 1 week; larger for augmentation (explain) users |
| Shen & Tamkin. *How AI Impacts Skill Formation.* arXiv:2601.20245 (2026) | RCT, 52 developers learning a new Python library | Quiz 50% with AI vs 67% without (p=.01); no significant speed gain |
| Jing Liu et al. *Course-Integrated AI Tutoring…: A Randomized University Trial.* IZA DP 18989 (2026) | 2,379 undergrads, 30 instructors | Within-course comparison: final grades −0.37 SD, LMS participation −0.90 SD |
| LearnLM Team & Eedi. *Measuring the impact of AI tutoring, from near transfer to standardised tests.* Tech report (Oct 2026) | 10-week RCT, 1,179 UK students | Near transfer 56–58% vs 43%; no advantage on broad Star Maths test |
| Fan et al. *Beware of metacognitive laziness.* BJET 2025, doi:10.1111/bjet.13544 | RCT, 117 students, writing | Better essays with ChatGPT, no difference in knowledge gain or transfer |
| Kestin et al. *AI tutoring outperforms in-class active learning.* Sci. Rep. 2025 | Crossover RCT, N=194 physics | Purpose-built tutor beat active learning on immediate post-test |
| Nie et al. *The GPT Surprise.* arXiv:2407.09975 (2024) | Randomized GPT-4 offer, 5,831 students | Offer cut exam participation 4.3 pp |
| Pardos & Bhandari. PLOS ONE 2024 | 274 learners, ChatGPT vs human hints | Equivalent gains from AI-authored hints |

**What they miss:** randomize *access* (or tutor design) and measure outcomes, but treat AI use as a binary or a single self-report question. They can't say *how* a given person used the AI or when their use changed.

## Group 2 — Reading the conversation: chat logs and behavior traces
| Paper | Design | Key result |
|---|---|---|
| **Li, Bianchi, Zou, Zhou. *Human-AI Conversational Behaviors Predict Unassisted Task Performance.* arXiv:2610.09547 (Oct 2026)** — closest prior work | Connect Four n=139, Othello n=111 (+100 no-AI); 3-LLM judge panel labels dialogue acts; 150-turn human check | Think-aloud prevalence ρ=+.36; solution requests ρ=−.22 with unassisted near transfer. **Per-session prevalence only — no within-session trajectory.** |
| Chen, …, Koedinger. *Chat-Based Support Alone May Not Be Enough.* AIED 2026, arXiv:2602.18807 | Discrete-math course, N=148, access timing randomized; LLM intent classifier (κ=.84 vs 80 human-coded sessions) | Ever answer-seeking → Midterm 3 −8.1 pts (d=.55); survives prior-midterm control, but **not** among chatbot users only (p>.09) |
| McNichols, Ikram, Lan. *The StudyChat Dataset.* LAK 2026, arXiv:2503.07928 | 203 students, 16,851 utterances, GPT-4.1 dialogue-act labels | Conceptual questions ↔ better exams (spring, p=.024); fall models null |
| Valle Torre, Specht, Oertel. *LLM Chatbots in High School Programming.* SAC '26, arXiv:2511.18985 *(secondary only)* | High-school Python | Solution-seeking ↔ worse exams |
| Chang Liu et al. *Behavioral Indicators of Overreliance…* CHI '26, doi:10.1145/3772318.3790332 *(secondary only)* | 77 participants, mouse/keyboard traces | 5 behavioral signatures of overreliance — logs can index reliance without self-report |
| Teo, Jain, Gerstenberg, Kleiman-Weiner. *AI Assistants Overassist.* arXiv:2607.21306 (2026) *(secondary only)* | INT-BENCH simulation | LLM tutors intervene earlier and give full solutions more than humans — the supply side of answer-seeking |
| Rismanchian et al. *Faster Completion, Less Learning.* arXiv:2605.21629 (2026) | ALEKS, 3.2M interactions, pre/post ChatGPT | Time on AI-susceptible items −26.9%; proctored retention odds −25%; graphing items unaffected |
| del Rio-Chanona, Laurentsyeva, Wachs. PNAS Nexus 2024 | Stack Overflow diff-in-diff | Posting −25% six months after ChatGPT |

**What they miss:** every chat-log study aggregates behavior into one number per person or session. None tracks *when* a person's requests change, and none tests behavior-from-messages against a randomized AI-removal outcome *and* persistence (skips) together. Most are single-dataset.

## Group 3 — Cognitive offloading and critical thinking
- Lee et al. CHI 2025 (319 knowledge workers, 936 episodes): higher confidence in AI ↔ less self-reported critical thinking.
- Gerlich, *Societies* 2025 (N=666): AI use r=−.68 with critical thinking (cross-sectional).
- Kosmyna et al. arXiv:2506.08872 (2025, N=54): 15/18 LLM users couldn't quote their own essay vs 2/18 others.
- Melumad & Yun, PNAS Nexus 2025 (>10k): learning via ChatGPT vs Google → shallower knowledge.
- 2026 additions *(secondary only, verify before citing)*: Frontiers in Psychology 2026 (N=112, offloading → weaker unaided higher-order thinking, indirect −0.34); J. Intelligence 14(7):116; PsyArXiv 83jum (preregistered, N=193).
- Classic anchor: Risko & Gilbert 2016, *Cognitive offloading*, TiCS.

**What they miss:** mostly self-report or small labs; "critical thinking" is measured by survey, not by observed behavior.

## Methods line — using LLM labels without hand labels
- *Agreement Is Not Validity* (arXiv:2610.08703, 2026): cross-LLM consensus ≠ validity.
- LLM-annotation + statistical correction (arXiv:2611.15197; prediction-powered inference line): LLM labels used as covariates can bias estimates.
- *Evaluating LLMs Without Oracle Feedback* (arXiv:2509.08809): consistency-based quality signals.
- **Precedents that let us borrow human validation:** Chen et al. (κ=.84), Li et al. (150 turns), StudyChat's GPT-4.1 labels, Liu Exp 2 self-report.

## The gap (draft for the report)
None of these studies measures, from what people actually type, *how a person's way of using AI changes during a session* and whether that change predicts what they do when the AI is gone — whether they keep trying or give up — beyond simply knowing they had AI. And none checks such a measure across independent datasets with different populations and tasks.

## Datasets (all verified to exist today)
| Dataset | Access | Size | Outcomes | Chat? |
|---|---|---|---|---|
| Liu et al. 2026 — github.com/graliuce/ai_assistance_experiments | Public, **no license file** (analyze, don't redistribute) | 1,219 ppl, 18,411 puzzle records, 5,293 user msgs | solved / skipped per puzzle; pretest; randomized arm | Yes |
| Bastani et al. 2025 — github.com/obastani/GenAICanHarmLearning | Public, **no license file** | ~1,000 students; 28,666 user msgs from 518 students | practice + unaided exam grades; 3 randomized arms | Yes (Turkish/English) |
| StudyChat — HF wmcnicho/StudyChat | CC BY 4.0, **gated (login + accept)** | 203 students, 16,851 utterances | assignment + exam grades (consenting) | Yes + GPT-4.1 labels |
| StudentBench — HF handshake-ai-research/studentbench | CC BY 4.0, open | 2,383 people, 175k msgs, 747 MB | item-level pre/post tests | Yes |
| Eedi QATD-2k, WildChat-1M, OATutor | various | — | weak or no learner outcomes | — |
