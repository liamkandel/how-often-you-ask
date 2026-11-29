# Claude's literature search (2026-11-24)

Verification legend: [V] = read the primary source (arXiv HTML/abs page); [S] = confirmed via search snippets / secondary coverage only.

## 1. Midterm citations — status check
| Cited as | Actual reference | Status |
|---|---|---|
| Liu et al., 2026 | G. Liu, B. Christian, T. Dumbalska, M. A. Bakker, R. Dubey. *AI Assistance Reduces Persistence and Hurts Independent Performance.* arXiv:2604.04721 (v6, 13 Oct 2026); press cites COLM 2026. | [V] Exp1 N=305 analyzed: solve 0.57 vs 0.74 (p<.001), skip 0.20 vs 0.11 (p=.020). Exp2 N=585: solve 0.71 vs 0.77 (p=.019), skip n.s.; direct-answer subgroup solve 0.65 vs 0.77 (p<.001), skip 0.13 vs 0.07 (p=.033). Exp3 (reading, N=168): solve 0.76 vs 0.89 (p=.007), skip 0.08 vs 0.01 (p=.008). AI-use self-report only in Exp2 (61/27/12%). **No data/code URL in the paper; project page graliuce.github.io/... returns 404.** |
| Rismanchian et al., 2026 | *Faster Completion, Less Learning* — arXiv:2605.21629, ALEKS, >4M students/yr | [S] 25% cumulative drop in odds of correct on proctored word problems post-ChatGPT; unproctored goes the other way; graphing (hard-to-outsource) items show no decline. Not peer reviewed. Can't observe actual AI use. |
| Contractor & Reyes, 2026 | Z. Contractor, G. Reyes. *Experimental Evidence on the Learning Impact of Generative AI.* IZA DP 18792; arXiv:2607.08849 | [S] RCT, Middlebury. AI access +0.27 SD on immediate test, persists at 1 week (proctored, unaided). Gains concentrated in "augmentation" users (explain concepts); "automation" users' gains vanish once AI removed. |
| StudyChat | H. McNichols, F. Ikram, A. Lan. *The StudyChat Dataset...* LAK 2026, DOI 10.1145/3785022.3785029; arXiv:2503.07928 | [V] 203 students, 2,214 conversations, 16,851 utterances, 7 assignments, 2 semesters (F24, S25). HF: `wmcnicho/StudyChat`, CC BY 4.0, gated (accept terms + login). **Already contains `llm_label` (GPT-4.1 dialogue acts), `userId`, `timestamp`, `topic`; v1.1 adds scores of consented students.** Paper: conceptual questions ↔ better exams; using LLM to write reports ↔ lower exams. |

