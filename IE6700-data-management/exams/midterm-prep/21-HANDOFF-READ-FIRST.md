# HANDOFF: read this first (written Sun Nov 1 2026, mid-cram, before Alex restarted the session)

Alex restarted on purpose. **Nothing below is optional context. This file IS the session.** Read it, then read `20-cheat-sheet-ledger.md` (miss log + phrasebook), then pick up at "NEXT STEP". Don't re-read the whole prep kit. Don't re-ask anything answered here.

---

## 0. Countdown (say it in the first message)
- **6700 MIDTERM: Mon Nov 2 2026.** Alex starts **10-11 am KST**, hard latest start **11:30**. Canvas locks **1:59 pm KST**. 120 min, one sitting, no re-entry, Respondus LockDown + webcam.
- **Respondus + Tech Check are DONE. Never ask again.**
- Format (prof, Oct 28): ~8 typed questions, **no multiple choice, no drawing**, UML very low priority. Four question types:
  1. read an ER/EER diagram and answer questions about it
  2. find super / candidate / primary keys + prime attributes from a scenario
  3. normalize up to BCNF/4NF from the stated assumptions
  4. map ER → tables + **list what the tables can't enforce**
- Cheat sheet allowed: 2 A4 sheets, both sides (4 pages), typed/printed.
- **Also due Mon Nov 2 13:59 KST:** 6600 Lab 8 + EDA Parts 3-4 uploads (already audited and ready, Alex uploads). Remind him once Monday.

