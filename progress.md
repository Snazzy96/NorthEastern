# Progress

## Current Term
**Summer 2026** — DADS6400 (Foundations for Data Analytics)
- Course officially started Wed Apr 29; Module 1 ran May 6–10; Module 2 ran May 11–17.

## What's Due This Week (Module 3 — Modern Data Structures & Data Wrangling — due Sun May 24, 11:59 p.m. ET = Mon May 25, 12:59 PM KST)

**Scope confirmed from Canvas Module Flow on 2026-05-23:** McKinney Ch 5, 6, 7, 8, 10 + Coursera Lessons 1/2/3 (DataFrames / Data Cleaning / Data Aggregation) + Canvas lab + Canvas quiz.

**Coursera (Foundations for Data Analytics Part 1 — Module 3):**
- [x] Lesson 1 — Intro to DataFrames *(reading + 9 min video)*
- [x] Lesson 2 — Data Cleaning and Transformation *(reading + 5 min video)*
- [x] Lesson 3 — Data Aggregation *(reading + 4 min video)*
- [ ] **Lesson 1 quiz — Assess Your Learning: DataFrames** *(50% on first attempt; needs retake to ≥80%)*
- [ ] **Lesson 3 quiz — Assess Your Learning: Data Cleaning, Transformation and Aggregation**

**Canvas (DADS6400):**
- [x] **3 — Overview** *(marked done)*
- [x] **3 — Module Flow** *(marked done — read 2026-05-23)*
- [ ] **3 — Hands-On Session Lab** *(100 pts — Module3.ipynb + sample_data.csv from Canvas; 3 required code blocks: dict→DataFrame+describe, isna+fillna(mean), pd.merge inner)*
- [ ] **3 — Quiz** *(100 pts)*
- [ ] **3 — Summary** *(mark done)*

**McKinney chapter learning progress (with tutor):**
- [x] **Ch 5** — Getting Started with pandas (Series, DataFrame, loc/iloc, boolean indexing, alignment, .describe, .value_counts, .unique, .isin, column aggregates, axis=)
- [ ] **Ch 6** — Data Loading (~20 min, mostly read_csv parameters)
- [ ] **Ch 7** — Data Cleaning (missing data, drop_duplicates, pd.cut, pd.get_dummies, str methods) — REQUIRED for lab Block #2
- [ ] **Ch 8** — Joins/Reshape (pd.merge 4 join types, concat, pivot, melt) — REQUIRED for lab Block #3
- [ ] **Ch 10** — Groupby/Aggregation (groupby, agg, pivot_table, transform)

## Upcoming Major Deadlines
- **Sun May 24** — Module 3 (Modern Data Structures & Data Wrangling)
- **Sun May 31** — Module 4 (Exploratory Data Analysis)
- **Sun Jun 7** — Module 5 (Clustering Intro)
- **Sun Jun 14** — Module 6 (Clustering Algorithms)
- **Sun Jun 21** — Module 7 + Project 1 (Clustering for Global Insight) + Coursera Part 1 certificate
- **Sun Jul 5** — Project 2 (Time Series Feature Extraction)
- **Sun Jul 26** — Project 3 (Keyword Co-Occurrence Networks) + Coursera Part 2 certificate
- **Sun Aug 9** — Final assignment (Expected Values & Variance)
- **Sun Aug 16** — End of Course Survey

## Live Sessions (KST conversions — Alex is in Korea, async learner)
| Session | KST | Status |
|---|---|---|
| Classroom Connect | Thu 8–9 a.m. | Skip (work) — catch the recording |
| Faculty OH | Thu 9–10 a.m. | Skip (work) |
| TA OH (Venkata) | Fri 7–8 a.m. | Skip (work) |
| TA OH (Swetha) | **Sat 9–10 a.m.** | Optional — only viable live session |

## Done

### Module 1 — Introduction to Python (May 6–10) ✅ COMPLETE
- Academic Integrity Attestation (1 pt, scored 1.0)
- Course Tools: Anaconda & Jupyter Notebook (1 pt, submitted)
- Meet Your Fellow Learners discussion (contributed)
- Welcome Info / Navigating Course / Module Flow / Overview / Summary (all marked done)
- 1 — Hands-On Session Lab (100 pts, submitted Houston.Module1.ipynb)
- 1 — Quiz: Introduction to Python (100 pts, submitted — verified all 10 answers correct via AI)
- Coursera Quiz 1: Python Fundamentals (100%)
- Coursera Quiz 2: Control Structures (done)

### Module 2 — Data Structures (May 11–17) ✅ COMPLETE
- McKinney Ch 3 & 4 covered conceptually (lists/tuples/dicts/sets/comprehensions/functions, partial NumPy)
- Coursera Lesson 1 (List/Tuples/Arrays) — video + reading
- Coursera Lesson 2 (Dictionaries/Sets) — video + reading
- Coursera Module 2 graded assignment (Lists, Tuples, Arrays & Dictionaries)
- 2 — Overview / Module Flow / Summary marked done
- 2 — Hands-On Session Lab: **97/100** (Code 50/50, Rationale 38/40, Additional Examples 9/10). Grader (Swetha) wanted more depth on rationale comments + more than one additional example.
- 2 — Quiz: Data Structures (100 pts — verified answers via AI before submit; would have missed 3 cold)

