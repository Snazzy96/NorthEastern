# NorthEastern — Class Assistant

Personal tutor / study buddy for my Northeastern MS in Data Analytics Engineering.

## What this is

A repo where I dump course materials (syllabi, slides, assignments, notes, readings) and Claude Code reads them to help me learn. Socratic by default, can flip to "just tell me" mode when I'm tapped.

## Tomorrow morning (first session)

1. Double-click `NorthEastern.cmd` on the Desktop. It opens Claude Code in this folder.
2. Drop the IE 6400 syllabus into `IE6400-foundations/syllabus/` (PDF or text — both work).
3. Tell Claude: *"I just dropped the syllabus. Read it and tell me (a) what the AI policy is for this class, (b) the assignment schedule, (c) anything I should know going in."*
4. Claude updates `IE6400-foundations/CLAUDE.md` with the AI policy + due dates so it remembers across sessions.
5. Go to class.

## Day-to-day usage

- **Adding materials:** drop files into the right course folder. Lecture slides → `lectures/`, assignments → `assignments/`, your own notes → `notes/`, textbook chapters → `readings/`.
- **Asking questions:** just ask. Claude reads what's relevant. Reference files by name if you want it to focus on something specific (e.g. *"explain the regression section of week2-slides.pdf"*).
- **Switching tutor modes:** say `tutor mode` (Socratic — default), `buddy mode` (explains directly), or `pinch mode` (just the answer, fast). Details in `_meta/tutor-modes.md`.

## Course folders

| Folder | Course | Status |
|---|---|---|
| `IE6400-foundations/` | Foundations for Data Analytics Engineering | **Summer 2026 — current** |
| `IE6600-visualization/` | Computation and Visualization for Analytics | Future |
| `IE6700-data-management/` | Data Management for Analytics | Future |
| `IE7275-data-mining/` | Data Mining in Engineering | Future |
| `IE7615-neural-nets/` | Neural Networks and Deep Learning | Future |
| `electives/` | TBD | Future |

## Other folders

- `_meta/` — Northeastern's AI policy, how to cite Claude, tutor mode reference. Read these once.
- `_templates/` — Templates for spinning up a new course folder when the time comes.

## Important — AI policy

Northeastern's Academic Integrity Policy treats AI use as **presumed unauthorized** unless the instructor explicitly permits it. **Read every syllabus carefully** for what your specific prof allows. The tutor in this repo defaults to "ask before helping with graded work" — see `_meta/ai-policy-northeastern.md`.
