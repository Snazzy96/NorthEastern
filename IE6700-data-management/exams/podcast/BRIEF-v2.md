# DADS6700 Midterm Podcast v2: beginner rewrite brief (2026-10-26)

Read `BRIEF.md` first for the exam facts, the ground-truth sources, accuracy rules, who Alex is, and the script format. **This file overrides BRIEF.md wherever they differ.**

## Why v2 exists (Alex's own words after listening to episode 1)
- "Saying a phrase once and then using the acronym the rest of the time killed me, bc I kept forgetting what the words were."
- "It got heavy quickly, especially when it got to layers in episode 1, and the next section after that, it started losing me. We gotta break this down, even if it means longer episodes."
- "The HomeRelay references went over my head bc I'm not deep in that system, but I liked the real world examples. The work examples were also nice."
- The pacing felt rushed ("punctuation wasn't really there").

## Source of truth for content
The current v1 script for your episode (`scripts/epNN-*.txt`) was just corrected against the audited cheat sheet (commit 4f63b5a). Treat its FACTS as correct, and keep every fact, definition, exam trap and quiz point it has. You are re-teaching the same material more slowly, not changing what's true. If you add a fact that isn't in the v1 script, check it in `exams/midterm-prep/15-tutor-index.md`, `AUDIT-2026-10-25.md`, or the book text `readings/lemahieu-ch0{1,2,3,4,6}-text.txt` (pages marked `=== pdf pNNN ===`). If you can't confirm it, leave it out.

## What changes
1. **Acronyms, every single time.** Say the full term and then the spaced letters EVERY time: "the database management system, the D B M S". Never use the letters alone, never use a bare pronoun-acronym ("it" is fine). Same for E R, E E R, U M L, B C N F, D M L, D D L, O C L, O L T P, O L A P and so on. Exceptions: I D, NULL, product names (MySQL, SQL Server, Oracle).
2. **Beginner pace. One idea at a time.** Alex is smart but not technical. For every concept:
   - Plain-words version first, with an everyday analogy (kitchen, restaurant, library, post office, phone contacts, spreadsheets he's used, a car, a gym).
   - Then the exact textbook term, said slowly, and SAM repeats it back in his own words.
   - Then one concrete example.
   - Then a 1-2 line "so far" recap before moving on.
   Never introduce more than one new term per MAYA turn. Never stack 3+ new terms in a row. If a section has a list (the three layers, the five file problems, the components), take each item as its own mini-section with its own analogy, then do a recap that lists them all.
3. **Recaps.** After each major section, SAM or MAYA recaps everything so far in plain words ("Okay, so far: one... two... three..."). End each part with a full recap.
4. **SAM is a real beginner.** He says "wait, I'm lost" or "say that again slower" when a new idea lands, and MAYA re-explains with a different analogy. That's the point where Alex would get lost, so the show slows down there.
5. **Examples.** Mostly everyday life and well-documented public events (pre-2025, details you're sure of), plus Alex's work (resume level only: target lists and target records, many source systems, duplicate and conflicting records, a ~50-query Power Query pipeline standing in for a database, dashboards, building tools on top of the data). Work examples are double value, they're also job-interview talking points, so 1-2 per part, framed like "this is how you'd explain it in an interview". **HomeRelay: at most one brief mention per part, and only with everyday words (landlord, apartment, tenant, repair request). Never rely on HomeRelay's data model to explain anything.**
6. **Pacing in the text.** Short sentences. One sentence per line inside a turn is handled by the builder, so just keep sentences short (under ~18 words) and use commas where a speaker would breathe. No audio tags in square brackets at all (no [laughs]); the only bracket line allowed is `[PAUSE]`.
7. **Length.** Episodes that the prompt says to split become two parts, A and B, each its own file and its own complete show (cold open, recap of the previous part at the start of part B, quiz, wrap). Each part: **2,800-3,600 spoken words**. Unsplit episodes: 3,200-4,000 words. Longer is fine if it's slower, not denser.
8. **Keep from v1:** the two hosts SAM and MAYA, the structure (cold open, exam relevance, meat, exam traps, cheat-sheet lines, 5-question quiz with `[PAUSE]`, wrap), mild swearing is fine, MAYA corrects SAM's wrong restatements. Sign-off says "That's part N of 12" using the part number your prompt gives.
9. Ear-only: no symbols, no parentheses, no bullet lists, no em dashes, no en dashes, no semicolons. Contractions are good.

## Output
Write to `scripts-v2/` with the exact filenames your prompt gives. First line `# Part N: Title`. Then run `python build_episode.py scripts-v2/<file> NUL` (DRY RUN, never `--go`) to check the format parses, and count words.

## Report (short)
Per file: word count, the dry-run character count, the examples used (public events + work), and any fact you weren't sure of and left out.
