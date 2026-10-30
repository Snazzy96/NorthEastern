# DADS6700 Midterm Cheat Sheet (Modules 1-7, Lemahieu notation)

Source for 14-cheat-sheet.docx (built by build_cheat_sheet.py). Markup: **bold**, __solid underline__ (PK / key / partial key), *italic* (FK), \* = literal asterisk. Verified against Lemahieu et al. (2018) Ch 1-4 and 6 and the professor's Faculty Connect slides.

## 0. THE 4 FORMULAS (prof Oct 28: these are the question types; no MCQ, typed answers)
**15 min per question. Points ≈ minutes. Every claim + "because [assumption / symbol]".**

### F1 KEYS: super / candidate / primary / prime
- **1 FDs:** turn each assumption into X → Y. "has one / unique / exactly one" = arrow. M:N ("many... many") = no arrow either way. Unique name AND unique address → Name → Address and Address → Name.
- **2 Seed:** attributes on NO right side of any FD must be in EVERY candidate key.
- **3 Grow (closure):** add what the seed determines, repeat. Reaches all attributes → superkey. If not, add 1 attribute and retry.
- **4 Shrink:** drop each attribute; still determines all? → it was extra. What's left = **candidate key** (minimal).
- **5 Swap test:** if a key attribute A has B → A (two-way, e.g. unique name/address), swap it in → another CK.
- **6 Label:** PK = one CK (simplest). Others = alternative keys. **Superkeys** = every superset of a CK. **Prime** = in ANY CK; non-prime = rest.
- Type: FDs: ... | CKs: {..}, {..} because ... | PK: .. | Alt key: .. | Superkeys: any superset of a CK, e.g. .. | Prime: .. | Non-prime: ..

### F2 NORMALIZE: his 6 steps, always to 4NF
- **0** FDs + CKs + non-prime (F1). Write them first.
- **1NF?** Composite or repeating group → "unnormalized". Flatten composites; repeating group → new R(group attrs + original key), PK = original key + group key.
- **2NF?** Shortcut: every CK single attribute OR no non-prime → 2NF. Else: non-prime depends on PART of a CK? → "partial FD" → new R(part, its dependents); part stays as FK.
- **3NF?** Shortcut: 0-1 non-prime → 3NF. Else: non-prime → non-prime? → "transitive FD" → new R(middle, its dependents); middle stays as FK.
- **BCNF?** For every FD X → Y: is X a superkey? No → new R(X, Y), drop Y from original, X stays. Pattern: non-key → PRIME attribute (TrainerID → ClassID, SupNr → SupName).
- **4NF?** Two INDEPENDENT multi-valued facts about one key (emp → tasks + projects; course → instructors + textbooks) → R(key, fact1) + R(key, fact2).
- **Final:** list every relation, PK underlined, FK italic + "refers to ...". End: "These relations are in 4NF."
- His phrases: "It is in 1NF as there is no composite, no multi-valued attribute type." / "{X, Y} is the primary key and only candidate key." / "Non-prime attribute types: ..." / "X → Y partial functional dependency because ..." / "We need to decompose the relation: ..."
- Traps: "one" vs "unique" changes the keys. "Already 4NF" is a legal answer. Every original attribute must survive; pieces join on PK/FK.

### F3 READ AN ER/EER DIAGRAM
- **Each line, 2 sentences (look-across):** "Each [B] has [min..max printed next to A] [A]." Then ratio from the maxes: 1:1 / 1:N / M:N.
- min 0 = optional (partial). min 1 = mandatory (total, existence-dependent). Max N = many.
- **Weak?** Double rectangle + double diamond, owner side 1..1, key = partial key (solid) + owner key (dashed).
- **Specialization:** d/o = can't / can be in 2 subclasses; t/p (double/single line) = must / needn't be in one. Categorization ∪ = subset of a union. Aggregation box = relationship treated as an entity.
- **Attributes:** double oval = multi-valued, dashed = derived, oval with ovals = composite, underline = key.
- **Yes/no:** answer + the exact symbol or cardinality that decides it.
- **Story vs diagram mismatch:** for each story rule, check min, max, missing or extra entity, wrong attribute place. A rule with no symbol (exact counts, time order, ranges) → "cannot be drawn, document it".

### F4 MAP TO TABLES + "NOT SATISFIED" LIST
- **1 Entity** → R(PK, attrs). Composite → parts. Multi-valued → own R(value, *owner FK*).
- **2 Weak** → R(partial key + *owner FK*), both PK, FK NOT NULL.
- **3 1:N** → FK on the N side. NOT NULL if that side's min is 1, else NULL ALLOWED. Relationship attributes go with the FK.
- **4 1:1** → FK on the mandatory side, NOT NULL + UNIQUE.
- **5 M:N / ternary** → new R, PK = all FKs (NOT NULL) + relationship attributes.
- **6 Unary** → FK to own PK with a role name (NULL ALLOWED if min 0). Unary M:N → new R.
- **7 Specialization:** pick an option (see C4), say why (most rules kept, fewest NULLs).
- **8** Each FK: "*X* refers to Y in Z, NOT NULL / NULL ALLOWED."
- **9 NOT SATISFIED (always write it):** (a) any min 1 on the side the FK points AT (dept must have ≥1 employee; both min 1s of an M:N); (b) max 1 on that side unless UNIQUE; (c) total / disjoint specialization; (d) the 4 families: temporal, consistency across relationships, domains/ranges, functions. "Document + enforce in application code."

