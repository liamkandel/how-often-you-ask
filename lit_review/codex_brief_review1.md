You are Codex, reviewing Claude's analysis for a student's data-science final project. Be a tough, specific reviewer — the student asked you two to disagree where warranted. Today 2026-11-24; slides due ~Nov 29.

Read: results/RESULTS_v1.md, lit_review/PREREG_reliance_breadth.md, lit_review/DESIGN_v1.md, and the scripts in scripts/ (rules.py, 02_rq1_withdrawal.py, 03_rq2_drift.py, 04_reliance_breadth.py, 05_studychat.py, 06_fig_scissors.py). Look at results/figures/fig_scissors.png. You may run read-only checks with /home/liamk/data_science_project/.venv/bin/python (do not write files).

Answer in markdown:
1. **Bugs / leakage**: any coding errors, off-by-one in puzzle positions, leakage of outcomes into features, CV mistakes, wrong denominators. Verify by running code where possible; give numbers.
2. **Is "reliance breadth" just a proxy for ability/struggle?** Breadth correlates with practice success because the AI solves the problem. Propose the 1–2 most convincing checks we can run in an hour (e.g., does breadth predict the final among participants with perfect pretest? does breadth on the EARLIEST easy puzzles — before any difficulty — still predict? compare high-breadth AI users to pretest-matched controls). Run at least one and report the number.
3. **Was the Exp 1 test truly held out?** Claude had printed Exp 1 MAEs for the prespecified RQ2 ladder (B2 activity features) before freezing the breadth spec. Does that contaminate the held-out claim? How should we word it?
4. **StudyChat null**: is it a fair test of H-R or a construct mismatch? Should it be presented as a failed replication or a boundary condition? Any quick, *prespecified-in-spirit* check that would distinguish the two without fishing?
5. **The headline** for an 8-slide talk: propose a title and a one-sentence claim that is defensible, plus the one claim we must NOT make.
Do not modify files.
