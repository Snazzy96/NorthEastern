# DADS6700 Midterm Cheat Sheet v2 (Modules 1-7, Lemahieu notation)

DRAFT v2 (Nov 1, built from 20-cheat-sheet-ledger.md). Build: python build_cheat_sheet.py 6.5 14-cheat-sheet-v2.md 14-cheat-sheet-v2.docx. Markup: **bold**, __underline__ (primary key), *italic* (foreign key), \* = literal asterisk, <!-- small --> ... <!-- /small --> = smaller font block.

## 0. THE 4 RECIPES (prof Oct 28: about 8 typed questions, these 4 types, no multiple choice)
**START HERE: which recipe? Find the question type, go to that section, do its steps in order.**
<!-- widths: 3.0,0.7,2.57 -->
| The question shows / says... | Go to | You end with |
|---|---|---|
| a scenario or table + "functional dependencies", "superkey / candidate / primary key", "prime" | **F1** | 5-part keys answer |
| a table + "unnormalized, 1NF, 2NF, 3NF, BCNF, 4NF?", "normalize", "convert" | **F2** (does F1 first) | verdict per level + final table list |
| an ER/EER PICTURE + "what does X mean / is it possible that / which cardinality" | **F3** | phrasebook sentence + "because [symbol]" |
| an ER/EER PICTURE + "map / convert to relational / tables" | **F4** | table list + enforced / not enforced |
**About 15 min per question. Every claim gets "because [the rule / the symbol]". The written rules decide, NEVER the sample rows.**
**GAME PLAN (120 min, 8 questions, one sitting):** (1) Skim all 8 first (2 min), label each F1 / F2 / F3 / F4 with the table above. (2) Do the ones that feel easiest first. (3) Type your step lists right in the answer box (arrow list, diamond list...), then the final answer under them: shown steps earn partial credit. (4) Stuck 5 min → write what you have + a plug-in sentence, move on, come back. (5) Never leave a box blank. (6) Last 10 min: fill blanks, check every "refers to" points at a TABLE. You cannot exit and re-enter.

### F1 KEYS (do the steps IN ORDER; each writes a list the next step uses)
**STEP 1. Write your ARROW LIST.** Go down the written rules one at a time, one arrow per rule, reason in brackets. Type arrows as -> in the exam box. (Step 2 uses this list. F2 step 0 reuses it.)
<!-- widths: 1.6,1.7,2.97 -->
| Words in the rule | Write | Example |
|---|---|---|
| each X has **one** Y | X -> Y (one way only) | "each dog has one name" → DogID -> DogName |
| each X has a **unique** Y | X -> Y **and** Y -> X | "unique supplier name" → SupNr -> SupName and SupName -> SupNr |
| many X ... many Y | no arrow, write the sentence | "No functional dependency between Actor and Movie (many-to-many)." |
| Z is **per** X **per** Y | X, Y -> Z | "quantity per supplier per product" → SupNr, ProdNr -> Quantity |
- **ONE ≠ UNIQUE.** "One name / one description" = one-way arrow only. Only "unique" gives the arrow back (two parts can both be "Bolt", two owners can both be "Kim").
- **Direction:** the thing that HAS goes LEFT, the thing it has goes RIGHT. In "A is per B per C" the arrow points AT A.
- Rule missing? Write it: "Assume each account has one balance."

**STEP 2. Write your CANDIDATE KEY LIST, using your step 1 arrows** (candidate key = smallest set of columns that fills in the whole row, nothing extra).
- **(a) Start set:** columns that **never appear on the RIGHT** of any arrow from step 1 must be in every candidate key.
- **(b) Fill-in-the-row game:** follow the arrows from the start set. Reaches every column? → superkey. If not, add one column and retry. Following a chain counts (RoomNo, TimeSlot -> CourseID -> InstructorID).
- **(c) Nothing extra:** drop each column in turn. Still reaches everything? → it was extra. Nothing can drop → **candidate key**.
- **(d) Swap test:** a key column with a "unique twin" (two-way arrow from step 1) → swap the twin in = another candidate key. {PartNumber, SupplierName} → {PartNumber, SupplierAddress}.
<!-- widths: 1.9,1.4,1.3,1.67 -->
| Group (CourseOffering) | Fills the row? | Anything extra? | So it is |
|---|---|---|---|
| {CourseID} | yes | no | candidate key (and superkey) |
| {CourseID, RoomNo} | yes | RoomNo | superkey only |
| {RoomNo} | no, R1 hosts 2 courses | n/a | not a key |

**STEP 3. Label, using your step 2 list.** Write: primary key + alternative key, then the PRIME LIST and NON-PRIME LIST (F2 needs the non-prime list), then 2 superkeys.
- **Primary key** = the candidate key you pick (numbers beat names: shorter, never change). The others = **alternative** keys (NOT "secondary key").
- **Prime** = in ANY candidate key (prime BECAUSE it's in a candidate key, not because of an arrow). **Non-prime** = in none. "Non-prime: none" is a legal answer (CourseOffering: all four prime).
- **Superkeys** = any set that contains a candidate key; give 2 examples.
- Curly brackets only around keys: {RegNo}. Prime/non-prime lists = plain names.

**STEP 4. ASSEMBLE THE FINAL ANSWER: copy your step 1-3 lists in this 5-line shape.** Car: each car has a unique registration number and a unique engine number.
- Functional dependencies: RegNo -> EngineNo, Model, Color (each car has a unique registration number). EngineNo -> RegNo, Model, Color (each car has a unique engine number).
- Candidate keys: {RegNo}, {EngineNo}, because each alone determines all other attributes and neither can be made smaller.
- Primary key: {RegNo}. Alternative key: {EngineNo}.
- Prime: RegNo, EngineNo. Non-prime: Model, Color.
- Superkeys: any set containing RegNo or EngineNo, e.g. {RegNo, Color}, {EngineNo, Model}.
- **Two-column version** (SupplierProduct, supplier names unique): "Candidate keys {SupNr, ProdNr}, {SupName, ProdNr}: each pair determines all other attributes; neither part works alone, because a supplier supplies many products and a product comes from many suppliers." Prime: SupNr, SupName, ProdNr. Non-prime: Quantity.

### F2 NORMALIZE (his wording: "unnormalized, 1NF, 2NF, 3NF, BCNF or 4NF? If not in 4NF, convert")
**STEP 0. Do F1 steps 1-3 first.** Write at the top: ARROW LIST + CANDIDATE KEYS + PRIME LIST + **NON-PRIME LIST**. Every test below names which of these lists it uses.
**STEP 1-5. CLIMB THE LADDER IN ORDER: 1NF → 2NF → 3NF → BCNF → 4NF.** At each rung use the table below:
- **Pass** → write the pass sentence, go up one rung.
- **Fail** → write the fail sentence, SPLIT (fix column in the table), then **redo step 0 for EACH new table** (each table has its own key + lists) and keep climbing with every table.
- "Is in 3NF" = passes. "Not in 3NF" = fails → split. Every failure ends in a split.
**STEP 6. ASSEMBLE THE FINAL ANSWER** (see "Final list" below): verdict per rung, then every table with primary key + foreign keys, then "These relations are in 4NF."
**WORKED: School.** Class(ClassCode, ClassName, Credits, Students(StudentID, StudentName, MajorCode, MajorName, Grade)).
- Step 0: ClassCode -> ClassName, Credits · StudentID -> StudentName, MajorCode · MajorCode -> MajorName · ClassCode, StudentID -> Grade.
- 1NF FAIL: Students is a list (a class has many students) → Class(__ClassCode__, ClassName, Credits) + Enrollment(__*ClassCode*, StudentID__, StudentName, MajorCode, MajorName, Grade). Redo step 0 on Enrollment: key {ClassCode, StudentID}; non-prime StudentName, MajorCode, MajorName, Grade.
- 2NF FAIL in Enrollment: halves = ClassCode, StudentID. StudentName, MajorCode, MajorName hang off the StudentID half alone → Student(__StudentID__, StudentName, MajorCode, MajorName) + Enrollment(__*ClassCode*, *StudentID*__, Grade).
- 3NF FAIL in Student: MajorCode (non-prime) -> MajorName (non-prime) → Major(__MajorCode__, MajorName) + Student(__StudentID__, StudentName, *MajorCode*). Class, Enrollment, Major pass (0-1 non-prime or all hang off the whole key).
- BCNF PASS (every left side is a key in its table). 4NF PASS (no independent lists). → final list below.
<!-- widths: 0.75,1.95,1.6,1.97 -->
| Test | The question | Look at | Fails → |
|---|---|---|---|
| 1NF | one value per cell? no lists (multi-valued), no bundles (composite) | the CELLS, not the arrows | list → new table carrying the outer key; bundle → separate columns, same table |
| 2NF | does a non-prime column hang off HALF a key? | step 0 NON-PRIME list vs the halves of EVERY candidate key | move it out with that half |
| 3NF | does a non-prime column hang off ANOTHER non-prime column? | step 0 NON-PRIME list + ARROW LIST | move it out with the middle column |
| BCNF | is the left side of EVERY arrow a key? | step 0 ARROW LIST (only arrows still in this table) | bad arrow → its own table |
| 4NF | two INDEPENDENT lists about one key? | the word "independent" | one table per list |

**1NF**
- Inner brackets in the table definition = a list or a bundle. The rules tell which: "many passengers per flight" = list; "one airline per flight" = bundle.
- Flatten a list: the NEW (inner) table carries the outer key. Never put the list's key into the outer table (one cell can't hold 30 students). Name the new table for what one row is (Enrollment = one student in one class); its key = outer key + inner key: {ClassCode, StudentID}.
- Pass: "It is in 1NF as there is no composite and no multi-valued attribute." Fail: "It is unnormalized because [Student] is a multi-valued (repeating) group: [a class has many students]."