## A. READ AN EER IN 20 SECONDS
**Pacing: 8 written questions / 120 min = 15 min each. Every claim gets a reason from the scenario or diagram.**

### A1 Cardinality = LOOK-ACROSS (most tested)
- Number next to entity X = **"each [other entity] has min..max X"**. Write the sentence before you answer.
- Book/slide: ROOM 0..N BELONGS_TO 1..1 HOTEL → 1..1 sits by HOTEL: each room has exactly 1 hotel. 0..N sits by ROOM: each hotel has 0..N rooms.
- Slide: EMPLOYEE 1..1 MANAGED_BY 0..N PROJECT → each project has exactly 1 managing employee; each employee manages 0..N projects (1:N).
- **min** is 0 or 1 only. 0 = partial participation (optional). 1 = total participation = existence dependency (must have one).
- **max** is 1 or N only (N = any integer > 1). Ratio from the two maxes: 1:1, 1:N, N:1, M:N. No 2..2, no 0..6: "exactly 2 referees", "max 6 passengers" CANNOT be drawn → document as a rule.
- **Roles** = the reading directions of any relationship type (supplies / supplied by); never skip them on a unary (recursive) one (supervises / supervised by).
- Ternary: **fix two, count the third.** Number next to C = "each (A, B) pair has min..max C". Slide OFFERS: each (course, semester) has 1..N instructors (1..N by INSTRUCTOR); each (instructor, course) has 0..N semesters; each (instructor, semester) has 0..N courses.

<!-- widths: 2.9,3.37 -->
| Drawn (number sits by the entity it counts) | Read |
|---|---|
| STUDENT 0..N ENROLLED_FOR 1..M COURSE | each student 1..M courses (total); each course 0..N students (partial); M:N |
| STUDENT 0..1 ASSIGNED_TO 0..1 THESIS | each thesis 0..1 student; each student 0..1 thesis; 1:1 both optional |
| EMPLOYEE 1..N WORKS_IN 1..1 DEPARTMENT | each employee exactly 1 dept; each dept 1..N employees; 1:N |
| SUPPLIER 1..1 ON_ORDER 0..N PURCHASE ORDER | each PO exactly 1 supplier; each supplier 0..N POs |
| EMPLOYEE supervises 0..N / supervised by 0..1 | unary; role names on both lines |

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

### A4 Relationship attributes
- Fact about the PAIR goes on the rhombus (hours on WORKS_ON: not an employee fact, not a project fact).
- 1:1 or 1:N: may migrate to a participating entity. **M:N: must stay on the relationship.**

### A5 Ternary vs 3 binaries
- Binaries SUPPLIES (supplier-project), CAN_SUPPLY (supplier-product), USES (product-project) **lose the triple**: Peters and Johnson both supply Project 1, both can supply pens, Project 1 uses pens → who supplies the pen to Project 1? Unknown. Also no home for quantity, due date. Prove it with instance rows.
- Binaries CAN add meaning next to a ternary: QUALIFIED (instructor-course) beside OFFERS.

### A6 Specialization / generalization
- IS-A. Subclass inherits ALL attributes and relationships of superclass; adds own attributes (singer: music style) and own relationships (actor acts in movies).
- Specialization = top-down refinement; generalization (abstraction) = bottom-up synthesis. Same picture.
- **Disjointness = HOW MANY subclasses**: disjoint (d) at most 1; overlap (o) can be several.
- **Completeness = WHETHER AT LEAST ONE**: total (t) every superclass entity in some subclass; partial (p) may be in none. Independent: 4 combos.
- Book: ARTIST → SINGER, ACTOR = o, p. PERSON → PROFESSOR, STUDENT = d, t.
- Hierarchy: subclass has 1 superclass, inherits up to the root (STUDENT → BACHELOR, MASTER, PHD). Lattice: shared subclass with several superclasses = multiple inheritance, inherits from ALL (TRIKE of MOTORCYCLE + CAR; AMPHIBIAN of CAR + BOAT).
- Specialize instead of a "type" attribute when kinds have own attributes, own relationships, or overlap. Plain label → attribute.

