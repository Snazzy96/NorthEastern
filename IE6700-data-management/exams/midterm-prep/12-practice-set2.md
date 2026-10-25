# DADS 6700 Practice Set 2: The Relational Model, Mapping, and Normalization

Practice Questions, Modules 6 and 7. Built for the Nov 2 midterm to fill the gap left by the promised (never posted) relational-model practice questions. Format follows the professor's Practice Set 1. Not an official course document.

**How this works.** Work by hand, on paper, closed book. Write relations as RELATION(<u>primary key</u>, attribute, *foreign key*): underline the primary key, put foreign keys in italics, and under each relation say what every foreign key refers to and whether it is NULL ALLOWED or NOT NULL. Where a question gives assumptions, use only those assumptions. If you need another one, write it down.

**What is being assessed.** Your reasoning. An answer with no justification scores nothing, even if the conclusion is correct. When you list a functional dependency, say which assumption it comes from. When you map a relationship type, say which of its cardinalities survive.

**Cardinality convention (same as the lecture and Practice Set 1): LOOK-ACROSS.** The min..max written next to an entity type is how many of THAT entity type one instance on the other side relates to.

**Timing guide.** The real exam is 8 written questions in 120 minutes, so about 15 minutes each. Parts A to D are exam-sized. Part E is a long textbook exercise. Part F is a quick check.

<!-- pagebreak -->

## Scenario: Harbourside Community Theatre

Harbourside is a volunteer-run community theatre in North Vancouver. The database covers one season.

- **Members.** Each member has a member number, a name (first and last), an email address, and one or more phone numbers. Every member has their own email address. Members of one household sometimes share a phone number.
- **Productions.** Each production has a production code and a title. Titles can repeat across seasons.
- **Casting.** Members are cast in productions. A member cast in a production plays a role, for example "Emily Webb". A production needs at least one cast member.
- **Directing.** Every production has exactly one director, who is a member. This season, no member directs more than one production.
- **Mentoring.** New members can be paired with one more experienced member as their mentor. A mentor can look after several new members.
- **Performances.** Each production has performances numbered 1, 2, 3, and so on within that production. Each performance has a date and is held at one venue.
- **Venues.** Each venue has a venue ID, a name, and a seating capacity.

## Part A: Reading relations

**A1.** Table 1 shows the MEMBER relation. Assume every member has a unique member number and a unique email address, two members can have the same name, and members of one household can share a phone number.

Table 1. MEMBER(member number, email, first name, last name, phone, postal code)

| member number | email | first name | last name | phone | postal code |
|---|---|---|---|---|---|
| 101 | ana.ruiz@mail.ca | Ana | Ruiz | 604-555-0101 | V7L 2K1 |
| 102 | b.okafor@mail.ca | Ben | Okafor | 604-555-0177 | V7M 1A3 |
| 103 | ana.r@shaw.ca | Ana | Ruiz | 604-555-0190 | V7L 2K1 |
| 104 | li.wei@mail.ca | Li | Wei | 604-555-0177 | V7M 1A3 |

(a) For each set of attribute types in Table 2, say whether it is a superkey and whether it is a key. Justify each "no".

Table 2. Candidate sets.

| # | Set of attribute types | Superkey? | Key? | Why |
|---|---|---|---|---|
| 1 | {member number} | | | |
| 2 | {member number, last name} | | | |
| 3 | {first name, last name} | | | |
| 4 | {email} | | | |
| 5 | {phone} | | | |
| 6 | {email, phone} | | | |
| 7 | all six attribute types | | | |

(b) List the candidate keys. Choose a primary key and justify the choice. What do we call the candidate key you did not choose?

(c) Which attribute types are prime, and which are non-prime?

(d) A colleague notices that no two rows in Table 1 share the same {first name, phone}, and concludes that {first name, phone} is a key. Evaluate the argument.

<!-- space:4 -->

**A2.** Harbourside's database contains these three relations and the state shown in Table 3. Capacity is an integer between 1 and 2,000.

- VENUE(<u>venue ID</u>, venue name, capacity)
- PRODUCTION(<u>production code</u>, title)
- PERFORMANCE(<u>*production code*</u>, <u>performance number</u>, performance date, *venue ID*)
  - production code refers to production code in PRODUCTION, NOT NULL
  - venue ID refers to venue ID in VENUE, NOT NULL

Table 3. Current state.