**2NF (Alex's method)**
- (1) Write the HALVES of every candidate key (dog: DogID, ClassID, TrainerID). (2) Go down your **NON-PRIME list from step 0** (NOT the right side of the arrows). (3) For each one: does one half ALONE decide it? Yes → it moves out with that half.
- Check against EVERY candidate key: TrainerName only fails against {DogID, TrainerID}.
- Shortcut: every candidate key is 1 column, or no non-prime columns → in 2NF automatically.
- Fail: "Not in 2NF: [EmployeeNo -> EmpName] is a partial functional dependency, because [EmpName] depends on only part of the candidate key [{EmployeeNo, Date}]. Decompose into [Employee(EmployeeNo, EmpName)] and [TimeSheet(EmployeeNo, Date, HoursWorked)], where [EmployeeNo] refers to [Employee]."

**3NF**
- Non-prime → non-prime = "transitive": the key reaches it only THROUGH a middle column. AccountNo -> OwnerSSN -> OwnerName.
- Shortcut: 0 or 1 non-prime columns → in 3NF automatically.
- Check EVERY table after a split, one line each. Breakouts can carry the problem (School: the Student breakout failed 3NF on MajorCode -> MajorName).
- Fail: "Not in 3NF: [StudentID -> MajorCode -> MajorName] is a transitive dependency ([MajorName] depends on the non-prime attribute [MajorCode]). Decompose into [Student(StudentID, StudentName, MajorCode)] and [Major(MajorCode, MajorName)]." Pass: "It is in 3NF, as there is only one non-prime attribute."
<!-- widths: 2.1,2.1,2.07 -->
| The column depends on... | Example | Problem |
|---|---|---|
| HALF of a 2-part key | ProductName on ProductNo in {OrderNo, ProductNo} | 2NF |
| another non-key column | MajorName on MajorCode | 3NF |

**BCNF**
- For each arrow still in the table: can its left side alone identify a whole row? No → not BCNF. Only test arrows whose columns ALL live in this table.
- 3NF misses it because 3NF only checks non-prime columns. BCNF catches a non-key column deciding a PRIME column: "each trainer works in one class" (TrainerID -> ClassID), "unique supplier name" (SupNr -> SupName).
- Fix: New(left side, right side); remove the right side from the original; the left side stays as the link. Dog: TrainerClass(TrainerID, ClassID) + DogTraining(DogID, TrainerID).
- Fail: "It is not in BCNF: [TrainerID -> ClassID], but [TrainerID] is not a superkey ([a trainer trains many dogs])."

**4NF**
- Independent lists: a student's hobbies + languages; a course's instructors + textbooks; an employee's tasks + projects. Every combination gets stored (10 hobbies x 7 languages = 70 rows instead of 17).
- Double arrow = "determines a LIST": Course ->> Instructor, Course ->> Textbook. Use ->> only here, never in step 1. Fix: CourseInstructor(Course, Instructor) + CourseTextbook(Course, Textbook).
- Fail: "It is not in 4NF: [Course ->> Instructor] and [Course ->> Textbook] are independent multi-valued dependencies." Pass: "There are no independent multi-valued facts."

**Final list (STEP 6, copy this shape)**
- Every table: Name(columns), then "Primary key: ...", then "Foreign key: X refers to Y". Underline the primary key (Ctrl+U), italic foreign key (Ctrl+I), AND write the key lines in case formatting is lost.
- In the breakout table the ID = PRIMARY key (its home). In the main table the same ID = FOREIGN key (points home). Like Power Query: unique in the lookup, repeats in the main. A name is never the key.
- Self-check: tick every original column once. A link table's key = 2 foreign keys (normal). End: "These relations are in 4NF."
- School: Class(__ClassCode__, ClassName, Credits) · Student(__StudentID__, StudentName, *MajorCode*) · Major(__MajorCode__, MajorName) · Enrollment(__*ClassCode*, *StudentID*__, Grade).
- Dog: Dog(__DogID__, DogName, OwnerName) · Trainer(__TrainerID__, TrainerName) · TrainerClass(__*TrainerID*__, ClassID) · DogTraining(__*DogID*, *TrainerID*__).
- Traps: "one" vs "unique" changes the keys. "Already 4NF" is a legal answer (City-Rainfall: one non-prime, fully dependent).

### F3 READ AN ER/EER DIAGRAM (do the steps IN ORDER)
**STEP 1. Find what the question points at** on the picture (a number, a diamond, an oval, a letter on a specialization). Circle it mentally. Use the shape table below if a shape is unfamiliar.
**STEP 2. Turn every number it involves into a sentence** with the 3 finger steps below. Write the sentences down: step 3 plugs them in.
**STEP 3. Pick the phrasebook line** for the question type and plug in your step 2 sentences:
<!-- widths: 3.0,3.27 -->
| The question asks about... | Phrasebook line (bottom of F3) |
|---|---|
| "what does 1..N / 0..1 mean", "how many X can a Y have" | #1 (one sentence per number) |
| "what kind of relationship", "mandatory / optional", "participation" | #2 (ratio = the two maxes; subject of each sentence) |
| an oval sitting on a diamond | #3 |
| a box linked to itself | #4 (two verbs) |
| two underlined ovals | #5 |
| a circle with d / o, p / t on the line (specialization) | #6 (+ the p/t/d/o table) |
| a big box around a diamond | #7 |
| a double rectangle | #8 |
| double / dashed / branching oval | #9 |
| "is it possible that...", "can a ..." (yes/no) | #10 |
| "does the diagram match the story" | Story vs diagram mismatch |
**STEP 4. FINAL ANSWER = the phrasebook sentence + "because [the exact number or symbol]".** Example Q: "Can a session exist without a course?" → "No: the 1..1 next to COURSE on organizes means each session is organized by exactly one course, so every session must have a course."
<!-- widths: 1.5,2.5,2.27 -->
| Shape | Means | Power Query |
|---|---|---|
| rectangle | a thing (entity type) | a table |
| oval | a fact about it (attribute) | a column |
| underlined oval | its ID (key) | the ID column |
| diamond | a connection (relationship) | how 2 tables link |
**3 finger steps. One sentence per number; a diamond has 2 numbers = 2 sentences + 1 ratio.**
- **(1)** Finger on a number. Which box is it TOUCHING? That's the box you're counting.
- **(2)** Start with the OTHER box: "One [other box] has ___ [box you're counting]."
- **(3)** Fill the blank:
<!-- widths: 1.5,4.77 -->
| Number | Say |
|---|---|
| 1..1 | exactly one |
| 0..1 | zero or one |
| 1..N | one or more |
| 0..N | zero or more |
- If the sentence sounds weird (a session belonging to many courses), you read the wrong number.
<!-- widths: 1.3,2.2,2.77 -->
| The two MAXES | Ratio | Mapping later |
|---|---|---|
| 1 and 1 | one-to-one (1:1) | foreign key on the mandatory side |
| 1 and N | one-to-many (1:N) | foreign key on the "many" side |
| N and N | many-to-many (M:N) | new link table |
- **Participation = the SUBJECT of each sentence.** "Each SESSION is organized by exactly one course" → SESSION mandatory (total). "Each COURSE organizes zero or more sessions" → COURSE optional (partial).
- **HR WORKS IN** (1..N touching EMPLOYEE, 1..1 touching DEPARTMENT): "Each department has one or more employees (1..N). Each employee works in exactly one department (1..1). WORKS IN is a one-to-many (1:N) relationship. Participation is mandatory for both."
- **Course admin organizes** (1..1 touching COURSE, 0..n touching SESSION): "Each session is organized by exactly one course (1..1). Each course organizes zero or more sessions (0..n). Organizes is 1:N. Participation is mandatory for SESSION and optional for COURSE."
- **Course admin teaches** (0..n touching SESSION, 1..n touching TEACHER): "Each session is taught by one or more teachers. Each teacher teaches zero or more sessions. M:N. Mandatory for SESSION, optional for TEACHER."
<!-- widths: 1.3,2.6,2.37 -->
| Letter on the specialization | Question | Answer |
|---|---|---|
| p = partial | must every superclass member be in a subclass? | no (not every employee is a manager) |
| t = total | same | yes |
| d = disjoint | can one member be in 2 subclasses? | no |
| o = overlapping | same | yes |

**ER PHRASEBOOK (plug in the names; drop the square brackets)**
- **1. Each end of a line:** "Each [OTHER box] [verb] [exactly one / zero or one / one or more / zero or more] [box the number touches] ([min..max])."
- **2. Ratio + participation (one per diamond):** "[DIAMOND] is a [one-to-one (1:1) / one-to-many (1:N) / many-to-many (M:N)] relationship. Participation is [mandatory / optional] for [box]." Participation = subject of each sentence from #1 (min 1 → mandatory, min 0 → optional). The min printed next to X tells you about the OTHER box's participation.
- **3. Oval on a diamond:** "[oval] is an attribute of the relationship [DIAMOND], because it depends on the combination of [A] and [B] (one result per student per session), not on either one alone." Same as the "per" arrow: Session, Student -> Result. It goes in the link table when mapping.
- **4. Recursive (a box linked to ITSELF). 2 ends = 2 sentences: one fact seen from both sides.** The fact "DB101 must be taken before DB201": DB201's view "I **have** a prerequisite: DB101"; DB101's view "I **am a prerequisite for** DB201". Each recursive diamond has two verbs, one per direction; write one sentence with each:
<!-- widths: 1.9,2.0,2.37 -->
| Diamond | Verb 1 | Verb 2 |
|---|---|---|
| prerequisites | has as prerequisite | is a prerequisite for |
| supervises | supervises | is supervised by |
| married to | is married to | is married to |
| contains (parts) | contains | is contained in |
- Template: "[DIAMOND] is a recursive relationship on [BOX]: each [BOX] [verb 1] [zero or more / ...] [BOX]s, and each [BOX] [verb 2] [zero or one / ...] [BOX]. It is [1:1 / 1:N / M:N]." HR: "each employee supervises zero or more employees, and each employee is supervised by zero or one employee (the CEO has none). 1:N."
- **5. Two+ underlined ovals:** "The key of [BOX] is the composite key ([oval 1], [oval 2]): neither alone identifies a [box], but together they do." (SESSION: location, date.)
- **6. Specialization:** "[SUB] is a [partial / total], [disjoint / overlapping] specialization of [SUPER]: every [SUB] is a [SUPER], [not every / every] [SUPER] must belong to a subclass, and a [SUPER] [cannot / can] belong to more than one subclass." (HR EER: "MANAGER is a partial specialization of EMPLOYEE: every manager is an employee, but not every employee is a manager.")
- **7. Aggregation (big box):** "[BOX] is an aggregation: the relationship [DIAMOND] between [A] and [B] is treated as one higher-level entity type, so [C] can relate to the combination." (ALLOCATION: employees work on a project as allocated to a department.)
- **8. Weak entity (double rectangle):** "[WEAK] is a weak entity type: it has no key of its own and is identified by its partial key [oval] (solid underline) together with the key of its owner [OWNER] (dashed), through the identifying relationship [DIAMOND] (double diamond, 1..1 next to the owner)." (ROOM: hotel number + room number.)
- **Not weak:** "[BOX] is not weak: although it must be related to [OWNER] (1..1, existence dependency), it has its own key [oval]." Must-have ≠ weak.
- **9. Oval types:** double oval = "multi-valued (a [box] can have several [oval]s)"; dashed oval = "derived (calculated from [source], not stored)"; oval with smaller ovals = "composite (made of [parts])".
- **10. Yes/no:** "[Yes / No]: [the exact symbol or number, e.g. the 0..1 next to X / the p on the specialization] shows that ..."
- **Story vs diagram mismatch:** for each story rule, check min, max, missing or extra box, attribute in the wrong place. A rule with no symbol (exact counts like "exactly 2", time order, value ranges) → "cannot be drawn; document it as a business rule."

### F4 MAP TO TABLES + "CAN'T ENFORCE" LIST (do the steps IN ORDER, each one uses the list from the step before)
Primary key = __underline__ (Ctrl+U). Foreign key = *italic* (Ctrl+I). Also write "X refers to Y" lines so it survives if formatting is lost.
**STEP 1. Write your TABLE LIST (the boxes).** Every rectangle → one line. Ovals → columns. Underlined oval(s) → primary key (2 underlined = both underlined).
- Write: [BOX](__key__, other ovals). Keep this list, step 3 adds to it.
- HR: EMPLOYEE(__SSN__, ename, address) · DEPARTMENT(__dnr__, dname, dlocation) · PROJECT(__pnr__, pname, pduration)
**STEP 2. Write your DIAMOND LIST (sort each diamond).** For EACH diamond: finger on its 2 numbers, read only the MAX (the part after the dots). Write one line per diamond: "[DIAMOND]: column / column + UNIQUE / new table".
<!-- widths: 1.9,1.0,3.37 -->
| Is there a ..1? | Ratio | Label it |
|---|---|---|
| yes, ONE end ..1 | 1:N | **column** |
| yes, BOTH ends ..1 | 1:1 | **column + UNIQUE** |
| no, both ..N (or ..M) | M:N | **new table** |
- HR: WORKS IN: column · IN CHARGE OF: column · SUPERVISES: column (box linked to itself) · MANAGES: column + UNIQUE · WORKS ON: new table
**STEP 3. Do each diamond on your step 2 list.** Go down the list. The label tells you which recipe to use. Write the sentence under it.
- **"column" (1:N).** (1) Finger on the ..1 number. The box it TOUCHES = the "one" side (same as F3 finger step 1). (2) Copy that box's key into the OTHER box's line on your step 1 list, in italics. (3) Min of that same number: 1..1 → NOT NULL · 0..1 → NULL allowed. (4) Self-check: read the cell out loud, "each project's dnr = its ONE department." If a row would need several values, it's in the wrong table.
  - Write: "[DIAMOND] is 1:N, so the key of [ONE side] goes into [OTHER side] as a foreign key. [key] refers to [ONE side], [NOT NULL / NULL allowed]."
  - HR: WORKS IN (1..1 touching DEPARTMENT) → EMPLOYEE gets *dnr*: "dnr refers to DEPARTMENT, NOT NULL." IN CHARGE OF (1..1 touching DEPARTMENT) → PROJECT gets *dnr*: "dnr refers to DEPARTMENT, NOT NULL."
- **"column" on a box linked to ITSELF.** Same recipe, but the column goes into that SAME box's line. Rename it for its role (it can't be called SSN twice).
  - HR: SUPERVISES (0..1) → EMPLOYEE gets *SupSSN*: "SUPERVISES is a recursive 1:N relationship, so EMPLOYEE gets a foreign key to itself. SupSSN refers to EMPLOYEE, NULL allowed (the top boss has no supervisor)."