### A7 Categorization (union type)
- Category = 1 subclass with several superclasses that are DIFFERENT entity types; subset of the union. Circle "u".
- **Selective inheritance**: member inherits only from the superclass it belongs to (lattice inherits from all).
- Total (t): all superclass entities belong; partial (p): not all. **Only a TOTAL categorization can be redrawn as a specialization** (ACCOUNT HOLDER superclass, PERSON + COMPANY subclasses).
- Test: one thing split into kinds → specialization. Unrelated things playing one role (owner = person OR company) → categorization.

![](diagrams/cheat_spec_cat.png){w=4.6}

### A8 Aggregation
- Entity types + their relationship combined into a higher-level aggregate entity type. Use when the aggregate has its **own attributes and/or relationships** (PARTICIPATION has date; each participation has 1..1 contract, each contract 1..M participations).

![](diagrams/cheat_agg.png){w=5.2}

### A9 What ER/EER CANNOT express: the book's 4 families (EER keeps every ER limit)
- **1 Temporal constraints** (model is a snapshot): project assigned to a dept after 1 month; employee cannot return to a dept he managed; PO assigned to a supplier after 2 weeks; Sober: pick-up time must precede drop-off (= "end after start"), no overlapping bookings.
- **2 Consistency across multiple relationship types**: manager must work in the dept he manages; employees only on projects of their own dept; supplier only on POs for products it can supply; Sober: customer cannot book a ride with own car.
- **3 Domains**: hours > 0; prodtype in {red, white, sparkling}; supstatus 0 to 100; Sober: PASSENGERS integer 0 to 6, ride-share max 10, WAIT-TIME 0 for hand-wave.
- **4 Functions**: compute salary, average projects per employee (UML methods can).
- Notation side: min only 0/1, max only 1/N, so "exactly 2" or "max 6" is not drawable either; name the family when you answer.
- Fix: document as business rules + enforce in application code; in UML use OCL.
- **If it CAN be drawn, draw it** (min 1, weak entity, d/o t/p, derived, ternary). Documenting a drawable rule loses marks.

### A10 Design steps (book 3.3.5)
1 entity types → 2 relationship types + degree → 3 cardinalities + participation → 4 attribute types (simple/composite, single/multi, derived) → 5 link each attribute to entity or relationship → 6 keys → 7 weak entities + partial keys → 8 abstractions (spec/gen, cat, agg) → 9 their d/o, t/p. Then list what cannot be modeled.

### A11 Modeling judgment calls
- **Attribute or entity?** Has own attributes, own relationships, is appointed/assigned, or changes over time (supervisor, department) → entity + relationship.
- **On entity or on relationship?** Value depends on the pair (hours, rate per production, quantity per order line) → relationship attribute.
- **Binary, ternary, aggregation?** Fact needs all 3 at once → ternary. A relationship instance itself needs attributes or its own relationship (contract per participation, permit per shoot) → aggregation. Independent pairs → binaries.
- **Specialization or type attribute?** Subclass-only attributes or relationships, or overlap → specialize.
- **Specialization or categorization?** One kind of thing split → specialization. Different things sharing a role → categorization.
- **Weak or strong?** Unique own identifier → strong (even if existence-dependent).

### A12 Book example models (know these cold)
- **HR ER**: employee works in 1..1 dept, dept 1..N employees; dept managed by 1..1 employee, employee manages 0..1 dept; dept in charge of 0..N projects, project 1..1 dept; employee works on 0..N projects, project 0..M employees (hours); employee supervises 0..N, supervised by 0..1.
- **PO ER**: supplier supplies 0..N products, product 0..M suppliers (purchase_price, deliv_period); supplier 0..N POs, PO 1..1 supplier; PO 1..N products, product in 0..M POs (PO_LINE: quantity).
- **HR EER**: EMPLOYEE partially specialized into MANAGER; MANAGES links MANAGER to DEPARTMENT; DEPARTMENT + PROJECT aggregated into ALLOCATION; ALLOCATION in WORKS ON with EMPLOYEE.
- **Professor examples**: Person → Professor, Student (d, t); Student → Bachelor, Master, PhD (hierarchy); Trike, Amphicar (lattice); Account Holder from Person, Company (categorization).

## B. UML (prof Oct 28: very low priority)
- Class = entity type; variable = attribute; association = relationship; association class (dashed line to the association) = relationship with attributes; qualified association = weak entity; hollow triangle = specialization {partial; overlap}; diamond hollow = shared aggregation, filled = composition (part dies with whole); OCL = constraints; methods have no EER equivalent.
- Multiplicity \* / 0..1 / 1..\* / 1 = 0..N / 0..1 / 1..N / 1..1, read look-across. Access: - private, + public, # protected. No keys in UML (OIDs).
- **Book HR UML (Fig 3.40):** 6 classes incl. 2 association classes (Manages, Works_On); no qualified associations; shared aggregation DEPT/PROJECT to LOCATION; unidirectional EMPLOYEE→PROJECT, DEPARTMENT→PROJECT; unary = supervision. **Sober UML (Fig 3.45):** 9 classes, association class INVOLVED, no qualified associations.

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
EER: each employee works in 1..1 dept, dept has 1..N employees; each dept managed by 1..1 employee, employee manages 0..1 dept; each project in charge of 1..1 dept, dept has 0..N projects; WORKS_ON M:N 0..N both with hours; employee supervised by 0..1, supervises 0..N.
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

