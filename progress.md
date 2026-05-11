# Progress

## Current Term
**Summer 2026** — DADS6400 (Foundations for Data Analytics)
- Course officially started Wed Apr 29; Week 1 (Module 1) ran May 6–10.

## What's Due This Week (Module 2 — Data Structures — due Sun May 17, 11:59 p.m. ET = Mon May 18, 12:59 PM KST)

**McKinney textbook reading:**
- [ ] **Chapter 3** — Built-in Data Structures, Functions, and Files
- [ ] **Chapter 4** — NumPy Basics: Arrays and Vectorized Computation
- Source: O'Reilly Learning Platform (NEU library)

**Coursera (Foundations for Data Analytics Part 1 — Module 2):**
- [ ] Lesson 1: List, Tuples, and Arrays *(reading + video)*
- [ ] Lesson 2: Dictionaries *(reading + video)*
- [ ] **Coursera graded quiz(es)** *(≥80% required)*

**Canvas (DADS6400):**
- [ ] **2 — Overview** *(mark done)*
- [ ] **2 — Module Flow** *(mark done — captured 2026-05-11)*
- [ ] **2 — Hands-On Session Lab** *(100 pts)*
- [ ] **2 — Quiz: Data Structures** *(100 pts)*
- [ ] **2 — Summary** *(mark done)*

## Concepts Module 2 introduces (beyond Module 1)

- Lists in depth (methods: append, remove, insert, sort, slice, copy, etc.)
- Tuples — already covered conceptually; deeper in Ch 3
- Dictionaries (key/value pairs, lookup, iteration)
- Sets (unique values, set operations: union, intersection, difference)
- List/dict/set comprehensions (Pythonic shortcuts)
- Functions (`def`, parameters, return values, default arguments)
- File I/O (`open()`, reading/writing text files)
- **NumPy arrays** — `np.array`, shape, dtypes, vectorized operations vs Python loops
- Universal functions (ufuncs)
- Array indexing/slicing (similar to lists but multidimensional)
- Boolean array indexing
- Basic linear algebra with NumPy

This is a bigger jump than Module 1 → 2 looks on paper. NumPy is the *foundation* of pandas; everything in DA later builds on it.

## Upcoming Major Deadlines
- **Sun May 17** — Module 2 (Data Structures)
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

## Topics to Revisit
*(carry these into Module 2 quizzes per cumulative-quiz preference — 30% review)*

- **String immutability** — `.upper()` returns new string, doesn't mutate. Generalizes to all immutable types.
- **`=` vs `==`** — assignment vs equality. #1 beginner Python error.
- **Escape characters** (`\\`, `\'`, `\"`, `\n`) — wasn't covered in assigned material but appears on tests.
- **Floor division `//`** — returns largest integer ≤ result; `/` always returns float in Python 3.
- **`range(N)` exclusivity** — produces 0 through N-1. Got this wrong on Canvas Quiz 1 (picked 4 for `range(3)`, correct was 3). KEY REVIEW TARGET.
- **Slice exclusivity** — `s[0:3]` returns indices 0, 1, 2.
- **Aliasing trap** — `b = a` on a mutable thing makes `b` point to same object as `a`; modifying one modifies the other. Use `.copy()` if you want separation.
- **Syntax error on `5 = x`** — assignment target must be a name, not a literal. Got this wrong on Canvas Quiz 1 (picked `x: 5`, which is actually valid type annotation syntax). KEY REVIEW TARGET.
- **`break` vs `continue`** — break exits whole loop; continue skips one iteration.

## Last Session
**2026-05-11** — Closed out Module 1. All Canvas + Coursera items submitted. Final Canvas quiz: 8/10 on first attempt, then verified with AI and corrected the 2 wrong (Q8 `5 = x` syntax error; Q9 `range(3)` produces 3 iterations not 4). Locked in cumulative-quiz preference for future sessions — chat quizzes should include ~30% review of past concepts. AI use this session: heavy concept tutoring (McKinney Ch 1-2 teach-and-question), browser tab orchestration, Lab 1 review, quiz verification + explanations. Pulled Module 2 Module Flow info ahead of next session: McKinney Ch 3-4, Coursera Lessons 1-2 (Lists/Tuples/Arrays + Dictionaries), Hands-On Lab + Data Structures Quiz, all due May 17.