| Relation | Tuples |
|---|---|
| VENUE | (V1, Main Hall, 220), (V2, Studio, 60) |
| PRODUCTION | (P24A, Our Town), (P24B, The Crucible) |
| PERFORMANCE | (P24A, 1, 2026-11-06, V1), (P24A, 2, 2026-11-07, V1), (P24B, 1, 2026-11-20, V2) |

For each operation in Table 4, starting each time from the state in Table 3, say whether it is accepted. If it is not, name the constraint it violates (domain, key, entity integrity, referential integrity, or a NOT NULL declaration on a foreign key) and explain.

Table 4. Operations.

| # | Operation | Accepted? | Constraint violated and why |
|---|---|---|---|
| 1 | Insert PERFORMANCE (P24B, 2, 2026-11-21, V3) | | |
| 2 | Insert PERFORMANCE (P24A, 2, 2026-11-08, V2) | | |
| 3 | Insert VENUE (NULL, Lobby, 40) | | |
| 4 | Update the capacity of V2 to "60 or 80, depending on the layout" | | |
| 5 | Delete PRODUCTION (P24B, The Crucible) | | |
| 6 | Update the venue ID of performance (P24A, 1) to NULL | | |
| 7 | Insert PRODUCTION (P25A, Our Town) | | |

<!-- space:3 -->
<!-- pagebreak -->

## Part B: From EER to relations

**B1.** Figure 1 is Harbourside's EER model.

![Figure 1](diagrams/ps2_fig1_theatre.png)

*Figure 1. The EER model for Harbourside Community Theatre. PERFORMANCE is a weak entity type. The owner key copied onto it is shown with a dashed underline.*

(a) Map Figure 1 to a relational model. Show every primary key, every foreign key, what it refers to, and whether it is NULL ALLOWED or NOT NULL. State any assumption you make about the primary key of a relation that comes from a multi-valued attribute type.

(b) For each of the five relationship types (CAST IN, DIRECTS, MENTORS, SCHEDULES, HELD AT), say how many of its four cardinalities your relational model enforces, and name any that are lost.

(c) The foreign key for DIRECTS could be placed in either relation. Write the other option, say how many cardinalities it enforces, and explain why you did not choose it.

(d) The artistic director wants to record a member who plays two roles in the same production (for example, a doubled part). Does your model allow it? If not, what is the smallest change that would?

<!-- space:8 -->
<!-- pagebreak -->

**B2.** Riverside Family Clinic in Kamloops is designing its database. Figure 2 shows six fragments of its EER model.

![Figure 2](diagrams/ps2_fig2_clinic_fragments.png)

*Figure 2. Six fragments of the Riverside Family Clinic EER model.*

Complete Table 5. In the second column say whether you add a foreign key (in which relation, NULL ALLOWED or NOT NULL) or create a new relation (with which primary key). Then count how many cardinalities survive. Binary and unary relationship types have four cardinalities, the ternary has six.

Table 5. Which cardinalities survive the mapping?

| # | How you map it | Cardinalities enforced (x of 4, or x of 6) | Which ones are lost, in plain language |
|---|---|---|---|
| 1 REGISTERED WITH | | | |
| 2 HEADS | | | |
| 3 ALLERGIC TO | | | |
| 4 CERTIFIED FOR | | | |
| 5 COVERS FOR | | | |
| 6 BOOKED IN | | | |

<!-- space:3 -->
<!-- pagebreak -->

**B3.** Harbourside extends its model (Figure 3). Some productions are funded by sponsors. A sponsor is either a local business or an individual patron, and not every business or patron the theatre knows about is a sponsor. Each casting (a member cast in a production) is covered by exactly one performer agreement, and one agreement can cover several castings of the same member.

![Figure 3](diagrams/ps2_fig3_sponsors_agreements.png)

*Figure 3. Sponsors (categorization) and performer agreements (aggregation). MEMBER, PRODUCTION, and CAST IN have the attributes shown in Figure 1.*

(a) Map Figure 3 to a relational model. Include MEMBER and PRODUCTION only by their primary keys.

(b) SPONSOR has no key attribute type of its own in Figure 3. Explain how you gave the SPONSOR relation a primary key, and why the business number or patron ID cannot simply be reused.

(c) Name two things the EER model says about sponsors that your relational model cannot enforce. Give an example tuple for each that the database would wrongly accept.

(d) What would change in your relational model if every business and every patron in the database had to be a sponsor?

(e) Which cardinality of COVERED BY is lost in your mapping?