## Topics to Revisit
*(carry into future cumulative quizzes — ~30% review of past concepts)*

- **String immutability** — `.upper()` returns new string, doesn't mutate. Generalizes to all immutable types.
- **`=` vs `==`** — assignment vs equality. #1 beginner Python error.
- **Escape characters** (`\\`, `\'`, `\"`, `\n`) — wasn't covered in assigned material but appears on tests.
- **Floor division `//`** — returns largest integer ≤ result; `/` always returns float in Python 3.
- **`range(N)` exclusivity** — produces 0 through N-1. Got this wrong on Canvas Quiz 1 (picked 4 for `range(3)`, correct was 3). KEY REVIEW TARGET.
- **Slice exclusivity** — `s[0:3]` returns indices 0, 1, 2.
- **Aliasing trap** — `b = a` on a mutable thing makes `b` point to same object as `a`; modifying one modifies the other. Use `.copy()` if you want separation. Extra relevant for NumPy in Module 3+ since NumPy slices are views (not copies).
- **Syntax error on `5 = x`** — assignment target must be a name, not a literal. Got this wrong on Canvas Quiz 1 (picked `x: 5`, which is actually valid type annotation syntax). KEY REVIEW TARGET.
- **`break` vs `continue`** — break exits whole loop; continue skips one iteration.
- **`.shallow()` doesn't exist** — shallow vs deep is the TYPE of copy, not the method name. List copy method is just `.copy()`. Deep copy requires `import copy; copy.deepcopy(x)`. Missed on Module 2 Canvas Quiz.
- **`.add()` vs `.append()`** — Sets use `.add()`, lists use `.append()`, dicts use `d[key] = value`. Same operation conceptually, different names because of how the collection is structured. Missed on Module 2 Canvas Quiz.
- **Dict keys must be hashable = immutable** — only str/int/float/tuple-of-hashables can be keys. Lists/sets/dicts are mutable → NOT hashable → can't be keys. Missed on Module 2 Canvas Quiz.
- **Trailing-comma single-item tuple** — `(item,)` is a tuple, `(item)` is just parens around a value. Showed up on Module 2 quiz.
- **NumPy not yet taught in depth** — covered conceptually (vectorization, array creation, shape/dtype, basic indexing) but Module 2 lab/quiz didn't require it. Re-encounter in Module 3 (pandas builds on NumPy) — make sure boolean indexing and `np.where` get full attention when pandas filtering arrives.
- **Hands-On Lab grading pattern (from Module 2 — Swetha)** — for full marks: (1) include **2+ additional examples**, not just one (rubric says "examples" plural); (2) comments must explain *why*, not just *what* — the dict `.pop()` comment ("Removes the 'age' key AND stores its value in a new variable") was held up as the gold standard. Apply this to every Hands-On Lab going forward.

## Last Session
**2026-05-23 (evening KST, break)** — Long session. Module 2 lab grade in (97/100). Built full Module 3 teaching outline from McKinney Ch 5/6/7/8/10. Captured all three Coursera Lesson transcripts + readings into `lectures/`. Saved Module 3 lab into `assignments/`. Started McKinney Ch 5 tutoring — Alex now owns: Series basics, label-vs-position lookup, `.loc`/`.iloc` (inclusive vs exclusive), boolean indexing, **data alignment by label**, DataFrame creation, single-bracket-string vs list-of-strings (Series vs DataFrame), `.loc[row, col]` wrapped-vs-bare dimension rule, boolean filter + column subset, `.describe()`, `.value_counts()`, `.unique()`, `.isin()`, column aggregates, `axis=` concept. Coursera Lesson 1 quiz attempted, got 50% (questions 2 & 3 — column-term distractors + pandas primary structures) — needs retake. Module 3 path: finish Ch 6 (light), Ch 7, Ch 8, Ch 10 with tutor → lab → quiz. Lab heavily uses Ch 7 (`fillna`) + Ch 8 (`pd.merge` with `how='inner'`), so cover those BEFORE writing rationale comments.

**2026-05-23** — Module 2 Lab grade in: **97/100** (Code 50/50, Rationale 38/40, Additional Examples 9/10). Two lessons banked for Module 3+ Hands-On Labs: (1) always include 2+ additional examples, (2) every comment must answer *why* not just *what*.

**2026-05-17 → 2026-05-20** — Closed out Module 2. Coursera Lesson 1 + 2 transcripts captured into `lectures/`, Coursera readings + Canvas pages saved into the repo. Hands-On Lab built incrementally in JupyterLab (4 required code blocks + PPAP bonus tuple/unpacking/slicing example) — multiple comment-revision rounds before submission to satisfy the 40-pt Rationale rubric. Canvas Quiz: Alex would have missed 3 cold (.shallow() method, .add() vs .append(), set as dict key) — verified with AI, submitted 100. Module Flow / Overview / Summary marked done. Discovered key pattern: Alex's preferred concept-check format is multiple-choice with distractors (saved as feedback memory) — not write-from-scratch. NumPy still needs proper teaching when Module 3 pandas work surfaces it.