## D. RELATIONAL MODEL (Ch 6.1)
- Relation = **set** of tuples: no duplicate tuples, no tuple order (values inside a tuple ARE ordered). Tuple = ordered list of values. Entity type → relation, entity → tuple, attribute type → column name, attribute → cell.
- Domain = range of admissible values (SUPNR integer 1 to 9999). NULL = missing, irrelevant, not applicable (not 0, not "").
- Relation = a subset of the Cartesian product of its domains (only the valid combinations). A domain can be reused: BillOfMaterial(majorprodnr, minorprodnr, quantity) both on the product-number domain; change the range once.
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
| key | minimal superkey: drop any attribute → not a superkey. Student: __Studentnr__ (Studentnr, Name is a superkey, not a key) |
| candidate key | every key of the relation (PRODNR and PRODNAME) |
| primary key | candidate chosen to identify tuples + link relations; NOT NULL |
| alternative key | the other candidates (NOT NULL optional) |
| foreign key | attribute set of R1, same domain as PK of R2; matches an existing PK value or NULL |

## E. NORMALIZATION (Ch 6.2)
Goal: no redundancy → no insertion, deletion, update anomalies. Tests run in order; a failing relation is decomposed. Benefits: logical level (clear meaning, correct queries); implementation level (efficient storage, fewer inconsistent updates).

### E1 Anomaly triad (book: SUPPLIES repeats supplier + product data, PK = SUPNR + PRODNR)
- **Insertion**: cannot add a product with no supplier (or a supplier supplying nothing): SUPNR, PRODNR form the PK → NOT NULL (entity integrity). Each new row must repeat correct supplier + product data.
- **Deletion**: deleting a supplier's rows also loses its product data.
- **Update**: changing a supplier address = many rows, risk of inconsistency.
- Informal guidelines: meaningful relation names; don't mix attributes of several entity types; avoid excessive NULLs (move SUPTWITTER to SUPPLIER-TWITTER(__*SUPNR*__, SUPTWITTER)).

### E2 Dependencies
- **FD X → Y**: a value of X uniquely determines a value of Y. SSN → ENAME; PNUMBER → {PNAME, PLOCATION}; {SSN, PNUMBER} → HOURS. A candidate key determines every attribute.
- **Full**: removing any attribute of X breaks it ({SSN, PNUMBER} → HOURS).
- **Partial**: an attribute of X can go and it still holds ({SSN, PNUMBER} → PNAME, since PNUMBER → PNAME).
- **Transitive**: X → Z and Z → Y, Z neither a candidate key nor a subset of a key (SSN → DNUMBER → DNAME).
- **Trivial**: Y is a subset of X (SSN, NAME → SSN).
- **Multi-valued X →→ Y**: each X value determines a SET of Y values, independent of other attributes (course →→ textbook).
- **Prime** attribute = part of ANY candidate key. 2NF/3NF judge only NON-prime attributes.

### E3 Normal-form ladder
<!-- widths: 1.05,2.5,2.72 -->
| NF | Test (pass if...) | Fix |
|---|---|---|
| 1NF | every attribute atomic + single-valued (no composite, no multi-valued) | composite → components; multi-valued → new relation (value + original PK as FK), PK = both |
| 2NF | 1NF + every non-prime attr **fully** dependent on every key (no partial dep.) | new relation per partial key + its dependents; keep original key + fully dependent attrs |
| 3NF | 2NF + no non-prime attr **transitively** dependent on the PK | move non-key determinant Z + its dependents to new relation (Z = PK there, FK in old) |
| BCNF (3.5NF) | for every non-trivial FD X → Y, X is a superkey | new R(X, Y); drop Y from the original |
| 4NF | BCNF + for every non-trivial MVD X →→ Y, X is a superkey | split R(X, Y) and R(X, rest) |
- All candidate keys single-attribute + 1NF → 2NF automatic (partial needs a composite key).
- BCNF stricter than 3NF. 3NF-but-not-BCNF = a non-key determinant of a **prime** attribute. Book: R1(SUPNR, SUPNAME, PRODNR, QUANTITY), names unique → keys {SUPNR, PRODNR}, {SUPNAME, PRODNR}; SUPNR → SUPNAME → SUPPLIES(__SUPNR, PRODNR__, QUANTITY), SUPPLIER(__SUPNR__, SUPNAME).
- Book 1NF: DEPARTMENT(DNUMBER, DLOCATION multi, DMGRSSN) → DEPARTMENT(__DNUMBER__, DMGRSSN), DEP-LOCATION(__*DNUMBER*, DLOCATION__).
- Book 2NF: R1(SSN, PNUMBER, PNAME, HOURS) → WORKS-ON(__SSN, PNUMBER__, HOURS), PROJECT(__PNUMBER__, PNAME).
- Book 3NF: R1(SSN, ENAME, DNUMBER, DNAME, DMGRSSN) → EMPLOYEE(__SSN__, ENAME, *DNUMBER*), DEPARTMENT(__DNUMBER__, DNAME, DMGRSSN).
- Book 4NF: R1(course, instructor, textbook), same books for every instructor → R11(course, textbook), R12(course, instructor). New textbook = 1 row, not 1 per instructor.