- **"column + UNIQUE" (1:1).** Pick the ..1 with MIN 1 (the 1..1). Copy the key of the box it touches into the OTHER box (the mandatory side). Add NOT NULL, UNIQUE (UNIQUE stops one employee managing 2 departments).
  - HR: MANAGES (1..1 touching EMPLOYEE) → DEPARTMENT gets *MgrSSN*: "MANAGES is 1:1, so the foreign key goes on the mandatory side (DEPARTMENT). MgrSSN refers to EMPLOYEE, NOT NULL, UNIQUE."
- **"new table" (M:N).** Leave the step 1 lines ALONE. ADD a new line to your table list, named after the diamond: both boxes' keys (a 2-column key brings both columns), all underlined AND italic. An oval on the diamond tags along at the end, plain (no underline, no italic). Order doesn't matter.
  - Write: "[DIAMOND] is M:N, so it becomes a new table. [key A] refers to [BOX A], [key B] refers to [BOX B], all NOT NULL."
  - HR: WORKS ON → add WORKS_ON(__*SSN*__, __*pnr*__, hours): "SSN refers to EMPLOYEE, pnr refers to PROJECT, all NOT NULL. hours is an attribute of the relationship."
  - Box linked to itself + M:N → same key twice, rename one: PREREQUISITE(__*cnb*__, __*prereq_cnb*__), both refer to COURSE.
