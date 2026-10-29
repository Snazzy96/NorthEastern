# 15 Tutor index: DADS 6700 midterm fast path (Oct 26 to Nov 1)

Read this one file at the start of every session. It is built so Claude can ask, quiz and grade without opening anything else. Open a source file only when a pointer says the full answer is long.

**Exam:** Modules 1 to 7, NO SQL. 8 written questions, 120 min, about 15 min each. 4 A4 sides of cheat sheet (`14-cheat-sheet.docx`). Take it Sun Nov 1, deadline Mon Nov 2 13:59 KST. Countdown: Mon 6 days, Tue 5, Wed 4, Thu 3, Fri 2, Sat 1, Sun exam day.

**Codes used everywhere below**
- **P1** = professor's Practice Set 1 (`../midterm-practice-set1.md`), key `03-practice-set1-worked-key.md` (cited `03 L44`).
- **P2** = Practice Set 2 `12-practice-set2.md`, key `12-practice-set2-key.md` (cited `12k L78`).
- **A** = Mock Exam A `07-practice-exam-A.md`, key `07-practice-exam-A-key.md` (`07k L135`).
- **B** = MC Exam B `08-practice-exam-B-mc.md`, answers at L389 to L446 (Qn answer sits on line 388+n). Skip Q59, Q60 (SQL).
- **C** = Mock Exam C `13-mock-exam-C.md`, key `13-mock-exam-C-key.md` (`13k L200`).
- **H1** = HW1 `../../assignments/hw1/p1-text.md`, `p2-text.md`, `p3-text.md`. **H2** = HW2 `../../assignments/hw2/hw2-text.md`.
- **FC** = flashcards `05-flashcards.md`. ID `M3-21` = Module 3, card 21 (line 221). `MC13` = multiple-choice item 13 at the end of 05.
- **CS** = cheat sheet section code in `14-cheat-sheet.md` (A1 L8, A2 L26, A3 L45, A4 L50, A5 L54, A6 L58, A7 L67, A8 L75, A9 L80, A10 L89, A11 L92, A12 L100, B L106, C1 L146, C2 L156, C3 L161, C4 L177, C5 L192, C6 L196, C7 L199, C8 L208, C9 L215, D L218, E1 L245, E2 L251, E3 L260, E4 L276, E4b L284, E4c L288, E4d L294, E5 L297, F1 L302, F2 L318, F3 L333, F4 L336, G L355, G2 L383, H L389, H2 L396).
- **Kit sections:** `01` §1 L9, §2 L25, §3 L54, §4 L67, §5 L104, §6 L121, §7 L131, §8 L141, §9 L161, §10 L188. `04` M1 L11, M2 L33, M3 L58, M4 L80, M5 L103, pairs L125. `06` §1 L9, §2 L50 (recipe L57), §3 L160 (ladder L183).
- **Book p** = PDF page of Lemahieu et al. (2018) in `../../readings/` (text files marked `=== pdf pNNN ===`). Never quote passages, cite the page.
- **Prof** = Faculty Connect deck in `../../lectures/faculty-connect/`, e.g. `Wk3 s25` = week 3 deck slide 25, `Wk5 sum` = week 5 session summary. Wk2 deck is logistics only, so Ch 1, 2 and 4 topics have no professor slide (Coursera notes `lectures/module0N/` instead, cited `Cour M2`). Week 7 normalization slides were not posted as of Oct 25. When they land, fill the `Wk7?` cells.

---

## 1. Session runbook

Every session: 10 min flashcards (70% today, 30% old), 40 min ladder, 10 min one timed paper question graded against its key. Tutor mode by default. If Alex misses the same rung twice, switch to buddy mode for that rung and move on.

### S1 Mon Oct 26: diagnostic + reading diagrams

**Use:** P1 Parts A and D (`../midterm-practice-set1.md` L15 to L65, figures `diagrams/set1_*.png`), `03` L42 to L286, `01` §4, CS A1 to A5, G.

**Cold diagnostic (15 min, read each aloud, no hints, log misses):**

| # | Ask | Answer | Miss → weight |
|---|---|---|---|
| D1 | STUDENT 0..N ENROLLED_FOR 1..M COURSE. How many courses can one student take? | 1..M. The number next to COURSE counts courses per student | S1 |
| D2 | PURCHASE ORDER has its own PONR and must have 1 supplier. Weak? | No. Own key, so existence-dependent only (p165) | S1 |
| D3 | Student(Studentnr, Name, ...). Is {Studentnr, Name} a key? | Superkey, not a key. Not minimal (p296) | S2 |
| D4 | 1:N relationship. Where does the FK go, and when NOT NULL? | N-side relation. NOT NULL if the number next to the 1-side is 1..1 (p329) | S2 |
| D5 | R1(SSN, PNUMBER, PNAME, HOURS). Which NF fails? | 2NF. PNAME depends on PNUMBER alone, a partial dependency (p315) | S3 |
| D6 | Specialization mapped with superclass + subclass relations. What can't it enforce? | Total and disjoint (option 1, p348) | S4 |
| D7 | DBA adds an index and no app changes. Name it. | Physical data independence (p84) | S5 |
| D8 | Who corrects a wrong value, steward or owner? | Owner. Steward measures and starts measures (p253, p254) | S5 |

**Ladder (easy to hard):**

| # | Ask | Answer / pointer |
|---|---|---|
| 1 | P1 Fig 1 COVERS: what does the 1..1 next to LOCATION count? | Locations per permit. Each permit covers exactly 1 location (`03 L44`) |
| 2 | Read the 0..N next to PERMIT. | Each location is covered by 0..N permits |
| 3 | Which min and max values are legal in this notation? | Min 0 or 1, max 1 or N. Nothing else (p161, Wk3 s25) |
| 4 | What does the book call min 1? | Total participation or existence dependency (p161) |
| 5 | Is PERMIT weak? | No. Solid-underlined own key, single box and diamonds. The 1..1 is existence dependency only (`03 L56`) |
| 6 | On a weak entity, which underline is solid and which dashed? | Partial key solid, owner key borrowed onto it dashed (p165, Wk4 s3) |
| 7 | Ternary: how do you read the number next to C? | Each (A, B) pair has min..max C. Fix two, count the third (Wk4 OH sum, CS A1) |
| 8 | P1-D1(a), five statements. | No, Yes, Yes, No, Yes, each with its symbol (`03 L243`) |
| 9 | P1-D1(b), two mismatches. | LEADS needs 0..N next to TOUR DATE. tasting fee moves to VISITS. tour code dashed is correct notation (`03 L253`) |
| 10 | P1-D2(a): which PLAYS ON number enforces one team per season? | The 1..1 next to TEAM (`03 L269`) |
| 11 | P1-D2(b) and (c): team plays itself? Exactly two referees? | Allowed, no EER construct stops it (consistency across relationship types, OCL `self.home <> self.away`). Two referees cannot be drawn, 1..N is closest (`03 L276`, `L280`) |
| 12 | P1-B5(a): can three binaries say who managed Steveston for Harbour Lights? | No. Pairs give Daniel and Priya, the triple is lost. Do the join on paper (`03 L137`) |

**Traps:** (1) Reading a number as the participation of the entity it sits beside (the HW1 habit). Make him say "each [other] has ..." first. (2) "Can't exist without X, so weak." Ask "own key?" (3) Swapping the underlines on a weak entity.

**Flashcards.** 70%: M3-10, M3-11, M3-17, M3-18, M3-19, M3-20, M3-21, M3-24, M3-25, M3-26, M3-27, MC13, MC14, MC15. 30%: M1-16, M2-09, M4-07, M5-14.

**Paper question (10 min):** P1-D1(a)+(b), grade against `03 L243` to `L259`.

### S2 Tue Oct 27: relational model + ER mapping

