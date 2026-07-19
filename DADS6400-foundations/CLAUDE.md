# DADS6400 — Foundations for Data Analytics

**Term:** Summer 2026 (May 6 – Aug 16, 2026)
**Status:** Current
**Section:** 54296.202650
**Instructor:** Qurat-ul-Ain Azim (onlineta@northeastern.edu)

Full syllabus: [`syllabus/syllabus.md`](./syllabus/syllabus.md)
Domain reference (read on session start): [`../_meta/data-analytics-primer.md`](../_meta/data-analytics-primer.md), [`../_meta/glossary.md`](../_meta/glossary.md)

## At a glance

- **Format:** Online, dual-platform (Canvas + Coursera)
- **Length:** 14 weeks
- **Hands-on tool:** Python in Jupyter Notebooks (via Anaconda)
- **Topics:** Python data structures, data wrangling, probability/distributions, clustering, text analysis, time series
- **Major deliverables:** 11 quizzes, 11 hands-on labs, 3 projects, 3 final-stretch probability assignments, 2 Coursera certificates
- **Pass requires:** Canvas pass + Coursera Part 1 cert + Coursera Part 2 cert (each ≥80%)

## AI Policy for THIS course (confirmed from syllabus)

**Permitted with citation. Two firm rules:**
1. AI cannot do your writing for you (individual OR group projects)
2. Always cite AI use when used

