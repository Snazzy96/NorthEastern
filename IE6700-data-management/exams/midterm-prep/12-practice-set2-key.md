# Practice Set 2: Worked Key

Answers for `12-practice-set2.md`. Built from Lemahieu et al. (2018) Ch 6 (sections 6.1 to 6.4) and the Week 6 Faculty Connect slides. Relations are written RELATION(<u>primary key</u>, attribute, *foreign key*).

**How to use this.** Try the question on paper first. Then read the "Intuition" line before the full answer. If your answer differs, find the exact step where it split off. That step is the thing to drill.

## Exam-likelihood at a glance

| Question | Topic | Exam-likely? |
|---|---|---|
| A1 | Superkeys, keys, prime attributes | MEDIUM (the professor spent a whole session on keys) |
| A2 | Which constraint does this operation break? | HIGH (slide 19 is a ready-made exam table) |
| B1 | Map a full EER model, count surviving cardinalities | HIGH (the core Ch 6 skill, worth the most points) |
| B2 | Which cardinalities survive | HIGH |
| B3 | Categorization and aggregation mapping | MEDIUM |
| B4 | Specialization options 1, 2, 3 | HIGH |
| C1 | Flat table to 3NF, step by step | HIGH (he called normalization "very important for the midterm") |
| C2 | Exercise 6.2E (Flight) | HIGH (textbook exercise, same shape as HW2 6.1E) |
| C3 | Find the BCNF violation | MEDIUM-HIGH |
| C4 | Anomalies | HIGH (slides 21 to 25 are all anomalies) |
| C5 | 4NF recognition | LOW-MEDIUM (one paragraph in the book) |
| D1, D2 | Taking a position | MEDIUM (Practice Set 1 had a Part C like this) |
| E1 | Exercise 6.5E (driving school) | MEDIUM-HIGH (same task wording as HW2 6.3E and 6.4E) |
| F | MC quick checks | LOW as a format (the exam is written), HIGH as concepts |

## The two cheat-codes for this whole set

**Mapping, in one breath.** Entity type becomes a relation. Composite attribute splits into its parts. Multi-valued attribute gets its own relation. 1:1 and 1:N: foreign key on the N side (or on the existence-dependent side for 1:1), NOT NULL if the min next to the other entity is 1. M:N, n-ary, and M:N recursive: a new relation whose primary key is all the foreign keys. Weak entity: owner's PK plus partial key. Then always ask "which min of 1 did I just lose?"

**Normal forms, in one breath.** 1NF: no composite, no multi-valued. 2NF: no non-prime attribute depends on PART of a key. 3NF: no non-prime attribute depends on another non-key attribute. BCNF: the left side of every non-trivial FD is a superkey. 4NF: the left side of every non-trivial multi-valued dependency is a superkey.

---

## A1. Keys (Exam-likely: MEDIUM)

**Intuition.** A superkey is any set of columns that can never repeat. A key is a superkey with no passengers on board: take any column away and it stops working. Keys come from the business rules, not from the rows you happen to see.

**(a)**

| # | Set | Superkey? | Key? | Why |
|---|---|---|---|---|
| 1 | {member number} | Yes | Yes | Unique by assumption. One attribute, so nothing to remove. |
| 2 | {member number, last name} | Yes | No | Unique because it contains member number. Last name is redundant: drop it and it is still unique. |
| 3 | {first name, last name} | No | No | Rows 101 and 103 are both Ana Ruiz. Names can repeat. |
| 4 | {email} | Yes | Yes | Unique by assumption, single attribute. |
| 5 | {phone} | No | No | 102 and 104 share 604-555-0177 (one household). |
| 6 | {email, phone} | Yes | No | Unique because of email. Phone is redundant. |
| 7 | All six | Yes | No | Every relation's default superkey (slide 10). Not minimal. |

**(b)** Candidate keys: {member number} and {email}. Primary key: member number. It is short, it never changes, and it is how Harbourside refers to members everywhere else. Email can change when someone switches provider, and a changing PK would have to be updated in every foreign key that points at it. The other candidate key, email, is the **alternative key**.

**(c)** Prime (part of some candidate key): member number, email. Non-prime: first name, last name, phone, postal code.

