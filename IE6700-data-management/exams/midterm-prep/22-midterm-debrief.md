# 6700 Midterm Debrief (taken Mon Nov 2, 2026, library)

Alex's read straight after: "bombed, maybe 10/100". Grade not posted yet. Treat that as a post-exam estimate, not the score.

## What the exam looked like (from Alex, same day, partial recall)
- **Functional dependency rules were COMPOUND.** Several rules per sentence, e.g. "a student can have multiple interviews per day, but an interview occurs at one specific date / time." Our drills only used one clean rule per sentence. This was the main thing that threw him.
- **A specialization question built from a table** (decide/describe specialization from tabular or text data).
- **Another question used a term he couldn't recall** (possibly categorization / generalization / aggregation; confirm when the exam is released or graded).
- **A "table within a table" question** (nested / repeating group in EER-style text, i.e. an unnormalized relation) asking for **all prime attributes**, with complex rules.

## Gaps this exposes (fix for the final, Dec 18)
1. **Compound rule parsing.** Cut each sentence at "but / and / while / although" → one clause = one rule → find the counting word ("one / specific" = arrow; "multiple / many / several" = no arrow + sentence; the "many" clause also tells you which column sets are NOT keys). State assumptions in writing.
2. **Nested tables → keys.** Flatten first (1NF: inner list gets the outer key), THEN find candidate keys and prime attributes on each flattened table.
3. **Specialization from data**, not just from a drawn diagram: decide disjoint/overlapping and total/partial from rows or text.
4. Drill material must use exam-realistic, multi-clause wording, not textbook one-liners.

## To do
- [ ] When Alex is ready: walk all 8 questions while still fresh, add them here.
- [ ] When graded: record score + grader comments here and in progress.md.
- [ ] Cheat sheet v3 for the final: add a "messy rules" parsing box to F1 step 1.