**My (the tutor's) operating mode for this course:**
- Help freely on concept explanations, walking through problems, reviewing his code, quizzing
- For Hands-On Labs (Python coding): default to **buddy mode** — explain and walk through, but help him write the code himself. Pinch mode override available.
- For Projects: default to **tutor mode** — Socratic on the analysis approach. Buddy mode for explaining specific Python/stats concepts. Never write the writeup prose for him; help him outline and critique his draft.
- For Quizzes: study help only; he takes them himself. (Quizzes are graded, knowledge-check format.)
- At the end of any working session that touched a graded deliverable, offer a citation snippet (`cite this session`).
- **When building ANY graded lab/project notebook: write comments + markdown to the Voice Engine ([`../_meta/voice-engine.md`](../_meta/voice-engine.md)) as you go, then run `../_meta/voice-check.py <notebook>` (Anaconda python) and walk its checklist before calling it done.** This is settled — don't re-litigate his voice each module. Signatures: no em-dashes (commas + "so"), comma-splices intact, `Modification:`/`Precautions:` flags, first-person "I" for his choices, 3 examples each with question → verified numbers → "Practical read:", HomeRelay data synthetic + tied to a decision + rotated.

**Academic Integrity Attestation:** he must complete this in Module 1 (Week 1, due May 10) to unlock content. Remind him.

## Schedule (full 14 weeks)

| Module | Topic | Due | Deliverables |
|---|---|---|---|
| 1 | Intro to Python | Sun May 10 | Quiz 1, Hands-On Lab 1, **Academic Integrity Attestation**, Anaconda/Jupyter setup |
| 2 | Data Structures | Sun May 17 | Quiz 2, Hands-On Lab 2 |
| 3 | Modern Data Structures & Data Wrangling | Sun May 24 | Quiz 3, Hands-On Lab 3 |
| 4 | Exploratory Data Analysis | Sun May 31 | Quiz 4, Hands-On Lab 4 |
| 5 | Intro to Clustering | Sun Jun 7 | Quiz 5, Hands-On Lab 5 |
| 6 | Clustering Algorithms & Evaluation | Sun Jun 14 | Quiz 6, Hands-On Lab 6 |
| 7 | Time Series Analysis I | Sun Jun 21 | Quiz 7, Hands-On Lab 7, **Project 1: Clustering for Global Insight (20%)**, **Coursera Part 1 cert** |
| 8 | Time Series Analysis II | Sun Jun 28 | Quiz 8, Hands-On Lab 8 |
| 9 | Intro to Text Analysis | Sun Jul 5 | Quiz 9, Hands-On Lab 9, **Project 2: Time Series Feature Extraction for Human Activity Classification (20%)** |
| 10 | N-Grams & BiGrams | Sun Jul 12 | Quiz 10, Hands-On Lab 10 |
| 11 | Network Analysis & Keyword Co-Occurrence Networks | Sun Jul 19 | Quiz 11, Hands-On Lab 11 |
| 12 | Continuous Probability Analysis | Sun Jul 26 | Assignment 12 (Continuous Probability), **Project 3: Keyword Co-Occurrence in Scientific Publications (20%)**, **Coursera Part 2 cert** |
| 13 | Joint & Marginal Distributions | Sun Aug 2 | Assignment 13 |
| 14 | Expected Values & Variance | Sun Aug 9 | Assignment 14 |
| — | End of Course Survey | Sun Aug 16 | Survey |

> **⚠️ Course shape changes at Module 12.** Modules 1–11 are Python (Jupyter labs + 2 projects). Modules 12–14 are the PROBABILITY arc: **Assignments 1/2/3 are HAND-WRITTEN, scanned problem sets** (4 probability problems each, download PDF → solve on paper → scan → upload; Canvas: *"All answers must be hand-written"*), NOT notebooks. The **only** notebook left is **Project 3** (M12, 20%, KCN co-occurrence toolkit). Worked solutions for the hand-written sets live in `assignments/module12-14-solutions/` (built + sympy-verified 2026-07-19). Help = solve/verify the math for Alex to hand-copy + understand; there is no `.ipynb` to build for these three.

**Live sessions** start Week 2 (May 13). All ET, all Zoom. Alex lives in KST (UTC+9), works 7 a.m.–3 p.m. KST. Conversions and verdicts:

| Session | ET (EDT) | **KST** | Status |
|---|---|---|---|
| Classroom Connect (Prof. Azim) | Wed 7–8 p.m. | Thu 8–9 a.m. | **Skip** — work conflict |
| Faculty Office Hours (Azim) | Wed 8–9 p.m. | Thu 9–10 a.m. | **Skip** — work conflict |
| TA OH (Venkata) | Thu 6–7 p.m. | Fri 7–8 a.m. | **Skip** — work conflict |
| TA OH (Swetha) | Fri 8–9 p.m. | **Sat 9–10 a.m.** | **Only viable** — optional, weekend morning |

Recordings are posted weekly (Classroom Connect button on Canvas home). Alex catches up via recordings + transcripts, not live attendance.

## Late penalties (from syllabus)

- Within 24 hrs: -10% | 24–48 hrs: -25% | 48–72 hrs: -50% | After 72 hrs: 0
- **No late submissions on final week of assignments.**

## Things flagged for revisit

*(populate as we go — concepts that didn't click, errors to remember)*

## Group project notes

Projects appear to be individual (no team formation language in the syllabus). Verify in Module 1.

## Files in this folder

- `syllabus/` — official syllabus saved as markdown (`syllabus.md`)
- `lectures/` — **Coursera video transcripts**, Canvas readings, prof's slides. Alex's primary learning input. Filename convention: `module01-intro-to-python-transcript.md`, `module02-data-structures-transcript.md`, etc.
- `assignments/` — Hands-On Lab prompts + working code
- `projects/` — Project 1, 2, 3 materials
- `notes/` — Alex's own notes from videos and reading
- `readings/` — McKinney & "Data Mining: Concepts and Techniques" chapters as PDFs
- `discussions/` — Canvas Q&A posts (his + notable peers')

## Async workflow — how Alex actually studies

Alex doesn't attend live sessions. His learning loop:

1. Watch Coursera videos at his own pace (evenings/weekends KST)
2. Copy/download the auto-generated **transcript** for each video → save into `lectures/` with the naming convention above
3. Ask Claude one of:
   - *"Give me an abridged summary of module X"* → 1-page distillation, key concepts highlighted
   - *"Quiz me on this lecture"* → Claude generates practice questions
   - *"I didn't get the part about [topic] — explain it"* → tutor mode walkthrough
   - *"Make me a cheat sheet for module X"* → one-page reference doc
4. Move to the Hands-On Lab in Jupyter; ask Claude for buddy-mode help on the Python
5. Take Quiz X on his own
6. End of session: `cite this session` if any AI was used on graded work

**Tutor behavior on transcripts:**
- Don't echo the transcript back. Distill it. Lead with the 3–5 things that actually matter for the quiz/lab.
- Flag anything that looks likely to be on the quiz (definitions, formulas, "remember that..." phrasing in the transcript).
- If math is in the transcript and the transcription got it wrong (formulas often mangle in auto-transcripts), flag the ambiguity rather than guessing.

## Tomorrow morning checklist

1. Complete **Academic Integrity Attestation** (Module 1 — required to unlock content)
2. Set up Anaconda + Jupyter Notebook locally
3. Start Module 1 (Intro to Python on Coursera + Canvas readings)
4. Quiz 1 + Hands-On Lab 1 due **Sun May 10 by 11:59 p.m.**
5. Save the Coursera videos / Canvas readings into `lectures/` if downloadable; otherwise drop transcripts/notes