- **SPECIAL SHAPES (EER pictures). In STEP 1 and STEP 3, if you see one of these, do this instead:**
<!-- widths: 1.35,2.6,2.32 -->
| You see | Do this (plug in) | Example (HOTEL picture, section A) |
|---|---|---|
| oval with smaller ovals (composite) | STEP 1: write the small ovals as columns, drop the big one | Address(Street, City) → HOTEL(..., Street, City) |
| double oval (multi-valued) | STEP 1: NEW table [BOX]_[OVAL](__*box key*__, __[oval]__), both underlined. "[oval] is multi-valued, so it gets its own table." | HOTEL_EMAIL(__*HNR*__, __Email__) |
| dashed oval (derived) | leave it out: "[oval] is derived from [source], so it is calculated, not stored." | Age: not stored |
| double rectangle (weak) + double diamond | STEP 3: key = owner's key + its own partial key, BOTH underlined; owner key italic, NOT NULL. "[WEAK] is weak, so its key combines [owner key] and [partial key]." | ROOM(__*HNR*__, __RNR__, Beds). HNR refers to HOTEL, NOT NULL. |
| diamond with 3 lines (ternary) | STEP 3: new table with ALL 3 keys underlined + italic, diamond ovals plain | BOOKING(__*TNR*__, __*ANR*__, __*HNR*__, price) |
| circle with d/o, p/t (specialization) | STEP 3: use Option 1 by default: superclass table + one table per subclass, subclass key = superclass key (underlined + italic). Then STEP 4 adds: t → total lost, d → disjoint lost. | ARTIST(__ANR__, aname) · SINGER(__*ANR*__, music style) · ACTOR(__*ANR*__). ANR refers to ARTIST. |
| big box around a diamond (aggregation) | STEP 3: the inner diamond's table gets the outer link as a column | PARTICIPATION(__*CNR*__, __*PNR*__, *CONTNR*, date), see C6 |
- Specialization sentence: "[SUPER] / [SUB] are mapped with option 1 (one table per class, each subclass key is a foreign key to [SUPER]), because it keeps every attribute in one place with no NULLs. The tables cannot enforce that [the specialization is total: every SUPER is in a subclass] / [it is disjoint: no SUPER is in two subclasses]." Other options + trade-offs: C4.
- **HOTEL FINAL ANSWER:** HOTEL(__HNR__, Hname, Street, City) · HOTEL_EMAIL(__*HNR*__, __Email__): HNR refers to HOTEL, NOT NULL · ROOM(__*HNR*__, __RNR__, Beds): HNR refers to HOTEL, NOT NULL. Age is derived, not stored. **Enforced:** each room belongs to exactly one hotel (HNR NOT NULL in ROOM). Nothing else has a min 1.
**STEP 4. MIN-1 SWEEP (the "can't enforce" list, always write it).** Back to the picture. Finger on every number whose MIN is 1. Skip anything starting with 0. **Go NUMBER by number, NOT box by box:** write one row per number, "[number] touching [box] ([diamond]) → yes / no". Going by box hides the 1..N's, and those are the answers.
<!-- widths: 1.2,1.6,3.47 -->
| Number | Enforced? | Why |
|---|---|---|
| 1..1 | YES | it became a NOT NULL column in step 3 |
| 1..N | NO, list it | nothing forces at least one row to point at / pair with it |
- Then add any rule that connects TWO diamonds (always NO). Also lost: exact counts, time order, value ranges, total/disjoint specialization.
- Write, enforced: "**Enforced:** each [box] has exactly one [other box], because [key] is a NOT NULL foreign key in [TABLE]."
- Write, lost: "**Not enforced:** the tables cannot enforce that [rule in words], because [reason]. It must be enforced by application code."
<!-- widths: 2.0,4.27 -->
| Kind of lost rule | "because..." |
|---|---|
| a 1..N | "...nothing forces at least one [row] to point at it." Both blanks = the box the 1..N TOUCHES ("one or more projects ... at least one project"). |
| a min 1 inside a new table | "...it is stored in a separate table, and nothing forces a row to exist there." |
| a rule linking two diamonds | "...it connects two relationships, and a foreign key can only check one." |
- HR: 1..1 WORKS IN, 1..1 IN CHARGE OF, 1..1 MANAGES → enforced. 1..N touching EMPLOYEE (WORKS IN), 1..N touching PROJECT (IN CHARGE OF) → lost. Two diamonds: a manager should work in the department they manage (MANAGES + WORKS IN) → lost.
**STEP 5. ASSEMBLE THE FINAL ANSWER (copy, in this order):** (a) your table list from step 1 WITH the step 3 columns added, plus the step 3 new tables, each with its "refers to" line · (b) the Enforced lines from step 4 · (c) the Not enforced lines from step 4. Done.
- **HR FINAL ANSWER:** EMPLOYEE(__SSN__, ename, address, *dnr*, *SupSSN*): dnr refers to DEPARTMENT, NOT NULL; SupSSN refers to EMPLOYEE, NULL allowed · DEPARTMENT(__dnr__, dname, dlocation, *MgrSSN*): MgrSSN refers to EMPLOYEE, NOT NULL, UNIQUE · PROJECT(__pnr__, pname, pduration, *dnr*): dnr refers to DEPARTMENT, NOT NULL · WORKS_ON(__*SSN*__, __*pnr*__, hours): SSN refers to EMPLOYEE, pnr refers to PROJECT, all NOT NULL. **Enforced:** each employee works in exactly one department, each project has exactly one department, each department has exactly one manager (NOT NULL foreign keys). **Not enforced:** each department has one or more employees; each department is in charge of one or more projects (nothing forces at least one row to point at it); a manager works in the department they manage (connects two relationships). Application code.
**NOTES (the why, if you blank):**
- 1:N = one-to-many, M:N = many-to-many (M and N are just two letters for "many"; the two manys can be different amounts). Read them from the MAXES only.
- ..1 = "only one" = fits in one cell → column. ..N = "many" = T1, T2, T3 in one cell breaks 1NF → new table, one row per pairing.
- **A foreign key is a COPY of another table's primary key** (same values, nothing combined, not a superkey). Only the NAME may change, for its role (MgrSSN, SupSSN both hold SSNs from EMPLOYEE). PQ: the ID column in your main table you merge on. **One diamond = one foreign key column**, never shared (Alice's boss is not always who runs her department).
- **"Refers to":** LEFT = a column (lowercase). RIGHT = the TABLE it came from. RIGHT: "SupSSN refers to EMPLOYEE". WRONG: "SupSSN refers to SSN", "SESSION refers to TEACHER".
- Never combine two box tables. 1:N adds a column, M:N adds a table, the box tables stay.
- Course admin version: SESSION(__location__, __date__, *cnb*) · QUALIFIED(__*cnb*__, __*tnb*__) · TEACHES(__*tnb*__, __*location*__, __*date*__) · ENROLLMENT(__*location*__, __*date*__, __*snb*__, result) · PREREQUISITE(__*cnb*__, __*prereq_cnb*__). Lost: each session has one or more teachers; teach only courses you're qualified for.

