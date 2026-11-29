You are collaborating with another AI (Claude) on a university data-science final project. Today is 2026-11-24. Be skeptical and precise; disagreement is welcome.

PROJECT CONTEXT (midterm, by the student):
- Question: "When does asking AI for help turn into asking it for the answer, and does that switch make people give up once the AI is gone?"
- Midterm used the public data from Liu et al. 2026 (1,222 people solved math problems, some with an AI helper; after ~10 min the AI was removed; AI group solved 57% alone vs 73% for no-AI). 5,293 user messages were labeled by an LLM classifier ("Jev") as answer-seeking / hint / checking. Result: people who mostly asked for answers solved ~8 pp fewer problems post-removal than never-AI (pretest-adjusted, p=0.004).
- Other cited work: Rismanchian et al. 2026 (ALEKS platform, 10 yrs, retention odds down 25% post-ChatGPT); Contractor & Reyes 2026 (211 college students, 1-week delayed test, gains lasted mainly for explanation-seekers); StudyChat (UMass, 203 students' ChatGPT logs + grades).
- NEW CONSTRAINT: the student will NOT hand-label any messages. The final goal is broader: find evidence and run experiments showing how AI is changing the way people think and learn.

YOUR TASK (use live web search; prefer arXiv, ACM DL, PNAS, Nature/Science family, NBER/SSRN, CHI/L@S/LAK/EDM/AIED proceedings):
Part A — Find recent work (prefer 2024-2026, especially anything from 2026) on CAUSAL / OUTCOME evidence:
  1. RCTs and field experiments of LLM/AI assistance on learning, retention, transfer, persistence (e.g., Bastani et al. "Generative AI can harm learning" PNAS; tutoring guardrails), and anything newer.
  2. Cognitive offloading / critical thinking / metacognition / "cognitive debt" / skill atrophy studies (e.g., Gerlich 2025; Lee et al. CHI 2025 Microsoft knowledge workers; Kosmyna et al. "Your Brain on ChatGPT"; Fan et al. "metacognitive laziness"), and newer ones.
  3. Large platform / natural-experiment studies of learning before vs after ChatGPT.
Part B — PUBLIC DATASETS (critical): find datasets that are downloadable today and contain AI-chat or AI-assistance logs AND some learning/performance outcome (or at least behavior signals like persistence, time-on-task, skips). Include Liu et al. 2026's release if you can locate it, StudyChat, and any others (e.g., tutoring dialogue datasets with outcomes, MOOC+LLM logs, WildChat-type corpora with education subsets). For each: URL, license, size, what outcomes exist, how to download.

OUTPUT FORMAT (markdown):
## Part A: Papers
For each paper (aim for 15-25): **Authors (Year). Title.** Venue or "preprint (arXiv:XXXX)". Link. | Design & N | Key finding WITH numbers | Relevance to our project (1 line) | Verified? (say "verified via <URL>" or "UNVERIFIED")
## Part B: Datasets
Table: name | URL | license | size | outcome variables | chat logs? | notes
## Part C: Your critical take
- 3-5 bullets: what the literature says that SUPPORTS, COMPLICATES, or CONTRADICTS the project's framing.
- 3 candidate experiment ideas that require NO hand labeling, each with the dataset it would use.

RULES: Never invent papers, numbers, or URLs. If you can't confirm something, mark it UNVERIFIED. Do not write files; just put everything in your final answer.