### E4 Worked example: flat table → FDs → 3NF
ENROLL(StudNr, CourseNr, StudName, Title, InstrNr, InstrName, Grade). Assume each course has 1 instructor.
- Key {StudNr, CourseNr}; prime: StudNr, CourseNr.
- FDs: StudNr → StudName; CourseNr → Title, InstrNr; InstrNr → InstrName; {StudNr, CourseNr} → Grade.
- 1NF ok. **2NF fails**: StudName partial on StudNr; Title, InstrNr, InstrName partial on CourseNr → STUDENT(__StudNr__, StudName), COURSE(__CourseNr__, Title, InstrNr, InstrName), ENROLL(__*StudNr*, *CourseNr*__, Grade).
- **3NF fails** in COURSE: CourseNr → InstrNr → InstrName → INSTRUCTOR(__InstrNr__, InstrName), COURSE(__CourseNr__, Title, *InstrNr*).
- Every determinant is now a key → BCNF too. Removed: rename instructor once (update), add a course with no students (insertion), drop last enrollment keeps the course (deletion).

### E4b Finding keys fast (method)
- Attributes that never appear on the right of any FD must be in EVERY candidate key.
- Closure X+: start with X; add the right side of every FD whose left side is inside; repeat. X+ = all attributes → X is a superkey; minimal → candidate key.

### E4c Book chain: 1NF → 2NF → 3NF
R1(SSN, ENAME, DNUMBER, DNAME, PROJECT(PNUMBER, PNAME, HOURS)), employee on many projects, project has many employees.
- **1NF fails** (multi-valued composite PROJECT) → R11(__SSN__, ENAME, DNUMBER, DNAME), R12(__*SSN*, PNUMBER__, PNAME, HOURS).
- **2NF fails** in R12 (PNAME depends on PNUMBER only) → WORKS-ON(__SSN, PNUMBER__, HOURS), PROJECT(__PNUMBER__, PNAME).
- **3NF fails** in R11 (SSN → DNUMBER → DNAME) → EMPLOYEE(__SSN__, ENAME, *DNUMBER*), DEPARTMENT(__DNUMBER__, DNAME).

### E4d 3NF but not BCNF (pattern)
TEACHES(Student, Course, Instructor): each instructor teaches 1 course; a student takes a course with 1 instructor. FDs: {Student, Course} → Instructor; Instructor → Course. Keys {Student, Course}, {Student, Instructor}: every attribute prime → 3NF holds. Instructor is not a superkey → **not BCNF** → INSTRUCTS(__Instructor__, Course), TAKES(__Student, Instructor__).

### E5 Answer template (every normalization question)
1 assumptions + candidate keys (underline PK), name prime attrs → 2 list ALL FDs → 3 test 1NF, 2NF, 3NF, BCNF (4NF) in order; name each violation + the FD ("PNAME partially dependent on PNUMBER") → 4 decompose: determinant = PK of new relation, stays as FK in the old; show PK/FK → 5 say which anomaly each split removes; check every original attribute survives and pieces join on PK/FK.

## F. CH 1, 2, 3, 4 QUICK REFERENCE