## A. ER/EER DETAIL (backup for F3)

### A1 Notation limits + ternary
- **min** is 0 or 1 only. **max** is 1 or N only. "Exactly 2 referees", "max 6 passengers" CANNOT be drawn → document as a rule.
- **Roles** = the two reading directions (supplies / supplied by); never skip them on a recursive one.
- Ternary: **fix two, count the third.** Number next to C = "each (A, B) pair has min..max C". OFFERS: each (course, semester) has 1..N instructors.

### A2 EER symbols
<!-- widths: 2.6,3.67 -->
| Symbol | Means |
|---|---|
| rectangle / double rectangle | entity type / weak entity type |
| rhombus / double rhombus | relationship type / identifying rel. (weak borrows key here) |
| ellipse; __underlined__ | attribute type; key attribute type (can be a combo: flight nr + date) |
| on weak entity: solid underline / dashed underline | partial key (RNR) / key borrowed from owner (HNR) |
| ellipse with sub-ellipses | composite (name, address) |
| double ellipse | multi-valued (email, phones) |
| dashed ellipse | derived (age from birth date) |
| circle d / o; t or p on superclass line | disjoint / overlap; total / partial specialization |
| arc on subclass line | subset symbol (IS-A) |
| circle u (+ t / p) | categorization (union) |
| box around 2 entities + their rel. | aggregation (aggregate entity type) |
| not drawn at all | domains (allowed values), relationship instances |

![](diagrams/cheat_er.png){w=5.6}

### A3 Weak vs existence-dependent
- **Weak** = no key of its own; identified only through the owner. Key = partial key + borrowed owner key. Always existence-dependent: the 1..1 is drawn **next to the OWNER** (each room has 1..1 hotel).
- **Existence-dependent but NOT weak**: PURCHASE ORDER has 1..1 SUPPLIER but its own PONR. Test: **own key? → not weak.**
- Weak-entity version of a ternary: SUPPLY weak on SUPPLIER, PRODUCT, PROJECT (min 1 each), key = 3 borrowed keys; use when the tool only does binary.

### A4 Relationship attributes + ternary vs binaries
- 1:1 or 1:N: a relationship attribute may migrate to a participating entity. **M:N: must stay on the relationship.**
- Binaries SUPPLIES, CAN_SUPPLY, USES **lose the triple**: who supplies pens to Project 1? Unknown. No home for quantity. Prove it with instance rows. Binaries CAN add meaning next to a ternary (QUALIFIED beside OFFERS).

### A5 Specialization / generalization
- IS-A. Subclass inherits ALL attributes and relationships of the superclass; adds own attributes (singer: music style) and own relationships (actor acts in movies). Specialization = top-down; generalization = bottom-up. Same picture.
- **Disjointness = HOW MANY subclasses** (d at most 1, o several). **Completeness = WHETHER AT LEAST ONE** (t every superclass entity in some subclass, p may be in none). 4 combos. Book: ARTIST → SINGER, ACTOR = o, p. PERSON → PROFESSOR, STUDENT = d, t.
- Hierarchy: 1 superclass per subclass (STUDENT → BACHELOR, MASTER, PHD). Lattice: shared subclass, multiple inheritance from ALL parents (TRIKE; AMPHIBIAN).
- Specialize instead of a "type" attribute when kinds have own attributes, own relationships, or overlap.

### A6 Categorization (union) + aggregation
- Category = 1 subclass of several DIFFERENT superclasses; subset of the union; circle "u". **Selective inheritance** (only from the superclass it belongs to). t: all superclass entities belong; p: not all. **Only TOTAL categorization can be redrawn as a specialization.** One thing split into kinds → specialization; unrelated things playing one role (owner = person OR company) → categorization.

![](diagrams/cheat_spec_cat.png){w=4.6}

- **Aggregation**: entity types + their relationship combined into a higher-level aggregate entity type, used when it has **own attributes and/or relationships** (PARTICIPATION has date; each participation 1..1 contract).

![](diagrams/cheat_agg.png){w=5.2}

### A7 What ER/EER CANNOT express: the book's 4 families
- **1 Temporal** (model is a snapshot): project assigned after 1 month; can't return to a dept he managed; Sober pick-up before drop-off, no overlapping bookings.
- **2 Consistency across relationship types**: manager must work in the dept he manages; employees only on their dept's projects; supplier only on POs for products it can supply; Sober: can't book a ride with own car.
- **3 Domains**: hours > 0; prodtype in {red, white, sparkling}; supstatus 0 to 100; Sober PASSENGERS 0 to 6.
- **4 Functions**: compute salary, average projects per employee (UML methods can).
- Fix: document as business rules + enforce in application code (UML: OCL). **If it CAN be drawn, draw it**; documenting a drawable rule loses marks.

### A8 Modeling judgment calls
- **Attribute or entity?** Own attributes, own relationships, appointed/assigned, or changes over time (supervisor, department) → entity + relationship.
- **On entity or relationship?** Value depends on the pair (hours, rate per production, quantity per order line) → relationship attribute.
- **Binary, ternary, aggregation?** Needs all 3 at once → ternary. Relationship instance needs its own attributes/relationship → aggregation. Independent pairs → binaries.
- **Weak or strong?** Unique own identifier → strong (even if existence-dependent).
- Design steps: entities → relationships + degree → cardinalities → attribute kinds → link attributes → keys → weak → spec/cat/agg + d/o, t/p → list what cannot be modeled.

### A9 Book example models
- **HR ER**: employee works in 1..1 dept, dept 1..N employees; dept managed by 1..1 employee, employee manages 0..1 dept; dept in charge of 1..N projects, project 1..1 dept; employee works on 0..N projects, project 0..M employees (hours); employee supervises 0..N, supervised by 0..1.
- **HR EER**: EMPLOYEE partially specialized into MANAGER; MANAGES links MANAGER to DEPARTMENT; DEPARTMENT + PROJECT aggregated into ALLOCATION; ALLOCATION in WORKS ON with EMPLOYEE.
- **PO ER**: supplier 0..N products, product 0..M suppliers (purchase_price, deliv_period); PO 1..1 supplier; PO 1..N products (PO_LINE: quantity).

