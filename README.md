# NorthEastern — Class Assistant

Personal tutor / study buddy for my Northeastern MS in Data Analytics Engineering (online MSDAE program).

## What this is

A repo where I dump course materials (syllabi, slides, assignments, notes, readings) and Claude Code reads them to help me learn. Socratic by default, can flip to "just tell me" mode when I'm tapped.

## Tomorrow morning (first session — May 6, Module 1)

1. Double-click `NorthEastern.cmd` on the Desktop. It opens Claude Code in this folder.
2. **Complete the Academic Integrity Attestation in Canvas first** — it gates the rest of the Module 1 content.
3. Install Anaconda + set up Jupyter Notebook locally. Drop a note in `DADS6400-foundations/notes/` confirming setup is done.
4. Start working through Module 1 on Coursera (Intro to Python videos) and Canvas (readings + Hands-On Lab + Quiz 1).
5. **Module 1 deadlines: Sun May 10 by 11:59 p.m. ET** — Quiz 1, Hands-On Lab 1, Academic Integrity Attestation, Anaconda setup.

## Day-to-day usage

- **Adding materials:** drop files into the right course folder. Lecture slides → `lectures/`, assignment prompts → `assignments/`, your notes → `notes/`, textbook chapters → `readings/`.
- **Asking questions:** just ask. Claude reads what's relevant. Reference files by name when you want it focused on something specific.
- **Switching tutor modes:** say `tutor mode` (Socratic — default), `buddy mode` (explains directly), or `pinch mode` (just the answer, fast).
- **Citation reminders:** say `cite this session` after a graded-work session and Claude generates a citation block to attach to your submission.

## Course folders

| Folder | Course | Status |
|---|---|---|
| `DADS6400-foundations/` | Foundations for Data Analytics | **Summer 2026 — current** |
| `IE6600-visualization/` | Computation and Visualization for Analytics | Future *(course code may differ in online program — verify on enrollment)* |
| `IE6700-data-management/` | Data Management for Analytics | Future |
| `IE7275-data-mining/` | Data Mining in Engineering | Future |
| `IE7615-neural-nets/` | Neural Networks and Deep Learning | Future |
| `electives/` | TBD | Future |

> *Note on course codes:* The Boston in-person program uses IE-prefixed codes; my online MSDAE program uses DADS-prefixed codes. The future course folders are stubbed with IE codes — rename them to actual codes when I enroll.

## Other folders

- `_meta/` — Northeastern's AI policy (confirmed for this course), how to cite Claude (APA/MLA), tutor mode reference
- `_templates/` — Templates for spinning up a new course folder when the time comes

## AI policy — confirmed for DADS6400

From the syllabus:
> *"AI is an important part of the innovation landscape. We encourage you to use such tools when appropriate, but in no case, can you allow an AI Chatbot or related tool to do your writing for you, whether it is for an individual assignment or a group project. If you use AI tools of any kind, cite them appropriately."*

**Operating rules:**
1. AI use is permitted and encouraged
2. Cite AI any time you use it
3. AI cannot do your writing for you (Claude won't draft your final submission prose; it'll help you outline, draft yourself, and critique)
4. Plagiarism rules apply to AI output the same as any source

Full reference: [`_meta/ai-policy-northeastern.md`](./_meta/ai-policy-northeastern.md)