## 2. Closest prior work (threatens / sharpens novelty)
- **Li, Bianchi, Zou, Zhou (Oct 2026). *Human-AI Conversational Behaviors Predict Unassisted Task Performance.* arXiv:2610.09547.** [V] Two game studies (Connect Four n=139; Othello n=111 + 100 no-AI). Turns labeled by a **3-LLM judge panel** (D'Mello dialogue-act taxonomy + "Solution Request"); human check on 150 turns (κ=0.62 for Think Aloud). Think Aloud prevalence ρ=+0.36 (p<.001); Solution Request ρ=−0.22 (p=.019) with unassisted near-transfer. **Aggregates per-session prevalence; does NOT model within-session trajectories/switches.** No data URL found. → Our "switch" / temporal angle is still open; our math/reading tasks + skip (persistence) outcome differ from their games.
- **Chen, ..., Koedinger (Feb 2026). *Chat-Based Support Alone May Not Be Enough...* arXiv:2602.18807 (AIED 2026).** [V] Discrete-math course, individual random assignment of access timing (N=148). LLM intent classifier validated on 80 human-coded sessions (κ=0.84), applied to 659 sessions. Ever answer-seeking → Midterm 3 lower by 8.1 pts (d=0.55, p=.002); holds controlling Midterm 2 (β=−0.19, p=.013) — but **not** among chatbot users only (p>.09). Repo: anonymous.4open.science/r/AIED26-6868.
- **Valle Torre, Specht, Oertel. *LLM Chatbots in High School Programming.* SAC '26; arXiv:2511.18985.** [S] Solution-seeking ↔ worse exams; understanding-seeking n.s. Possible data on 4TU (lead only).
- **Liu C., ..., Chen X. A. *Behavioral Indicators of Overreliance During Interaction with Conversational LMs.* CHI '26, DOI 10.1145/3772318.3790332; arXiv:2602.11567.** [S] 77 participants, mouse/keyboard traces → 5 behavioral patterns of overreliance. Shows behavior logs (not self-report) can index reliance.
- **Teo, Jain, Gerstenberg, Kleiman-Weiner (Jul 2026). *AI Assistants Overassist.* arXiv:2607.21306.** [S] INT-BENCH: LLM "teachers" intervene earlier/more often than humans and give full solutions instead of hints → optimize short-term success over learning. Supply-side complement to our demand-side (what users ask) analysis.

## 3. Cognitive offloading / critical thinking (2026)
- Frontiers in Psychology 2026 (doi 10.3389/fpsyg.2026.1906199) [S]: 112 students, heavier offloading → weaker higher-order thinking once AI removed (indirect effect −0.34, 95% CI [−0.48, −0.21]).
- J. Intelligence 14(7):116 (2026) [S]: Chinese undergrads; offloading depth → cognitive-autonomy relinquishment (β=0.25); motivation strongest protective factor.
- PsyArXiv 83jum (Nov 2026) [S]: preregistered, N=193; GenAI improved initial accuracy, some evidence of poorer later unaided reasoning.
- Classics to cite (Codex to confirm details): Bastani et al. PNAS 2025 "Generative AI without guardrails can harm learning"; Lee et al. CHI 2025 (knowledge workers, critical thinking); Kosmyna et al. 2025 "Your Brain on ChatGPT"; Fan et al. BJET 2025 "metacognitive laziness"; Risko & Gilbert 2016 cognitive offloading.

## 4. Doing this without hand labels — methodological literature
- *Agreement Is Not Validity* (arXiv:2610.08703, 2026) [S]: cross-LLM consensus can mask shared misreading; warns against treating LLM agreement as validity.
- *Anytime-Valid ... Inference from LLM Annotations with Adaptive Human Auditing* (arXiv:2611.15197) [S] and prediction-powered inference line: LLM labels as covariates can bias downstream estimates.
- *Evaluating LLMs Without Oracle Feedback* (arXiv:2509.08809) [S]: consistency-based label-quality estimate without gold labels.
- **Implication for us:** with no hand labels we can't claim classifier *accuracy*. We can (a) borrow external human validation (StudyChat's GPT-4.1 labels; Liu et al.'s self-report as a weak external criterion — midterm already showed 61/27/12 vs 66/22/12), (b) report multi-LLM agreement *as reliability, not validity*, (c) run **robustness checks**: show the outcome effect survives across labelers/prompts and with label-free features (e.g., message length, problem-text copy-paste, turn count), and (d) use convergent validity against behavioral signals (time-on-problem, answer correctness during AI phase).

## 5. Takeaways for the project
1. Novelty: the within-session *trajectory* (help → answer switch) remains unstudied; Li et al. 2026 and Chen et al. 2026 both aggregate per person/session.
2. Data risk: Liu et al. chat logs have no public URL in the paper; we need the copy used for the midterm.
3. StudyChat is a strong second dataset that comes **pre-labeled** — perfect fit for the no-hand-labeling constraint, and has real grades (ecological validity vs. Liu's 10-minute lab task).
4. Complication to state honestly: Chen et al.'s answer-seeking effect disappears among users only — selection (C3) is real.