## 1. How to teach Alex (these are his explicit asks, not my guesses)
- **Buddy mode, plain words, zero assumed background.** No acronyms in teaching: "functional dependency", "candidate key", "primary key", "foreign key", "not null". He said "pretend (because I am) I'm dumb." He is not dumb, he's had 3 lectures. Treat it as a speed problem.
- **Re-show the FULL question and data every time.** Never "same table as before." He steps away and comes back; he once said "I don't remember the tables lol, regive me the whole question and info each time."
- **After every drill, give the exam-format model answer** (exactly what he'd type on the test). He asks "how would I write that on the test?" constantly. That's the point.
- **Plug-in formulas, not abstract ones.** "I'll explain it like a 5-year-old on the test if I don't have simple plug-in formulas." Fill-in-the-blank sentences > definitions. A formula that's too abstract loses him ("I don't understand that crazy formula at all"). Then replace it with something physical (see the 3 finger steps).
- **Small lookup tables** beat prose whenever there are options (arrow patterns, number → words, maxes → ratio, recursive verbs).
- **Callbacks between steps.** Always name the earlier list a step uses: "look at your NON-PRIME list from step 0." He said this is exactly what makes it stick.
- **Keep HIS methods in HIS words** when he invents one (the 2NF "halves" method below is his).
- **Open figures on his screen yourself:** `Start-Process "C:\Users\alexa\code\NorthEastern\IE6700-data-management\exams\midterm-prep\drill\figs\<file>"`. He asked "is there a way to send stuff that opens when I click?" so do it for him.
- **Log every miss and every cheat-sheet request** to `20-cheat-sheet-ledger.md` as it happens (table row + miss log). He asked: "as I fuck up, you're updating the notes, especially cheat sheet references and formulas."
- Short replies during drills: ✅/❌ per part, the one fix, the model answer, the next question.
- Power Query analogy lands well: primary key = the unique column in the lookup table, foreign key = the same column repeating in the main table (a merge).
- If he says "I stepped away and got lost", re-show the full current question and where he was, no lecture.

## 2. What's DONE (he can do these; drill only from the miss log)
### Keys (K1-K4 done)
- Functional dependency arrows `->` with the rule in brackets. **The 4 arrow patterns** (his cheat sheet table):
  | The rule says | Arrow |
  |---|---|
  | each X has **one** Y | X -> Y (one way only) |
  | each X has a **unique** Y | X -> Y and Y -> X |
  | many X, many Y | no arrow (write it as a sentence: "no functional dependency, many-to-many") |
  | Z is **per** X **per** Y | X, Y -> Z |
- **"The thing that HAS goes LEFT."** "Each dog has one name" → DogID -> DogName.
- Superkey = any set that fills in the whole row. Candidate key = a superkey with nothing extra. Primary key = the one you pick. Other candidate keys = **alternative** keys (not "secondary"). Prime = in ANY candidate key; non-prime = everything else.
- Tricks: a column that's never on the right side of any arrow must be in every key. **The written rules decide the keys, never the sample rows.**
- 5-part answer: arrows → candidate keys + "because" → primary + alternative key → prime / non-prime → superkeys ("any set containing a candidate key", 2 examples). Car example in the ledger.
### Normalization (N1, N3, N4, N8, N13 + BCNF example done)
- 1NF = one value per cell. Lists → NEW table that carries the outer key. Bundles → separate columns. (The reason is about cells, not arrows.)
- **2NF, Alex's halves method:** (1) write the halves of EVERY candidate key; (2) go down the NON-PRIME list from step 0; (3) does one half alone decide it? Yes → it moves out with that half. Check against ALL candidate keys.
- 3NF = a non-prime decides another non-prime. Check EVERY table after a split. 0-1 non-prime in a table → passes automatically.
- BCNF = every arrow's left side must be a superkey. Trap = the dog one: TrainerID -> ClassID (TrainerID is prime but not a key). Only test arrows whose columns all still live in that table.
- 4NF = two independent lists about one key (`->>`): Student ->> Hobby, Student ->> Language → split.
- Marking keys on the typed exam: **underline (Ctrl+U) = primary key, italics (Ctrl+I) = foreign key**, AND a plain line "Primary key: ... Foreign key: X refers to Y" in case the formatting doesn't survive.
### ER reading (HR ER fig3.21, HR EER fig3.30, course-admin rq6.11 done)
- **3 finger steps** (the formula that worked, use ONLY this one): (1) finger on a number, which box is it TOUCHING? That's what you count. (2) "One [OTHER box] has ___ [box you're counting]." (3) 1..1 = exactly one, 0..1 = zero or one, 1..N = one or more, 0..N = zero or more.
- Ratio = the two maxes (1:1 / 1:N / M:N).
- **Participation = the SUBJECT of each sentence.** "Each session is organized by exactly one course" → SESSION mandatory. (I once stated STUDENT/COURSE participation backwards, corrected it openly. Be careful here.)
- Recursive = 2 sentences with 2 verbs. **The DB101/DB201 example clicked:** "DB201 has a prerequisite: DB101" / "DB101 is a prerequisite for DB201." Verb table is in the ledger phrasebook #4.
- Oval on a diamond = a "per X per Y" fact (callback to the arrow rule) → goes in the link table when mapping.
- The full 10-sentence ER phrasebook is at the bottom of `20-cheat-sheet-ledger.md`. Use it as the model-answer wording.

## 3. Miss log (re-drill these in the Monday warm-up)
1. **one vs unique** (×2): "one name" is a one-way arrow, only "unique" gives the arrow back.
2. **Arrow direction** (×3): wrote DogName, Owner -> DogID; reversed the "per" rule. The thing that HAS goes left.
3. Picked a non-minimal key {EmployeeNo, EmpName}.
4. 1NF flatten: put the list's foreign key in the OUTER table (it goes in the new inner table).
5. Called a partial dependency (2NF) a 3NF problem.
6. BCNF: tested an arrow that had already moved to another table.
7. **Look-across flipped** on organizes: read the 1..1 next to COURSE as counting sessions. The number counts the box it TOUCHES.