## B. UML (prof Oct 28: very low priority)
- Class = entity type; association = relationship; association class (dashed line) = relationship with attributes; qualified association = weak entity; hollow triangle = specialization; hollow diamond = shared aggregation, filled = composition (part dies with whole); methods have no EER equivalent; no keys (OIDs). Multiplicity \* / 0..1 / 1..\* / 1 = 0..N / 0..1 / 1..N / 1..1, read look-across. Access - private, + public, # protected.
- Book HR UML: 6 classes incl. 2 association classes (Manages, Works_On), no qualified associations. Sober UML: 9 classes, association class INVOLVED.

## C. MAP EER → RELATIONAL (Ch 6.3-6.4)

Write: R(__PK__, attr, *FK*) then "FK *X* refers to Y in Z, NOT NULL / NULL ALLOWED". Then **"Semantics lost: ..."**. Correct mapping gives a normalized model automatically.

### C1 Recipe
- **Entity type** → relation. Simple attr → column; composite → its components; key attr → PK (other keys → alternative keys).
- **Weak entity** → relation + *FK* to owner PK, **NOT NULL**; PK = partial key + FK. Room(__RNR, *HNR*__, beds).
- **1:1** → FK on one side. Existence dependency → FK in the existence-dependent relation, NOT NULL. Rel. attributes go with the FK.
- **1:N** → FK in the **N-side** relation → PK of the 1-side. NOT NULL if min 1, else NULL ALLOWED. Rel. attributes to the N side.
- **M:N** → new relation; PK = the 2 FKs (so NOT NULL); rel. attributes inside. WORKS_ON(__*SSN*, *PNR*__, hours).
- **Unary 1:1 / 1:N** → FK to own PK with role name (supervisor), NULL allowed if min 0. **Unary M:N** → new relation SUPERVISION(__*Supervisor*, *Supervisee*__), both NOT NULL.
- **n-ary** → new relation, FK to each of the n relations, PK = **all** FKs (NOT NULL) + rel. attributes. BOOKING(__*TNR*, *ANR*, *HNR*__, price).
- **Multi-valued attr** → new relation: value + FK to owner. PK by business rule: value alone if a phone belongs to 1 employee; value + FK if shared. EMP-PHONE(__PhoneNr__, *SSN*).

### C2 The enforcement rule (explains every "lost" case)
- An FK constrains only **the row that holds it**: NOT NULL → that row's min 1; single-valued → that row's max 1.
- Nothing limits how many rows point AT a referenced row → a **min 1 or max 1 on the referenced side is always lost**. Max N is never lost.
- Lost semantics → document + enforce in application code.

### C3 Cardinality lookup (each A has x B)
<!-- widths: 2.35,1.95,1.97 -->
| Case (book example) | FK goes / NULL? | Kept, lost |
|---|---|---|
| 1:1 MANAGES: each dept 1..1 employee, each employee 0..1 dept | DEPARTMENT.*SSN*, NOT NULL | 3/4. Lost: employee max 1 (can manage 3 depts) |
| same, FK in EMPLOYEE instead | EMPLOYEE.*DNR*, NULL ALLOWED | 2/4. Lost: dept min 1 + max 1; many NULLs. Worse |
| 1:N WORKS_IN: each emp 1..1 dept, each dept 1..N emps | EMPLOYEE.*DNR*, NOT NULL | 3/4. Lost: dept min 1 |
| 1:N ON_ORDER: each PO 1..1 supplier, each supplier 0..N POs | PURCHASE_ORDER.*SUPNR*, NOT NULL | 4/4 |
| M:N 0..N both (WORKS_ON) | new relation, PK = 2 FKs | 4/4 |
| M:N with min 1 on both sides | same | 2/4. Lost: both min 1 |
| unary 1:1 supervises (0..1 each) | EMPLOYEE.*supervisor*, NULL ALLOWED | 3/4. Lost: max 1 supervisee |
| unary 1:N (supervises 0..N) | same FK | 4/4 |
| unary M:N | SUPERVISION(2 FKs) | 4/4; any min 1 lost |
| n-ary BOOKING / OFFERS | new relation, PK = all FKs | BOOKING 6/6; OFFERS: min 1 lost |
| weak ROOM: each room 1..1 hotel, hotel 0..N rooms | ROOM.*HNR* in PK, NOT NULL | 4/4 |

### C4 Specialization: 3 options
- **Opt 1**: relation for superclass + each subclass; subclass PK = FK to superclass. ARTIST(__ANR__, aname), SINGER(__*ANR*__, music style), ACTOR(__*ANR*__).
- **Opt 2**: subclass relations only, superclass attrs copied into each. SINGER(__ANR__, aname, music style), ACTOR(__ANR__, aname).
- **Opt 3**: one relation + type attribute: ARTIST(__ANR__, aname, music style, discipline). Discipline values encode the characteristics.

<!-- widths: 0.6,1.75,2.1,1.82 -->
| | Opt 1 | Opt 2 | Opt 3 |
|---|---|---|---|
| d, t | lost: total + disjoint | total ok; lost: disjoint | all ok; many NULLs |
| d, p | lost: disjoint | NOT usable (p-only entity has no table) | all ok; NULLs |
| o, t | lost: total | ok; overlap = duplicated rows | all ok; NULLs |
| o, p | perfect | NOT usable | all ok; NULLs |

- Opt 1 when the superclass has its own relationships (Sober: CAR, RIDE). Lattice: PHD-STUDENT(__*SSN*, *SNR*__) FKs to EMPLOYEE + STUDENT; total not enforceable.

### C5 Categorization
- Category gets a new **surrogate key**: ACCOUNT-HOLDER(__CustNo__, ...). Add CustNo as FK **in each superclass** relation: PERSON(__PNR__, ..., *CustNo*), COMPANY(__CNR__, ..., *CustNo*). FK **NOT NULL if total, NULL ALLOWED if partial**. Superclasses share one key type → reuse it, no surrogate.
- Lost: (1) a category row may match no superclass row (subset-of-union not guaranteed); (2) a person and a company can share a CustNo (holder is both).

### C6 Aggregation
- PARTICIPATION(__*CNR*, *PNR*__, *CONTNR*, date): PK = FKs to CONSULTANT + PROJECT; CONTNR FK to CONTRACT **NOT NULL** (1..1 contract); aggregate's own attribute (date) inside. Plus CONSULTANT, PROJECT, CONTRACT relations.

### C7 Worked example: book HR model → relations
EER: each employee works in 1..1 dept, dept has 1..N employees; each dept managed by 1..1 employee, employee manages 0..1 dept; each project in charge of 1..1 dept, dept has 1..N projects (figure 3.21 says 1..N); WORKS_ON M:N 0..N both with hours; employee supervised by 0..1, supervises 0..N.
- EMPLOYEE(__SSN__, ename, streetaddress, city, sex, dateofbirth, *MNR*, *DNR*): MNR → SSN in EMPLOYEE, NULL ALLOWED; DNR → DEPARTMENT, NOT NULL.
- DEPARTMENT(__DNR__, dname, dlocation, *MGNR*): MGNR → SSN in EMPLOYEE, NOT NULL.
- PROJECT(__PNR__, pname, pduration, *DNR*): DNR → DEPARTMENT, NOT NULL.
- WORKS_ON(__*SSN*, *PNR*__, HOURS): both NOT NULL.
- Composite address → streetaddress, city. Multi-valued phone would add EMP-PHONE(__PhoneNr__, *SSN*).
- **Lost**: dept min 1 employee; one employee can manage several depts; manager works in own dept (ER limit); employees only on own dept's projects (ER limit).