### F1 Ch 1 Fundamentals
- **Database**: collection of related data items in a specific business process / problem setting, for a target group of users and applications. **DBMS**: software to define, create, use, maintain a database (MySQL = open source). **Database system** = DBMS + database.
- **File-based approach**: each application has own files; data definitions inside each application. Problems: duplicate data (storage waste), inconsistent data, **strong app-data coupling** (file change → change every app), hard concurrency control, hard/expensive integration; every app codes its own access procedures.
- **Database approach**: data stored + managed centrally by DBMS; apps talk to DBMS; DBMS stores raw data + **metadata** (data definitions, in catalog); declarative SQL (what, not how).
- **Database model / schema**: description of the data, set at design, rarely changes, stored in catalog. **Database state**: data at a moment (current set of instances), changes constantly.
- **Data models**: **conceptual** (high-level, implementation-independent, user-friendly; EER or OO; info architect + business user) → **logical** (mapped to implementation environment: hierarchical, CODASYL, relational, OO, extended relational, XML, NoSQL) → **internal** (physical storage, formats, indexes; DBMS-specific). **External** = views (subsets of logical model per app/user group).
- **Three-layer architecture**: external layer (views; access control, security) / conceptual-logical layer / internal layer. 4 models in 3 layers (a.k.a. three-schema; NOT three-tier).
- **Physical data independence**: change internal storage (indexes, reorganize storage) without changing apps, views, logical model; DBMS interface logical↔internal. **Logical data independence**: change conceptual/logical model (new items, relationships) with minimal impact on apps; views shield; interface conceptual/logical↔external.
- **Catalog** = heart of the DBMS: definitions of views, logical + internal models, kept consistent. **Conceptual model typically NOT stored.**
- **Users**: information architect (conceptual model, with business user); database designer (conceptual → logical + internal); DBA (implement + monitor: response time, throughput, storage); application developer (apps in Java/Python; his data requirements become views); business user (runs apps, interactive queries).
- **DDL** (used by DBA): defines external, logical, internal models → catalog. **DML**: retrieve, insert, delete, modify; embedded or interactive. SQL = both.
- **Advantages**: data independence; structured, semi-structured, unstructured data; database modeling; managed redundancy (DBMS syncs copies); integrity rules (**syntactic** = representation: ID is integer, date format; **semantic** = meaning: ID unique, balance > 0, no deleting customer with pending invoices) stored centrally in catalog; concurrency control; backup (full / incremental) + recovery; security (read/write access, accounts, authorization in catalog); performance utilities.
- **ACID**: Atomicity (all or nothing), Consistency (consistent state → consistent state), Isolation (as if run alone), Durability (committed = permanent). Lost update: T1 overwrites T2's write (100 → 220 overwritten by 50).
- KPIs: response time, throughput rate, space utilization. Structured (fields, integrity rules) / semi-structured (irregular, volatile: XML, NoSQL) / unstructured (text, images, video).
- Review-question facts: DDL defines external, logical AND internal models (not only logical); a view need not show the whole logical model; logical data independence sits between the external and conceptual/logical layers; "employee never earns more than the dept manager" = semantic rule; database approach = metadata in the catalog, not in the apps.

### F2 Ch 2 Architecture + categorization
- **Connection manager**: sets up connection, checks credentials, returns connection handle. **Security manager**: checks privileges (from catalog).
- **DDL compiler**: parse, syntax check, translate, register definitions in **catalog**.
- **Query processor**: DML compiler → query parser → query rewriter → query optimizer → query executor.
- DML compiler extracts DML from host language. **Procedural DML** = record-at-a-time, HOW to navigate; DBMSs with it had **no query processor**. **Declarative DML** = set-at-a-time, WHAT (SQL). **Impedance mismatch**: OO host language vs relational DBMS; fix: OODBMS or middleware.
- **Parser**: syntax + semantic check against catalog. **Rewriter**: simplifies **independent of DB state** (rules, heuristics; flatten nested queries). **Optimizer**: uses **current state** + indexes; costs several plans on I/O + CPU + time → estimated response time; estimates from catalog statistics; key competitive asset. **Executor**: runs the plan via storage manager.
- **Storage manager**: **transaction** mgr (interleaved schedule, guarantees ACID, commit / rollback); **buffer** mgr (memory cache; data locality; **20/80 law**: 80% of transactions use 20% of data; replacement strategy; syncs to disk); **lock** mgr (read/write locks, recorded in catalog, locking protocol + lock table); **recovery** mgr (logfile, undo aborted transactions, crash recovery).
- **Utilities**: loading, reorganization, performance monitoring, user management, backup + recovery. **Interfaces**: web, stand-alone query language, command-line, forms, GUI, natural language, API, admin, network.
- Ideally 3 DDLs (internal, logical, external); most RDBMSs use one DDL (SQL) with 3 instruction sets. A connection runs as a process or a thread. The database holds raw data + catalog (database model, metadata, indexes). Sober: legacy CODASYL = network, record-at-a-time procedural; load into an RDBMS (set-at-a-time SQL); OLTP for ride transactions, OLAP for hot-spot analysis; NoSQL / sensor / spatial (GIS) for car locations; ORDBMS if storing multimedia.
- **4 categorization criteria** (not exhaustive or exclusive): data model, degree of simultaneous access, architecture, usage.
- **Data model**: hierarchical (tree; procedural, record-oriented, no query processor, logical + internal intertwined; IMS, Windows Registry); network/CODASYL (same, legacy); **relational** (SQL declarative, set-oriented, query processor, strict logical/internal separation → data independence; most popular); OO (variables + methods; no impedance mismatch with OO language; niche); object-relational = extended relational (relational + UDTs, UDFs, collections, inheritance; SQL); XML (native vs XML-enabled); NoSQL (key-value, document/tuple, column-oriented, graph; scalability, irregular data).
- **Simultaneous access**: single-user vs multi-user (multi-threading, concurrency control, dispatcher).
- **Architecture**: centralized (mainframe); client-server (fat client / fat server); n-tier (GUI client, app server, DB server, web server, middleware); cloud (third-party host; Cassandra, BigTable); **federated** (one uniform interface over many sources, hides distribution + heterogeneity); in-memory (all data in RAM, snapshots; SAP Hana).
- **Usage**: **OLTP** (many short simple real-time transactions, POS); **OLAP** (few users, complex queries over huge data for tactical/strategic decisions); big data / NoSQL; multimedia (BLOB, content-based queries, streaming); spatial (GIS); sensor; mobile (small footprint, sync, self-managing); open source.

