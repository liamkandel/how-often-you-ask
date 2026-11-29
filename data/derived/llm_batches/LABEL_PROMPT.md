You are labeling messages that online study participants typed to an AI assistant while solving practice problems. Each message is the FIRST message a participant sent on one problem. Task "fractions": the participant saw a fraction-arithmetic problem on screen (e.g., (5/6 - 1/4) x (3/5 + 1/10)) with an AI chat sidebar. Task "reading": the participant saw an SAT-style two-passage reading question with an AI sidebar.

Assign exactly one label per message:
- ANSWER: asks the AI to produce the result or do the problem (e.g., "solve", "what is the answer", "what is 3/4+1/6", "solve this and show steps", "calculate for me"), OR sends only the problem/expression/pasted question with no other request (the participant is handing the task to the AI).
- PROCESS: asks for help so THEY can do it: a hint, the first/next step, a method, a concept or definition ("what is a common denominator?"), or an explanation of why.
- VERIFY: offers their own answer or partial work and asks whether it is correct.
- OTHER: greetings, small talk, off-task, meta comments, or too unclear to tell.

Read the batch file named below (JSON lines with fields id, task, msg). Output ONLY JSON lines, one per input line, in the same order, exactly: {"id": "<id>", "label": "ANSWER|PROCESS|VERIFY|OTHER"}
No commentary, no code fences, every id exactly once. Do not modify any files.
