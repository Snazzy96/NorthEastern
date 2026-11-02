# Cheat sheet change ledger (apply all in one final draft Sun night, then print)

## DESIGN RULES for the final draft (Alex, Oct 31). These override everything else
- **Not cryptic.** Plain words, no unexplained shorthand (no FD/CK/NN; write "functional dependency", "candidate key", "not null"). If he'd forget what a line means under stress, rewrite it.
- **Callbacks between steps.** Every step names what to look at from an earlier step: e.g. 2NF = "look at your NON-PRIME list from step 0: does each one need the WHOLE key?" Never assume he remembers which list a test uses.
- **Formula + injected example.** Each recipe step is followed by its mini worked example (Car, TimeSheet, BankAccount, School/Enrollment, Supplies, CourseMaterial) so he can pattern-match.
- **Small lookup tables over prose** wherever there's a choice between options (Alex asked for "like this" on the recursive two-verb table): arrow patterns, number → words, maxes → ratio, p/t d/o, recursive verbs, 2NF vs 3NF. The build script must render md tables (check `build_cheat_sheet.py` handles them; add support if not).
- **Exam sentences to copy.** Fill-in-the-blank sentence for every verdict (pass and fail) and for the final list.
- **Font can shrink** (now Arial 6.5 pt; 6 pt is OK, test-print a page) and the UML/chapter-theory sections can be cut harder to make room. The four recipes (keys, normalize, read ER, map) get priority space, ideally the whole front of page 1 + page 2.

Source: `14-cheat-sheet.md` → rebuild with `build_cheat_sheet.py` → check it's still 4 pages (`cheatprobe.ps1`) → print double-sided at actual size.

> Status note (Nov 1): rows 1-22 are already applied in `14-cheat-sheet-v2.md` (section 0). Mapping rows go in next, into v2's F4 section.

