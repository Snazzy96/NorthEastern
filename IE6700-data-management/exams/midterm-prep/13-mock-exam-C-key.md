# Mock Exam C: Answer key, rubric and traps

How each question is laid out: **Model answer**, then **Rubric** (what earns full and partial credit), then **Traps** (the two or three ways people lose the points), then **Cheat-sheet line** (the line on your two A4 sheets that would have saved you).

Every rule in this key was checked against Lemahieu, vanden Broucke and Baesens (2018). Section numbers are given so you can look them up. PDF page numbers refer to the PDF copy in `readings/`.

Cardinalities read look-across, as in the Chapter 3 slides: the number next to entity type X says how many X one instance on the other side relates to.

---

## Question 1. Reading a model (12 points)

### (a) Yes, no, or cannot tell (6 points)

| # | Statement | Answer | What decides it |
|---|---|---|---|
| 1 | A run visits no agencies. | **No** | The 1..N next to AGENCY on VISITS. Each run visits one to N agencies, so the minimum is 1. |
| 2 | A new depot has no agencies. | **Yes** | The 0..N next to AGENCY on ASSIGNED TO. Each depot has zero to N agencies. |
| 3 | A satellite collects from two hubs. | **No** | The 0..1 on the *hub* role of COLLECTS FROM. Each satellite has at most one hub. |
| 4 | An agency is its own hub. | **Yes** | Nothing in a recursive relationship type stops the same entity from filling both roles. EER has no construct that says "the two ends must be different entities." |
| 5 | One van on two runs on the same day. | **Yes** | The 0..N next to RUN on USES. Each van has zero to N runs, and EER cannot compare dates. |
| 6 | A driver who is not a volunteer. | **No** | DRIVER hangs off VOLUNTEER with a subset arc. A subclass is an IS-A: every driver is a volunteer (Lemahieu 3.3.1). |

**Rubric.** 1 point per row: half for the answer, half for pointing at the right symbol. A correct yes/no with no pointer earns 0.5. "Cannot tell" earns nothing on any row here, because every statement is settled by the figure.

**Traps.**
- Row 4: answering "no, that makes no sense." The question is what the diagram *allows*, not what is sensible. Same trap as the hockey team playing itself in Practice Set 1, D2(b).
- Row 5: reading the 0..N on the wrong side. Thumb over VAN, look at RUN: the number next to RUN counts runs per van.
- Row 1: reading the 1..N next to AGENCY as "an agency is visited by at least one run." That is the reverse reading (the HW1 mistake).

**Cheat-sheet line.** "Each [other side] has [min..max] [this one]. Absence of a rule = allowed."

### (b) Two mismatches (4 points)

1. **cases delivered is on AGENCY. It belongs on VISITS.** The scenario says the driver records the cases "at each stop." The number depends on the run AND the agency: St. Mark's might get 12 cases on Monday's run and 8 on Thursday's. On AGENCY it can only hold one number per agency for all time. Move it to the VISITS diamond, next to stop order.
2. **DRIVES has 1..N next to DRIVER. It should be 1..1.** Read look-across: 1..N next to DRIVER says each run has one to N drivers. The scenario says a run "is driven by one driver." Change it to 1..1 next to DRIVER. The 0..N next to RUN (a driver drives zero to N runs) stays.

**Rubric.** 2 points each: 1 for spotting the place, 1 for the fix with the scenario sentence that proves it. Missing attributes such as an agency's address are omissions in a partial draft, not mismatches. They earn nothing unless the two real mismatches are also found.

**Traps.**
- Flagging COLLECTS FROM as wrong because "most agencies are neither." The 0..1 and 0..N already allow that.
- Fixing DRIVES by changing the 0..N next to RUN. That number is right. Write the sentence for each side before you change anything.

**Cheat-sheet line.** "A fact about the pair goes on the diamond (daily rate, jersey number, tasting fee, cases per stop)."

### (c) Number of stops (2 points)

A **derived attribute** "number of stops" on RUN, drawn as a **dashed ellipse**. It can be computed by counting the VISITS relationships of that run, so storing it would create a second copy that can disagree with the real visits (Lemahieu 3.2.3.5). Whether to store it later as a column is a design choice: the book's Sober model keeps a derived DURATION. Say which you chose and why.

**Rubric.** 1 for "derived, dashed ellipse, on RUN." 1 for the reason (computable from VISITS). Placing it on VISITS or AGENCY earns 0.

**Trap.** Putting it on VISITS. A count of stops describes the whole run, not one stop.

**Cheat-sheet line.** "Dashed ellipse = derived (age, counts, totals). Derived = computable from something already in the model."

---

## Question 2. Building the model (15 points)

![Key Q2](diagrams/examC_key_q2.png)

### (a) Agency kinds (4 points)

**Model answer.** A **specialization** of AGENCY into PANTRY, SHELTER and SCHOOL PROGRAM, with **o** (overlap) in the circle and **t** (total) next to the superclass line. Number of beds sits on SHELTER, school board on SCHOOL PROGRAM.

- **Overlap**, because "a few agencies run a pantry and a shelter from the same building." One agency can be in two subclasses.
- **Total**, because "every agency is a pantry, a shelter or a school program." No agency is left in the superclass alone.
- **Why not a type attribute.** A single-valued type attribute cannot say "pantry and shelter" for one agency. And bed count and school board would sit on AGENCY, NULL for most agencies. The subclasses carry their own attributes (Lemahieu 3.3.1).
- PANTRY has no attributes of its own. Keep it anyway: without it, "every agency is at least one of the three" cannot be drawn.