## 3b. LIVE STATE (updated Sun Nov 1 evening)
- Mapping taught on rq6.11 (all rules) + HR fig3.21 done SOLO through step 4 (he got all 5 min-1 numbers right once laid out as a table). Last open item: the two-diamond "not enforced" sentence (answer: "department"). Then STEP 5 assemble = the HR FINAL ANSWER on the cheat sheet. He hit "brain melting" here and took a break.
- Cheat sheet v2 F4 is now a strict 5-step recipe (table list → diamond list → per-label recipe → min-1 sweep → assemble) with HR worked through every step + notes block. Rebuilt, committed. **Page count NOT checked yet** (F4 roughly tripled, may exceed 4 pages; trim old section C1-C3 mapping backup first if so). cheatprobe pops Word, warn Alex.
- Remaining tonight (shrink if he's tired): short break → mini mock (1 of each type, maybe just 2) → page check + print. Theory is optional. Mon 9:30 warm-up from miss log, which now includes the mapping misses.

## 4. NEXT STEP (original, now done): Mapping block (my last message was "say go for mapping"; he restarted instead. Start here.)
**Open the figure first:** `Start-Process "C:\Users\alexa\code\NorthEastern\IE6700-data-management\exams\midterm-prep\drill\figs\rq6.11-course-admin-ER.jpeg"`

**Re-show the diagram facts in text** (he already read these sentences himself):
- COURSE(cnb, cname) · TEACHER(tnb, tname) · STUDENT(snb, sname) · SESSION(location, date): **both underlined in the clear image = composite key**
- organizes: 1..1 next to COURSE, 0..N next to SESSION → each session has exactly one course; 1:N
- prerequisites: recursive on COURSE, 0..N both ends; M:N
- qualified: 0..N / 0..N between COURSE and TEACHER; M:N
- teaches: 1..N next to TEACHER, 0..N next to SESSION → each session has one or more teachers; M:N
- enrollment: 0..N both sides between STUDENT and SESSION, attribute **result**; M:N

**Teach one rule at a time** (plain words, each with a plug-in sentence, log each as a ledger row in section F4):
1. Every rectangle → a table. Ovals → columns. Underlined oval(s) → the primary key.
2. **1:N → no new table.** Find the number with max 1 (`..1`). The box it TOUCHES is the "one" side. Copy ITS key into the OTHER box's table as a foreign key. Min 1 (1..1) → NOT NULL; min 0 (0..1) → NULL allowed. (Callback to the finger steps: same "touching" idea.)
3. **M:N → new link table.** Its key = both boxes' keys together, each one a foreign key, NOT NULL. Ovals on the diamond go in here (callback: "per X per Y" from keys).
4. Recursive M:N → link table with the same key twice under two role names (cnb, prereq_cnb). Recursive 1:N → a foreign key pointing at its own table.
5. 1:1 → foreign key on the mandatory side, NOT NULL + UNIQUE. Weak entity → partial key + owner key together = primary key. Specialization → pick an option from cheat sheet C4 and say why (most rules kept, fewest NULLs).
6. **"What the tables can't enforce" list** (the second half of the question, always write it): any min 1 on the side the foreign key points AT (here: teaches loses the min 1 next to TEACHER, so a session with no teacher can be inserted); max 1 unless UNIQUE; total/disjoint specialization; rules across two relationships (here: a teacher should only teach sessions of courses they're qualified for). Plug-in sentence: "The relational model cannot enforce [rule], because [reason]. It must be enforced in application code."

**Model answer for rq6.11** (show after he tries it; primary key underlined, foreign key italic on the exam):
- COURSE(__cnb__, cname)
- TEACHER(__tnb__, tname)
- STUDENT(__snb__, sname)
- SESSION(__location, date__, *cnb*). cnb refers to COURSE, NOT NULL.
- PREREQUISITE(__*cnb*, *prereq_cnb*__). Both refer to COURSE, NOT NULL.
- QUALIFIED(__*cnb*, *tnb*__)
- TEACHES(__*location*, *date*, *tnb*__). (location, date) refers to SESSION, tnb refers to TEACHER.
- ENROLLMENT(__*location*, *date*, *snb*__, result)
- Not satisfied: min 1 of teaches next to TEACHER; "teach only qualified courses".
- Alternative a grader accepts: invent sessnb as the session key and say "Assume a session number." `16-past-exam-practice.md` L11-50 uses that version + a survival table (4/4 for all except teaches 3/4).

**Then solo:** HR `fig3.21-HR-ER.jpeg` (key in `14-cheat-sheet.md` C7), then one of `ex6.3E-electricity` / `ex6.4E-airline` / `ex6.5E-driving-school` (keys listed in `19-drill-runbook.md` Block 4). Same rhythm: he types, ✅/❌, model answer, ledger.

## 5. Rest of the plan (behind schedule; Saturday's mapping never happened)
| When | What |
|---|---|
| Sun | Mapping (~2 h) → break → **mini mock** (~1 h: one of each of the 4 types, cold, timed, WITH the cheat sheet) → quick theory (~20 min, runbook Block 5 T1-T8) |
| Sun night | **Final cheat sheet:** apply mapping ledger rows to the F4 section of `14-cheat-sheet-v2.md` → build `python build_cheat_sheet.py 6.5 14-cheat-sheet-v2.md 14-cheat-sheet-v2.docx` → page check `powershell -ExecutionPolicy Bypass -File cheatprobe.ps1` (pops a Word window, **warn Alex first**; reads `$env:TEMP\cheatprobe\cheatprobe.log`, must say `pages 4`; Read the PNGs to eyeball) → Alex test-prints one page at 6-6.5 pt → prints double-sided. Ask before replacing the original `14-cheat-sheet.*` with v2. |
| Mon ~9:30 KST | 20-min warm-up from the miss log (arrow direction, one vs unique, look-across), 1 key + 1 normalization drill → exam start 10-11, hard latest 11:30 |
| After exam | Ask Alex what was asked (types, anything that surprised him) and log it in `22-midterm-debrief.md` for the final. Update progress.md, commit. |

## 6. Cheat sheet state
- `14-cheat-sheet-v2.md/.docx` = the draft built from the ledger (rows 1-22 applied to section 0: Keys, Normalize, Read ER + phrasebook). Theory chapters kept in a `<!-- small -->` block (body −0.7 pt). UML cut to 2 lines. Estimated ~92% of the old sheet's length (old = 4 pages at 6.5 pt), **not Word-verified yet**. F4 mapping section is still the old version: mapping rows go there tonight.
- `14-cheat-sheet.md/.docx` = the original, untouched (keep as fallback).
- `build_cheat_sheet.py [body_pt] [src.md] [out.docx]`. With no arguments it builds the original. Tables must NOT be indented in the md.
- Design rules for the final draft are at the top of the ledger. Ledger rows say "pending" but rows 1-22 are already applied in v2. Mark them done when finalizing.

## 7. Side context (don't bring up unless relevant)
- Gemini API key = Windows user env var `GEMINI_API_KEY`. **Never print it.** Podcast builder: `IE6700-data-management/exams/podcast/` (build_gemini.py).
- Two side questions were answered mid-session (which future courses use proctored exams; whether adding a certificate could extend Grad PLUS). The detailed answers didn't survive the context summary, so re-research them if he asks again. Don't guess.
- SFS financial-aid email draft is ready, Alex is holding; send before ~mid-Nov. VA case #VET0004781 / RVAB still open.

## 8. For the FINAL cram (Fri Dec 18, 18%, same proctoring, Milestone 5 presentation same day)
- The Fall 2021 final (`16-past-exam-practice.md`) = **mapping 25 + normalization 25** + SQL/Cypher/MongoDB. So today's work transfers directly. Assume the final repeats mapping + normalization and adds SQL + NoSQL. **Verify scope + cheat-sheet rule on Canvas** when it's announced.
- Reuse this whole method: ledger + miss log from day 1, buddy mode, plain words, exam-format model answers, plug-in formulas, lookup tables, finger-step-style physical rules, cheat sheet built from his misses.
- **Start ~6 weeks out, not 2 days out.** He got blindsided by the midterm (learned Oct 11, crammed Oct 31-Nov 1). Countdown every session (memory `feedback_exam_countdown`).
- Start the final cram by drilling this file's section 3 miss log cold, to see what stuck.