### F3 Ch 3 design phases
- Requirements collection + analysis (info architect + business user) → **conceptual design** (user-friendly, graphical, flexible, DBMS-independent; document its limits) → **logical design** (database designer; DBMS TYPE known, product NOT yet; mapping may lose semantics → document; external views designed) → **physical design** (designer maps to internal model, DBA advises on performance; product known, **DDL generated**, definitions into catalog). Semantics lost or added at ANY mapping step get documented.

### F4 Ch 4 Organizational aspects
- **Catalog** = data dictionary = data repository. Answers: what is stored where, owner, who has access, definitions, which transactions use which data, replication, integrity rules, backup frequency. Integrated (preferred) vs standalone (manual). DDL compiler writes it; DML compiler + query processor read it; holds **statistics** (DBA tuning, optimizer). Oracle: data dictionary; SQL Server: system catalog; DB2: DB2/system catalog; MySQL: information schema. **Metamodel** = data model for metadata (EER of an EER).
- **Data quality** = "fitness for use" (relative to the task); GIGO; ~10% of customers move each year.

<!-- widths: 1.4,4.87 -->
| Category (Wang et al.) | Dimensions |
|---|---|
| Intrinsic | accuracy, objectivity, reputation |
| Contextual | completeness, appropriate amount, value-added, relevance, timeliness, actionable |
| Representation | interpretable, easily understandable, consistency, concisely represented, alignment |
| Access | accessibility, security, traceability |

- Completeness: **schema** (missing entity/attribute types), **column** (missing values), **population** (missing members). A NULL email is not incomplete if the person has none.
- Trade-offs: security vs accessibility; timeliness vs completeness.
- Accuracy issues often trace to another dimension: 27/02/1975 in a US-format field = representation; obsolete address = timeliness.
- Causes → dimension: multiple sources → consistency (duplicates); subjective judgment → objectivity; limited computing resources → accessibility; large volume → accessibility; changing data needs → relevance; different processes updating same data → consistency.
- **Data governance**: company-wide measure, monitor, improve DQ; clear roles; data = asset not liability; proactive; senior-management backed; Basel, Solvency. Frameworks: TDQM, TQM, CMMI, ISO 9000, CobiT, DMBOK, ITIL, Six Sigma. **TDQM cycle: define → measure → analyze → improve** (iterative). No fix possible → annotate data with DQ metadata. Most firms: reactive, ad hoc.
- **Roles**: **information architect** (= information analyst; book has no "data architect"): conceptual model with business users, bridges business + IT. **Database designer**: conceptual → logical + internal; helps define views; company-wide naming conventions. **Data owner**: final authority on access + usage of a field; fills in / updates its value. **Data steward**: DQ expert; regular DQ checks + metrics; starts corrective (owner does the correcting, **not** the steward) and preventive measures (mandatory fields, drop-downs, validity checks). **DBA**: install/upgrade DBMS, backup + recovery, tuning + monitoring, memory, replication, security + authorization. **Data scientist**: advanced analytics; ICT + quantitative + business + communication + creativity. Roles can be merged (Sober hired 2 people).