| # | Added | Section | Change | Status |
|---|---|---|---|---|
| 1 | Sat Oct 31, K1 | F1 Keys | Add the 5-part answer skeleton with the Car worked example right under F1 (arrows with rule in brackets → CKs + "because" → PK + alternative key → prime/non-prime → superkeys "any set containing a CK" + 2 examples). Text below. | pending |
| 2 | Sat Oct 31, K1 | F1 Keys | Terminology traps line: "other CKs = **alternative** key (NOT 'secondary key')". Curly brackets only around keys (sets), not single attributes in prime/non-prime lists. | pending |
| 3 | Sat Oct 31, K2 | F1 Keys | Top of F1: "**The written assumptions decide the keys, NEVER the sample rows.** Small data can fool you." Plus: "superkey + can't remove anything = candidate key; say candidate key when it's minimal." | pending |
| 4 | Sat Oct 31, arrows drill | F1 step 1 | Replace the FDs line with the 4-row translation table: "each X has **one** Y" → X -> Y · "each X has a **unique** Y" → X -> Y AND Y -> X · "many X… many Y" → no arrow (write "no FD, M:N") · "Z is **per** X **per** Y" → X, Y -> Z. Note: type arrows as `->` in the exam box. | pending |
| 5 | Sat Oct 31, normalization | F2 top | One-line plain-English test per level: 1NF one value per cell (no lists = multi-valued, no bundles = composite) · 2NF detail column hangs off HALF a 2-part key · 3NF detail column hangs off ANOTHER detail column · BCNF every arrow's left side is a key · 4NF two independent lists about one key. Plus: "is in 3NF" = passes; "not in 3NF" = fails → split. | pending |
| 6 | Sat Oct 31, N3 | F1/F2 | "Rule missing? State it: 'Assume each account has one balance.'" | pending |
| 7 | Sat Oct 31, N4 | F2 step 0 | "Write key + prime/non-prime at the top AND again for every new table after a split (each table has its own key). 2NF/3NF check non-prime only; BCNF checks every arrow." | pending |
| 8 | Sat Oct 31, K3/N3 miss ×2 | F1 step 1 (bold, top) | "**ONE ≠ UNIQUE.** 'one name/description' = one-way arrow only. Only 'unique' gives the arrow back." (missed on Description AND OwnerName) | pending |
| 9 | Sat Oct 31, K4 miss | F1 step 1 | "'A is per B per C' → B, C -> A. The described thing goes on the RIGHT." | pending |
| 10 | Sat Oct 31, N4 miss | F2 1NF | "Flatten a list: the NEW (inner) table carries the outer key (ClassCode). Never put a list FK in the outer table. Name the new table for what one row is (Enrollment = one student in one class)." | pending |
| 11 | Sat Oct 31, N4 miss | F2 2NF/3NF | "Half the key → 2NF. Non-key → non-key → 3NF. 2NF trick: scan arrows whose LEFT side is only part of the key. (Not the same as the keys trick 'never on the right'.)" | pending |
| 12 | Sat Oct 31, N4 miss | F2 BCNF | "After a split, only test arrows whose columns ALL live in that table." | pending |
| 13 | Sat Oct 31, N4 | F2 Final | "Self-check: tick every original column once. Link table key = 2 FKs (normal)." | pending |
| 14 | Sun Nov 1, N8 | F2 2NF (Alex's own method, keep his wording) | "2NF method: (1) write out the HALVES of EVERY candidate key (dog: DogID, ClassID, TrainerID). (2) Go down your NON-PRIME list from step 0, NOT the right side of the arrows. (3) For each non-prime ask: does one half ALONE decide it? Yes → it moves out with that half." Check against BOTH/ALL candidate keys (TrainerName only fails against {DogID, TrainerID}). | pending |
| 15 | Sun Nov 1, N8 | F2 split | "In the breakout table the ID = PRIMARY key (its home). In the main table the same ID = FOREIGN key (points home). Like PQ: unique in lookup, repeats in main. Name never = key." | pending |
| 16 | Sun Nov 1, N8 | F2 3NF | "Check EVERY table after a split, one line each (breakouts can carry the problem: School's Student table failed 3NF). Shortcut: 0-1 non-prime → passes." | pending |
| 17 | Sun Nov 1, N8 | F2 1NF | "1NF reason is about CELLS, not arrows: 'no composite and no multi-valued attribute'." | pending |
| 18 | Sun Nov 1, N8 | F1 | "Prime BECAUSE it's in a candidate key (not because of an arrow)." | pending |
| 19 | Sun Nov 1, ER read | F3 top (Alex: "I need the sentence formula each time"; the abstract version confused him, USE THIS ONE) | **3 finger steps:** (1) finger on a number, which box is it TOUCHING? that's what you count. (2) "One [OTHER box] has ___ [box you're counting]." (3) 1..1 = exactly one · 0..1 = zero or one · 1..N = one or more · 0..N = zero or more. (Old abstract version, don't use: "Each [OTHER box] [verb] [min] to [max] [THIS box]" where THIS box = the one the numbers sit next to.) Then: "Ratio = the two maxes (1:1 / 1:N / M:N). Participation: min 1 = mandatory (total), min 0 = optional (partial)." Worked example HR WORKS IN: 1..N next to EMPLOYEE → "Each department has 1 to many employees"; 1..1 next to DEPARTMENT → "Each employee works in exactly 1 department"; 1:N. | pending |
| 20 | Sun Nov 1, ER read | F3 attributes | "Oval on a DIAMOND = a 'per X per Y' fact (hours per employee per project) → it goes in the link table when mapping." Callback to the 'per' arrow rule. | pending |
| 21 | Sun Nov 1, ER read | F3 shapes | 4-shape table: rectangle = thing (table) · oval = fact (column) · underlined oval = ID (key) · diamond = connection (link). | pending |
| 22 | Sun Nov 1, ER read | F3 (Alex: "I'll explain it like a 5-year-old without plug-in formulas") | **ER PHRASEBOOK**: fill-in professional sentences for every ER question type: cardinality pair + ratio/participation, attribute on relationship, recursive, composite key, specialization p/t d/o, aggregation, weak entity, multi-valued/derived/composite attribute, yes/no. Text = "ER phrasebook" section at the bottom of this file (copy into F3 verbatim). | pending |
| 23 | Sun Nov 1, mapping M1 | F4 step 1 | "Every rectangle → a table. Ovals → columns. Underlined oval(s) → primary key (underline with Ctrl+U). Two underlined = composite key, BOTH underlined." Alex got rq6.11's 4 tables right first try. | applied to v2 F4 |
| 24 | Sun Nov 1, mapping M2 | F4 1:N | "1:N → NO new table. Finger on the number with max 1 (..1): the box it TOUCHES is the 'one' side. Copy ITS key into the OTHER box's table as a foreign key (italics, Ctrl+I). 1..1 → NOT NULL · 0..1 → NULL allowed." Example: organizes → SESSION(location, date, cnb), cnb refers to COURSE, NOT NULL. | applied to v2 F4 |
| 25 | Sun Nov 1, mapping M2 | F4 1:N | Alex's answer was right but skipped "refers to COURSE". Cheat sheet: "Every foreign key line = 3 parts: [key] refers to [TABLE], [NOT NULL / NULL allowed]." | applied to v2 F4 |
| 26 | Sun Nov 1, mapping M3 | F4 M:N | "M:N → NEW link table. Name it after the diamond. Key = BOTH boxes' keys together (both underlined AND both italic = each is a foreign key). Ovals on the diamond go in here too." Example: OWNS(ownerID, dogID) for co-owned dogs. | applied to v2 F4 |
| 27 | Sun Nov 1, mapping M4 | F4 recursive | "Box linked to ITSELF, M:N → new table with the same key twice, rename the 2nd for its role: PREREQUISITE(cnb, prereq_cnb). Row DB201 | DB101 = 'DB201 has prerequisite DB101'." | applied to v2 F4 |
| 28 | Sun Nov 1, mapping M5 | F4 can't enforce | **"Min-1 sweep":** (1) finger on every number whose MIN is 1 (1..1 or 1..N). (2) Did it become a NOT NULL column inside a row? Yes → enforced. No (it lives in a link table) → CAN'T enforce, list it. (3) Add any rule that connects TWO diamonds (teach only qualified courses). Plug-in: "The tables cannot enforce that [sentence from the number], because [the link table can't force a row to exist / the rule spans two relationships]. It must be enforced by application code." rq6.11: 1..1 at COURSE → cnb NOT NULL ✅ · 1..N at TEACHER → can't ❌ · qualified-vs-teaches ❌. | applied to v2 F4 |

