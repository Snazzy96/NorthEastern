# Module 7 — Introduction to Time Series Analysis (Reading Folder)

> **Due Sun Jun 21, 11:59 p.m. ET = Mon Jun 22, 12:59 PM KST** (grace window to Jun 24)
> **Captured 2026-06-21 live (Canvas Module Flow + all 4 Coursera lessons/readings via Chrome MCP).**

## The big picture: this is the HEAVIEST week of the term so far

Module 7 is light on *new* concept volume but heavy on *deliverables*. Three graded things land at once:
1. **Hands-On Lab 7** (Time Series, 100 pts) — small: run `Module7.ipynb` + add 2 code blocks
2. **Quiz 7: Time Series Analysis I** (100 pts)
3. **Project 1: Clustering for Global Insight** (100 pts, **20% of the whole course grade**) — this is the heavy one, and it's CLUSTERING not time series
4. Plus: finishing the 4 Coursera lessons + 3 Assess Your Learning quizzes unlocks the **Coursera Part 1 certificate** (required to pass the course)

**Triage:** the lab is ~1 hr (it mirrors Modules 3–6). The Project is the real lift — it's 20% and pulls together everything from the clustering block (K-Means, elbow method, hierarchical, dendrograms, linkage, scaling). Budget most of the time there.

## Module Flow (prescribed order from Canvas)
1. **Coursera Lesson 1** — Time Series Analysis (video 2m + reading)
2. **Coursera Lesson 2** — Components of Time Series (video 2m + reading)
3. **Coursera Lesson 3** — Visual Analytics of Time Series (video 4m + reading)
4. **Coursera Lesson 4** — Time Series Data Techniques (video 6m + reading)
5. **Canvas 7 — Hands-On Session Lab** (100 pts)
6. **Canvas 7 — Quiz: Time Series Analysis I** (100 pts)
7. **Canvas 7 — Project 1: Clustering for Global Insight** (100 pts)

**Coursera graded assessments:** 3 (Time Series Analysis / Visual Analytics / Time Series Data Techniques). Each ≥80%. Due Jun 22 12:59 PM KST.

## What Module 7 (time series) covers
The actual time-series content is conceptual and shallow — it's "Part I," intro level. The four ideas:
1. **What a time series is** — data at regular time intervals; the defining trait is **time-dependency** (observations correlated with time).
2. **Three components** — **trend** (long-term direction), **seasonality** (fixed-frequency recurring pattern), **randomness/noise** (residual). (Bonus: **cyclical** = predictable but NOT fixed-frequency, e.g. economic cycles.)
3. **Visual analytics** — seasonal plot, **lag plot** (value at `t` vs `t+1`), and the **ACF** (autocorrelation function). Know the ACF signatures: trend → slow decay from high positive; seasonality → peaks at the cycle interval; random → fluctuates around 0.
4. **Techniques** — **decomposition** (additive vs multiplicative vs STL) and **moving averages** (SMA vs EMA, order `m`, centered/double smoothing).

## The textbook reading
The Overview lists a "Textbook Reading" under Canvas content, but the Module Flow does NOT enumerate a specific chapter (unlike earlier modules). No standalone textbook page appeared in the module item list. **Action:** if Alex wants the textbook angle, check the Canvas "7 — Overview" page for an embedded link, or ask — otherwise the 4 Coursera lessons + readings fully cover the quiz. (This mirrors Module 6, which had no real textbook reading despite the boilerplate.)

## Files captured (in lectures/)
- `module07-time-series-analysis-coursera-transcript.md` — Lesson 1 (what TS is; visual vs quantitative)
- `module07-components-of-time-series-coursera-transcript.md` — Lesson 2 (trend/seasonality/randomness)
- `module07-visual-analytics-coursera-transcript.md` — Lesson 3 (seasonal/lag/ACF plots; additive vs multiplicative) ← quiz-dense
- `module07-data-techniques-coursera-transcript.md` — Lesson 4 (decomposition; moving averages) ← quiz-dense
- `module07-coursera-readings.md` — all 4 lesson readings, verbatim

In assignments/:
- `module07-canvas-pages.md` — Overview, Module Flow, **full Lab prompt + both code blocks**, **full Project 1 prompt + rubric**, Quiz note, Summary

## Still needed (DOWNLOADS — require Alex's go-ahead)
- **`Module7.ipynb`** — lab starter (Canvas → Lab page Step 1)
- **`Project1.ipynb`** — project starter (Canvas → Project 1 page)
- **Democracy Index CSV** — the project dataset (Canvas → Project 1 → Dataset section)
- **"Congratulations!" Coursera reading** — gates the Part 1 cert; grab when closing out Coursera

## Deprecation landmines in the lab (Rationale points)
Code Block #1 has TWO deprecated calls that double as the 40-pt Rationale opportunity:
- `use_line_collection=True` → **removed** in matplotlib ≥3.7 (will error). Drop the arg.
- `freq='M'` → deprecated in pandas ≥2.2 → use `freq='ME'`.
See `assignments/module07-canvas-pages.md` for the full writeup. This is the same spot-fix-and-explain move that scored 100/100 on Modules 3 & 4.
