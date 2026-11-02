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

## Root cause check (Alex asked: "did our research find this?") — YES, it did
- **Nested table + compound rules was in the research.** Fall 2021 final P2c `Order_Information(... Customer(...), Product(...) ...)` (on BOTH 2021 finals) and Lemahieu 6.2 `Flight(... passenger(...), pilot(...) ...)` (the professor's own Example 1). Their assumptions are written as compound sentences ("a flight can have multiple passengers and a passenger can do multiple flights"). The professor's Oct 28 session also named "super / candidate / primary keys and prime attributes" as a top type.
- **Specialization from a scenario + categorization + aggregation were in Practice Set 1** (B6 Riley Chen disjoint/overlapping + total/partial, B7 OWNER categorization, C1 SHOOT aggregation).
- **What went wrong (Claude's drill design, not Alex):**
  1. The runbook rewrote the assumptions into tidy shorthand ("Flights and passengers M:N", "Students and classes are M:N"), so Alex never had to decode the raw sentences. Only N8 DogTraining kept the real compound wording.
  2. N9 Flight and N10 Order_Information (the two closest matches) were in the runbook but never drilled. The final weekend went to keys, N3/N4/N8 and mapping M1-M5.
  3. Practice Set 1 Part B (specialization / categorization) was never drilled live in the final week.
- **CONFIRMED by Alex (Nov 2): Order_Information was ON the midterm.** We had flagged it "near certain" in `16-past-exam-practice.md` (P2c, key written) and `18-what-will-be-asked.md`, listed it as N10 in the runbook, and never drilled it. The single biggest miss of the prep.
- **Rule for the final:** drills use the source's raw assumption sentences, never pre-digested "X and Y are M:N". Drill every nested-table past-exam item cold.

## Blank answers (Alex, Nov 2)
- Some questions were left completely blank: "I just didn't know what to even write." Freeze, not lack of content.
- **Fix for the final:** a "when stuck, write this" box on cheat sheet page 1 so no question is ever blank (restate the rules as one-line arrows, flatten any inner table, name a key and say why, state assumptions). Plus timed cold drills on raw past-exam wording so the freeze happens in practice, not in the exam.