<!-- space:6 -->

**B4.** Figure 4 shows how Riverside models its staff. Some staff members (receptionists, the office manager) are neither physicians nor nurses. Every staff member works shifts. Physicians have several attribute types of their own (more will be added later), nurses have two.

![Figure 4](diagrams/ps2_fig4_clinic_staff.png)

*Figure 4. Staff specialization at Riverside Family Clinic (disjoint, partial).*

(a) Write the relations for each of the three options for mapping a specialization: option 1 (a relation for the superclass and one for each subclass), option 2 (relations for the subclasses only), and option 3 (one relation with a type attribute type).

(b) Complete Table 6.

Table 6. Comparing the three options for Figure 4.

| | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| Can a receptionist (neither subclass) be stored? | | | |
| Can it stop a staff member being both a physician and a nurse? | | | |
| Where does the foreign key for WORKS point? | | | |
| Main cost (NULLs, redundancy, something else) | | | |

(c) Choose an option for Riverside and justify it. Say what the application code will have to check.

(d) Riverside now allows one staff member to be both a physician and a nurse (for example, a nurse who later qualifies as a physician and keeps both roles), so the specialization becomes overlapping. Does your choice still work? Explain.

<!-- space:6 -->
<!-- pagebreak -->

## Part C: Normalization

**C1.** Pedal Pushers rents bikes from stations along the Victoria waterfront. Its rentals have been kept in one spreadsheet, shown as relation RENTAL. The group of attribute types in brackets repeats for every bike on a rental.

RENTAL(rental number, rental date, customer number, customer name, customer email, station code, station address, bikes(bike ID, model code, model name, hourly rate, hours ridden))

Assumptions:

- Each rental has a unique rental number, is made by one customer on one date, and starts at one station.
- Each customer has a unique customer number, one name, and one email address. No two customers share an email address. A customer can make many rentals.
- Each station has a unique station code and one address.
- One rental can include several bikes. A bike appears at most once on a rental but on many rentals over time.
- Each bike has a unique bike ID and is exactly one model. Each model has a unique model code, one model name, and one hourly rate.
- Hours ridden is recorded for each bike on each rental.

Table 7. Sample data.

| rental number | rental date | customer | station | bike ID | model | hourly rate | hours |
|---|---|---|---|---|---|---|---|
| 5001 | 2026-07-04 | C12 Maya Chen, maya@mail.ca | DT, 812 Wharf St | B07 | CRU Cruiser | 12.00 | 3 |
| | | | | B11 | EBK E-bike | 20.00 | 2 |
| 5002 | 2026-07-04 | C30 Omar Haddad, omar@mail.ca | OB, 2200 Beach Dr | B15 | CRU Cruiser | 12.00 | 4 |
| 5003 | 2026-07-05 | C12 Maya Chen, maya@mail.ca | OB, 2200 Beach Dr | B07 | CRU Cruiser | 12.00 | 1 |
| | | | | B11 | EBK E-bike | 20.00 | 1 |
| | | | | B20 | KID Kids bike | 8.00 | 1 |

(a) List every functional dependency that follows from the assumptions.

(b) Bring RENTAL into first normal form. Give the primary key of each relation.

(c) Bring the result into second normal form. Name each partial dependency you remove.

(d) Bring the result into third normal form. Name each transitive dependency you remove.

(e) Check your final relations against BCNF. Look at every determinant, including customer email.

(f) Pedal Pushers raises the E-bike's hourly rate in August. In your final model, rental 5001 now looks as if it was charged the new rate. Is this a normalization problem? What would you add to fix it, and does the addition break third normal form?

<!-- space:8 -->
<!-- pagebreak -->

**C2. Lemahieu et al. (2018), Exercise 6.2E.** Normalize the following relation, using the textbook's assumptions:

Flight(Flightnumber, Flighttime, airline(airlinename), passenger(passengername, gender, date of birth), pilot(pilotname, gender, date of birth), departure_city, arrival_city, airplane(planeID, type, seats))

Assumptions (from the textbook, in brief):

- A flight has a unique flight number, a passenger has a unique name, a pilot has a unique name.
- A flight is always handled by one airline.
- A flight can have many passengers, and a passenger can be on many flights.
- A flight has one pilot, and a pilot can fly many flights.
- A flight is always handled by exactly one airplane.

Show each step (1NF, 2NF, 3NF, BCNF check), name every dependency you remove, and give PK, FK, and NOT NULL for the final relations. Note any extra assumption you need.

