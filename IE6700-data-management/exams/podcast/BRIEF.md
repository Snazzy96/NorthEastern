# DADS6700 Midterm Commute Podcast — shared brief

Alex listens to one episode per 20-minute drive (KST, to and from his day job). Audio is generated with ElevenLabs, so the script is the whole product. He has been slacking at home; the car is where this gets learned.

## The exam (verified on Canvas 2026-10-21)
- DADS6700 Data Management for Analytics midterm. Due Sun Nov 1 11:59 pm ET = Mon Nov 2 12:59 pm KST. 15% of grade.
- **Covers Modules 1–7 only. NO SQL.** Module 8 (SQL) is not on it. Never teach SQL.
- **8 written questions, 120 minutes, one attempt**, Respondus LockDown Browser + webcam, closed book, BUT **a two-page cheat sheet (two A4 sheets, both sides) is allowed.** "Write your answer clearly and with good organization."
- Professor's Practice Set 1 (`exams/midterm-practice-set1.md`) shows the style: read a diagram and answer questions about it, build an ER/EER from a business story, take positions (e.g., ternary vs three binaries, what EER can't express). More practice sets promised; the answer key isn't out yet.
- Module map: M1 fundamentals; M2 DBMS architecture + categorization; M3 design phases + ER model; M4 EER + UML; M5 organizational aspects (catalog/metadata, data quality, governance, roles); M6 relational model, keys, mapping ER/EER to relational; M7 normalization (anomalies, informal guidelines, functional dependencies, prime vs non-prime attributes, candidate keys from FDs, 1NF/2NF/3NF/BCNF) + EER mapping.
- Textbook: Lemahieu, vanden Broucke & Baesens, *Principles of Database Management* (2018). Use its terms.

## Ground truth sources (all under C:\Users\alexa\code\NorthEastern\IE6700-data-management\)
- `exams/midterm-prep/` — the prep kit: 01 ER/EER cheatsheet, 02 HomeRelay reference model, 03 Practice Set 1 worked key, 04 Modules 1–5 review (+ confusable pairs), 05 flashcards, 06 Modules 6–8 preview (ignore its SQL section), 07/08 practice exams.
- `lectures/faculty-connect/*.txt` — **the professor's own slides and AI summaries of his live sessions and office hours, weeks 2–6.** This is what HE emphasizes. Where the professor's framing differs from the prep kit, follow the professor and note it in your report.
- `lectures/module01..05/` — Coursera lesson notes.
- `readings/lemahieu-ch03-slides-EER-UML.pdf` — official chapter 3 slides.

## Non-negotiable accuracy rules
- **Cardinality is LOOK-ACROSS** in this course (verified on official slides 19 and 21): the min..max printed next to entity X tells you how many X one instance of the OTHER entity is related to. Slide 21: Room 0..N, BELONGS TO, 1..1 Hotel = a room belongs to exactly one hotel; a hotel has zero to N rooms. The spoken sentence is always "each [other entity] has [min to max] [this entity]." Weak entity: the 1..1 sits next to the OWNER. Say this convention explicitly whenever cardinality comes up. Alex got this backwards on HW1.
- Every definition must match the sources. If unsure and the sources don't settle it, leave it out. Wrong content is worse than none.
- Never invent numbers, quotes, or details of public events. Only well-documented events from before 2025.

## Who Alex is
Non-CS background, smart, blunt, swears, hates fluff and "great question!" energy. Day job: Target List Manager / imagery analyst (contractor) at USFK J25 Targeting; he built a ~50-query Power Query ETL pipeline integrating target records (MIDB) and other enterprise sources with geospatial enrichment into a dashboard; maintains target records. Knows Power Query and data wrangling cold, SQL basics only. Side startup: HomeRelay / Landlord-Relay, a maintenance-request app: landlords, properties, units, tenants, leases, vendors, work-order tickets, messages. **Vendors are stored per landlord on purpose** (landlord-scoped dispatch); never call that a mistake. Lives in Korea.
- Work references stay at resume level: target lists, target records, multiple source systems, duplicate/conflicting records, a Power Query pipeline standing in for a database, dashboards. Never invent operational or classified detail; never describe real targets, locations, or operations.

## Style: long-form, Joe Rogan-esque (inspired by, not an impersonation; never mention Rogan or any real host)
- Two speakers. **SAM** = the host: curious, blunt everyman, asks the dumb question out loud, "hold on, back up," "that's wild," riffs, mild swearing is fine (damn, hell, shit — sparingly), relates things to his own life. **MAYA** = the guest expert: knows this cold, loves it, tells stories, goes on short tangents that always come back to the point, explains intuition first then the exact textbook term.
- SAM sometimes restates things wrong in his own words so MAYA corrects him. That's how exam traps get taught.
- Loose and conversational, but the content density is real: a 20-minute episode should leave Alex able to answer exam questions on its topic.
- Written for the EAR: short sentences, no symbols, no parentheses, no bullet lists, no abbreviations a voice would mangle (say "foreign key", "one to many", "zero to N", "B C N F" spelled with spaces, "third normal form"). Never read code. No more than 4 items in one breath. Repeat key definitions twice, different words. Signpost ("three things here").
- Diagrams don't exist in audio: describe them as sentences. Teach him to SAY a diagram out loud ("each landlord owns zero to N properties; each property is owned by exactly one landlord").
- Real-world ties: HomeRelay, his J25 data work (resume level), and well-documented public events (e.g., Equifax 2017, Southwest Airlines Dec 2022 meltdown, UK Post Office Horizon scandal, Knight Capital 2012, Healthcare.gov 2013 launch, Y2K). 4–6 per episode, short, and each one has to actually illuminate the concept. Don't use the same event in two episodes — the episode prompt assigns which you may use.
- Optional ElevenLabs v3 audio tags, sparingly (max ~1 per 300 words), inline at the start of a turn: [laughs], [chuckles], [sighs], [excited], [curious], [whispers]. Nothing else in square brackets except the [PAUSE] line below.

## Structure (every episode)
1. Cold open, ~1 minute: a story that makes the topic matter.
2. Quick "here's what's on the exam from this topic" (one or two lines).
3. The meat: concepts, intuition then exact term, with ties and tangents.
4. "Exam traps" stretch: the confusions the exam will test, done as SAM getting them wrong and MAYA fixing them.
5. "Cheat sheet" moment: MAYA tells him the 3–5 lines from this episode worth writing on his two-page cheat sheet.
6. Rapid-fire quiz: 5 questions, written-exam style (some "explain why", some "which of these"). Format: MAYA asks, then a `[PAUSE]` line, then SAM takes a swing at it (sometimes wrong), then MAYA gives the right answer and the one-sentence why.
7. 30-second wrap and sign-off with the episode number ("That's episode N of 8").

## Format (a parser reads this — follow exactly)
- Plain text file. Every non-empty line is exactly one of: `SAM: text`, `MAYA: text`, `[PAUSE]`, or a `#` comment. First line: `# Episode N: Title`.
- Turns mostly 1–4 sentences; MAYA can run 6–8 sentences when explaining, max ~120 words per turn.
- **Length: 3,000–3,300 spoken words** (≈20 minutes). Check with a word count before finishing.

## Report back (keep it short)
Word count; the real-world ties used; any place the professor's slides/summaries differed from the prep kit and which you followed; anything you left out because the sources were ambiguous.