**Use:** P2 A1, A2, B1, B2, F1 to F4 (`12` L27 to L131, L347 to L397), `12k` L34 to L137 and L480, `06` §1, §2, CS C1 to C3, C7, C9, D, H2. Alex's Milestone 2 Table 1 (`../../projects/milestone2/build_m2_docx.py` L76 to L91).
**Checkpoint:** given any 6-entity ER diagram, writes tables with PK, FK, NOT NULL and names what got lost.

| # | Ask | Answer / pointer |
|---|---|---|
| 1 | A relation is a set of tuples. So what two things cannot exist? | Duplicate tuples and meaningful tuple order (p291, Wk6 s2) |
| 2 | Superkey vs key? | Key = minimal superkey. Drop any attribute and it stops being a superkey (p296, Wk6 s11) |
| 3 | P2-A1(a), rows 1 to 7, superkey / key? | Y/Y, Y/N, N/N, Y/Y, N/N, Y/N, Y/N (`12k L40`) |
| 4 | P2-A1(b): candidate keys, PK, and the name of the other one? | {member number}, {email}. PK member number (stable, short). Email = alternative key (`12k L50`) |
| 5 | P2-A1(d): no duplicates in the sample, so {first name, phone} is a key? | No. A key must hold in every state. Rows can only disprove a key (`12k L54`) |
| 6 | Name the four relational constraints. | Domain, key, entity integrity, referential integrity (p301, Wk6 s19) |
| 7 | P2-A2, seven operations. | RI, key, entity integrity, domain, RI, NOT NULL declaration, accepted (`12k L62`) |
| 8 | Does a NULL foreign key break referential integrity? | No. RI allows NULL. Only a declared NOT NULL rejects it (p298, Wk6 s13) |
| 9 | Map WORKS_IN (each employee 1..1 dept, each dept 1..N employees). | EMPLOYEE gets DNR, NOT NULL. 3 of 4, lost: dept min 1 (CS C3) |
| 10 | Map MANAGES 1:1 (dept 1..1 manager, employee manages 0..1). Where, why? | DEPARTMENT.MGNR NOT NULL, the existence-dependent side. 3 of 4, lost employee max 1. Other side = 2 of 4 plus NULLs (p326 to p329) |
| 11 | M:N with min 1 on both sides. | New relation, PK = both FKs. 2 of 4, both min 1 lost (p331 to p333) |
| 12 | P2-B1: map Harbourside and count survivors. | 6 relations. CAST IN 3/4, DIRECTS 3/4, MENTORS 4/4, SCHEDULES 3/4, HELD AT 4/4 (`12k L78` to `L108`) |
| 13 | P2-B2 #6 ternary BOOKED IN. | New relation, PK = all 3 FKs. 5 of 6, lost max 1 next to PHYSICIAN (`12k L135`) |

**Traps:** (1) FK on the 1-side (C-Q5c DEPOT.agency_no). (2) Calling a NULL FK a referential-integrity violation (C-Q5b row 6). (3) Mapping with no "Semantics lost" line.

**Flashcards.** 05 has no Module 6 cards. 70%: B-Q49 to Q54, P2-F1, F2, F3 (answers b, b, d). 30%: M3-23, M3-24, M4-22, M1-21.

**Paper question:** P2-B2 Table 5 (all six rows), grade against `12k L128` to `L137`.

### S3 Wed Oct 28: normalization (Quiz #3 already DONE 2026-10-25, 9/10, missed Q6)

**Use:** P2 C1 to C5, D1, D2 (`12` L180 to L321), `12k` L212 to L405, `06` §3, CS E1 to E5, H2 Problem 1 (6.1E, `hw2-text.md` L3 to L81). Book Exercise 6.2E is P2-C2.
**Checkpoint:** flat table + assumptions → FDs, violation named, 3NF in under 15 min.