<!-- space:8 -->

**C3.** Riverside Family Clinic keeps a relation that records which physician treats each patient in each specialty.

TREATS(patient number, specialty, physician number)

Assumptions: for each specialty, a patient sees exactly one physician. Each physician practises exactly one specialty. A specialty has several physicians.

Table 8. Sample state of TREATS.

| patient number | specialty | physician number |
|---|---|---|
| P01 | Cardiology | D10 |
| P01 | Dermatology | D22 |
| P02 | Cardiology | D10 |
| P03 | Cardiology | D11 |
| P03 | Dermatology | D22 |

(a) List the non-trivial functional dependencies.

(b) Find every candidate key. Show why each one is a key.

(c) Which attribute types are prime?

(d) Is TREATS in 2NF? In 3NF? In BCNF? Justify each answer from the definitions.

(e) Using Table 8, describe one update anomaly and one insertion anomaly.

(f) Decompose TREATS into BCNF. Then say which assumption the decomposed relations can no longer enforce on their own, with an example.

<!-- space:6 -->
<!-- pagebreak -->

**C4.** Ridgeview Dog Daycare records every stay in one relation.

STAY(dog ID, visit date, dog name, owner number, owner name, owner phone, room code, room size)

The primary key is {dog ID, visit date}. Assumptions: each dog has one owner, and an owner can have several dogs. On a given day a dog stays in one room. Each room has one fixed size. A room holds several dogs.

Table 9. Sample state of STAY.

| dog ID | visit date | dog name | owner number | owner name | owner phone | room code | room size |
|---|---|---|---|---|---|---|---|
| D1 | 2026-10-05 | Biscuit | O7 | Priya Nair | 250-555-0142 | R1 | Large |
| D1 | 2026-10-06 | Biscuit | O7 | Priya Nair | 250-555-0142 | R2 | Small |
| D2 | 2026-10-05 | Juno | O7 | Priya Nair | 250-555-0142 | R1 | Large |
| D3 | 2026-10-06 | Pepper | O9 | Tom Becker | 250-555-0188 | R3 | Medium |

(a) Using the rows in Table 9, give one concrete example each of an insertion anomaly, a deletion anomaly, and an update anomaly.

(b) For each anomaly, name the functional dependency that causes it.

(c) What is the highest normal form STAY satisfies? Name the first violation you find.

(d) Decompose STAY into 3NF and show that each of your three anomalies is gone.

<!-- space:6 -->

**C5.** For each production, Harbourside records the rooms it rehearses in and the businesses that sponsor it. The two lists have nothing to do with each other.

Table 10. PRODUCTION_SETUP(production code, rehearsal room, sponsor)

| production code | rehearsal room | sponsor |
|---|---|---|
| P24A | Studio | Pacific Credit Union |
| P24A | Studio | Dana's Bakery |
| P24A | Hall B | Pacific Credit Union |
| P24A | Hall B | Dana's Bakery |

(a) What is the primary key? Does the relation have any non-trivial functional dependency?

(b) Is it in BCNF? Explain.

(c) Dana's Bakery is replaced by a new sponsor. How many tuples change? What if P24A used five rooms?

(d) Name the type of dependency causing the redundancy, the normal form it violates, and decompose the relation.

<!-- space:4 -->
<!-- pagebreak -->

## Part D: Taking a position

**D1.** A teammate on your project says: "Chapter 6 says that if you map an EER model with the correct rules, the relational model comes out normalized. We mapped ours carefully, so we can skip normalization." Do you agree? Take a position and defend it with an example from this practice set.

<!-- space:6 -->

**D2.** To avoid an extra table, a Riverside developer wants to store all of a patient's phone numbers in one column: PATIENT(patient number, name, phones), with values like "250-555-0101, 250-555-0102". Evaluate the proposal. Name the rule it breaks and give two concrete problems it would cause.

<!-- space:6 -->
<!-- pagebreak -->

## Part E: One more model to map

**E1. Lemahieu et al. (2018), Exercise 6.5E.** Figure 5 is the textbook's EER model for a driving school company, redrawn in our notation with the cardinalities exactly as printed. (The textbook leaves the relationship type between applicants and driving instructors unnamed.)

![Figure 5](diagrams/ps2_fig5_driving_school.png)

*Figure 5. EER model for a driving school company (redrawn from Lemahieu et al., 2018, Exercise 6.5E).*