**Rubric.** 1 for choosing specialization with a reason. 1 for overlap with the quoted sentence. 1 for total with the quoted sentence. 1 for bed count and school board on the right subclasses. A type attribute with a solid argument (for example a multi-valued type plus documented NULLs) earns 2 of 4 at most.

**Traps.**
- Defaulting to disjoint because three kinds "sound exclusive." The pantry-and-shelter sentence is planted to force overlap.
- Writing partial out of habit. Practice Set 1 and Mock A were both partial. This one is total.
- Dropping PANTRY because it has no attributes, which silently breaks totality.

**Cheat-sheet line.** "d/o = how many subclasses (at most one vs several). t/p = whether every superclass entity lands in at least one. Quote the sentence for each."

### (b) Hubs and satellites (3 points)

**Model answer.** A recursive (unary) relationship type COLLECTS FROM on AGENCY with two role names, *hub* and *satellite*.
- **0..1 on the hub role:** each satellite agency collects from zero or one hub. Most agencies collect from none, and no agency has two hubs.
- **0..N on the satellite role:** each hub agency serves zero to N satellites. The minimum has to be 0, because the role sits on AGENCY and most agencies are not hubs.

**Rubric.** 1 for a recursive relationship with both role names. 1 for each correct cardinality with its sentence.

**Traps.**
- Leaving out the role names. On a recursive relationship the diagram is unreadable without them (Lemahieu 3.2.4.1).
- Writing 1..N on the satellite role because "a hub by definition has satellites." The entity type is AGENCY, not HUB, so the minimum must allow agencies that are not hubs.

**Cheat-sheet line.** "Recursive = same entity type twice, ALWAYS name both roles, then read each number as 'each [other role] has min..max [this role]'."

### (c) Inspections (3 points)

**Model answer.** INSPECTION is a **weak entity type** (double rectangle) owned by AGENCY through an **identifying relationship type** UNDERGOES (double diamond).
- **inspection number** is the **partial key**, with a **solid** underline. Inspection 1 exists for every agency, so it identifies nothing on its own.
- **agency number** copied onto INSPECTION is the **borrowed** key, with a **dashed** underline. Full key = agency number plus inspection number.
- **1..1 next to AGENCY** (each inspection belongs to exactly one agency), **0..N next to INSPECTION** (an agency has zero to N inspections, zero for a brand-new agency). 1..N is also fine if you say "every agency is inspected" means at least once.

**Rubric.** 1 for weak entity plus identifying relationship. 1 for the underlines the right way round. 1 for cardinalities with the 1..1 next to the owner.

**Traps.**
- Swapping the underlines. The course and the book (Lemahieu 3.2.5, Figure 3.14) put the dashed line on the borrowed owner key, not on the partial key. Elmasri does it the other way.
- Putting the 1..1 next to INSPECTION. Look-across: the 1..1 sits next to the owner.

**Cheat-sheet line.** "Weak: double box + double diamond. Partial key SOLID, borrowed owner key DASHED. 1..1 next to the OWNER."

### (d) What EER can and cannot express (5 points)

| # | Rule | Answer | Construct or reason |
|---|---|---|---|
| 1 | An inspection cannot exist without its agency. | **Yes** | Weak entity type with identifying relationship (existence dependency, minimum 1 next to AGENCY). |
| 2 | A satellite's hub has the same home depot. | **No** | It ties two relationship types together (COLLECTS FROM and ASSIGNED TO). EER cannot guarantee consistency across multiple relationship types (Lemahieu 3.2.8). |
| 3 | A failed agency is re-inspected within 30 days. | **No** | Temporal constraint. The ER model is a snapshot and cannot express rules over a time interval (Lemahieu 3.2.8). |
| 4 | Best-before is later than date received. | **No** | A rule about the order of two dates. The book files this kind of rule (pick-up before drop-off, end date after start date) as a **temporal constraint** (Lemahieu 3.2.8, and the Sober scenario at the end of Chapter 3, PDF p211, where pick-up before drop-off is the example). Document it as a business rule, or write it in OCL in UML. |
| 5 | A donation is put away in at most one bay. | **Yes** | Maximum cardinality 1: 0..1 next to BAY on STORED IN. |

**Rubric.** 1 point each: half for yes or no, half for naming the construct or one of the book's four limitation families (temporal constraints, consistency across multiple relationship types, domains, functions). On row 4, "domain" or "compares two values" earns the half point only if you also say it cannot be drawn and must be documented.

**Traps.**
- Saying "no" to row 5 out of momentum. If it can be drawn, draw it. Documentation is only for rules that truly cannot be drawn (Discussion 4 lost two points this way).
- Answering "no" without naming why. The limitation categories are where the points are.

**Cheat-sheet line.** "EER CANNOT (book's four families): temporal (incl. date A after date B), consistency across relationship types, domains, functions. Course notation also has no counts beyond 0/1/N. EER CAN: min 1 (= existence dependency), max 1, weak, d/o, t/p."

---

## Question 3. Taking a position (13 points)

### (a) What the two associations store (4 points)