| # | Ask | Answer / pointer |
|---|---|---|
| 1 | What does X → Y mean? | A value of X uniquely determines a value of Y (p310) |
| 2 | Prime attribute? | Part of any candidate key (p310, p311) |
| 3 | The three anomalies in the book's SUPPLIES table. | Insert: product with no supplier impossible (PK parts NOT NULL). Delete: removing a supplier loses product data. Update: supplier address in many rows (p305, Wk6 s23 to s25) |
| 4 | 1NF test. | Every attribute atomic and single-valued. Composite AND multi-valued both break it. Same as the domain constraint (p312) |
| 5 | 2NF test, and when is it automatic? | Every non-prime attribute fully dependent on every key. Automatic when no candidate key is composite (p315, p316) |
| 6 | Transitive dependency, exact definition. | X → Z → Y where Z is neither a candidate key nor a subset of a key (p317) |
| 7 | BCNF test. | For every non-trivial FD X → Y, X is a superkey (p319) |
| 8 | P2-C1(a): list the FDs. | 7 FDs incl. customer email → customer number (`12k L218`) |
| 9 | P2-C1(b) to (d): reach 3NF. | CUSTOMER, STATION, RENTAL, MODEL, BIKE, RENTAL_LINE (`12k L226` to `L253`) |
| 10 | P2-C3 TREATS: keys and NF? | {patient, specialty}, {patient, physician}. All prime, so 2NF and 3NF yes. BCNF no, physician → specialty (`12k L320`) |
| 11 | P2-C5: which dependency, which NF? | Multi-valued production →→ room and →→ sponsor. 4NF violated, split in two (`12k L384`) |
| 12 | H2 6.1E extension: a book can have several publishers. What changes? (Quiz #3 Q6 miss) | ISBN no longer determines publisher, so BOOK_PUBLISHER(ISBN, publisher_name, number_of_copies) M:N. "At least one publisher" now lost (`hw2-text.md L69`) |

**Traps:** (1) Stopping at 2NF and leaving a transitive chain inside (C-Q6d). (2) Calling a 3NF-not-BCNF case "transitive" when the attribute is prime (C-Q6e). (3) Writing FDs the wrong direction or from sample rows (description → product_code).

**Flashcards.** 70%: B-Q55 to Q58, P2-F5 (a), P2-F6 (b), plus "name the NF" quick fire from CS E3. 30%: M1-18, M1-19, M3-27, M4-12.

**Paper question:** P2-C2 (6.2E Flight) or C-Q6(a) to (d), grade against `12k L266` to `L307` or `13k L313` to `L399`.

### S4 Thu Oct 29: EER mapping + UML

**Use:** P2 B3, B4, E1, F7 (`12` L136 to L176, L326 to L340), `12k` L141 to L208, L409 to L476, P1 Parts B and C (`03` L88 to L235), `02-homerelay-reference-model.md`, CS B, C4 to C6, C8, `01` §9.
**Checkpoint:** chooses a specialization option and defends it in two sentences.

| # | Ask | Answer / pointer |
|---|---|---|
| 1 | Name the three specialization options. | 1 superclass + subclass relations (sub PK = FK). 2 subclass relations only. 3 one relation + discipline attribute (p347 to p350) |
| 2 | What can option 1 not enforce? | Total and disjoint (p348) |
| 3 | When can option 2 be used, and what can't it enforce? | Only a total specialization. Cannot enforce disjoint (p349) |
| 4 | Option 3 cost? | Supports every combination but produces NULLs (p350) |
| 5 | P2-B4: STAFF (d, p), superclass in WORKS. Pick. | Option 1. Partial rules out 2, WORKS needs one table. App checks disjoint (`12k L202`) |
| 6 | P2-F7. | c. Option 1 enforces neither, so statement 1 is false (`12k L490`) |
| 7 | Map a categorization. | New surrogate key in the category, added as FK in EACH superclass. NOT NULL if total, NULL ALLOWED if partial (p352) |
| 8 | What does the categorization mapping lose? | Category row may match no superclass row, and two superclass rows can share one category key (p352, p353) |
| 9 | Map the book's aggregation. | PARTICIPATION(CNR, PNR, CONTNR, date): PK = 2 FKs, CONTNR NOT NULL FK to CONTRACT (p354) |
| 10 | UML for a weak entity, and its multiplicities. | Qualified association. Qualifier box on the owner end. 1 at owner, 0..1 at the part (p196, p197) |
| 11 | Hollow vs filled diamond. | Shared aggregation (part in several wholes, survives) vs composition (at most one composite, deleted with it) (p199) |
| 12 | "Manager must work in the dept he manages" in UML? | OCL invariant: Context: Department invariant: self.managed_by.works_in = self (p203, p204) |
| 13 | Defend option 1 for 6.5E driving school in two sentences. | Overlapping + partial is exactly what option 1 represents, and the subclass has its own relationship (Employs) (`12k L458`) |

**Traps:** (1) Saying option 1 "enforces" overlap or partial (it allows them, C-Q4b rubric). (2) UML weak entity = association class (it is the qualified association). (3) Categorization FK placed in the category relation instead of the superclasses.

**Flashcards.** 70%: M4-13, M4-15, M4-20, M4-21, M4-22, M4-25, M4-28, M4-29, M4-30, M4-31, M4-33, M4-34, MC18, MC19. 30%: M3-28, B-Q53, M5-13, M2-12.

**Paper question:** P2-B3 (sponsor categorization + agreement aggregation), grade against `12k L141` to `L170`.

### S5 Fri Oct 30: Modules 1, 2, 5 short answers + cheat sheet pass

**Use:** `04` M1, M2, M5, pairs (L125). FC Modules 1, 2, 5. CS F1, F2, F4. C-Q7, C-Q8 (`13k L420` to `L511`). A-F1 to F5 (`07k L180`). B-Q1 to Q18, Q43 to Q48. Then the cheat sheet line by line, mark changes, print double-sided. Disc 8 initial post due 12:59 KST ("post it").

| # | Ask | Answer / pointer |
|---|---|---|
| 1 | Database vs DBMS vs database system. | Related data for a setting and users. Software to define, create, use, maintain it. DBMS + database (p63) |
| 2 | Five file-based problems. | Duplicate data, inconsistency, strong app-data coupling, hard concurrency control, hard integration (p66, p67) |
| 3 | Three layers and the four models in them. | External (views), conceptual/logical (conceptual + logical models), internal (p77) |
| 4 | Physical vs logical data independence, with the interface the DBMS provides. | Storage change, apps/views/logical model untouched, logical↔internal interface. Logical model change, apps minimally affected, views shield, conceptual/logical↔external interface (p84) |
| 5 | Which model is typically not in the catalog? | The conceptual model (p80, Ch 1 endnote p103) |
| 6 | Query processor parts in order, and which is state-dependent. | DML compiler, parser, rewriter, optimizer, executor. Optimizer uses current state, rewriter does not (p110 to p116) |
| 7 | C-Q7(c): double claim and power failure. | Lock manager + transaction manager. Recovery manager with log file undoes the unfinished transaction (`13k L449`) |
| 8 | Why do hierarchical and network DBMSs have no query processor? | Procedural record-at-a-time DML. The program navigates itself (p124) |
| 9 | Four DBMS categorization criteria. | Data model, degree of simultaneous access, architecture, usage (p123) |
| 10 | C-Q8(a), four problems. | Completeness/contextual, consistency/representation, accuracy/intrinsic, security/access (`13k L466`) |
| 11 | An obsolete address is which dimension per the book? | Timeliness, not accuracy (p243) |
| 12 | C-Q8(b): who decides access, who runs monthly checks? | Data owner. Data steward (does not correct, owner does) (`13k L485`, p253, p254) |
| 13 | C-Q8(c): TDQM on missing best-before dates. | Define, Measure, Analyze, Improve, one Riverbend line each, repeat (`13k L494`, p247, p248) |

**Traps:** (1) Completeness under intrinsic (it is contextual). (2) Swapping physical and logical independence. (3) Giving the steward the correcting job, or the DBA the quality job.

**Flashcards.** 70%: M1-06, M1-16, M1-18, M1-19, M1-21, M2-04, M2-09, M2-11, M2-12, M2-14, M2-17, M5-01, M5-08, M5-10, M5-11, M5-13, M5-14. 30%: M3-21, M4-15, B-Q54, B-Q58.

**Paper question:** A-F1 to F5 in 10 min, grade against `07k L180`.

### S6 Sat Oct 31: Mock Exam C under real conditions

**Use:** `13-mock-exam-C.md` + figures `diagrams/examC_fig*.png`, `13k`. 120 min, paper, cheat sheet only, phone away. Then grade with the rubric in each key section. Points: Q1 12, Q2 15, Q3 13, Q4 15, Q5 12, Q6 15, Q7 9, Q8 9.

**Debrief ladder (one why-question per item, after grading):**

| # | Ask | Answer / pointer |
|---|---|---|
| 1 | Q1(a) row 4, agency its own hub. Why "yes"? | Nothing in a recursive relationship forbids it. Allowed unless a symbol forbids (`13k L20`) |
| 2 | Q1(b) the two mismatches. | cases delivered belongs on VISITS. DRIVES needs 1..1 next to DRIVER (`13k L33`) |
| 3 | Q2(a) d/o and t/p with the sentences. | o ("a few agencies run a pantry and a shelter"), t ("every agency is a pantry, a shelter or a school program") (`13k L62`) |
| 4 | Q2(d) row 4, best-before after received. Family? | Temporal constraint (book files date ordering as temporal, p211) (`13k L116`) |
| 5 | Q3(b) aggregation vs ternary: one thing only aggregation does. | Enrolment can exist without a coordinator, and the 1..1 coordinator survives mapping (`13k L151`) |
| 6 | Q3(c) the qualifier box. | Qualified association = UML weak entity. 1 at Agency, 0..1 at Inspection (`13k L175`) |
| 7 | Q4(a) where is MANAGES's FK and why? | DEPOT.manager_id NOT NULL, the existence-dependent side (`13k L222`) |
| 8 | Q4(a) categorization direction. | donor_no FK in PERSON and BUSINESS, NULL ALLOWED (partial) (`13k L227`) |
| 9 | Q5(b) row 6, NULL driver_id. | NOT NULL declaration, not RI (`13k L286`) |
| 10 | Q6(c) highest NF of ORDER_LOG. | Not even 1NF (allergens list) (`13k L346`) |
| 11 | Q6(e) INTAKE. | Keys {depot, category}, {depot, coordinator}. 3NF yes, BCNF no (`13k L403`) |
| 12 | Q7(b)(ii) layers for the new column. | Logical independence, conceptual/logical and external (`13k L439`) |

**Score bands:** 85+ ready, 70 to 84 redo justification losses, under 70 redo Q4 and Q6 Sunday (`13k L519`). Log per-question scores into progress.md before Sunday.

**Flashcards (short, before starting):** 10 cards from whatever S1 to S5 missed.

### S7 Sun Nov 1: fix the gaps, break, take the exam

45 min max, then a break, then the exam (start at least 2.5 h before you need to stop). Use the triage table: any Mock C question under about 75% gets its row.

| Mock C loss | Re-drill (in this order) |
|---|---|
| Q1 reading | S1 rungs 1, 8, 10. A-D1(a) (`07k L111`). Say each sentence aloud |
| Q2 building | P1-B6, B8 (`03 L165`, `L187`). Rubric R2 below |
| Q3 position / UML | P1-C1 (`03 L207`), A-C1 (`07k L95`). S4 rungs 10 to 12 |
| Q4 mapping | P2-B1, B3 (`12k L78`, `L141`). CS C2 enforcement rule |
| Q5 keys / constraints | P2-A2 (`12k L62`). S2 rungs 6 to 8 |
| Q6 normalization | P2-C4 then C3 (`12k L349`, `L311`). CS E5 template |
| Q7 Ch 1, 2 | S5 rungs 2 to 8 |
| Q8 Ch 4 | S5 rungs 10 to 13 |

**Last rapid fire (5 min, all from traps):** look-across sentence for one figure, weak vs existence-dependent, partial key underline, temporal vs domain for "end after start", FK side for 1:N, NULL FK and RI, option 1 can't enforce t/d, 3NF vs BCNF, steward vs owner, conceptual model not in catalog.

**Exam-day setup:** `11-final-week-plan.md` L30.

---

## 2. Topic locator

Truth = what the book and slides say, in one line. Q = practice items that test it.

### ER (Ch 3.1 to 3.2)

| Topic | One-line truth | CS | Kit | Q | Book p | Prof |
|---|---|---|---|---|---|---|
| Design phases | Requirements → conceptual (DBMS-independent) → logical (DBMS type known, product not) → physical (product known, DDL generated). Any mapping step can lose or add semantics, document it | F3 | 04 M3 | FC M3-01 to 04, MC10 | 149 to 151 | Wk3 s7 |
| Entity type vs entity | Concept vs one instance. Model types, not instances | A2 | 01§1 | FC M3-12 | 153 | Wk3 s9 |
| Domain | Set of allowed values, may include NULL. Not drawn in ER | A2 | 01§2 | P1-B8, C-Q2d | 155 | Wk3 s13 |
| Key attribute | Distinct per entity, underlined, can be a combination (flight nr + date) | A2 | 01§2 | P1-A2, A-A2 | 155 | Wk3 s14, s15 |
| Simple vs composite | Composite splits into meaningful parts (address, name) | A2 | 01§2 | P1-A2, A-A2 | 156 | Wk3 s16 |
| Single vs multi-valued | Multi-valued = several values, double ellipse | A2 | 01§2 | P1-A2, B-Q20 | 157 | Wk3 s17 |
| Derived attribute | Computable from other attributes, dashed ellipse. Storing it is a design choice (Sober keeps DURATION) | A2 | 01§2 | P1-D1c, A-A1c, A-D1c, C-Q1c, B-Q21 | 158, 210 | Wk3 s18 |
| Degree | Number of participating entity types: unary 1, binary 2, ternary 3 | A1 | 01§3 | B-Q23, FC M3-17 | 160 | Wk3 s22 |
| Roles | The reading directions of any relationship type. Always name both on a recursive one | A1 | 01§3 | P1-B3, A-B4, C-Q2b | 160 | Wk3 s22, s23 |
| Recursive (unary) | Same entity type twice with two roles. Nothing stops an entity filling both roles | A1 | 01§3 | P1-B3, C-Q1a4, C-Q2b, P2-B1 | 160 | Wk3 s23 |
| Cardinality min/max | Min 0 (partial) or 1 (total participation = existence dependency). Max 1 or N. Ratios 1:1, 1:N, N:1, M:N | A1 | 01§4 | FC M3-19, M3-20, P1-D2c | 161 | Wk3 s25, s26 |
| Look-across reading | Number next to X = how many X each entity on the other side has | A1 | 01§4 | P1-A1a, P1-D1a, A-A1a, A-D1a, C-Q1a, B-Q22, MC13 | 231 fn 1 | Wk3 sum, book deck s21 |
| Ternary reading | Number next to C = how many C per (A, B) pair | A1 | 01§4 | P1-D2a, P1-B5b | 166 to 168 | Wk4 s9, s10, Wk4 OH sum |
| Relationship attribute | Fact about the pair goes on the rhombus. 1:1, 1:N may migrate, M:N must stay | A4 | 01§3 | P1-B2, P1-D1b, A-B2, C-Q1b, B-Q26, H1 P3 | 162, 163 | Wk4 s1 |
| Weak entity | No key of its own, borrows owner key via identifying relationship. Double rectangle + double diamond | A2, A3 | 01§1 | P1-B4, A-B3, C-Q2c, B-Q24, P2-B1 | 164, 165 | Wk4 s2 |
| Partial key underline | Partial key SOLID, owner key borrowed onto the weak entity DASHED | A2 | 01§1 | P1-B4, P1-D1b, C-Q2c | 165 | Wk4 s3 |
| Weak vs existence-dependent | Weak is always existence-dependent, not the reverse. PURCHASE ORDER: own PONR, 1..1 supplier, not weak | A3 | 01§1 | P1-A1b, A-A1b, B-Q25, MC14 | 165 | Wk4 s5 |
| Ternary vs 3 binaries | Binaries lose which triple went together and have no home for triple attributes. Prove with rows | A5 | 01§3 | P1-B5, A-B5, C-Q3a, B-Q27, MC15 | 166 to 169 | Wk4 s8 |
| Ternary as weak entity | Tool without ternaries: weak entity SUPPLY keyed by the 3 owner keys | A3 | 01§3 | FC M3-28 | 169 | none |
| Attribute or entity | Appointed, assigned, own attributes, own relationships, or changes over time → entity + relationship (kit judgment rule) | A11 | 01§10 | P1-B1, H1 P3 (graded) | none (kit rule from grading) | none |
| ER limits, 4 families | Temporal constraints, consistency across multiple relationship types, domains, functions. EER keeps all of them | A9 | 01§8 | P1-B8, P1-D2b, A-B7, C-Q2d, B-Q28, P2-E1a, H2 P2a | 172, 184, 211 | Wk4 s13, s14, Wk5 s14 |
| "End after start" | Temporal constraint (pick-up before drop-off). Not domain | A9 | 01§8 | P1-B8.2, C-Q2d4, FC M4-38 | 211 | Wk4 s13 |
| Counts beyond 0/1/N | "Exactly 2", "max 6" cannot be drawn. Document. The book files PASSENGERS 0 to 6 under domains | A1, A9 | 01§8 | P1-D2c, A-B7.6, Disc 4 | 161, 211 | Wk3 s25 |

### EER (Ch 3.3)

| Topic | One-line truth | CS | Kit | Q | Book p | Prof |
|---|---|---|---|---|---|---|
| Specialization / generalization | IS-A. Subclass inherits all attributes and relationships, adds its own. Specialization top-down, generalization bottom-up | A6 | 01§5 | B-Q32, B-Q35, FC M4-02, M4-03 | 175 | Wk5 s4, s5 |
| Disjoint / overlap | How many subclasses: d = at most one, o = several | A6 | 01§5 | P1-B6, A-B6, C-Q2a, B-Q29, B-Q31 | 176 | Wk5 s6 |
| Total / partial | Whether at least one: t = every superclass entity in some subclass, p = may be in none. Independent of d/o | A6 | 01§5 | P1-B6, A-B6, C-Q2a, B-Q30 | 176, 177 | Wk5 s6 |
| d/o t/p notation | d or o in the circle, letter t or p beside the superclass-to-circle line, subset arc on subclass lines | A2 | 01§5 | P1-D1a4, P1-D2 | 177 (Figs 3.24, 3.25) | Wk5 s7 |
| Book examples | ARTIST → SINGER, ACTOR (o, p). PERSON → PROFESSOR, STUDENT (d, t) | A6 | 01§5 | MC16, FC M4-07 | 176, 177 | Wk5 sum |
| Hierarchy vs lattice | Hierarchy: one superclass each, inherit to root. Lattice: shared subclass, several superclasses, inherits from all (TRIKE, AMPHICAR) | A6 | 01§5 | none | 178, 179 | Wk5 s8, s9 |
| Specialize or type attribute | Specialize when kinds have own attributes, own relationships, or overlap. Plain label → attribute | A11 | 01§10 | P1-C2, A-B1, C-Q2a | 175 | Wk5 sum |
| Categorization | Category = subclass of several different superclasses, subset of their union, circle u, letter t or p beside circle-to-category line | A7 | 01§6 | P1-B7, A-B7.7, A-C2, B-Q33 | 180, 181 | Wk5 s10 |
| Selective inheritance | Category member inherits only from the superclass it belongs to (lattice inherits from all) | A7 | 01§6 | FC M4-13 | 180 | Wk5 s11, sum |
| Total categorization | Can be redrawn as a total, disjoint specialization. Partial cannot | A7 | 01§6 | FC M4-15, MC18 | 181 | Wk5 s11, sum |
| Aggregation (EER) | Entity types + their relationship boxed into an aggregate that can have its own attributes and relationships | A8 | 01§7 | P1-C1, A-C1, C-Q3b, B-Q34, P2-B3 | 182 | Wk5 s12 |
| EER design steps | 9 steps: entities, relationships + degree, cardinalities, attributes, link, keys, weak, abstractions, their d/o t/p | A10 | 04 M4 | rubric R2 | 184, 185 | Wk5 s15 |

### UML (Ch 3.4). No professor UML slides, book Ch 3 deck only

| Topic | One-line truth | CS | Kit | Q | Book p |
|---|---|---|---|---|---|
| Class, object, variable, method | = entity type, entity, attribute type, none. Box: name / variables / methods | B | 01§9 | FC M4-18, B-Q36 | 189, 206 |
| Access modifiers | - private, + public, # protected. Private + getters/setters = information hiding | B | 01§9 | FC M4-32 | 192 |
| No keys | Objects have an OID. Uniqueness goes in OCL. Derived `/age`, multi-valued `[0..4]` or `[*]`, composite decompose or own domain | B | 01§9 | FC M4-25, M4-26 | 190, 191 |
| Multiplicity | `*` 0..N, `0..1`, `1..*` 1..N, `1` 1..1. Sits at the same end as the look-across number | B | 01§9 | B-Q37, B-Q38, FC M4-22 | 194, 207 |
| Association class | Relationship with attributes. Own box tied to the line by a dashed line | B | 01§9 | C-Q3a, H1 P2 | 195 |
| Navigability | Arrow = unidirectional. No arrow = bidirectional | B | 01§9 | FC M4-27 | 195, 196 |
| Qualified association | Qualifier = index key on the owner end, reduces multiplicity. UML weak entity: 1 at owner, 0..1 at part | B | 01§9 | C-Q3c1, B-Q39, MC19 | 196, 197 |
| UML specialization | Hollow triangle, constraints beside it in book style {partial; overlap}. Multiple inheritance allowed | B | 01§9 | C-Q3 Fig 2 | 198 |
| Shared vs composite aggregation | Hollow: part in several composites, can exist alone. Filled: part in at most one composite (max 1, min 0 or 1), removed with it | B | 01§9 | B-Q40, FC M4-28 | 199 |
| Changeability | default, addOnly, frozen (Sober number variables frozen) | B | 01§9 | FC M4-33 | 202, 213 |
| OCL | Declarative constraints: invariants, pre/post-conditions. `Context: X invariant: ...` | B | 01§9 | C-Q3c2, B-Q41, P1-D2b | 203, 204 |
| Dependency | Dashed line, a "using" relationship (method uses another class's object) | B | 01§9 | FC M4-34 | 205 |
| UML vs EER | Table 3.2 pairs class/entity type ... qualified association/weak entity, aggregation/aggregation. UML richer: methods + OCL. No UML categorization listed | B, G | 04 M4 | B-Q42, MC21 | 206, 207 |

### Relational model (Ch 6.1)

| Topic | One-line truth | CS | Kit | Q | Book p | Prof |
|---|---|---|---|---|---|---|
| Relation, tuple | Relation = set of tuples (no duplicates, no order). Entity type → relation, entity → tuple, attribute type → column, attribute → cell | D | 06§1 | none | 291, 292 | Wk6 s2 to s4 |
| Domain + domain constraint | Range of admissible values. Each value atomic, single, from dom(A) (= 1NF) | D | 06§1 | P2-A2.4, C-Q5b4, P2-D2 | 293 to 295, 312 | Wk6 s6, s7 |
| Superkey / key | Superkey = no two tuples share it, may hold extras, all attributes = default. Key = minimal superkey | D | 06§1 | P2-A1, C-Q5a, B-Q49 | 296 | Wk6 s9 to s11 |
| Candidate / primary / alternative | Candidate = every key. Primary = the chosen one, NOT NULL. Alternative = the rest | D | 06§1 | P2-A1b, C-Q5a | 296, 297 | Wk6 s12 |
| Foreign key | Same domain as the PK it refers to. Value matches an existing PK value or is NULL. Can point at its own relation | D, H2 | 06§1 | P2-F1, F2, F3 | 297 to 300 | Wk6 s13 |
| 4 relational constraints | Domain, key, entity integrity (PK NOT NULL), referential integrity | D | 06§1 | P2-A2, C-Q5b, B-Q50 | 301 | Wk6 s19 |
| Informal guidelines | Clear names, don't mix entity types in one relation, avoid many NULLs (SUPPLIER-TWITTER) | E1 | 06§3 | none | 308, 309 | Wk6 s5 |

### Mapping ER/EER → relational (Ch 6.3, 6.4). Prof: Wk6 s14 to s18 (FK examples only), rest `Wk7?`

| Topic | One-line truth | CS | Kit | Q | Book p |
|---|---|---|---|---|---|
| Entity type | Relation. Composite → components, key → PK, other keys → alternative keys | C1, C9 | 06§2 | C-Q4a | 325 |
| 1:1 | FK in the existence-dependent relation, NOT NULL. 3 of 4 kept, other side's max 1 lost. Other placement = 2 of 4 + NULLs | C1, C3 | 06§2 | P2-B1c, P2-B2.2, C-Q4a, A-E1 | 326 to 329 |
| 1:N | FK in the N-side relation. NOT NULL if min 1 there. "Every one has at least one many" lost | C1, C3 | 06§2 | P2-B2.1, C-Q5c, B-Q51, B-Q54 | 329 to 331 |
| M:N | New relation, PK = both FKs, relationship attributes inside. Any min 1 lost | C1, C3 | 06§2 | P2-B1, P2-B2.3, B2.4, C-Q5c, B-Q52 | 331 to 333 |
| Unary | 1:1 or 1:N: FK to own PK with role name. M:N: new relation with two NOT NULL FKs | C1 | 06§2 | P2-B1 MENTORS, P2-B2.5, C-Q5c | 333 to 336 |
| n-ary | New relation, FK to each, PK = ALL FKs, NOT NULL. Min 1 not guaranteed | C1 | 06§2 | P2-B2.6 | 336 to 338 |
| Multi-valued | New relation: value + owner FK. PK = value alone if not shared, value + FK if shared | C1 | 06§2 | P2-B1, P2-D2, C-Q4a, C-Q5c | 339, 340 |
| Weak entity | FK to owner NOT NULL, PK = partial key + FK | C1 | 06§2 | P2-B1, C-Q4a, B-Q53 | 341 |
| Enforcement rule | An FK constrains only the row holding it. A min 1 or max 1 on the referenced side is always lost | C2 | 06§2 | C-Q4c, A-E1b | 331 (synthesis) |
| ER summary | Table 6.4 lists every ER construct and its relational counterpart | C9 | 06§2 | none | 343 |
| Spec option 1 | Superclass + subclass relations, sub PK = FK. Cannot enforce total or disjoint. Use when superclass has relationships | C4 | 06§2 | P2-B4, P2-F7, C-Q4b, A-E1a, H2 P2 | 347, 348 |
| Spec option 2 | Subclass relations only, superclass attributes copied. Total only, cannot enforce disjoint | C4 | 06§2 | P2-B4, P2-F7 | 349 |
| Spec option 3 | One relation + discipline attribute. Supports all combinations, many NULLs | C4 | 06§2 | P2-B4, Disc 7 | 350 |
| Spec lattice | Shared subclass gets FKs to all superclasses (PHD-STUDENT) | C4 | 06§2 | none | 350, 351 |
| Categorization | Surrogate key in category, FK in each superclass, NOT NULL total / NULL partial. Lost: subset of union, exclusivity | C5 | 06§2 | P2-B3, C-Q4a | 352, 353 |
| Aggregation | Aggregate relation: PK = FKs of its entity types + NOT NULL FK to the related entity (PARTICIPATION) | C6 | 06§2 | P2-B3, C-Q3b | 354 |
| Sober mapping | 10 relations, both specializations option 1, t + d not enforceable, BOOK and INVOLVED min 1 lost | C8 | none | Disc 7 | 356 to 358 |

### Normalization (Ch 6.2). Prof: Wk6 s20 to s26, NFs `Wk7?`

| Topic | One-line truth | CS | Kit | Q | Book p | Prof |
|---|---|---|---|---|---|---|
| Anomalies | Insert (PK parts NOT NULL), delete (lose other facts), update (many rows, inconsistency) | E1 | 06§3 | P2-C4, C-Q6c, P2-C3e, B-Q57 | 305, 306 | Wk6 s21 to s25 |
| Benefits | Logical level: clear meaning, correct queries. Implementation: efficient storage, fewer inconsistent updates | E | 06§3 | none | 306 | Wk6 s26 |
| FD | X → Y: a value of X determines one value of Y. A candidate key determines everything | E2 | 06§3 | P2-C1a, C-Q6a, A-E2 | 310 | Wk7? |
| Prime attribute | Part of any candidate key. 2NF/3NF judge only non-prime | E2 | 06§3 | P2-A1c, P2-C3c, C-Q6b | 310, 311 | Wk7? |
| Full / partial | Full: drop any part of X and it fails. Partial: a proper part of X still determines Y | E2 | 06§3 | P2-C1c, P2-C4c | 315 | Wk7? |
| Transitive | X → Z → Y, Z neither a candidate key nor a subset of a key | E2 | 06§3 | P2-C1d, A-E2, B-Q55 | 317 | Wk7? |
| Trivial | Y is a subset of X | E2 | 06§3 | none | 319 | Wk7? |
| MVD | X →→ Y: each X value determines a set of Y values, independent of the rest | E2 | 06§3 | P2-C5 | 320, 321 | Wk7? |
| 1NF | Atomic + single-valued. Composite → parts, multi-valued → new relation with original PK | E3 | 06§3 | P2-C1b, C-Q6d, H2 P1 | 312 to 314 | Wk7? |
| 2NF | 1NF + every non-prime fully dependent on every key. Automatic if no composite candidate key | E3 | 06§3 | P2-C1c, P2-C4c, B-Q56 | 315, 316 | Wk7? |
| 3NF | 2NF + no non-prime transitively dependent on the PK | E3 | 06§3 | P2-C1d, P2-F5, A-E2 | 317, 318 | Wk7? |
| BCNF | Every non-trivial FD X → Y has X a superkey. Stricter than 3NF. Book SUPNR/SUPNAME example | E3, E4d | 06§3 | P2-C3, C-Q6e, B-Q58, P2-F6 | 319, 320 | Wk7? |
| 4NF | BCNF + every non-trivial MVD X →→ Y has X a superkey (course, instructor, textbook) | E3 | 06§3 | P2-C5 | 320 to 322 | Wk7? |
| Mapping → normalized | Correct translation rules give a normalized model, but only if the EER model is right | C | 06§3 | P2-D1 | 324 | none |
| Finding keys | Attribute never on a right side is in every key. Closure X+. (Kit method, not in the book) | E4b | 06§3 | C-Q6b, P2-C3b | none | none |

### Ch 1, 2, 4 (no professor slides beyond logistics)

| Topic | One-line truth | CS | Kit | Q | Book p | Notes |
|---|---|---|---|---|---|---|
| Database / DBMS / system | Related data for a setting and users. Software that defines, creates, uses, maintains. DBMS + database | F1 | 04 M1 | B-Q2, FC M1-01 to 03 | 63 | Cour M1 |
| File vs DB approach | File: definitions in each app, 5 problems. DB: stored once, DBMS manages, metadata in catalog | F1 | 04 M1 | C-Q7a, B-Q1, Q3, Q7, MC1 | 66 to 70 | Cour M1 |
| Model vs state | Schema = description, set at design, rarely changes, in catalog. State = data now, changes constantly | F1 | 04 M1 | none | 73, 74 | |
| Four data models | Conceptual, logical, internal, external (views) | F1 | 04 M1 | B-Q10, FC M1-12 | 75 to 77 | |
| Three-layer architecture | External / conceptual-logical / internal. Book name, not "three-tier" | F1 | 04 M1 | C-Q7b, A-F1, B-Q4, B-Q9 | 77 to 79 | |
| Catalog + metadata | Heart of the DBMS, holds external, logical, internal definitions. Conceptual model typically not stored | F1, F4 | 04 M1 | C-Q8d, A-F4, B-Q6, MC2 | 80, 103 | |
| Users | Information architect, database designer, DBA, application developer, business user (book order) | F1 | 04 M1 | FC M1-22 | 81 | |
| DDL / DML | DDL (DBA) defines external, logical, internal models. DML retrieves and changes data. SQL is both | F1 | 04 M1 | FC M1-24 to 26 | 82 | |
| Data independence | Physical: storage change, logical↔internal interface. Logical: model change, views shield, conceptual/logical↔external interface | F1 | 04 M1 | C-Q7b, A-F1, F2, B-Q5, MC3 | 84 | |
| Advantages | Data independence, modeling, structured/semi/unstructured, managed redundancy, integrity rules (syntactic, semantic), concurrency, backup + recovery, security, performance | F1 | 04 M1 | B-Q7 | 84 to 94 | |
| ACID | Atomicity, consistency, isolation, durability. Transaction manager guarantees them | F1, F2 | 04 M2 | B-Q12 | 91, 117 | |
| Connection + security mgr | Connection: credentials, handle. Security: privileges from catalog | F2 | 04 M2 | FC M2-01, 02 | 108 | Cour M2 |
| DDL compiler | Parses, checks, registers definitions in the catalog | F2 | 04 M2 | MC4 | 109 | |
| Query processor | DML compiler → parser → rewriter (state-independent) → optimizer (state-dependent, costs plans) → executor | F2 | 04 M2 | B-Q11, MC5 | 110 to 116 | |
| Procedural vs declarative DML | Record-at-a-time HOW vs set-at-a-time WHAT. Impedance mismatch = OO host vs relational | F2 | 04 M2 | FC M2-05, 06 | 110 to 114 | |
| Storage manager | Transaction (schedule, ACID), buffer (cache, 20/80), lock (locks, recorded in catalog), recovery (log, undo) | F2 | 04 M2 | C-Q7c, MC6 | 117 to 119 | Disc 2 |
| Utilities + interfaces | Loading, reorganization, monitoring, user mgmt, backup. Web, CLI, GUI, API, ... | F2 | 04 M2 | FC M2-16 | 120, 121 | |
| DBMS categorization | 4 criteria: data model, simultaneous access, architecture, usage. Not exhaustive or exclusive | F2 | 04 M2 | A-F5, B-Q13 to Q18, MC7 to 9 | 123 to 133 | |
| Catalog names, metamodel | Data dictionary, data repository. Integrated preferred. Metamodel = model of metadata | F4 | 04 M5 | FC M5-01 to 05 | 235 to 237 | Cour M5 |
| Data quality | Fitness for use. Wang: intrinsic, contextual, representation, access | F4 | 04 M5 | C-Q8a, A-F3, B-Q43, B-Q44, MC22 | 239, 240 | |
| Completeness views, traps | Schema, column, population. Obsolete address = timeliness. Date-format mixup = representation | F4 | 04 M5 | C-Q8a1 | 243 | |
| DQ causes | Each cause maps to a dimension (multiple sources → consistency) | F4 | 04 M5 | none | 245 | |
| Governance + TDQM | Company-wide, roles, proactive. TDQM = Define, Measure, Analyze, Improve, iterative | F4 | 04 M5 | C-Q8c, B-Q46, B-Q48, MC24 | 247 to 249 | |
| Roles | Info architect (= analyst), designer, owner (access authority, corrects), steward (measures, does not correct), DBA, data scientist | F4 | 04 M5 | C-Q8b, B-Q8, Q45, Q47, MC23 | 250 to 256 | |

---

## 3. Answer-check rubrics (6 recurring question types)

### R1 Read an EER (yes / no / cannot tell, mismatches)
- **Full credit:** verdict + the exact symbol + the look-across sentence. "Not forbidden = allowed." A mismatch must contradict a scenario sentence, then the fix with that sentence quoted.
- **Common losses:** verdict without pointer (half). Reverse reading. "Cannot tell" when a symbol decides it. Calling a sensible-but-allowed case "no" (team plays itself, agency its own hub). Listing omissions as mismatches. Fixing the correct side of a pair.
- **Skeleton:** "Yes. The 0..N next to AGENCY on ASSIGNED TO says each depot has zero to N agencies, so a depot with none is allowed." Sources: `13k L13` to `L52`, `03 L243`.

### R2 Build an EER
- **Full credit:** right construct, named relationship (verb), role names on recursive, every cardinality look-across, attributes on the right box, d/o and t/p each with a quoted sentence, weak entity with solid partial key and dashed borrowed key, one stated assumption, short "cannot be modeled" list.
- **Common losses:** drawable rule only documented (Disc 4, −2). Assigned or appointed thing as an attribute (HW1, −2). No roles. d/o t/p with no quote. 1..1 placed next to the weak entity instead of the owner. Dropping an attribute-less subclass and breaking totality (C-Q2a).
- **Skeleton:** entities + keys → relationships + roles → cardinalities with sentences → attribute kinds → weak → spec/cat/agg with d/o t/p + quotes → "Cannot be modeled: X (family)". Sources: `13k L58` to `L107`, `03 L88` to `L201`, CS G2.

### R3 Map to relational
- **Full credit:** every relation, PK underlined, FKs italic, "refers to Y, NOT NULL / NULL ALLOWED" under each, the book rule per step, specialization option named with why the others fit worse, then "Semantics lost" per relationship as x of 4.
- **Common losses:** 0.5 per relation with no PK mark or no NULL rule. FK on the 1-side. 1:1 FK in the non-dependent side. M:N without composite PK. n-ary PK of only some FKs. Categorization reversed (keys inside the category). Weak entity PK without the owner key. Listing as "lost" something the NOT NULL actually enforces.
- **Skeleton:** `RELATION(<u>pk</u>, attr, *fk*)` / "fk refers to X, NOT NULL" / "Semantics lost: dept min 1 employee (1:N min on the 1-side)". Sources: `13k L198` to `L261`, `12k L74` to `L137`, CS C.

### R4 Normalize
- **Full credit:** 5-step template (CS E5): assumptions + candidate keys + prime attributes → all FDs, each from an assumption → test 1NF, 2NF, 3NF, BCNF in order, naming each violation by type and FD → decompose with PK and FK shown after every step → anomaly removed, every attribute survives, joins on PK/FK.
- **Common losses:** final tables with no steps (max 2 of 4 on C-Q6d). FDs read off sample rows or backwards. Missing a second candidate key. Calling a prime-attribute case transitive. Anomalies not tied to the given rows. Forgetting FKs.
- **Skeleton:** "Key {order_no, product_code}. Prime: order_no, product_code. FD2 agency_no → depot_code makes depot_phone transitively dependent on order_no via agency_no, so 3NF fails. Split DEPOT(<u>depot_code</u>, depot_phone), depot_code stays in AGENCY as FK." Sources: `13k L311` to `L416`, `12k L212` to `L345`.

### R5 What EER / UML can't express
- **Full credit:** yes/no + construct (if yes) or the book's family (if no) + one line why. If UML is asked, the OCL invariant written out.
- **Common losses:** "no" without a family name (half). Saying "no" for something drawable (min 1, max 1, weak, d/o, t/p). Calling date ordering "domain" (book: temporal). "Document it" when the question asks for UML (answer OCL).
- **Skeleton:** "No. It ties COLLECTS FROM to ASSIGNED TO, and EER cannot guarantee consistency across multiple relationship types (p172). Document it, or in UML: Context: Agency invariant: self.hub.homeDepot = self.homeDepot." Sources: `13k L109` to `L125`, `L181`, `03 L187`.

### R6 Short concept answer
- **Full credit:** the term + the book's definition in plain words + a scenario example + the contrast with its confusable twin ("not the other one"). For data independence: kind + two layers + interface. For storage manager: component + what it does.
- **Common losses:** generic advantages ("databases are faster"). Swapped pairs. A role without saying why not the other role. Coursera-only claims stated as the book's (logical independence "harder").
- **Skeleton:** "Physical data independence. The internal layer changed (new index) and the conceptual/logical layer, views and apps did not, because the DBMS provides an interface between the logical and internal models (p84)." Sources: `13k L420` to `L511`, `07k L180`.

---

## 4. Confusable pairs

- **Weak vs existence-dependent:** weak = no own key (borrows owner key). Existence-dependent = min 1. Weak implies existence-dependent, never the reverse (PURCHASE ORDER, p165).
- **Partial key vs borrowed key:** partial key solid underline, owner's key copied onto the weak entity dashed (p165).
- **Cardinality next to X:** counts X per one on the other side (look-across), not X's own participation.
- **Min 1 vs max 1:** min 1 = must participate (total). Max 1 = at most one.
- **Disjoint vs total:** d/o = how many subclasses. t/p = whether at least one. Four independent combos.
- **Specialization vs categorization:** one superclass split into kinds vs one category drawn from several different superclasses (union, circle u).
- **Lattice vs categorization:** lattice inherits from all superclasses, category inherits selectively from its own.
- **Aggregation (EER) vs aggregation (UML):** EER boxes a relationship into an aggregate entity. UML aggregation is a whole-part diamond. Drawn differently, yet Table 3.2 pairs them, so answer to the wording (p206).
- **Shared aggregation vs composition:** hollow, part in several and survives vs filled, part in at most one and deleted with it (p199).
- **Qualified association vs association class:** qualifier = key (UML weak entity) vs class = attributes of the link.
- **Ternary vs aggregation:** ternary = one fact needing all three. Aggregation = the pair is a thing with its own attributes or relationships, can exist without the third.
- **Temporal vs domain limitation:** time order or time window (end after start, re-inspect in 30 days) vs allowed values of one attribute (hours > 0).
- **Consistency across relationships vs cardinality:** cardinality counts instances, it cannot say WHICH instance (manager works in own dept).
- **Superkey vs key:** key = minimal superkey.
- **Candidate vs primary vs alternative:** every key, the chosen one, the others.
- **Entity integrity vs referential integrity:** PK not NULL vs FK matches a PK value or is NULL.
- **NULL FK vs NOT NULL FK:** RI allows NULL. NOT NULL is an extra declaration that carries a min 1.
- **Partial vs transitive dependency:** on part of a key (2NF) vs through a non-key Z (3NF).
- **3NF vs BCNF:** 3NF polices only non-prime attributes. BCNF requires every determinant to be a superkey. 3NF-not-BCNF needs overlapping candidate keys.
- **FD vs MVD:** one value vs an independent set of values (4NF).
- **Option 1 vs option 3:** one table per class, can't enforce t or d vs one table with a type, enforces all, NULLs.
- **Logical vs physical design:** DBMS type known, product not vs product known, DDL generated.
- **Logical vs physical data independence:** model change shielded by views vs storage change shielded by the logical↔internal interface.
- **Three-layer vs three-tier:** book's data architecture (external, conceptual/logical, internal) vs n-tier deployment architecture.
- **Catalog vs data dictionary:** same thing (also data repository). Oracle says data dictionary, SQL Server system catalog, MySQL information schema.
- **Database model vs database state:** schema vs current instances.
- **Rewriter vs optimizer:** state-independent simplifying vs state-dependent costing.
- **Buffer vs recovery manager:** cache (20/80) vs log file and undo.
- **Lock vs transaction manager:** who waits vs all-or-nothing and the schedule.
- **OLTP vs OLAP:** many short real-time transactions vs few complex analytical queries.
- **Data owner vs data steward:** decides access and corrects values vs measures quality and starts measures, never corrects personally.
- **Information architect vs database designer:** conceptual model with business users vs conceptual → logical + internal, naming conventions.
- **Accuracy vs timeliness:** wrong value vs out-of-date value (obsolete address, p243).
- **Accuracy vs consistency:** wrong vs represented two ways (kg vs lb, NY vs New York).
- **Security vs accessibility:** both Access category, trade off against each other.

---

## 5. Alex-specific notes

**Graded record and where the points went**

| Item | Score | Lost on | Exam rule it becomes |
|---|---|---|---|
| HW1 | 97 | −2 supervisor kept as an attribute on CONTRACT (H1 p3 L19), grader wanted an entity linked to the pharmacy ("appointed by the pharmacy", L25). −1 no reference list | Assigned / appointed / changes over time → entity + relationship (P1-B1, A-B1) |
| Disc 4 | 97 | −2 tree rule only documented, ACCIDENT thin. −1 reference list repeated in replies, over word limit | If it can be drawn (derived count, min 1, weak), draw it. Document only the truly undrawable |
| Disc 3 | 99 | minor wording | none |
| Milestone 1 | 99 | Requirements 39/40 | none |
| Quiz #2 | 9/10 | Q3, split answer bubble (aggregation has own attributes and relationships) | Pick by full option text |
| Quiz #3 | 9/10 | Q6, BOOK / AUTHOR / PUBLISHER normal form with "a book can have multiple publishers" | S3 rung 12. When an assumption kills an FD, the FK becomes an M:N relation |
| HW2, Milestone 2 | not graded yet | | |

**Habits in his own work that the exam will mark down (book wins)**
- HW1 labelled cardinalities participation-style ("CENTER is 1..N", H1 p1). The exam uses look-across (P1 header, book p231 fn 1).
- HW1 P3 called the DRUG partial key a "dashed underline". Book: partial key solid, borrowed owner key dashed (p165).
- HW1 UML used {complete; disjoint}. Book style is {total; disjoint}, {partial; overlap} (Fig 3.38, p198).
- HW1 and Milestone 2 drew weak entities as composition + qualifier. Table 3.2 pairs weak entity with the qualified association only (p206). Lead with "qualified association".
- Disc 3 made ACCIDENT weak under CAR. The book's Sober has ACCIDENT strong (ACC-NR), M:N INVOLVED with CAR, DAMAGE AMOUNT on the relationship (p210). If Sober shows up, use the book's version.
- Disc 4 filed six passengers as "EER can't do counts". Book files PASSENGERS 0 to 6 under domains (p211). Both true, name the family.
- Disc 7 collapsed CAR with option 3 (NOT NULL type enforces d and t, correct per p350). The book chose option 1 for CAR (p356). Either is fine if the cost is named.

**His models to use as examples (personal beats textbook for recall)**
- **Sober (Disc 3, 4, 7, 8):** RIDE (d, t) → RIDE_HAILING (1:N lead customer) and RIDE_SHARING (M:N with CUSTOMER, negotiated fee on the relationship). Mapped RIDE with option 1, SHARED_RIDE_CUSTOMER(ride nr, customer ID, fee). Duration derived. Lost: min 1 customer per shared ride, ten-passenger cap, tree rule.
- **HomeRelay Milestone 2 (`build_m2_docx.py`):** APP_USER (o, t) option 1. UNIT weak, UnitNumber partial key, QRCode alternative key not PK (reprinted codes). DISPATCH_ATTEMPT weak under TICKET. FinalCost derived, not stored. TICKET_PHOTO = multi-valued attribute relation. LANDLORD_VENDOR M:N with UNIQUE(LandlordID, CallOrder) as a second candidate key (BCNF check). 14 relations. Constraint table rule 3 "tenant must live in the ticket's unit" = consistency across relationship types.
- **HomeRelay teaching model (`02`):** PERSON (o, p), UNIT and MESSAGE weak, REOPENS recursive, ASSIGNED ternary (ticket, vendor, technician), INVOICE existence-dependent but not weak, invoice-vendor check fixed by aggregation (WORK_ORDER).
- **Real-life hooks:** `ticket_quotes` = relationship attribute on ticket × vendor (Disc 3). Postgres row locks so a vendor isn't dispatched twice = lock + transaction manager (Disc 2). Power Query pipelines of copied spreadsheets = file-based approach (Disc 1).

**Say it like this**
- "The number sits next to the thing being counted. Each [other] has min..max [this]."
- "Own key? Then not weak, however dependent it is."
- "Solid is the partial key, dashed is the borrowed one."
- "d/o is how many, t/p is whether any."
- "If it can be drawn, draw it. If it can't, name the family."
- "Date A after date B is temporal."
- "A foreign key can force a row to point at something. It can't force something to be pointed at."
- "Option 1 can't enforce t or d. Option 2 needs t. Option 3 does everything and pays in NULLs."
- "2NF is about part of a key. 3NF is about going through a non-key. BCNF is every determinant a superkey."
- "Physical is the disk. Logical is the schema, and the views are the shield."
- "The steward measures, the owner fixes."
- "The conceptual model never goes in the catalog."

## Past exam patterns (IE 6700 spring 2022 final, two students' scanned answers on Course Hero, read 2026-10-28)
Older offering, different format (6 problems, handwritten on paper, scanned + honor pledge) and it was the FINAL (also had SQL, Cypher, MapReduce). The student answers contain errors, so use them for question TYPES only, never as a key. Midterm-relevant problems:
- **P1 mapping:** ER (actor/director/movie/producer) to tables. Expected answer shape: `TABLE(PK underlined, FK dashed)`, then one line per FK: "X refers to X in TABLE; NULL allowed / not allowed". Then a **"loss of semantics"** list, each item tagged with the book's three EER shortcomings (p211): **temporal** constraint, **consistency across relationship types**, **domains** not supported.
- **P2 UML reading = the book's Sober UML (Fig 3.45, p212-214) verbatim:** how many classes (9), is there an association class (INVOLVED, between CAR and ACCIDENT, with damage amount), any qualified associations (none; it's UML's weak entity), specializations + their constraints (RIDE into RIDE HAILING / RIDE SHARING, CAR into SOBER CAR / OTHER CAR). Drill the Sober EER (Fig 3.44) and UML (Fig 3.45) until he can answer these cold.
- **P3 normalization:** flat table (sales dept; student/advisor), name the normal form, decompose to 2NF then 3NF.

**Fall 2021 final (same instructions as our midterm, word for word): practice set + keys in `16-past-exam-practice.md`.** Mapping = 25/100 (book review question 6.11 diagram, answer (a)), normalization = 25/100. Book solutions for 6.2E to 6.5E (raw text, git-ignored, in `../past-exams/`) agree with our keys C2 and E1; borrow the 4-bucket answer for 'semantics EER can't enforce' (temporal / consistency across relationship types / integrity rules / behavior).

**2026-10-30 synthesis of all research: `18-what-will-be-asked.md` (ranked question types + book MC answer key). Professor signals: `17-professor-signals.md`.**
