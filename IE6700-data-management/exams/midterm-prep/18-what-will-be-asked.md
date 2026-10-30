# What the midterm will most likely ask: synthesis of all research (2026-10-30)

**Why there's no old midterm to look at:** IE 6700 (2020-2022) had no midterm, just quizzes and a final. One first shows up in 2023, and Dinesh's online DADS 6700 version is newer still. So the evidence comes from five places:
- (a) his own practice materials: Practice Set 1 plus its official key, the 8 normalization examples, and his session summaries
- (b) the IE 6700 finals of Fall 2021, Spring 2022 and Summer 2021, which use the **identical instruction block** our midterm uses
- (c) the original instructor's "Midterm Review" deck and a student's 2025 midterm cheat sheet (titles and snippets only)
- (d) the textbook's own review questions and exercises
- (e) no student discussion of this course exists on Reddit, RateMyProfessors or YouTube

Format we know: 8 written questions, 100 points, 120 minutes, Modules 1-7, no SQL.

> **Update (Oct 28 sessions, read 2026-10-30): the professor said no MCQs, typed answers, no drawing, UML very low priority. A new top type is "identify super/candidate/primary keys and prime attributes". The ranking below is superseded by `19-drill-runbook.md`; use that file to study.**

## Ranked question types (how likely, what it looks like, where to practice)

| # | Type | Likelihood | Looks like | Practice here |
|---|---|---|---|---|
| 1 | **Normalization to 3NF / BCNF / 4NF** | Near certain, probably 2 questions | Schema plus assumptions, or a **data table with sample rows**. "Determine the normal form; if not 4NF, convert." Includes one unnormalized relation (the 13-point type) and a BCNF trap. | `17` (his 8 examples, his template), `16` P2a-c, book 6.1E and 6.2E, `12` C-section |
| 2 | **Map ER/EER to tables + which cardinalities survive** | Near certain | Diagram with min..max, then "map, clearly indicate PK/FK, NOT NULL / NULL ALLOWED", then "which cardinalities are/aren't supported". Was 25/100 on the Fall 2021 final. | `16` P1 (book 6.11), book 6.3E-6.5E (keys in repo), `12` E1, cheat sheet mapping table |
| 3 | **Read a given ER/EER model** | Very likely | Like his Practice Set 1 Parts A and D: what does this 0..N mean, is X weak, yes/no plus the deciding part of the diagram, find the mismatches with the business story | `03` (reconciled against his key), `01`, `13` mock C |
| 4 | **Build or judge a model from a short story** | Likely | Practice Set 1 Parts B and C: attribute vs entity, where a relationship attribute goes, specialization constraints, categorization, ternary vs binaries, pick Figure 1 or 2 and defend it | `03`, book 3.1E and 3.5E (most compact), `02` |
| 5 | **"What can't the EER / relational model enforce?"** | Very likely, often a sub-part | Answer in the book's buckets: **temporal**, **consistency across relationship types**, **integrity rules/domains**, **behavior** | `16` (bucket list), book 6.3E-6.5E solutions, Sober p211 |
| 6 | **UML reading** | Likely | Spring 2022 final used the **book's Sober UML (Fig 3.45)** verbatim; Summer 2021 used the **book's HR UML**. Count classes, name the association class, any qualified associations, specializations plus their constraints, then map to tables. | `16` S2 (HR UML, book Fig 3.40, keyed), book Fig 3.45 (9 classes, INVOLVED association class, no qualified associations), `03` C-section |
| 7 | **Ternary to binaries plus weak entity** | Possible | Summer 2021 final P1: remodel a ternary BOOKING (tourist/hotel/agency) "with only binary relationship types... using a weak entity type", with cardinalities | `16` S1 (keyed), `03` B5, cheat sheet ternary section. **Trap:** three plain binaries can NOT always replace a ternary. You need the weak entity in the middle. |
| 8 | **Short-answer theory (Modules 1, 2, 4)** | Likely 1-2 questions | Three-layer architecture plus data independence (the original instructor's midterm review deck opens on this), DBMS components, the four relational constraints, the three anomalies, data quality dimensions and the TDQM cycle, governance frameworks, data roles | `04`, `05` flashcards, `17` section 3, book review questions below |

## The book's multiple-choice review questions: official answers (from pdbmbook.com/quiz)
Use these as quick concept checks. The quiz at https://www.pdbmbook.com/quiz is free and shows the answer after each question.
- Ch1: 1.1 d, 1.2 b, 1.3 c, 1.4 b, 1.5 a, 1.6 a, 1.7 b, 1.8 b, 1.9 a, 1.10 d, 1.11 c, 1.12 b
- Ch2: 2.1 b, 2.2 a, 2.3 a, 2.4 a, 2.5 d, 2.6 d, 2.7 b, 2.8 d, 2.9 b, 2.10 c, 2.11 b, 2.12 d, 2.13 c, 2.14 a
- Ch3: 3.1 c, 3.2 d, 3.3 a, 3.4 b, 3.5 b, 3.6 b, 3.7 b, 3.8 b, 3.9 d, 3.10 d, 3.11 c, 3.12 d, 3.13 d, 3.14 a, 3.15 b
- Ch4: 4.1 d, 4.2 c, 4.3 a, 4.4 d, 4.5 c
- Ch6: 6.1 b, 6.2 d, 6.3 b, 6.4 d, **6.5 b (printed book; the online quiz version differs)**, 6.6 b, 6.7 a, 6.8 b, 6.9 c, 6.10 d, 6.11 a
- The ones most likely to trip him up: 1.9-1.11 (data independence), 2.7-2.8 (which manager does what), 3.4-3.5 (weak vs existence-dependent), 3.12 (protected = visible to subclasses), 3.15 (OCL is declarative), 6.1 and 6.5 (reading NULL rules), 6.4 (counting rows).

## Traps seen in old quiz snippets
- "Referential integrity says a PK can't be NULL" is wrong. That's **entity integrity**.
- "Three binaries can always replace a ternary" is wrong (Lemahieu). It needs a weak entity, and some ternary semantics are lost anyway.

## Two days to go: priority order
1. **Fri:** normalization. Do his 8 examples blind using his template, then `16` P2c (the 13-pointer), then 6.1E. Spend 20 min on the 4 constraints and 3 anomalies.
2. **Sat:** mapping (`16` P1, then 6.5E from the diagram), then Sober EER and UML cold (Fig 3.44/3.45: count, association class, specializations, what's lost), then one ternary-to-weak-entity drill, then Practice Set 1 Parts A and D timed. Final pass on the cheat sheet, then **print it**.
3. **Sun:** 45 min of book review-question MC for Ch 1, 2 and 4 (theory refresh), then take the exam.

## Optional unlocks (Course Hero)
- ~~Summer 2 2021 final~~: unlocked 2026-10-30 (questions only, no solutions). Our keys are in `16` S1-S3. Its Order_Information question repeats the Fall 2021 one, so that type is near certain.
- "Exam Revision 4 Solution(1).pdf" (IE 6700, a hand-drawn EER, 18 views): unknown content.
- "IE 6700 Lecture PPT - Midterm Review.pdf" (CollegeSidekick 7616952): the original instructor's 12-page midterm review. May need a separate account.