### C8 Book Sober mapping (scenario conclusion)
- 10 relations. Both specializations (RIDE → RIDE HAILING, RIDE SHARING; CAR → SOBER CAR, OTHER CAR) mapped with **Opt 1** because the superclasses have relationships (RIDE with CAR, CAR with ACCIDENT).
- Total + disjoint in EER, **not enforceable**: a CAR row in neither subclass (partial), or in both (overlap).
- OPERATED BY, LEAD CUSTOMER, OWNS: all 4 cardinalities kept. Min 1 of BOOK and INVOLVED **lost** (an accident with no car can be inserted).
- Full schema (FKs all NOT NULL): CAR(__CAR-NR__, CARTYPE); SOBER CAR(__*S-CAR-NR*__) → CAR; OTHER CAR(__*O-CAR-NR*__, *O-CUST-NR*) → CAR, CUSTOMER; ACCIDENT(__ACC-NR__, ACC-DATE-TIME, ACC-LOCATION); INVOLVED(__*I-CAR-NR*, *I-ACC-NR*__, DAMAGE AMOUNT); RIDE(__RIDE-NR__, PICKUP-DATE-TIME, DROPOFF-DATE-TIME, DURATION, PICKUP-LOC, DROPOFF-LOC, DISTANCE, FEE, *R-CAR-NR*); RIDE HAILING(__*H-RIDE-NR*__, PASSENGERS, WAIT-TIME, REQUEST-TYPE, *H-CUST-NR*); RIDE SHARING(__*S-RIDE-NR*__); CUSTOMER(__CUST-NR__, CUST-NAME); BOOK(__*B-CUST-NR*, *B-S-RIDE-NR*__).
- Note: DURATION (derivable) is still stored as a column in the book's RIDE.

### C9 ER → relational summary (Table 6.4)
entity type → relation; weak entity type → FK (in PK); 1:1 or 1:N → FK; M:N → new relation with 2 FKs; n-ary → new relation with n FKs; simple attr → attribute; composite → component attributes; multi-valued → relation + FK; key attr → primary or alternative key.

### C10 FK facts (book review questions)
- An FK may refer to the PK of its OWN relation (unary: supervisor → SSN). A relation may have several FKs, or none. An FK can be NULL unless declared NOT NULL.
- One-table model of a 1:N (country, athlete) repeats the "one" side's data.
- SUPERVISOR NULL allowed → an employee need not have a supervisor; MGNR NOT NULL in DEPARTMENT → each dept has exactly 1 manager, but one employee can manage several depts.
- Spec Opt 1 (sub PK = FK) enforces neither completeness nor disjointness. Dropping the superclass relation (Opt 2) makes completeness enforceable.
- Bridge relations (2-FK PKs) let both sides be "many". Partial specialization with 1 subclass fits Opt 1 with nothing lost: STUDENT + REPRESENTATIVE(__*S-StudentID*__, Email).

<!-- small -->
## D. RELATIONAL MODEL (Ch 6.1)
- Relation = **set** of tuples: no duplicate tuples, no tuple order (values inside a tuple ARE ordered). Entity type → relation, entity → tuple, attribute type → column name, attribute → cell.
- Domain = range of admissible values (SUPNR integer 1 to 9999). NULL = missing, irrelevant, not applicable (not 0, not "").
- Relation = a subset of the Cartesian product of its domains. A domain can be reused: BillOfMaterial(majorprodnr, minorprodnr, quantity) both on the product-number domain.
- Book PO model: SUPPLIER(__SUPNR__, SUPNAME, SUPADDRESS, SUPCITY, SUPSTATUS), PRODUCT(__PRODNR__, PRODNAME, PRODTYPE, AVAILABLE QUANTITY), SUPPLIES(__*SUPNR*, *PRODNR*__, PURCHASE_PRICE, DELIV_PERIOD), PURCHASE_ORDER(__PONR__, PODATE, *SUPNR*), PO_LINE(__*PONR*, *PRODNR*__, QUANTITY).

<!-- widths: 1.5,4.77 -->
| Constraint | Rule |
|---|---|
| Domain | every value atomic + single + from dom(A) (= 1NF) |
| Key | every relation has at least 1 key |
| Entity integrity | PK attributes NOT NULL |
| Referential integrity | FK has the same domain as the PK it refers to; FK value occurs as that PK value **or is NULL** |

<!-- widths: 1.4,4.87 -->
| Key | Definition |
|---|---|
| superkey | attribute set no 2 tuples share; may hold redundant attributes; all attributes = default superkey |
| key | minimal superkey: drop any attribute → not a superkey. (Studentnr, Name) is a superkey, not a key |
| candidate key | every key of the relation (PRODNR and PRODNAME) |
| primary key | candidate chosen to identify tuples + link relations; NOT NULL |
| alternative key | the other candidates (NOT NULL optional) |
| foreign key | attribute set of R1, same domain as PK of R2; matches an existing PK value or NULL |

## E. NORMALIZATION THEORY (Ch 6.2, backup for F2)
- Goal: no redundancy → no insertion, deletion, update anomalies. Benefits: logical (clear meaning, correct queries) + implementation (efficient storage, fewer inconsistent updates).
- **Anomalies** (book SUPPLIES, PK = SUPNR + PRODNR): **insertion** = can't add a product with no supplier (PK part would be NULL: entity integrity); **deletion** = deleting a supplier's rows loses its product data; **update** = changing an address means many rows, risk of inconsistency. Guidelines: meaningful names; don't mix entity types; avoid excessive NULLs (SUPTWITTER → SUPPLIER-TWITTER).
- **FD X → Y**: X value determines one Y value. **Full**: removing any attribute of X breaks it. **Partial**: part of X suffices ({SSN, PNUMBER} → PNAME). **Transitive**: X → Z → Y, Z not a key nor part of one. **Trivial**: Y subset of X. **Multi-valued X →→ Y**: X determines a SET of Y, independent of other attributes.
- 2NF/3NF judge only NON-prime attributes. BCNF: every non-trivial X → Y has X a superkey. 4NF: every non-trivial X →→ Y has X a superkey.
- Book 1NF: DEPARTMENT(DNUMBER, DLOCATION multi, DMGRSSN) → DEPARTMENT(__DNUMBER__, DMGRSSN), DEP-LOCATION(__*DNUMBER*, DLOCATION__). Book 2NF: R1(SSN, PNUMBER, PNAME, HOURS) → WORKS-ON(__SSN, PNUMBER__, HOURS), PROJECT(__PNUMBER__, PNAME). Book 3NF: R1(SSN, ENAME, DNUMBER, DNAME, DMGRSSN) → EMPLOYEE(__SSN__, ENAME, *DNUMBER*), DEPARTMENT(__DNUMBER__, DNAME, DMGRSSN). Book BCNF: SUPNR → SUPNAME (names unique) → SUPPLIES(__SUPNR, PRODNR__, QUANTITY), SUPPLIER(__SUPNR__, SUPNAME). Book 4NF: course/instructor/textbook → R11(course, textbook), R12(course, instructor).

## F. CH 1, 2, 3, 4 QUICK REFERENCE (insurance for short theory questions)

