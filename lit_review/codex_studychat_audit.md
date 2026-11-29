**StudyChat is feasible as an exploratory classroom test of help-seeking drift. I would freeze Exam 2 as the primary outcome.** It has a prior proctored exam for a baseline, a natural early/late split between assignments 3 and 4, and **119 eligible students** across semesters. Of those, **91 have a nonzero change** in ANSWER share under the proposed mapping. The main limitation is timing. The release identifies the assignment and timestamps every prompt, but it gives the assessment order without exam dates. The defensible claim is about changes across assignments scheduled before an exam.

I streamed both local JSONLs with the project virtual environment. I used grade files only for IDs, schema, and non-missingness. I fit no models, hand-labeled no prompts, and modified no files. The local top-level `README.md` was absent, so I checked the authors’ published dataset card alongside the local scores README. [StudyChat dataset card](https://huggingface.co/datasets/wmcnicho/StudyChat) · [Local scores README](/home/liamk/data_science_project/data/raw/studychat/scores/README.md)

## 1. What a dialogue row represents

One row is **one student prompt paired with its assistant response**. Fall 2024 has **6,864 rows in 937 conversations**. Spring 2025 has **9,987 rows in 1,277 conversations**. All **16,851** rows have the same 12 fields and types. The semester comes from the filename. The published card illustrates a `semester` field that is absent from the local rows.

| Field | Type | Meaning |
|---|---|---|
| `userId`, `chatId` | string | Anonymized student ID and conversation ID |
| `topic` | string | One of `a1` through `a7`. Every observed conversation has a single topic. |
| `prompt`, `response` | string | Current student message and corresponding assistant reply |
| `messages` | list of objects | Conversation context through the current prompt, with `role` and `content` |
| `timestamp` | integer | Unix time in milliseconds for the current prompt |
| `interactionCount` | integer | Zero-based turn index within the conversation |
| `chatTotalInteractionCount` | integer | Reported total interactions for the conversation |
| `chatTitle`, `chatStartTime` | string | Conversation title and ISO-formatted start time |
| `llm_label` | object | GPT-4.1 dialogue-act `label` and textual `justification` |

One actual F24 record, with IDs and long strings shortened for display:

```json
{
  "userId": "011bd560…",
  "chatId": "58ee2342…",
  "topic": "a4",
  "prompt": "cross validation tests it on multiple sets, so does it randomly select data on my dataset? concise",
  "response": "Yes, cross-validation randomly splits your dataset into multiple subsets (or \"folds\"). …",
  "messages": "[system message, earlier user/assistant exchanges, current user prompt]",
  "timestamp": 1729128916365,
  "interactionCount": 6,
  "chatTitle": "The R-squared score",
  "chatStartTime": "2024-10-16T18:09:18.602392",
  "chatTotalInteractionCount": 17,
  "llm_label": {
    "label": "contextual_questions>Other",
    "justification": "The user is asking a specific question about how cross validation works, …"
  }
}
```

**Count turns from rows.** `messages` carries cumulative context. On **16,851/16,851** rows its final item has role `user` and content exactly equal to `prompt`. Expanding the histories would repeatedly count earlier exchanges. There are zero duplicate `(userId, chatId, interactionCount)` keys. For a first-prompt analysis, select `interactionCount == 0` explicitly. That yields **931 F24** and **1,265 S25** opening prompts. Six fall conversations and twelve spring conversations have later rows but no released turn zero.

## 2. Complete taxonomy and frozen mapping

Counts are current student turns, before grade linkage or window filtering. Both semesters contain the same **32 distinct literal values**, including five total `misc>error` rows. The alternative column is a second complete specification. An equals sign inherits the primary mapping.

| Exact `llm_label.label` | F24 | S25 | Primary | Alternative |
|---|---:|---:|---|---|
| `conceptual_questions>Computer Science` | 509 | 669 | PROCESS | = |
| `conceptual_questions>Mathematics` | 79 | 76 | PROCESS | = |
| `conceptual_questions>Other Concept` | 109 | 214 | PROCESS | = |
| `conceptual_questions>Programming Language` | 514 | 757 | PROCESS | = |
| `conceptual_questions>Programming Tools` | 216 | 268 | PROCESS | = |
| `conceptual_questions>Python Library` | 777 | 1,011 | PROCESS | = |
| `contextual_questions>Assignment Clarification` | 440 | 636 | PROCESS | = |
| `contextual_questions>Code Explanation` | 404 | 546 | PROCESS | = |
| `contextual_questions>Interpret Output` | 240 | 273 | PROCESS | VERIFY |
| `contextual_questions>Other` | 132 | 267 | OTHER | PROCESS |
| `editing_request>Edit Code` | 87 | 126 | ANSWER | VERIFY |
| `editing_request>Edit English` | 63 | 134 | ANSWER | VERIFY |
| `editing_request>Other` | 3 | 5 | ANSWER | OTHER |
| `misc>Other` | 13 | 17 | OTHER | = |
| `misc>error` | 2 | 3 | OTHER | = |
| `off_topic>Chit-Chat` | 47 | 55 | OTHER | = |
| `off_topic>Gratitude` | 20 | 15 | OTHER | = |
| `off_topic>Greeting` | 51 | 33 | OTHER | = |
| `off_topic>Other` | 10 | 19 | OTHER | = |
| `provide_context>Assignment Information` | 168 | 266 | OTHER | = |
| `provide_context>Code` | 271 | 425 | OTHER | = |
| `provide_context>Error Message` | 367 | 612 | OTHER | VERIFY |
| `provide_context>Other` | 385 | 534 | OTHER | = |
| `verification>Other` | 22 | 28 | VERIFY | = |
| `verification>Verify Code` | 192 | 228 | VERIFY | = |
| `verification>Verify Output` | 32 | 45 | VERIFY | = |
| `verification>Verify Report` | 47 | 53 | VERIFY | = |
| `writing_request>Code/Data Conversion` | 143 | 204 | ANSWER | = |
| `writing_request>Other` | 22 | 41 | ANSWER | = |
| `writing_request>Summarize` | 15 | 37 | ANSWER | PROCESS |
| `writing_request>Write Code` | 1,021 | 1,513 | ANSWER | = |
| `writing_request>Write English` | 463 | 877 | ANSWER | = |
| **Total** | **6,864** | **9,987** | | |

The consequential ambiguity is **who is being asked to do the work**. “Fix my code” requests a corrected artifact, which puts `Edit Code` in primary ANSWER. The same label can cover a student debugging an existing attempt, which motivates alternative VERIFY. Editing prose has a similar ambiguity. An error message or code paste alone gives weaker evidence of intent, so primary OTHER is appropriate. Interpreting output can mean learning what a result means or checking one’s interpretation. Summarization can produce a deliverable or support comprehension. The alternative encodes these judgments at the label level and requires no prompt-by-prompt decisions.

Freeze the denominator as **all eligible prompts, including OTHER**. Otherwise a change in context-pasting or greetings would change which turns qualify. Use the released `label` directly. The `justification` is unnecessary for either mapping.

## 3. Grade linkage, windows, and timing

Join on semester and `userId`. Grade IDs are unique within each CSV. Every grade row has non-missing `a1`–`a7` and `e1`–`e3`. No ID appeared in both semesters.

| Distinct students | F24 | S25 | Total |
|---|---:|---:|---:|
| Have dialogue rows | 84 | 119 | 203 |
| Have a grade row | 70 | 111 | 181 |
| Have both | 65 | 110 | 175 |
| Dialogues only | 19 | 9 | 28 |
| Grades only | 5 | 1 | 6 |

For drift, a student needs evidence on **both sides of the same exam window**. I used assignment boundaries to match Liu’s fixed practice positions. For the three-assignment final window, I froze `a5` as early and `a6–a7` as late. “Eligible” requires at least one released conversation-opening prompt per side and a non-missing target exam grade.

| Target and early → late split | Any turn on both sides, F24 / S25 | Opening prompt on both sides, F24 / S25 | Eligible with grades, F24 / S25 | Eligible total | Eligible with ≥2 openings per side, F24 / S25 |
|---|---:|---:|---:|---:|---:|
| `e1` · `a1` → `a2` | 38 / 41 | 38 / 41 | 26 / 40 | **66** | 4 / 8 |
| `e2` · `a3` → `a4` | 57 / 78 | 56 / 78 | 46 / 73 | **119** | 14 / 27 |
| `e3` · `a5` → `a6–a7` | 62 / 69 | 62 / 69 | 48 / 66 | **114** | 12 / 28 |

The `e3` split matters. Using `a5–a6` early and `a7` late yields **47 F24 + 60 S25 = 107** eligible. Predeclare that as a sensitivity analysis. Across the three primary splits, the 299 eligible student-exam observations come from **146 distinct students**.

For analyses that require activity in **two separate exam blocks**, the counts below use at least one released turn anywhere in each named block. These students need not have activity on both sides *within* either block.

| Blocks with activity | Dialogue students, F24 / S25 | Also have grades, F24 / S25 |
|---|---:|---:|
| `e1` block and `e2` block | 72 / 95 | 57 / 92 |
| `e2` block and `e3` block | 76 / 84 | 60 / 79 |
| `e1` block and `e3` block | 70 / 76 | 55 / 73 |
| All three blocks | 68 / 76 | 54 / 73 |

**Timing is only partially recoverable.** The score documentation gives the due-date order `a1 → a2 → e1 → a3 → a4 → e2 → a5 → a6 → a7 → e3` and explicitly says students could start or finish later assignments before an exam. Actual topics overlap in time. Among eligible `e2` students, **1/46 F24 and 3/73 S25** had an `a3` opening prompt after an `a4` opening prompt. A topic split therefore measures change across scheduled assignments. Timestamps can identify these reversals, but the audited files supply neither exam start times nor individual sitting times to enforce a strict pre-exam cutoff. [Local scores README](/home/liamk/data_science_project/data/raw/studychat/scores/README.md)

## 4. Recommended outcome and feature design

Use **one student per row for the primary `e2` analysis**. The outcome is the released normalized proctored Exam 2 score, expressed in percentage points and retaining extra credit. Use one label per released conversation opening for wording features. This is the closest available analogue to Liu’s first prompt per puzzle, although a student can open several chats about the same assignment. Count all current-prompt rows for activity. [Liu design](/home/liamk/data_science_project/lit_review/DESIGN_v1.md)

| Model | Frozen inputs for `e2` |
|---|---|
| B0 | Training-fold mean exam score |
| B1 | B0’s intercept plus semester, prior proctored `e1` score, and the mean of normalized `a1–a4` grades |
| B2 | B1 plus total current-prompt count on `a3–a4`, counts of opening prompts on `a3` and `a4` separately, and mean opening-prompt length in characters |
| B3 | B2 plus pooled ANSWER share: ANSWER openings divided by all openings across `a3–a4` |
| Full | B3 plus `ANSWER share on a4 − ANSWER share on a3` |

For `e1`, B1 has the `a1–a2` grade mean and no earlier proctored score. For `e3`, use the `a1–a7` grade mean and mean of `e1–e2`. Window-assignment grades measure performance during AI-supported practice, as initial solve rates do in Liu. Their posting dates are unavailable, so a strict live-forecast sensitivity for `e2` should use only `e1` and `a1–a2` as grade predictors. Exclude released `llm` and `no_llm` aggregates throughout because they include later assessments or the target itself. [Local scores README](/home/liamk/data_science_project/data/raw/studychat/scores/README.md)

Use the same eligible students and semester-stratified five folds for every rung. A simple linear model with prespecified ridge regularization and training-fold scaling keeps the comparison manageable. Report paired out-of-fold **MAE(B3) − MAE(Full)** in exam percentage points, with a student-bootstrap interval and semester-specific errors. Positive values favor drift. Freeze the mapping, folds, and outcome choice before fitting. Useful sensitivities are the alternate mapping, all current prompts instead of openings, and excluding students whose early/late opening times overlap.

**N is adequate for a modest exploratory comparison, but precision is a real limit.** Under the primary mapping, nonzero drift occurs in **39/66** eligible `e1` students, **91/119** for `e2`, and **69/114** for `e3`. Requiring two opening prompts per side reduces those samples to **12, 41, and 40**. Keep that threshold as a sparsity check. Exam 2 has the cleanest split and the most students with observable change. A small or uncertain MAE gain would be an informative result. These counts alone cannot establish power for a particular gain.

## 5. Interpretation risks

- **Selection differs by semester.** Chat release required consent, grade release required disclosure, and the drift cohort additionally requires repeated use. Grade linkage covers **65/84** fall dialogue users versus **110/119** spring dialogue users. A grade-only ID establishes absence from the released dialogue file, not the student’s actual AI use. [Dataset card](https://huggingface.co/datasets/wmcnicho/StudyChat) · [Scores README](/home/liamk/data_science_project/data/raw/studychat/scores/README.md)
- **Assignment and semester differences can look like drift.** For example, `a1` contributes **864** fall turns and **303** spring turns, despite spring having more dialogue users. Assignment point maxima also changed, including `a4` from **61 to 90** and `a5` from **65 to 105**. A shift from `a3` to `a4` can reflect what the assignments ask students to produce. Compare semesters and describe the result as predictive. [Scores README](/home/liamk/data_science_project/data/raw/studychat/scores/README.md)
- **Exam 2 permits scores above 100%.** The scores README attributes this to extra credit. Preserve the released values and allow predictions above 100. I did not inspect score magnitudes or count above-100 cases in this outcome-blind audit. [Scores README](/home/liamk/data_science_project/data/raw/studychat/scores/README.md)
- **A stable label vocabulary does not establish stable measurement.** Both files use the same 32 strings, but prompt mix and ambiguity can vary by assignment or semester. `Write English`, for example, accounts for **463/6,864** fall turns and **877/9,987** spring turns. That frequency difference alone cannot identify classifier drift. The authors report held-out average human–LLM agreement of **κ = 0.4927** on specific labels. Report the frozen alternate mapping and describe ANSWER as a property of classified requests. The data cannot establish whether a student copied an answer or learned from it. [StudyChat paper, §3.5](https://arxiv.org/html/2503.07928)