**Model answer.**

*enrols in* links (with the Enrolment association class holding the start date):
(St. Mark's, Fresh Produce, 2026-01-15), (St. Mark's, Weekend Backpacks, 2026-03-01), (Eastside, Fresh Produce, 2025-09-01), (Eastside, Holiday Hampers, 2025-11-20).

*coordinates* links:
(Dana, St. Mark's), (Luis, St. Mark's), (Luis, Eastside), (Dana, Eastside).

**No, Figure 2 cannot answer it.** The coordinates links say both Dana and Luis coordinate *something* at St. Mark's, and nothing connects a staff member to a program. St. Mark's has two enrolments and two coordinators, so the pairing is lost. The fact "Dana coordinates Fresh Produce at St. Mark's" is about three things at once, and pairs of two cannot rebuild it. This is the same loss as Lemahieu's ternary example, where three binary relationship types cannot say who supplies the pen for Project 1 (3.2.6, Figure 3.18).

**Rubric.** 1 for the enrols-in links. 1 for the coordinates links. 2 for "no" with the reason shown on the actual rows (two coordinators at St. Mark's, no staff-to-program link). "No, because it is a binary" without rows earns 1 of the 2.

**Traps.**
- Answering in general terms without listing rows. The question says "using Table 2." The rows are the proof.
- Missing that the multiplicity 1..* at the Staff end already allows several coordinators per agency, which is exactly why the answer is ambiguous.

**Cheat-sheet line.** "Ternary vs binaries: write the pair tables out. If two rows on one side match two on the other, the triple is lost."

### (b) Ternary or aggregation (5 points)

![Key Q3b](diagrams/examC_key_q3.png)

**Model answer (aggregation, the stronger choice).** Box AGENCY, ENROLS IN and PROGRAM into the aggregate ENROLMENT. Start date sits on ENROLS IN, inside the box. ENROLS IN has 0..N next to PROGRAM (each agency enrols in zero to N programs) and 0..N next to AGENCY (each program has zero to N agencies). STAFF relates to ENROLMENT through COORDINATES, with **1..1 next to STAFF** (each enrolment has exactly one coordinator) and **0..N next to ENROLMENT** (each staff member coordinates zero to many enrolments).

Why:
- The enrolment is a thing in its own right with its own attribute (start date) and its own relationship (coordination). That is exactly when Lemahieu recommends aggregation (3.3.3).
- The rule "exactly one coordinator per enrolment" becomes a plain 1..1, and it survives mapping: the aggregate becomes ENROLMENT(<u>agency_no, program_code</u>, start_date, staff_id NOT NULL), so the primary key allows one row per agency and program, and one staff_id in it (Lemahieu 6.4.3, the PARTICIPATION example).
- What the ternary cannot do: record an enrolment that has no coordinator yet (Dana leaves and nobody is assigned), because every ternary instance needs all three. And when a ternary is mapped, its primary key is the combination of all three foreign keys (Lemahieu 6.3.2.5), so the table would accept two coordinators for the same agency and program.

**If you pick the ternary.** COORDINATES among AGENCY, PROGRAM and STAFF, start date on the diamond, 1..1 next to STAFF (each agency-program pair has exactly one coordinator), 0..N next to AGENCY and next to PROGRAM. It is simpler to draw and answers the Q3(a) question. Full credit is possible if you justify it and honestly name what it costs (no enrolment without a coordinator, start date tied to the coordination fact).

**Rubric.** 1 for a correct drawing of the chosen construct. 1 for cardinalities on every participant read look-across. 1 for placing the start date. 1 for a justification tied to the scenario. 1 for one concrete thing the other option cannot do.

**Traps.**
- Hanging STAFF off the ENROLS IN diamond instead of off the aggregate box. Only the box can take part in another relationship.
- Writing 1..1 next to ENROLMENT. That would say each staff member coordinates exactly one enrolment.
- Choosing without naming the cost of your choice. "Take a position" questions reward the concession.

**Cheat-sheet line.** "Aggregation = box a relationship so it can have its own attributes and relationships. Ternary = one fact about three things, all three required."

### (c) Qualified association and OCL (4 points)

**(i) Model answer.** inspectionNo is a **qualifier** on a **qualified association**. It works as an index key: an agency combined with a given inspection number leads to at most one inspection. It is how UML draws a **weak entity type** (Lemahieu 3.4.5.3, Figure 3.37). The **1** at the Agency end says each inspection belongs to exactly one agency. The **0..1** at the Inspection end says that for one agency and one inspection number there is zero or one inspection.

**Rubric.** 1 for qualifier, index key and weak entity. 1 for both multiplicities in plain English.

**Trap.** Calling it an association class. An association class hangs off the line with a dashed tie and holds attributes of the link (like Enrolment). A qualifier is a key.

**(ii) Model answer.** **OCL** (Object Constraint Language), written as a class invariant:

```
Context: Agency
invariant: self.hub.homeDepot = self.homeDepot
```

A careful version guards agencies with no hub: `self.hub->notEmpty() implies self.hub.homeDepot = self.homeDepot`. Either earns full credit.

**Rubric.** 1 for naming OCL and saying it is an invariant on Agency. 1 for a rule that navigates through the role names (hub, homeDepot) and compares them.

**Trap.** Answering "a note" or "document it." UML can do better than EER here, and that is the point of the question.

**Cheat-sheet line.** "UML weak entity = qualified association (qualifier box on the OWNER end, 1 at owner, 0..1 at part). Rules EER cannot draw = OCL invariant."

---

## Question 4. From model to tables (15 points)

### (a) The schema (10 points)

Primary keys are underlined. FK = foreign key.

| Relation | Foreign keys |
|---|---|
| PERSON(<u>person_id</u>, first_name, last_name, date_of_birth, email_address, donor_no) | donor_no references DONOR, NULL ALLOWED |
| PERSON_PHONE(<u>person_id, phone_number</u>) | person_id references PERSON, NOT NULL |
| VOLUNTEER(<u>person_id</u>, background_check_date) | person_id references PERSON, NOT NULL |
| STAFF(<u>person_id</u>, job_title) | person_id references PERSON, NOT NULL |
| BUSINESS(<u>business_no</u>, legal_name, donor_no) | donor_no references DONOR, NULL ALLOWED |
| DONOR(<u>donor_no</u>, first_gift_date) | none |
| DEPOT(<u>depot_code</u>, name, street, city, postal_code, manager_id) | manager_id references STAFF, NOT NULL |
| BAY(<u>depot_code, bay_number</u>, temperature_zone) | depot_code references DEPOT, NOT NULL |
| DONATION(<u>donation_no</u>, date_received, donor_no, depot_code, bay_number) | donor_no references DONOR, NOT NULL. depot_code references DEPOT, NOT NULL. (depot_code, bay_number) references BAY, bay_number NULL ALLOWED |
| PRODUCT(<u>product_code</u>, description, category) | none |
| DONATION_LINE(<u>donation_no, product_code</u>, quantity, best_before_date) | donation_no references DONATION, product_code references PRODUCT, both NOT NULL |

Step by step, with the book rule behind each:
- **Strong entity types** become relations. The composite name and address are flattened into their parts (6.3.1). The derived age is left out here because it can be computed from date_of_birth. Keeping it is a design choice the book allows (Sober keeps DURATION), but then you must say how it stays correct.
- **Multi-valued phone numbers** get their own relation with the owner's key as FK. The PK is both columns because housemates can share a phone (6.3.3).
- **Weak BAY**: owner key depot_code as a NOT NULL FK, PK = partial key plus owner key (6.3.4).
- **1:1 MANAGES**: the FK goes in the existence-dependent side, DEPOT, as NOT NULL, because every depot has exactly one manager (6.3.2.1).
- **1:N GIVES and RECEIVES**: FK on the N side, DONATION, NOT NULL because the 1..1 next to DONOR and next to DEPOT make them mandatory (6.3.2.2).
- **1:N STORED IN**: FK to BAY's composite key on DONATION, NULL ALLOWED because of the 0..1 next to BAY. Strong answer: reuse depot_code for both FKs, so the composite FK (depot_code, bay_number) also forces the bay to be in the depot that received the donation, which the scenario wants ("one bay of the depot"). Two separate columns (bay_depot_code, bay_number) are also correct, but then a donation could sit in another depot's bay.
- **M:N CONTAINS**: a new relation with both FKs as the PK and the relationship attributes quantity and best-before date (6.3.2.3).
- **Specialization**: option 1, see (b).
- **Categorization**: DONOR gets its own relation with the surrogate key donor_no, and that key is added as a FK to each superclass relation, NULL ALLOWED because the categorization is partial (6.4.2). Riverbend's donor number is the surrogate key.

**Rubric (10).** Strong entities with composite flattened and age dropped or explicitly justified: 1. PERSON_PHONE: 1. BAY with composite PK: 1.5. MANAGES FK in DEPOT, NOT NULL: 1. GIVES and RECEIVES FKs in DONATION, NOT NULL: 1. STORED IN composite FK, NULL ALLOWED: 1. DONATION_LINE with both FKs as PK and both attributes: 1.5. VOLUNTEER and STAFF with person_id as PK and FK: 1. Categorization with donor_no in PERSON and BUSINESS, NULL ALLOWED: 1. Lose 0.5 per relation where the PK is not marked or a FK has no NULL rule.

**Traps.**
- Putting depot_code in STAFF for MANAGES. Book: put the FK in the existence-dependent relation. The depot needs a manager, the staff member does not need a depot.
- Making bay_number alone the FK, or BAY's PK just bay_number. Every depot has a bay 1.
- Mapping the categorization the wrong way round, with person_id and business_no inside DONOR. The book puts the surrogate key into each superclass relation.
- Storing age with no word on how it stays correct.

**Cheat-sheet line.** "Mapping order: strong, weak (owner key + partial key), 1:1 (FK in existence-dependent side), 1:N (FK on N side), M:N (new table, both FKs = PK), multi-valued (new table), n-ary (all FKs = PK), spec, cat (surrogate key as FK in each superclass), aggregation."

### (b) Specialization option (2 points)

**Model answer.** **Option 1**: one relation for PERSON and one for each subclass, with person_id as both PK and FK in VOLUNTEER and STAFF. The specialization is **overlapping and partial**, and option 1 handles both: a weekend-volunteering staff member appears in both subclass relations, and an event sign-up appears only in PERSON (6.4.1). Option 1 cannot enforce total or disjoint, but this specialization is neither, so nothing is lost. STAFF also needs its own relation because DEPOT.manager_id must point at staff, not at any person.
- **Option 2** (subclass relations only) only works for a **total** specialization, and it cannot enforce disjoint. People who only signed up at an event would have nowhere to live.
- **Option 3** (one relation with all attributes plus a discipline attribute) supports every combination but fills background_check_date and job_title with NULLs, and manager_id could then point at a person who is not staff.

**Rubric.** 1 for option 1 with the overlap and partial reasoning. 1 for ruling out option 2 because it needs total. Saying option 1 "enforces" the overlap or the partial completeness is wrong wording: it allows them, and it could not enforce the opposite. Mentioning option 3's NULLs is a bonus that can make up for a slip elsewhere in the question.

**Trap.** Picking option 2 because it "avoids a join." It loses the event sign-ups.

### (c) What the schema cannot enforce (3 points)

Any three, 1 point each, each tied to a symbol in Figure 3:
- **Every donor has at least one donation**: the 1..N next to DONATION on GIVES. A minimum of 1 on the N side of a 1:N is lost (6.3.2.2).
- **Every donation contains at least one product**: the 1..N next to PRODUCT on CONTAINS. M:N minimums of 1 are lost (6.3.2.3).
- **Every depot has at least one bay**: the 1..N next to BAY on HAS.
- **A staff member manages at most one depot**: the 0..1 next to DEPOT on MANAGES. The book's 1:1 mapping cannot stop one staff member managing three depots (6.3.2.1). A UNIQUE constraint on manager_id would fix it, but that is beyond PK, FK and NOT NULL.
- **Categorization**: nothing stops a DONOR row that no person or business points to, or a person and a business sharing one donor_no (6.4.2).
- **Age**: if it was left out, the application must compute it. If it was kept, nothing keeps it in step with date_of_birth.

**Trap.** Listing things the schema CAN enforce, such as "each donation has one donor." The NOT NULL FK enforces that.

**Cheat-sheet line.** "Lost in mapping: every 'one' has at least one 'many' (1:N min 1), M:N minimums, the max 1 on the non-FK side of 1:1, categorization subset and exclusivity. Spec option 1 cannot enforce t or d, option 2 needs t, option 3 = NULLs."

---

## Question 5. Keys, constraints and a mapping review (12 points)

### (a) Keys of VAN (3 points)

**Model answer.** Candidate keys: **van_no**, **plate_number**, **vin**. Each is unique on its own and has nothing redundant in it. Primary key: **van_no**, because Riverbend assigns it, it never changes, and it is short to use as a FK in RUN (a plate changes when a van is re-registered). The other two become **alternative keys** (6.1.3.2).

{plate_number, capacity_cases} is a **superkey** because plate_number alone is unique, so any set containing it is unique too. It is **not a key** because it is not minimal: drop capacity_cases and what remains is still a superkey (6.1.3.1).

**Rubric.** 1 for all three candidate keys. 1 for a PK with a reason and "alternative keys" named. 1 for the superkey and minimality argument.

**Trap.** Listing only van_no because it is the one that looks like an ID.

### (b) Accept or reject (6 points)

| # | Operation | Answer |
|---|---|---|
| 1 | Insert RUN with van V9 | **Rejected. Referential integrity**: V9 does not exist in VAN. |
| 2 | Insert VAN with NULL van_no | **Rejected. Entity integrity**: a primary key value cannot be NULL. |
| 3 | Insert VAN with plate RFN-201 again | **Rejected, if plate_number was declared as an alternative key (it should be).** The duplicate breaks the uniqueness of that key. As the schema is written, with nothing saying plate_number is unique, the DBMS would accept it, and that is the design gap. |
| 4 | Insert capacity "about 90" | **Rejected. Domain constraint**: the value is not from the integer domain of capacity_cases. |
| 5 | Delete VAN V2 | **Rejected. Referential integrity**: R502 still refers to V2, and van_no in RUN is NOT NULL, so it cannot be set to NULL. |
| 6 | Insert RUN with NULL driver_id | **Rejected. NOT NULL constraint on driver_id**, declared because of the 1..1 next to DRIVER. Referential integrity on its own would have allowed a NULL foreign key (6.1.3.3). |

**Rubric.** 1 point each: half for accept or reject, half for the right constraint name.

**Traps.**
- Row 6: answering "referential integrity." A NULL FK never breaks referential integrity. The NOT NULL comes from the cardinality.
- Row 3: answering "accepted, the PK V3 is new" without noticing plate_number is a candidate key.
- Row 2: calling it the key constraint. NULL in a primary key is entity integrity.

**Cheat-sheet line.** "Domain = value in range and atomic. Key = some key unique. Entity integrity = PK not NULL. Referential integrity = FK matches a PK value or is NULL."

### (c) Three mapping mistakes (3 points)

1. **DEPOT carries agency_no: the FK is on the wrong side.** ASSIGNED TO is 1:N, and a depot serves many agencies. With agency_no in DEPOT, D1 can only point at one agency (St. Mark's or Lakeview, not both). Fix: DEPOT(<u>depot_code</u>, name) and AGENCY gets depot_code, references DEPOT, NOT NULL (6.3.2.2).
2. **AGENCY.phone_numbers holds a list** ("613-555-0142, 613-555-0199"). That breaks the domain constraint, which needs one atomic value per cell, and so 1NF. Fix: AGENCY(<u>agency_no</u>, name, hub_agency_no, depot_code) plus AGENCY_PHONE(<u>agency_no, phone_number</u>) (6.3.3).
3. **VISIT has run_no alone as its PK.** A run visits several agencies, so R501 needs one row per stop, and the second row would repeat run_no and break the key constraint. VISITS is M:N. Fix: VISIT(<u>run_no, agency_no</u>, stop_order, cases_delivered), with (run_no, stop_order) as an alternative key (6.3.2.3).

**Rubric.** 1 per mistake: half for naming what goes wrong with an example, half for the corrected relation.

**Trap.** Calling hub_agency_no a mistake. A recursive 1:N is mapped with a FK to the same relation, NULL ALLOWED here because most agencies have no hub (6.3.2.4).

**Cheat-sheet line.** "FK on the N side. One value per cell. M:N table PK = both FKs."

---

## Question 6. Normalization (15 points)

### (a) Functional dependencies (3 points)

```
FD1  order_no              -> order_date, agency_no
FD2  agency_no             -> agency_name, depot_code
FD3  depot_code            -> depot_phone
FD4  product_code          -> description
FD5  order_no, product_code -> cases
```
allergens is a multi-valued attribute of the product (one product, a set of allergens), so it is not a normal FD. Note what is NOT a dependency: description does not determine product_code, because two products can share a description.

**Rubric.** 0.5 per FD, plus 0.5 for treating allergens as multi-valued rather than writing product_code -> allergens as if it were one value. Writing order_no -> depot_code instead of FD2 plus FD3 loses 0.5, because it hides the transitive chain.

**Traps.**
- Writing description -> product_code. The rule about shared descriptions is planted to stop that.
- Hanging depot_code off order_no directly. The rules say depot is a fact about the agency.

**Cheat-sheet line.** "X -> Y: if two rows agree on X they agree on Y. One FD per real-world rule."

### (b) Candidate key (2 points)

**Model answer.** **{order_no, product_code}.** From these two: order_no gives order_date and agency_no (FD1). agency_no gives agency_name and depot_code (FD2). depot_code gives depot_phone (FD3). product_code gives description (FD4), and the pair gives cases (FD5). Every attribute is reached, so it is a superkey. Neither half works alone (order_no never reaches product_code, and the reverse), so it is minimal, a key. It is the only candidate key, because order_no and product_code never appear on the right side of any FD, so every key must contain both.

**Prime attributes:** order_no and product_code. Everything else is non-prime (6.2.3).

**Rubric.** 1 for the key with the chain that proves it. 1 for the prime attributes.

**Trap.** Choosing {order_no, description}. Descriptions are not unique.

**Cheat-sheet line.** "Attribute never on a right side = in every key. Prime = part of ANY candidate key."

### (c) Normal form and anomalies (3 points)

**Model answer.** ORDER_LOG is **not even in 1NF**: allergens holds a list ("tree nuts, milk, soy"), and 1NF needs atomic, single values (6.2.4.1). Fixing that leaves it in 1NF but not 2NF and not 3NF:
- **Partial dependencies** (2NF): order_date, agency_no, agency_name, depot_code, depot_phone depend on order_no alone. description depends on product_code alone.
- **Transitive dependencies** (3NF): agency_name and depot_code depend on order_no through agency_no. depot_phone depends on agency_no through depot_code.

Anomalies from Table 3:
- **Update:** D1 changes its phone number. Rows 1, 2 and 4 all carry 613-555-0100. Miss one and D1 has two phone numbers.
- **Insertion:** a new agency, A-30, joins but has not ordered yet. It cannot be entered, because the primary key (order_no, product_code) cannot be NULL (entity integrity).
- **Deletion:** order 9004 is cancelled and deleted. Lakeview School Breakfast, its name and its link to depot D2 disappear from the data entirely.

**Rubric.** 1 for "not in 1NF" with the reason. 1 for naming partial and transitive dependencies with examples. 1 for all three anomalies on real rows (one third each).

**Traps.**
- Saying "1NF" because it is a spreadsheet with one value per column header. Look inside the cells.
- Giving textbook anomalies about suppliers instead of using Table 3. The question asks for these rows.

**Cheat-sheet line.** "1NF = one atomic value per cell. 2NF = no non-prime on PART of a key. 3NF = no non-prime through another non-key. Update, insert, delete anomaly: give one row each."

### (d) Decomposition to 3NF (4 points)

**Step 1, 1NF.** Take the multi-valued allergens out into its own relation (6.2.4.1):
```
ORDER_LOG_1 (order_no, product_code, order_date, agency_no, agency_name, depot_code, depot_phone, description, cases)
            PK (order_no, product_code)
PRODUCT_ALLERGEN (product_code, allergen)    PK (product_code, allergen)
```
The book's recipe says to carry the original relation's primary key into the new relation. Allergens describe the product, not the order, so product_code is the part of that key it needs. Carrying order_no too is accepted, but it copies the allergen list onto every order of the product, and you must say so.

**Step 2, 2NF.** Split off each partial dependency with the part of the key it depends on, and keep the full dependency with the whole key (6.2.4.2):
```
ORDER_LINE    (order_no, product_code, cases)       PK (order_no, product_code)
AGENCY_ORDER  (order_no, order_date, agency_no, agency_name, depot_code, depot_phone)   PK order_no
PRODUCT       (product_code, description)            PK product_code
PRODUCT_ALLERGEN (product_code, allergen)            PK both, product_code FK -> PRODUCT
```

**Step 3, 3NF.** Split off each transitive dependency, with the non-key determinant as the new primary key (6.2.4.3):
```
AGENCY_ORDER     (order_no, order_date, agency_no)   PK order_no,                agency_no FK -> AGENCY
AGENCY           (agency_no, agency_name, depot_code) PK agency_no,              depot_code FK -> DEPOT
DEPOT            (depot_code, depot_phone)            PK depot_code
ORDER_LINE       (order_no, product_code, cases)      PK (order_no, product_code), order_no FK -> AGENCY_ORDER, product_code FK -> PRODUCT
PRODUCT          (product_code, description)          PK product_code
PRODUCT_ALLERGEN (product_code, allergen)             PK (product_code, allergen), product_code FK -> PRODUCT
```
Every determinant in every relation is now a key, so these are in BCNF as well. Check against (c): D1's phone is stored once, A-30 can be inserted into AGENCY with no orders, and deleting order 9004 leaves Lakeview in AGENCY.

**Rubric.** 1 for the 1NF step. 1 for the 2NF step. 1 for the 3NF step. 1 for every PK and FK marked. Jumping straight to the final tables with no steps earns 2 of 4 at most, because the question asks for the steps.

**Traps.**
- Doing 2NF and stopping. AGENCY_ORDER after step 2 still has agency_name and depot_phone hiding in it.
- Naming the order table ORDER. Fine on paper, but say AGENCY_ORDER or ORDERS, since ORDER is a reserved word in SQL.
- Forgetting the FKs that glue the pieces back together.

**Cheat-sheet line.** "Write it as: FDs, key, violation by type, split with PK and FK, one sentence on the anomaly removed."

### (e) The BCNF wrinkle (3 points)

**Model answer.** FDs: {depot_code, category} -> coordinator, and coordinator -> category.
- **Candidate keys:** {depot_code, category} and {depot_code, coordinator}. The second works because coordinator gives category, and then {depot_code, category} gives the rest. Neither attribute alone does it.
- **3NF: yes.** Every attribute is part of some candidate key, so there are no non-prime attributes, and 2NF and 3NF only restrict non-prime attributes (6.2.4.2, 6.2.4.3).
- **BCNF: no.** coordinator -> category is a non-trivial FD whose left side is not a superkey (6.2.4.4). The symptom: Ana's category is repeated on every depot row she works at.
- **Decompose:** COORDINATOR(<u>coordinator</u>, category) and INTAKE_ASSIGNMENT(<u>depot_code, coordinator</u>) with coordinator as a FK to COORDINATOR.
- **What you give up:** the rule "one coordinator per category per depot" no longer sits inside one relation. Nothing in the keys stops D1 from getting two fresh-food coordinators (Ana and Ben, both fresh). The application or a trigger has to check it. Textbooks beyond Lemahieu call this losing dependency preservation.

**Rubric.** 1 for both candidate keys. 1 for "3NF yes, BCNF no" with the reason. 1 for the decomposition plus what is given up.

**Traps.**
- Calling it "not 3NF" because coordinator -> category looks transitive. A transitive dependency is about non-prime attributes, and category is prime.
- Finding only one candidate key.

**Cheat-sheet line.** "BCNF: every non-trivial X -> Y has X a superkey. 3NF-not-BCNF needs overlapping candidate keys, all attributes prime."

---

## Question 7. Why a database, and what the DBMS does (9 points)

### (a) File-based problems (3 points)

Any two, each with a Riverbend example and the database fix (Lemahieu 1.3.1 and 1.3.2):
- **Duplicate data leading to inconsistent data.** Eastside Shelter moves. The D2 workbook gets the new address, the routing CSV does not, and a driver goes to the old building. *Fix:* the data is stored once and managed centrally by the DBMS, so one update reaches every application.
- **Strong coupling between applications and data.** The routing app has the CSV's column layout built into its code, so adding a column to the CSV breaks the app. *Fix:* the data definitions live in the DBMS catalog, not in each application.
- **Hard concurrency control.** Two coordinators edit the shared workbook at once and one overwrites the other. *Fix:* the DBMS's concurrency control (locks, transactions).
- **Hard to integrate.** The board cannot get one network-wide count of agencies, because three copies disagree. *Fix:* one integrated database queried in one place.

**Rubric.** 1.5 per problem: 0.5 for the name, 0.5 for a Riverbend example, 0.5 for the database feature that removes it.

**Trap.** Listing a generic advantage ("databases are faster") instead of a problem the book names.

**Cheat-sheet line.** "File-based, five problems: duplication (wasted storage), inconsistency, app-data coupling, hard concurrency control, hard integration. DB: store once, metadata in catalog."

### (b) Data independence (3 points)

- **(i) Physical data independence.** Storage changes in the **internal layer** (new disk, new index) do not affect the **conceptual/logical layer**, the views or the applications. The DBMS must provide **interfaces between the logical and internal data models** (1.5.1).
- **(ii) Logical data independence.** A change in the **conceptual/logical layer** (a new column) does not affect the **external layer**: the portal's view acts as a protective shield. The DBMS must provide **interfaces between the conceptual/logical and external layers** (1.5.1).

**Rubric.** 1.5 each: 0.5 for the kind, 0.5 for the two layers, 0.5 for the interface the DBMS provides.

**Traps.**
- Swapping physical and logical. Disk and index = physical. New column = logical.
- Naming the layers "physical and logical" for (ii). It is logical and external.

**Cheat-sheet line.** "Three layers top to bottom: external, conceptual/logical, internal. Physical DI = internal change, logical untouched. Logical DI = logical change, views untouched."

### (c) Storage manager (3 points)

- **Two drivers claim the same pickup.** The **lock manager** gives the first transaction a write lock on the pickup row, so the second has to wait and then sees it is already claimed. The **transaction manager** schedules the interleaved operations and guarantees isolation, committing the first claim (2.1.4.1, 2.1.4.3).
- **Power fails halfway through a 12-line donation.** The **recovery manager** uses its **log file** to undo the operations of the transaction that never finished, so the database does not hold a half donation. This is atomicity: all twelve lines or none. The transaction manager had not committed it, so it is rolled back (2.1.4.1, 2.1.4.4).

**Rubric.** 1.5 each: 1 for the right component or components, 0.5 for what it does.

**Traps.**
- Naming the buffer manager for the power failure. The buffer manager caches pages in memory. The log and the undo belong to the recovery manager.
- Naming only "the transaction manager" for the double claim without the lock manager.

**Cheat-sheet line.** "Storage manager = transaction (schedule, ACID, commit/rollback), buffer (cache, 20/80), lock (read/write locks), recovery (log file, undo)."

---

## Question 8. Data quality and roles (9 points)

### (a) Dimensions and categories (4 points)

| # | Problem | Dimension | Category |
|---|---|---|---|
| 1 | 18% of lines missing best-before | **Completeness** (column completeness) | **Contextual** |
| 2 | kg at D1, pounds at D3 | **Consistency** (of format) | **Representation** |
| 3 | 140 typed for 14 | **Accuracy** | **Intrinsic** |
| 4 | Every volunteer can open donor addresses | **Security** | **Access** |

Source: Lemahieu Table 4.1 (the Wang et al. framework), 4.1.3.

**Rubric.** 1 point each: half for the dimension, half for the category.

**Traps.**
- Putting completeness under intrinsic. In this framework completeness and timeliness are contextual.
- Calling problem 2 an accuracy problem. Both numbers may be correct in their own units. The book's New York versus NY example is consistency.

**Cheat-sheet line.** "Intrinsic: accuracy, objectivity, reputation. Contextual: completeness, timeliness, relevance, value-added, appropriate amount, actionable. Representation: consistency, interpretable, understandable, concise, alignment. Access: accessibility, security, traceability."

### (b) Roles (2 points)

1. **Data owner.** The owner has the authority to decide on access to, and usage of, the data (4.2.3). A steward checks quality but does not decide who sees what.
2. **Data steward.** The steward runs regular quality checks with metrics and acts on the results, but does not correct the data personally. Correcting is the owner's job, so the steward asks the depots to fill the gaps (4.2.4).

**Rubric.** 1 each: 0.5 for the role, 0.5 for the "not the other one" reason.

**Trap.** Giving task 2 to the DBA. The DBA implements and monitors the database (backups, tuning, security setup), not the meaning of the data.

### (c) TDQM cycle (2 points)

- **Define:** completeness of best-before dates on donation lines is the dimension that matters, because expired food cannot go out.
- **Measure:** the percentage of donation lines with no best-before date, per depot per week (18% now).
- **Analyze:** find the root cause, for example the intake screen lets volunteers skip the field, or farm produce arrives without printed dates.
- **Improve:** make the field mandatory with a date picker and a "no date printed" option, train intake volunteers, then measure again, because the cycle repeats (4.1.4).

**Rubric.** 0.5 per step, in the right order with a Riverbend-specific line.

**Trap.** Wrong order, or skipping "analyze" and jumping from the number straight to a fix.

### (d) Catalog (1 point)

In the **catalog** (also called data dictionary or data repository): the metadata, including data definitions, owners and access privileges (4.1.1). You will **not** find the **conceptual data model** (the EER diagram) there. It is typically not stored in the catalog (Chapter 1, endnote 4).

**Rubric.** 0.5 for the catalog with "metadata." 0.5 for the conceptual model.

**Cheat-sheet line.** "Catalog = metadata (definitions, owners, access rights, integrity rules, statistics). Conceptual model is NOT in it."

---

## Time check and scoring

Suggested split for 120 minutes: read everything 5, Q1 13, Q2 17, Q3 15, Q4 18, Q5 13, Q6 18, Q7 10, Q8 10, final check 1. If you are short on time, Q4(a) and Q6(d) carry the most points per minute once the method is automatic, so practise those two until they are.

| Score | What it means |
|---|---|
| 85 and up | Ready. Spend the last days on speed. |
| 70 to 84 | Solid. Redo the questions where you lost points for missing justifications. |
| Below 70 | Go back to the cheat-sheet lines above and redo Q4 and Q6 from scratch tomorrow. |

## Reference
Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). *Principles of database management: The practical guide to storing, managing and analyzing big and small data.* Cambridge University Press.