### F1 Ch 1 Fundamentals
- **Database**: related data items for a business process / problem setting, for target users + apps. **DBMS**: software to define, create, use, maintain a database (MySQL = open source). **Database system** = DBMS + database.
- **File-based approach**: each app has own files + data definitions. Problems: duplicate data, inconsistent data, **strong app-data coupling** (file change → change every app), hard concurrency control, hard integration; each app codes its own access procedures.
- **Database approach**: data stored + managed centrally by DBMS; DBMS stores raw data + **metadata** (data definitions, in catalog); declarative SQL (what, not how).
- **Database model / schema**: description of the data, set at design, rarely changes, in catalog. **Database state**: the data at a moment, changes constantly.
- **Data models**: **conceptual** (high-level, implementation-independent; EER or OO; info architect + business user) → **logical** (implementation environment: hierarchical, CODASYL, relational, OO, extended relational, XML, NoSQL) → **internal** (physical storage, formats, indexes; DBMS-specific). **External** = views (subsets of logical model per app/user group).
- **Three-layer architecture**: external (views; access control, security) / conceptual-logical / internal. 4 models in 3 layers (three-schema, NOT three-tier).
- **Physical data independence**: change internal storage (indexes, reorganize) without changing apps, views, logical model. **Logical data independence**: change conceptual/logical model with minimal impact on apps; views shield.
- **Catalog** = heart of the DBMS: definitions of views, logical + internal models. **Conceptual model typically NOT stored.**
- **Users**: information architect (conceptual model, with business user); database designer (conceptual → logical + internal); DBA (implement + monitor: response time, throughput, storage); application developer (his data needs become views); business user (runs apps, interactive queries).
- **DDL** (DBA): defines external, logical, internal models → catalog. **DML**: retrieve, insert, delete, modify; embedded or interactive. SQL = both.
- **Advantages**: data independence; structured, semi-structured, unstructured data; modeling; managed redundancy; integrity rules (**syntactic** = representation: ID integer, date format; **semantic** = meaning: ID unique, balance > 0, no deleting a customer with pending invoices) stored centrally in catalog; concurrency control; backup (full / incremental) + recovery; security (authorization in catalog); performance utilities.
- **ACID**: Atomicity (all or nothing), Consistency (consistent → consistent), Isolation (as if alone), Durability (committed = permanent). Lost update: T1 overwrites T2's write.
- KPIs: response time, throughput, space utilization. Structured / semi-structured (XML, NoSQL) / unstructured (text, images).
- Review facts: DDL defines external, logical AND internal; a view need not show the whole logical model; logical independence sits between external and conceptual/logical; "employee never earns more than the manager" = semantic rule.

### F2 Ch 2 Architecture + categorization
- **Connection manager**: sets up connection, checks credentials, returns handle. **Security manager**: checks privileges (catalog). **DDL compiler**: parse, syntax check, translate, register in **catalog**.
- **Query processor**: DML compiler → parser → rewriter → optimizer → executor. **Procedural DML** = record-at-a-time, HOW (no query processor). **Declarative DML** = set-at-a-time, WHAT (SQL). **Impedance mismatch**: OO host language vs relational DBMS; fix: OODBMS or middleware.
- **Parser**: syntax + semantic check against catalog. **Rewriter**: simplifies **independent of DB state**. **Optimizer**: uses **current state** + indexes + catalog statistics; costs plans on I/O, CPU, time. **Executor**: runs the plan via storage manager.
- **Storage manager**: **transaction** mgr (ACID, commit / rollback); **buffer** mgr (cache; **20/80 law**; replacement strategy); **lock** mgr (read/write locks, lock table); **recovery** mgr (logfile, undo, crash recovery).
- **Utilities**: loading, reorganization, performance monitoring, user management, backup + recovery. **Interfaces**: web, query language, command-line, forms, GUI, natural language, API, admin, network.
- Ideally 3 DDLs (internal, logical, external); most RDBMSs use one (SQL) with 3 instruction sets. A connection runs as a process or a thread. The database holds raw data + catalog (model, metadata, indexes). Sober: legacy CODASYL (record-at-a-time) → RDBMS (set-at-a-time); OLTP rides, OLAP hot spots; NoSQL / sensor / GIS for car locations; ORDBMS for multimedia.
- **4 categorization criteria**: data model, simultaneous access, architecture, usage.
- **Data model**: hierarchical (tree; procedural, no query processor; IMS, Windows Registry); network/CODASYL (legacy); **relational** (declarative, set-oriented, data independence); OO (no impedance mismatch; niche); object-relational (UDTs, UDFs, collections, inheritance); XML (native vs enabled); NoSQL (key-value, document, column, graph).
- **Access**: single- vs multi-user. **Architecture**: centralized; client-server (fat client / fat server); n-tier; cloud; **federated** (one interface over many sources, hides distribution + heterogeneity); in-memory (SAP Hana). **Usage**: **OLTP** (many short real-time transactions); **OLAP** (complex queries, decisions); big data; multimedia; spatial (GIS); sensor; mobile (small footprint, sync, self-managing); open source.

### F3 Ch 3 design phases
- Requirements (info architect + business user) → **conceptual design** (graphical, DBMS-independent; document its limits) → **logical design** (designer; DBMS TYPE known, product NOT; mapping may lose semantics → document; views) → **physical design** (product known, **DDL generated**, catalog). Semantics lost at any step get documented.

### F4 Ch 4 Organizational aspects
- **Catalog** = data dictionary = repository: what is stored where, owner, access, definitions, transactions, replication, integrity rules, backup. Integrated (preferred) vs standalone (manual). DDL compiler writes it; DML compiler + query processor read it; holds **statistics** (tuning, optimizer). Oracle: data dictionary; SQL Server: system catalog; DB2: system catalog; MySQL: information schema. **Metamodel** = data model for metadata.
- **Data quality** = "fitness for use" (relative to the task); GIGO; ~10% of customers move each year. Accuracy issues often trace to another dimension (US date format = representation; old address = timeliness). Categories (Wang): **intrinsic** (accuracy, objectivity, reputation); **contextual** (completeness, amount, value-added, relevance, timeliness, actionable); **representation** (interpretable, understandable, consistency, concise, alignment); **access** (accessibility, security, traceability).
- Completeness: **schema** (missing entity/attribute types) / **column** (missing values) / **population** (missing members); a NULL email is not incomplete if the person has none. Trade-offs: security vs accessibility; timeliness vs completeness. Causes: multiple sources → consistency; subjective judgment → objectivity; limited resources or volume → accessibility; changing needs → relevance.
- **Data governance**: company-wide measure, monitor, improve DQ; frameworks TDQM, TQM, CMMI, ISO 9000, CobiT, DMBOK, ITIL, Six Sigma. clear roles; data = asset; proactive; senior-management backed (Basel, Solvency). **TDQM: define → measure → analyze → improve** (iterative). No fix possible → annotate data with DQ metadata. Most firms: reactive, ad hoc.
- **Roles**: information architect (conceptual model with business users); database designer (conceptual → logical + internal, naming conventions); **data owner** (authority on a field, corrects it); **data steward** (DQ checks + metrics, starts corrective/preventive measures, does NOT fix); DBA (install, backup, tuning, security); data scientist (ICT + quantitative + business + communication + creativity). Roles can be merged (Sober hired 2 people).

## G. TRAP LIST
- Cardinality backwards: finger on the number, which box does it TOUCH? Weak entity: 1..1 by the OWNER.
- Only min 0/1, max 1/N. "Exactly 2", "max 6" → cannot draw, document it.
- Own key → NOT weak, even if existence-dependent. Partial key SOLID underline, borrowed owner key DASHED.
- Appointed / assigned / changes over time → entity + relationship, not attribute.
- Ternary split into binaries loses the triple: show instance rows.
- d/o = how many subclasses; t/p = whether at least one. Lattice (all parents) ≠ categorization (selective).
- UML weak entity = qualified association, NOT association class.
- Mapping: NOT NULL only enforces the FK row's min 1; referenced side's min 1 / max 1 always lost. Always write "Semantics lost".
- Spec Opt 2 only if TOTAL. Opt 1 cannot enforce total or disjoint. Opt 3 = all, NULLs. Categorization FK sits in the SUPERCLASS relations.
- Referential integrity ALLOWS NULL FK; "must have" needs NOT NULL on top.
- Catalog: no conceptual model. Physical independence = storage; logical = schema. Rewriter state-independent; optimizer state-dependent.
- Steward measures DQ, owner corrects. Logical design: DBMS type known, product not.
- Every answer needs a justification from the scenario or diagram. No justification = 0.
<!-- /small -->