**(d)** The argument is wrong. A key must hold in every possible state of the relation, not just the four rows on the screen (the book's definition says "any relation state"). Nothing in the assumptions stops two members called Ana who share a household phone. Sample data can prove something is NOT a key (one counterexample is enough), but it can never prove something IS a key.

---

## A2. Which constraint breaks? (Exam-likely: HIGH)

**Intuition.** Four constraints, four questions. Domain: is the value the right kind of thing, atomic and single? Key: is the PK value already taken? Entity integrity: is any part of the PK NULL? Referential integrity: does this FK point at something that exists?

| # | Accepted? | Constraint and why |
|---|---|---|
| 1 | No | **Referential integrity.** V3 does not exist in VENUE, so the FK venue ID points at nothing. |
| 2 | No | **Key constraint.** (P24A, 2) is already a primary key value in PERFORMANCE. The new date and venue do not matter, the PK repeats. |
| 3 | No | **Entity integrity.** Venue ID is the primary key, so it cannot be NULL. |
| 4 | No | **Domain constraint.** Capacity must be one atomic integer between 1 and 2,000. "60 or 80" is two values and not an integer. (This is also the 1NF rule, the book says they are the same.) |
| 5 | No, as stated | **Referential integrity.** Performance (P24B, 1) still refers to P24B. Deleting the production would leave a dangling FK. The DBMS rejects it, or (if the FK was declared that way) cascades and deletes the performance too. |
| 6 | No | **NOT NULL declaration** on the foreign key venue ID. Careful: this is NOT entity integrity, because venue ID is not part of PERFORMANCE's primary key. And a NULL FK does not violate referential integrity by itself (slide 13 says an FK must match a PK value or be NULL). It is only rejected because we declared it NOT NULL, which is how the 1..1 from the EER model got enforced. |
| 7 | Yes | Titles may repeat across seasons and P25A is a new PK value. Title is not a key. |

---

## B1. Map Harbourside (Exam-likely: HIGH)

**Intuition.** Walk the diagram in a fixed order: entity types, then weak entity types, then each relationship type by its maxes, then multi-valued attributes. After each relationship, ask which of its four numbers survived.

**(a) Relational model**

- MEMBER(<u>member number</u>, first name, last name, email, *mentor number*)
  - mentor number refers to member number in MEMBER, NULL ALLOWED (a member can have no mentor)
  - Composite "member name" is split into first name and last name.
- MEMBER_PHONE(<u>*member number*</u>, <u>phone number</u>)
  - member number refers to MEMBER, NOT NULL
  - Assumption: household members can share a phone (given in the scenario), so phone number alone is not unique and the PK is the combination. If each phone belonged to only one member, phone number alone would do (Section 6.3.3).
- PRODUCTION(<u>production code</u>, title, *director number*)
  - director number refers to member number in MEMBER, NOT NULL (every production has exactly one director)
- VENUE(<u>venue ID</u>, venue name, capacity)
- PERFORMANCE(<u>*production code*</u>, <u>performance number</u>, performance date, *venue ID*)
  - production code refers to PRODUCTION, NOT NULL (existence dependency). PK = owner's key + partial key.
  - venue ID refers to VENUE, NOT NULL
- CASTING(<u>*member number*</u>, <u>*production code*</u>, role name)
  - member number refers to MEMBER, NOT NULL. production code refers to PRODUCTION, NOT NULL.
  - role name lives here because it depends on the pair.

Six relations: 3 entity types (MEMBER, PRODUCTION, VENUE) + 1 weak entity type + 1 M:N + 1 multi-valued attribute.

**(b) Surviving cardinalities**

| Relationship | Mapping | Survive | Lost |
|---|---|---|---|
| CAST IN (M:N) | New relation CASTING | 3 of 4 | Min 1 next to MEMBER: "every production has at least one cast member". A PRODUCTION row with no CASTING rows is accepted. |
| DIRECTS (1:1) | FK director number in PRODUCTION, NOT NULL | 3 of 4 | Max 1 next to PRODUCTION: "a member directs at most one production". Nothing stops the same member number appearing as director of two productions. |
| MENTORS (1:N unary) | FK mentor number in MEMBER, NULL ALLOWED | 4 of 4 | Nothing. FK is single-valued (max 1 mentor), NULL allowed (min 0), many members can share a mentor (max N), a member can mentor nobody (min 0). |
| SCHEDULES (identifying, 1:N) | Weak entity: owner PK inside PERFORMANCE, NOT NULL | 3 of 4 | Min 1 next to PERFORMANCE: "every production has at least one performance". |
| HELD AT (1:N) | FK venue ID in PERFORMANCE, NOT NULL | 4 of 4 | Nothing. A venue can have zero or many performances anyway. |

Pattern to remember: **a min of 1 on the "many" side is almost always lost.** The relational model can force a row to point at something (NOT NULL FK), but it cannot force something to be pointed at.

**(c) The other DIRECTS option**

MEMBER(<u>member number</u>, ..., *directed production code*), NULL ALLOWED.

It enforces only 2 of 4. A member directs at most one production (single-valued FK, OK) and can direct none (NULL, OK). But a production could have zero directors (nobody points at it) or two directors (two members point at it). It also fills the column with NULLs, because most members never direct. The book's rule for 1:1: put the FK on the existence-dependent side (PRODUCTION cannot exist without a director) and declare it NOT NULL. That gives 3 of 4.

Beyond the book: in real SQL you could add a UNIQUE constraint on director number and recover the lost max of 1. On a Ch 6 exam, say "lost, document it and enforce in application code", which is the book's wording.

**(d) Two roles in one production**

No. CASTING's PK is (member number, production code), so the second row for the same member and production would repeat the key. Smallest fix: make role name part of the primary key, CASTING(<u>member number</u>, <u>production code</u>, <u>role name</u>). This also tells you the EER model's assumption changed: the role is now part of what identifies a casting.

---

## B2. Which cardinalities survive? (Exam-likely: HIGH)

**Intuition.** Read each fragment out loud with look-across first, then apply the recipe by the maxes, then check the mins.

| # | Read it | Mapping | Survive | Lost |
|---|---|---|---|---|
| 1 REGISTERED WITH | Each patient has exactly 1 physician. Each physician has 0..N patients. | FK physician number in PATIENT, NOT NULL | 4 of 4 | None |
| 2 HEADS | Each department has exactly 1 head. Each physician heads 0..1 departments. | FK head physician number in DEPARTMENT, NOT NULL (department is existence-dependent) | 3 of 4 | Max 1 next to DEPARTMENT: one physician could head several departments. (FK in PHYSICIAN instead would give only 2 of 4 plus many NULLs.) |
| 3 ALLERGIC TO | M:N, both mins 0 | New relation ALLERGY(<u>*patient number*</u>, <u>*medication code*</u>), both NOT NULL | 4 of 4 | None |
| 4 CERTIFIED FOR | Each procedure has 1..N certified nurses. Each nurse is certified for 1..N procedures. | New relation CERTIFICATION(<u>*nurse number*</u>, <u>*procedure code*</u>) | 2 of 4 | Both mins of 1: a nurse with no certifications and a procedure nobody is certified for are both accepted. |
| 5 COVERS FOR | M:N unary, both 0..N | New relation COVERAGE(<u>*covering physician*</u>, <u>*covered physician*</u>), both refer to PHYSICIAN, NOT NULL. Role names become column names. | 4 of 4 | None |
| 6 BOOKED IN | For one patient in one time slot: 0..1 physician. For one physician in one slot: 0..N patients. For one physician and patient: 0..N slots. | New relation BOOKING(<u>*physician number*</u>, <u>*patient number*</u>, <u>*slot ID*</u>), all NOT NULL (book's rule: PK = all FKs) | 5 of 6 | Max 1 next to PHYSICIAN: the patient could be booked with two physicians in the same slot, because (D10, P01, 9:00) and (D22, P01, 9:00) are different keys. |

Note on #6 (beyond the book's recipe): if you made (patient number, slot ID) the PK and kept physician number as a NOT NULL non-key FK, the max 1 would be enforced. Worth one sentence on an exam as "a possible fix", but lead with the book's rule.

---

## B3. Categorization and aggregation (Exam-likely: MEDIUM)

**Intuition.** A category is a "club" whose members come from different families. Give the club its own membership number (surrogate key) and stamp that number into each family's record. Aggregation: the relationship becomes a thing with its own row, so other things can point at it or it can point at them.

**(a)**

- BUSINESS(<u>business number</u>, business name, *sponsor ID*)
  - sponsor ID refers to SPONSOR, NULL ALLOWED (partial categorization: not every business sponsors)
- PATRON(<u>patron ID</u>, patron name, *sponsor ID*)
  - sponsor ID refers to SPONSOR, NULL ALLOWED
- SPONSOR(<u>sponsor ID</u>, recognition name)
- FUNDING(<u>*sponsor ID*</u>, <u>*production code*</u>, amount), both NOT NULL
- MEMBER(<u>member number</u>, ...), PRODUCTION(<u>production code</u>, ...)
- AGREEMENT(<u>agreement number</u>, signed date, fee)
- CASTING(<u>*member number*</u>, <u>*production code*</u>, role name, *agreement number*)
  - agreement number refers to AGREEMENT, NOT NULL (each casting has exactly one agreement)
  - This is the book's PARTICIPATION pattern (Section 6.4.3): the aggregate's relation has the two FKs as PK plus a NOT NULL FK to the related entity type.

**(b)** I added a **surrogate key**, sponsor ID, a new artificial key for the category, and put it as a foreign key in each superclass relation (Section 6.4.2). Business numbers and patron IDs are different key attribute types from different domains. Business 17 and patron 17 could both exist, so one column could not tell them apart. The book's exception: if the superclasses share the same key attribute type, use that one instead.

**(c)** The two the book names (Section 6.4.2):

1. **The category is not guaranteed to be a subset of the union.** SPONSOR(S9, "Friends of the Arts") with no business and no patron pointing at S9 is accepted. A sponsor that is nobody.
2. **One sponsor can be a business and a patron at the same time.** BUSINESS(B4, Dana's Bakery, S3) and PATRON(PT12, Dana Lee, S3) both point at S3, which makes S3 both kinds. The EER model says each sponsor comes from exactly one superclass.

A third one for extra credit: FUNDS has 1..N next to PRODUCTION (every sponsor funds at least one production). A SPONSOR row with no FUNDING row is accepted.

**(d)** Total categorization: sponsor ID becomes NOT NULL in both BUSINESS and PATRON (Section 6.4.2). Problems 1 and 2 above remain.

**(e)** Min 1 next to CASTING: an AGREEMENT row that covers no casting is accepted. Also not enforceable: the scenario rule that one agreement only covers castings of the SAME member. Two castings of different members could carry the same agreement number. That is a business rule outside both models.

---

## B4. Specialization options (Exam-likely: HIGH)

**Intuition.** Option 1 = a family tree (one table per box). Option 2 = only the children, no parent table. Option 3 = everyone in one big table with a "type" column. Each one breaks something different. The scenario decides.

**(a)**

Option 1:
- STAFF(<u>staff number</u>, staff name, hire date)
- PHYSICIAN(<u>*staff number*</u>, licence number, specialty, billing number), staff number refers to STAFF
- NURSE(<u>*staff number*</u>, registration number, unit), staff number refers to STAFF
- WORKS(<u>*staff number*</u>, <u>*shift ID*</u>), SHIFT(<u>shift ID</u>, shift date, start time)

Option 2:
- PHYSICIAN(<u>staff number</u>, staff name, hire date, licence number, specialty, billing number)
- NURSE(<u>staff number</u>, staff name, hire date, registration number, unit)

Option 3:
- STAFF(<u>staff number</u>, staff name, hire date, licence number, specialty, billing number, registration number, unit, staff type), where staff type is "physician", "nurse", or NULL

**(b)**

| | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| Receptionist stored? | Yes, a STAFF row with no subclass row | **No.** There is no table for someone who is neither. Option 2 only works for total specialization. | Yes, staff type NULL |
| Stops "both physician and nurse"? | No. The same staff number can sit in PHYSICIAN and NURSE. | No. The same staff number can sit in both tables. | Yes. Staff type holds one value. |
| WORKS FK points to | STAFF | Nowhere single. Shifts would need two FKs or two WORKS tables. | STAFF |
| Main cost | Disjointness only in app code, joins to see a full physician | Fails partial, redundancy if someone were in both, broken WORKS | Lots of NULLs (a receptionist has 5 empty columns, growing as physician attributes are added). Cannot stop a nurse row having a licence number without extra checks. |

**(c)** Choose **option 1**. Two facts from the scenario decide it. The specialization is partial (receptionists exist), which rules out option 2. And the superclass takes part in a relationship type (WORKS), which needs one table to point at. This is the same reason the book gives for using option 1 in the Sober scenario (Ch 6 Scenario Conclusion). Option 3 would also work, but physicians' attribute list keeps growing, so the NULL problem gets worse over time.

Application code must check: no staff number appears in both PHYSICIAN and NURSE (disjointness).

Option 3 is a defensible answer if you argue it enforces disjointness, which option 1 cannot. Say what you give up (NULLs).

**(d)** Option 1 still works, and gets better: overlap is exactly what option 1 represents naturally (Section 6.4.1, Madonna in both SINGER and ACTOR). The disjointness check in the app simply goes away. Option 3 would need a staff type value like "physician and nurse" or two yes/no flags.

---

## C1. Pedal Pushers to 3NF (Exam-likely: HIGH)

**Intuition.** Every fact should be stored once, in the table whose key it is about. A customer's email is about the customer, so it should not be repeated on every rental. The hourly rate is about the model, so it should not be repeated on every bike.

**(a) Functional dependencies**

1. rental number → rental date, customer number, station code (one customer, date, station per rental)
2. customer number → customer name, customer email
3. customer email → customer number (emails are unique, so email is also a candidate key for customers)
4. station code → station address
5. bike ID → model code (each bike is one model)
6. model code → model name, hourly rate
7. {rental number, bike ID} → hours ridden

**(b) 1NF.** "bikes" is a multi-valued composite attribute (a repeating group). Move it out with the original key:

- RENTAL(<u>rental number</u>, rental date, customer number, customer name, customer email, station code, station address)
- RENTAL_BIKE(<u>*rental number*</u>, <u>bike ID</u>, model code, model name, hourly rate, hours ridden)

PK of RENTAL_BIKE is the combination because a rental has many bikes and a bike appears on many rentals.

**(c) 2NF.** Only relations with a composite key can have partial dependencies.

- RENTAL has a single-attribute key, so it is already 2NF.
- RENTAL_BIKE: model code, model name, hourly rate depend on **bike ID alone**, which is only part of the key. Partial dependency. Split:
  - RENTAL_LINE(<u>*rental number*</u>, <u>*bike ID*</u>, hours ridden)
  - BIKE(<u>bike ID</u>, model code, model name, hourly rate)

**(d) 3NF.** Look for a non-key attribute determining another non-key attribute.

- RENTAL: rental number → customer number → customer name, customer email. Also rental number → station code → station address. Two transitive dependencies.
- BIKE: bike ID → model code → model name, hourly rate. Transitive.

Final model:

- CUSTOMER(<u>customer number</u>, customer name, customer email), email is an alternative key
- STATION(<u>station code</u>, station address)
- RENTAL(<u>rental number</u>, rental date, *customer number*, *station code*)
  - customer number refers to CUSTOMER, NOT NULL. station code refers to STATION, NOT NULL.
- MODEL(<u>model code</u>, model name, hourly rate)
- BIKE(<u>bike ID</u>, *model code*), model code refers to MODEL, NOT NULL
- RENTAL_LINE(<u>*rental number*</u>, <u>*bike ID*</u>, hours ridden), both refer to their relations, NOT NULL

**(e) BCNF.** Check the left side of every FD in every final relation.

- CUSTOMER: determinants are customer number and customer email. Both are candidate keys. BCNF holds.
- All other relations: the only determinant is the primary key. BCNF holds.

The email FD is the trap. In the original RENTAL, customer email → customer number made email look like a problem, but once it sits in CUSTOMER it is a candidate key, and a candidate key on the left side is always allowed.

**(f)** Not a normalization problem, it is a modeling problem. "The rate that was charged on this rental" is a different fact from "the model's current rate". The charged rate belongs to the rental line: {rental number, bike ID} → rate charged. Add it to RENTAL_LINE. It depends on the whole key, so 2NF and 3NF still hold, and it is not determined by model code (the model's rate changes over time). Industry note: this "price snapshot" pattern is standard in every order or invoice table.

---

## C2. Lemahieu Exercise 6.2E, Flight (Exam-likely: HIGH)

**Intuition.** Same moves as C1. Peel off the repeating group (passengers), then pull out each "thing" (passenger, pilot, airplane) that is described by its own key.

**FDs from the assumptions**

1. Flightnumber → Flighttime, airlinename, departure_city, arrival_city, pilotname, planeID
2. passengername → passenger gender, passenger date of birth
3. pilotname → pilot gender, pilot date of birth
4. planeID → type, seats

**1NF.** Passenger is multi-valued and composite (many passengers per flight). Airline, pilot, and airplane are composite but single-valued (one each per flight), so they are just flattened into their parts.

- FLIGHT(<u>Flightnumber</u>, Flighttime, airlinename, pilotname, pilot gender, pilot date of birth, departure_city, arrival_city, planeID, type, seats)
- FLIGHT_PASSENGER(<u>*Flightnumber*</u>, <u>passengername</u>, passenger gender, passenger date of birth)

**2NF.** FLIGHT_PASSENGER has a composite key. Gender and date of birth depend on passengername alone. Partial dependency.

- PASSENGER(<u>passengername</u>, gender, date of birth)
- BOOKING(<u>*Flightnumber*</u>, <u>*passengername*</u>)

FLIGHT has a single key, so it is already 2NF.

**3NF.** In FLIGHT: Flightnumber → pilotname → pilot gender, pilot date of birth, and Flightnumber → planeID → type, seats. Two transitive dependencies.

Final model:

- FLIGHT(<u>Flightnumber</u>, Flighttime, airlinename, departure_city, arrival_city, *pilotname*, *planeID*)
  - pilotname refers to PILOT, NOT NULL (a flight has one pilot)
  - planeID refers to AIRPLANE, NOT NULL (always exactly one airplane)
- PILOT(<u>pilotname</u>, gender, date of birth)
- AIRPLANE(<u>planeID</u>, type, seats)
- PASSENGER(<u>passengername</u>, gender, date of birth)
- BOOKING(<u>*Flightnumber*</u>, <u>*passengername*</u>), both NOT NULL

**BCNF.** Every determinant is the key of its relation. BCNF holds.

**Extra assumptions worth writing down (this is where graders give the last points):**

- If every airplane of the same type has the same number of seats, then type → seats is another transitive dependency and you split AIRPLANE_TYPE(<u>type</u>, seats) out of AIRPLANE.
- Airline has only a name here, so keeping airlinename as a plain attribute is fine. If the airline had more data, make AIRLINE(<u>airlinename</u>, ...) and turn airlinename into a NOT NULL FK.
- "Flight number is unique" means each flight number is one single flight. In real life KE081 flies every day, and the key would be (flight number, date). Say you followed the book's assumption.

---

## C3. Find the BCNF violation (Exam-likely: MEDIUM-HIGH)

**Intuition.** BCNF catches the case 3NF lets through: an attribute that determines PART of a key. 3NF only polices non-prime attributes. Here every attribute is prime, so 3NF has nothing to complain about, but the redundancy is still there.

**(a) FDs**

1. {patient number, specialty} → physician number (one physician per specialty per patient)
2. physician number → specialty (each physician practises one specialty)

**(b) Candidate keys**

- {patient number, specialty}: determines physician by FD 1, so it determines everything. Neither part alone works (P01 has two rows, Cardiology has three rows). Key.
- {patient number, physician number}: physician gives specialty by FD 2, so this pair determines everything. Neither part alone works (P01 has two physicians, D10 has two patients). Key.
- {physician number, specialty} does not determine patient. Not a superkey.

**(c)** All three attribute types are prime (each is in at least one candidate key).

**(d)**

- 2NF: Yes. 2NF only cares about non-prime attributes, and there are none.
- 3NF: Yes, for the same reason.
- BCNF: **No.** FD 2, physician number → specialty, is non-trivial and physician number is not a superkey.

**(e)** Anomalies:

- Update: "D10 is Cardiology" is stored twice (P01 and P02). If D10's specialty was recorded wrongly and must be corrected (say to Internal Medicine), both the P01 and P02 rows must change, and missing one makes D10 practise two specialties.
- Insertion: a new cardiologist D30 with no patients yet cannot be recorded, because patient number is part of every key and cannot be NULL (entity integrity).
- Deletion (bonus): delete P03's Cardiology row and the database forgets that D11 is a cardiologist.

**(f) BCNF decomposition**

- PHYSICIAN(<u>physician number</u>, specialty)
- TREATS(<u>patient number</u>, <u>*physician number*</u>), physician number refers to PHYSICIAN, NOT NULL

What is lost: "a patient sees only one physician per specialty". TREATS now accepts (P01, D10) and (P01, D11), two cardiologists for the same patient, because those are two different keys. The FD {patient, specialty} → physician spans both tables and no key enforces it. This trade-off has a name outside Ch 6, "dependency preservation": a BCNF split is not always able to keep every FD checkable inside one relation. The book does not discuss it, so on the exam just state the lost rule and say application code must enforce it.

---

## C4. Anomalies (Exam-likely: HIGH)

**Intuition.** Anomalies are the symptoms, functional dependencies are the disease. Every anomaly traces back to one fact stored in the wrong table.

**(a) and (b)**

| Anomaly | Concrete example from Table 9 | Caused by |
|---|---|---|
| Insertion | The daycare builds room R4 (Large). It cannot be recorded until a dog stays there, because the PK (dog ID, visit date) would be NULL (entity integrity). Same for a new owner whose dog has not visited yet. | room code → room size (and owner number → owner name, owner phone) |
| Deletion | Delete Pepper's only stay (D3, 2026-10-06). The database forgets Tom Becker's phone and that R3 is Medium. | owner number → owner name, owner phone, and room code → room size |
| Update | Priya Nair gets a new phone. Three rows must change. Miss one and owner O7 has two phone numbers. | owner number → owner phone (reached through dog ID → owner number) |

**(c)** STAY is in 1NF only. First violation: **2NF.** Dog name and owner number depend on dog ID alone, which is only part of the key {dog ID, visit date}. (Owner name and phone also depend on dog ID alone, via owner number.) There is also a 3NF problem: room size depends on room code, a non-key attribute.

**(d) 3NF decomposition**

- OWNER(<u>owner number</u>, owner name, owner phone)
- DOG(<u>dog ID</u>, dog name, *owner number*), owner number refers to OWNER, NOT NULL
- ROOM(<u>room code</u>, room size)
- STAY(<u>*dog ID*</u>, <u>visit date</u>, *room code*), dog ID refers to DOG, NOT NULL, room code refers to ROOM, NOT NULL

Check: R4 is one row in ROOM (insertion fixed). Deleting Pepper's stay only removes a STAY row, and Tom and R3 remain (deletion fixed). Priya's phone is in one OWNER row (update fixed).

---

## C5. 4NF recognition (Exam-likely: LOW-MEDIUM)

**Intuition.** Two independent lists crammed into one table produce every combination, like a multiplication table. The book's course/instructor/textbook example (Section 6.2.4.5) is the same shape.

**(a)** PK = all three attribute types. There are no non-trivial functional dependencies (production code does not determine one room or one sponsor).

**(b)** Yes, BCNF holds, because there is no non-trivial FD whose left side could fail to be a superkey.

**(c)** Two tuples change (one per room). With five rooms, five tuples change. Adding a sponsor adds one tuple per room.

**(d)** Multi-valued dependencies: production code →→ rehearsal room, and production code →→ sponsor. Production code is not a superkey, so the relation violates **4NF**. Decompose:

- PRODUCTION_ROOM(<u>production code</u>, <u>rehearsal room</u>)
- PRODUCTION_SPONSOR(<u>production code</u>, <u>sponsor</u>)

---

## D1. "We mapped carefully, so skip normalization" (Exam-likely: MEDIUM)

**Position: partly agree, but do not skip it.** The book does say that if the correct mapping rules are applied, the resulting relational model is normalized (opening of Section 6.3). But that promise depends on the EER model being right. If an attribute was put on the wrong entity type in the EER model, the mapping copies the mistake faithfully.

Example from this set: if the Pedal Pushers EER model had put "hourly rate" on BIKE instead of on a MODEL entity type, mapping gives BIKE(bike ID, model code, hourly rate), which is a 3NF violation (model code → hourly rate). Same with postal code → city in F4. Mapping cannot catch that, only an FD check can. Also, a lot of real data never came from an EER model at all (spreadsheets like RENTAL, STAY). So normalization is the quality check on the conceptual model, not a redundant step.

## D2. Phones in one column (Exam-likely: MEDIUM)

It breaks the **domain constraint**, which is the same as **1NF**: every value must be atomic and single-valued (Week 6 slide 7, Section 6.2.4.1). Concrete problems:

1. Searching "which patient has 250-555-0102?" needs text matching inside a string instead of an exact match on a column.
2. Updating or removing one number means editing a string, which invites typos and inconsistent separators.
3. The DBMS cannot check each number's format, and nothing stops the same number being typed twice.

Fix: PATIENT_PHONE(<u>*patient number*</u>, <u>phone number</u>), the standard multi-valued attribute mapping. "Avoiding an extra table" is not a valid reason, a join is exactly what the relational model is built for.

---

## E1. Lemahieu Exercise 6.5E, driving school (Exam-likely: MEDIUM-HIGH)

**Intuition.** It is a big diagram, but every piece is a pattern you already know: seven 1:N relationships, one M:N with a weird max of 2, and an overlapping partial specialization.

Reading it with look-across (worth writing on the exam, it shows you can read the notation):

- Each exam opportunity has exactly 1 examiner. An examiner has 0..N exam opportunities.
- Each exam opportunity is tried by exactly 1 applicant. An applicant tries 0..N exam opportunities.
- Each exam opportunity uses exactly 1 route. A route has 0..N exam opportunities.
- Each examiner is employed by exactly 1 center. A center employs 1..N examiners.
- Each route belongs to exactly 1 center. A center has 1..N routes.
- Each applicant has 1..2 driving instructors. An instructor has 0..N applicants.
- Each trained official instructor is employed by exactly 1 company. A company employs 1..N of them.
- Each car is owned by exactly 1 company. A company owns 1..N cars.
- DRIVING INSTRUCTORS is specialized, overlapping and partial, into TRAINED OFFICIAL DRIVING INSTRUCTOR and FAMILY MEMBERS.

**(a) Semantics the EER model cannot enforce (examples)**

- An examiner should only run exams on routes that belong to the examination center that employs him. The model has the path examiner → center and the path examiner → exam → route → center, but nothing says they must meet at the same center.
- An exam on a route with "Possible in Winter = no" should not be scheduled on a winter date.
- An examiner, or an applicant, cannot be in two exam opportunities at the same time.
- A family member instructor should actually be related to the applicant they train (the model does not record family ties at all).
- An applicant probably needs at least one trained instructor or must wait between failed attempts. Neither rule is in the model.

**(b) Relational model**

- EXAMINATION_CENTER(<u>Location</u>)
- EXAMINER(<u>Employee-ID</u>, *Location*)
  - Location refers to EXAMINATION_CENTER, NOT NULL
- EXAM_DRIVING_ROUTE(<u>Route-ID</u>, PossibleInWinter, *Location*)
  - Location refers to EXAMINATION_CENTER, NOT NULL
- APPLICANT(<u>SSN</u>, Name)
- EXAM_OPPORTUNITY(<u>ID</u>, Date, Duration, *Employee-ID*, *Route-ID*, *ApplicantSSN*)
  - Employee-ID refers to EXAMINER, NOT NULL
  - Route-ID refers to EXAM_DRIVING_ROUTE, NOT NULL
  - ApplicantSSN refers to SSN in APPLICANT, NOT NULL
  - Duration is an attribute of the 1:N relationship Tries, so it moves to the N side with the FK.
- DRIVING_INSTRUCTOR(<u>SSN</u>, Name)
- TRAINED_OFFICIAL_INSTRUCTOR(<u>*SSN*</u>, *VATNumber*)
  - SSN refers to DRIVING_INSTRUCTOR (also the PK)
  - VATNumber refers to DRIVING_SCHOOL_COMPANY, NOT NULL
- FAMILY_MEMBER(<u>*SSN*</u>), SSN refers to DRIVING_INSTRUCTOR
- TRAINED_BY(<u>*ApplicantSSN*</u>, <u>*InstructorSSN*</u>)
  - ApplicantSSN refers to APPLICANT, InstructorSSN refers to DRIVING_INSTRUCTOR, both NOT NULL
  - (Name invented because the book's relationship type is unnamed. Say so.)
- DRIVING_SCHOOL_COMPANY(<u>VATNumber</u>, Name)
- CAR(<u>ID</u>, Brand, YearOfPurchase, *VATNumber*)
  - VATNumber refers to DRIVING_SCHOOL_COMPANY, NOT NULL

Specialization mapped with **option 1**. It is partial and overlapping, which option 1 represents perfectly (Section 6.4.1), and the subclass TRAINED OFFICIAL DRIVING INSTRUCTOR takes part in its own relationship type (Employs).

**(c) Loss of semantics**

| Relationship | Survive | Lost |
|---|---|---|
| Is_assigned_to (examiner) | 4 of 4 | None |
| Tries | 4 of 4 | None |
| Is_assigned_to (route) | 4 of 4 | None |
| Employed_by | 3 of 4 | A center with no examiners is accepted (min 1) |
| Has | 3 of 4 | A center with no routes is accepted (min 1) |
| Owns | 3 of 4 | A company with no cars is accepted (min 1) |
| Employs | 3 of 4 | A company with no trained instructors is accepted (min 1) |
| Applicant to instructor (M:N) | 2 of 4 | An applicant with no instructor (min 1) AND an applicant with three or more instructors (max 2) are both accepted |
| Specialization (o, p) | Fully | Option 1 handles overlap and partial |

Plus everything in (a) is still not enforced, since the relational model inherits every gap the EER model already had.

Notation note: the book writes 1..2 here. Our course notation only uses 0 or 1 as a min and 1 or N as a max, so do not draw 1..2 on the exam unless the question does.

---

## F. Quick checks

| # | Answer | Why |
|---|---|---|
| F1 | b | manager ID sits in BRANCH and nothing makes it unique, so one staff ID can manage many branches. (a is wrong: many staff can share a mentor. c is wrong: branch number is single-valued in STAFF. d: no constraint links WORKS_EVENT to the staff member's branch.) |
| F2 | b | mentor ID is NULL ALLOWED, so a staff member can have zero mentors. "Exactly one" is false. a, c, and d are all true. |
| F3 | d (7) | 1 VOLUNTEER + 1 ORGANIZATION + 1 EVENT + 4 SERVES_ON (the new event plus three existing) = 7. The organization must exist before the event can reference it (referential integrity). |
| F4 | b | postal code → city is a transitive dependency in MEMBER (assuming one postal code belongs to one city, which holds in Canada). LEADS and ATTENDS have composite keys, so a, c, d are all false. |
| F5 | a | This is the book's 3NF definition (Section 6.2.4.3). |
| F6 | b | Every BCNF relation is in 3NF, not the other way round (Section 6.2.4.4). Order from loose to strict: 1NF, 2NF, 3NF, BCNF, 4NF. |
| F7 | c | Statement 1 is false: option 1 cannot enforce disjoint either (the same bike ID can sit in both subclass tables). 2 is true. 3 is true in the book's sense: option 2 has no superclass table, so every bike is in a subclass. 4 is true: a BIKE row with no subclass row is accepted. |

## Reference

Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). *Principles of database management: The practical guide to storing, managing and analyzing big and small data*. Cambridge University Press. https://doi.org/10.1017/9781316888773