## Miss log (what Alex got wrong, to re-drill Sun + Mon warm-up)
- one vs unique (×2: Description, OwnerName) → re-test Sun
- "per" arrow direction (K4 rule 3)
- picked a non-minimal key {EmployeeNo, EmpName} (N1) → fixed with the "never on the right" trick
- 1NF flatten: put the list FK in the outer table (N4)
- ER look-across flipped on organizes (Sun): read 1..1 next to COURSE as counting sessions. Re-drill.
- labeled a partial dependency as 3NF (N4); used MajorCode → ClassCode instead of StudentID
- BCNF: tested an arrow that had moved to another table (N4)
- **M:N mapped as two foreign keys** (Sun, qualified): put tnb in COURSE and cnb in TEACHER instead of a new link table. Why it breaks: a course with 3 teachers would need 3 values in one cell = breaks 1NF (callback). Cheat sheet: "M:N = NEVER touch the two box tables. Build a THIRD table." Re-drill Mon.
- **Foreign key sentence used table names on both sides** (Sun, teaches): wrote "SESSION refers to TEACHER". Fix: "[COLUMN] refers to [TABLE] it came from" → "tnb refers to TEACHER". Cheat sheet: "left of 'refers to' = a column; right = the table that column came from."
- **1:N foreign key in the WRONG table** (Sun, HR IN CHARGE OF): put pnr into DEPARTMENT; the 1..1 touches DEPARTMENT so dnr goes into PROJECT. Self-check to add to F4 step 3a: "Read your row out loud: can this one cell hold the answer? A department is in charge of 1..N projects → many → won't fit → wrong table." Also forgot NOT NULL + the sentence on both (×2). Re-drill Mon.
- "Refers to" right side = a COLUMN (SupSSN refers to SSN) → must be a TABLE (EMPLOYEE). 2nd refers-to miss, re-drill Mon.
- Asked if a foreign key is a "new column from thin air or a superkey" → added "What a foreign key IS" line to F4 (copy of another table's key, renamed for role). Also added 1:1 recipe line (UNIQUE explained).
- **Min-1 sweep done by BOX, not by NUMBER** (Sun, HR): listed MANAGER/DEPARTMENT/EMPLOYEE all "yes", skipped both 1..N numbers (the ones that are NOT enforced). Fix: write a table, one row per number "[number] touching [box] ([diamond]) → yes/no". Re-drill Mon.
- Asked why a 1..N min 1 isn't enforced (good question; answer: NOT NULL only forces the row holding the column, the column lives on the N side). Then filled #5's blanks with "employee/department" instead of "projects/project". Tip added to F4: both blanks = the box the 1..N touches. Brain melt at this point (~19:30 KST Sun), break.
- Didn't know where "M:N" comes from. Cheat sheet line: "M and N = two different letters for 'many' (the two manys can be different amounts). N:N would mean the same amount both ways."
- Arrow DIRECTION ×2 more (N8, Sun): wrote DogName, Owner -> DogID (should be DogID -> DogName, OwnerName) and reversed the "per" rule (DogID, TrainerID -> ClassID instead of DogID, ClassID -> TrainerID). → cheat sheet: "The thing that HAS goes LEFT. The thing it has goes RIGHT. 'Each dog has one name' → DogID -> DogName." Re-drill Mon warm-up.
- **Mon Nov 2 sheet-lookup drill (EMPLOYEE / DEPARTMENT):**
  - Keys: put a non-minimal {EmpID, DeptNo} as candidate key (added DeptNo "because it has its own arrow"). Fix = step 2(c) drop test. Empty start set when there's a two-way arrow → try single columns.
  - Superkeys: gave {EmpID, Email} and {Email, EmpID} = same set. Superkey = candidate key + ANY other column.
  - 2NF: confused "more than one candidate key" with "a key made of 2+ columns". Only multi-column keys can fail 2NF.
  - Missing fail sentence + "refers to" line on the 3NF split; BCNF reason only mentioned the primary key (must cover Email -> EmpID: Email is a candidate key).
  - ER (c) "manage a dept you don't work in": didn't know how to answer → "yes, two separate diamonds, can't be drawn, business rule".
  - **MANAGES 1:1 key moved the WRONG WAY again** (DeptNo into EMPLOYEE instead of EmpID into DEPARTMENT) + merged both diamonds into one column. 2nd direction miss after IN CHARGE OF. Hook: "the 1..1 TOUCHES = copy FROM; one diamond = one column".

## Text for #1 (paste into F1)
Car(RegNo, EngineNo, Model, Color); unique reg no + unique engine no.
FDs: RegNo → EngineNo, Model, Color (unique reg no) | EngineNo → RegNo, Model, Color (unique engine no)
CKs: {RegNo}, {EngineNo}: each alone determines all, can't be smaller | PK: {RegNo} | Alt key: {EngineNo}
Prime: RegNo, EngineNo | Non-prime: Model, Color | Superkeys: any set containing RegNo or EngineNo, e.g. {RegNo, Color}

## ER phrasebook (ledger #22, paste into F3 verbatim)
1. **Each end of a line (one sentence per number):** "Each [OTHER entity] [verb] [exactly one / zero or one / one or more / zero or more] [entity the number touches] ([min..max])."
2. **Ratio + participation (one sentence per diamond):** "[REL] is a [one-to-one (1:1) / one-to-many (1:N) / many-to-many (M:N)] relationship. Participation is [mandatory / optional] for [entity]." **Participation rule: look at the SUBJECT of each sentence from #1.** "Each SESSION is organized by exactly one course" → SESSION mandatory. "Each COURSE organizes zero or more sessions" → COURSE optional. (Min 1 in the sentence → its subject is mandatory; min 0 → optional. The min printed next to X tells you about the OTHER box's participation.)
3. **Attribute on a diamond:** "[attr] is an attribute of the relationship [REL], because it depends on the combination of [A] and [B] (e.g. one result per student per session), not on either entity alone."
4. **Recursive (a box linked to ITSELF). 2 ends = 2 sentences: one fact seen from both sides.** (This example clicked for Alex; print it as is.)
   - The fact: "DB101 must be taken before DB201."
     - DB201's view: "I **have** a prerequisite: DB101."
     - DB101's view: "I **am a prerequisite for** DB201."
   - Each recursive diamond has **two verbs**, one per direction. Write one sentence with each:

     | Diamond | Verb 1 | Verb 2 |
     |---|---|---|
     | prerequisites | has as prerequisite | is a prerequisite for |
     | supervises | supervises | is supervised by |
     | married to | is married to | is married to |
     | contains (parts) | contains | is contained in |

   - Template: "[DIAMOND] is a recursive relationship on [BOX]: each [BOX] [verb 1] [zero or more / ...] [BOX]s, and each [BOX] [verb 2] [zero or one / ...] [BOX]. It is [1:1 / 1:N / M:N]."
5. **Two+ underlined ovals:** "The key of [ENTITY] is the composite key ([attr1], [attr2]): neither alone identifies a [entity], but together they do."
6. **Specialization:** "[SUB] is a [partial/total], [disjoint/overlapping] specialization of [SUPER]: every [SUB] is a [SUPER], [not every / every] [SUPER] must belong to a subclass, and a [SUPER] [cannot / can] belong to more than one subclass."
7. **Aggregation:** "[BOX] is an aggregation: the relationship [REL] between [A] and [B] is treated as one higher-level entity type, so [C] can relate to the combination."
8. **Weak entity:** "[WEAK] is a weak entity type: it has no key of its own and is identified by its partial key [attr] (solid underline) together with the key of its owner [OWNER] (dashed), through the identifying relationship [REL] (double diamond, 1..1 next to the owner)."
   - Not weak: "[E] is not weak: although it must be related to [OWNER] (1..1, existence dependency), it has its own key [attr]."
9. **Attribute types:** double oval = "multi-valued (a [entity] can have several [attr])"; dashed oval = "derived (calculated from [source], not stored)"; oval with child ovals = "composite (made of [parts])".
10. **Yes/no question:** "[Yes/No]: [the exact symbol or cardinality, e.g. the 0..1 next to X / the p on the specialization] shows that ..."