(a) Discuss some examples of semantics that cannot be enforced by the EER model.

(b) Map the model to a relational model. Clearly indicate the primary key and foreign key relationships, and specify NOT NULL declarations where necessary.

(c) Discuss the possible loss of semantics in your mapping, relationship by relationship.

<!-- space:10 -->
<!-- pagebreak -->

## Part F: Quick checks

These are re-worded from the Chapter 6 review questions of Lemahieu et al. (2018), with new scenarios. Choose one answer and give a one-line reason.

**F1 and F2** use this relational model of a restaurant group (PK underlined, FK in italics).

- STAFF(<u>staff ID</u>, staff name, address, *mentor ID*, *branch number*)
  - mentor ID refers to staff ID in STAFF, NULL ALLOWED
  - branch number refers to branch number in BRANCH, NOT NULL
- BRANCH(<u>branch number</u>, city, *manager ID*)
  - manager ID refers to staff ID in STAFF, NOT NULL
- EVENT(<u>event number</u>, event title, *branch number*)
  - branch number refers to branch number in BRANCH, NOT NULL
- WORKS_EVENT(<u>*staff ID*</u>, <u>*event number*</u>, hours)
  - staff ID refers to STAFF, NOT NULL. event number refers to EVENT, NOT NULL

**F1.** Which statement is correct?

a. A mentor can mentor at most one staff member.

b. The same staff member can be recorded as the manager of several branches.

c. A staff member can belong to more than one branch.

d. The model guarantees that staff only work events of their own branch.

**F2.** Which statement is NOT correct?

a. Every branch has exactly one manager.

b. Every staff member has exactly one mentor.

c. Every event belongs to exactly one branch.

d. The model allows a staff member to belong to one branch and manage another.

**F3.** A volunteer database has these relations: VOLUNTEER(<u>volunteer ID</u>, name, phone), SERVES_ON(<u>*volunteer ID*</u>, <u>*event ID*</u>), EVENT(<u>event ID</u>, description, *organizer*) where organizer refers to name in ORGANIZATION, and ORGANIZATION(<u>name</u>, city). A new volunteer signs up and is immediately placed on a brand-new event run by an organization that is not yet in the database, and on three events that already exist. How many tuples must be added?

a. 1

b. 4

c. 6

d. 7

**F4.** A gym uses this model: MEMBER(<u>member number</u>, name, street, house number, postal code, city), ATTENDS(<u>*member number*</u>, <u>*class number*</u>), CLASS(<u>class number</u>, class name), TRAINER(<u>trainer number</u>, trainer name), LEADS(<u>*class number*</u>, <u>*trainer number*</u>). Which statement is correct?

a. A class cannot be led by more than one trainer.

b. The model can be normalized further.

c. A trainer cannot lead more than one class.

d. A class cannot be attended by more than one member.

**F5.** A relation in 2NF is also in 3NF when...

a. no non-prime attribute type is transitively dependent on the primary key.

b. no prime attribute type is transitively dependent on the primary key.

c. the primary key is not transitively dependent on any prime attribute type.

d. the primary key consists of a single attribute type.

**F6.** Which statement is correct?

a. BCNF is stricter than 4NF.

b. BCNF is stricter than 3NF.

c. 2NF is stricter than BCNF.

d. 1NF is stricter than 3NF.

**F7.** A bike fleet is modeled as BIKE(bike ID, purchase date), specialized (disjoint, total) into PEDAL BIKE and E-BIKE(battery capacity). It is mapped as BIKE(<u>bike ID</u>, purchase date), PEDAL_BIKE(<u>*bike ID*</u>), E_BIKE(<u>*bike ID*</u>, battery capacity), where both foreign keys refer to BIKE. Consider:
1. The relational model cannot enforce the total constraint, but it can enforce the disjoint constraint.
2. The relational model can enforce neither the total constraint nor the disjoint constraint.
3. Dropping the BIKE relation (and copying purchase date into both subclass relations) makes every bike belong to a subclass.
4. The relational model allows a bike that is in neither subclass.

Which option is correct?

a. Statements 1 and 2 are both correct.

b. Statements 1 and 4 are both incorrect.

c. Only statement 1 is incorrect.

d. Only statement 4 is incorrect.

## Reference

Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). *Principles of database management: The practical guide to storing, managing and analyzing big and small data*. Cambridge University Press. https://doi.org/10.1017/9781316888773