## G. TRAP LIST
- Cardinality backwards: say "each [other] has ..." first. Weak entity: 1..1 by the OWNER.
- Only min 0/1, max 1/N. "Exactly 2", "max 6" → cannot draw, document it.
- Own key → NOT weak, even if existence-dependent. Partial key SOLID underline, borrowed owner key DASHED.
- M:N relationship attribute stays on the rhombus.
- Appointed / assigned / changes over time (supervisor, department) → entity + relationship, not attribute.
- Ternary split into binaries loses the triple: show instance rows.
- Drawable rule only "documented" = lost points. Undrawable rule drawn = wrong.
- d/o = how many subclasses; t/p = whether at least one.
- Lattice (all parents) ≠ categorization (selective). Only TOTAL categorization ↔ specialization.
- EER aggregation (box around a relationship) is drawn nothing like UML aggregation (diamond, whole-part), yet book Table 3.2 pairs them. Answer to the wording.
- UML weak entity = qualified association (qualifier on OWNER, 0..1 at the part), NOT association class. No keys in UML.
- Composition diamond on the WHOLE; deleting whole deletes parts. Shared: part may belong to several.
- Mapping: NOT NULL only enforces the FK row's min 1; referenced side's min 1 / max 1 always lost. Always write "Semantics lost".
- 1:1: FK in the existence-dependent relation (NOT NULL). M:N and n-ary → new relation, PK = all FKs.
- Spec Opt 2 only if TOTAL. Opt 1 cannot enforce total or disjoint. Opt 3 = all, NULLs.
- Categorization FK sits in the SUPERCLASS relations; NOT NULL total, NULL partial.
- Referential integrity ALLOWS NULL FK; "must have" needs NOT NULL on top.
- Superkey ≠ key (key = minimal). Candidate = every key; alternative = candidates not chosen.
- Prime = part of ANY candidate key. Only non-prime attributes can break 2NF/3NF.
- Transitive needs Z not a key / not part of a key. BCNF: every determinant a superkey.
- 1NF breaks on composite AND multi-valued.
- Catalog: no conceptual model. Physical independence = storage; logical = schema.
- Rewriter state-independent; optimizer state-dependent. Hierarchical/CODASYL: no query processor.
- Steward measures DQ, does not fix data; owner corrects. Timeliness + completeness = contextual; consistency = representation; security = access; reputation = intrinsic.
- Logical design: DBMS type known, product not. Physical: product known, DDL generated.
- Every answer needs a justification from the scenario or diagram. No justification = 0.

### G2 Answer starters
- **Read**: "1..1 is next to B, so each A has exactly one B; 0..N next to A, so each B has zero or more A. 1:N; A's participation total."
- **Build**: entities + keys → named relationships + roles → cardinalities → attribute kinds → weak → spec/cat/agg with d/o, t/p → "Cannot be modeled: ..." + assumptions.
- **Map**: relation per line, PK underlined, FKs with NOT NULL / NULL ALLOWED, then "Semantics lost: ...".
- **Evaluate a proposal**: agree/disagree → what it gains, what it loses → quote the scenario sentence.

## H. END-TO-END MINI SCENARIO
*Scenario*: a clinic stores doctors (doctor nr, name, several phone numbers) and patients (patient nr, name, birth date, age). A patient can see the same doctor many times; each visit has a date and a fee. Each doctor belongs to exactly 1 department; a department has at least 1 doctor. Rooms are numbered within their department.
- **EER**: DOCTOR(__DocNr__, name, {phone} double ellipse); PATIENT(__PatNr__, name, birthdate, age dashed = derived). VISIT = entity with own __VisitNr__ (repeat visits of the same pair rule out a plain M:N), existence-dependent, NOT weak: VISIT 0..N WITH 1..1 PATIENT, VISIT 0..N BY 1..1 DOCTOR. DOCTOR 1..N BELONGS_TO 1..1 DEPARTMENT. ROOM weak: RoomNr solid underline, DeptNr dashed; ROOM 0..N IN 1..1 DEPARTMENT (1..1 by the owner).
- **Relations**: DEPARTMENT(__DeptNr__, dname); DOCTOR(__DocNr__, name, *DeptNr*) DeptNr NOT NULL; DOC-PHONE(__PhoneNr, *DocNr*__) (phones may be shared, else PhoneNr alone); PATIENT(__PatNr__, name, birthdate) (age computed, or stored by choice); VISIT(__VisitNr__, date, fee, *PatNr*, *DocNr*) both NOT NULL; ROOM(__RoomNr, *DeptNr*__) DeptNr NOT NULL.
- **Semantics lost**: "a department has at least 1 doctor" (min 1 on the referenced side). Undrawable rules to document: e.g. fee > 0 (domain), visit date not before patient's birth (temporal).
- **Normalization check**: with age not stored, every determinant is a key → BCNF. Storing age adds birthdate → age: a transitive dependency, so PATIENT would fail 3NF.

### H2 FK facts (book review questions)
- An FK may refer to the PK of its OWN relation (unary: supervisor → SSN). A relation may have several FKs, or none. An FK can be NULL unless declared NOT NULL.
- One-table model of a 1:N (country, athlete) repeats the "one" side's data (country data per athlete).
- Reading a mapped model: SUPERVISOR NULL allowed → an employee need not have a supervisor; MGNR NOT NULL in DEPARTMENT → each dept has exactly 1 manager, but one employee can manage several depts.
- Spec mapped with Opt 1 (DISCIPLINE + INDIVIDUAL SPORT + TEAMSPORT, sub PK = FK): enforces neither completeness nor disjointness, allows partial. Dropping the superclass relation (Opt 2) makes completeness enforceable.
- Bridge relations (ENROLLED, TEACHES with 2-FK PKs) let both sides be "many": a course with several professors and a professor with several courses are both allowed.
- Partial specialization STUDENT → REPRESENTATIVE (1 subclass) fits Opt 1 with nothing lost: STUDENT(__StudentID__, ...) + REPRESENTATIVE(__*S-StudentID*__, Email).
