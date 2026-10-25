# DADS 6700 Midterm, Mock Exam C: Riverbend Food Network

**Instructions (same format as the real midterm)**

- Covers Modules 1 to 7 only. There is no SQL on this exam.
- 8 written questions, 120 minutes, one attempt. 100 points in total.
- Closed book. You may use your cheat sheet: two A4 sheets, written on both sides.
- Write your answer clearly and with good organization.
- Draw every diagram by hand in the notation from the lectures (Lemahieu). An answer with no justification scores nothing, even if the conclusion is correct. When you make an assumption, write it down.

**Cardinality placement.** Same as the Chapter 3 slides and the professor's practice set. The min..max written next to an entity type says how many instances of THAT entity type one instance on the other side relates to. In Figure 1, the 1..1 next to DEPOT means "each agency is assigned to exactly one depot." Only minimum 0 or 1 and maximum 1 or N are allowed.

**Points.** Q1 12, Q2 15, Q3 13, Q4 15, Q5 12, Q6 15, Q7 9, Q8 9. Pace yourself at about 1.2 minutes per point: Q2 is an 18-minute question, Q7 an 11-minute one. Read all eight questions before you start.

---

## Scenario: Riverbend Food Network

Riverbend Food Network collects donated food, stores it in its depots and delivers it to partner agencies (food pantries, shelters and school breakfast programs) that hand it out to families.

**Depots.** Each depot has a depot code, a name and an address (street, city, postal code). The floor of each depot is divided into storage bays numbered 1, 2, 3 and so on within that depot, so every depot has a bay 1. Each bay has a temperature zone (ambient, chilled or frozen). Every depot is managed by exactly one staff member, and a staff member manages at most one depot.

**Agencies.** Each agency has an agency number, a name, an address and one or more contact phone numbers. Every agency is assigned to exactly one home depot. A newly opened depot may not serve any agencies yet. Every agency is a pantry, a shelter or a school program, and a few agencies run a pantry and a shelter from the same building. Shelters record their number of beds. School programs record their school board.

**Hubs and satellites.** Some large agencies act as hubs: a small satellite agency collects its food from one hub agency. A hub can serve several satellites. Most agencies are neither.

**Inspections.** Riverbend inspects every agency for food safety. Inspections are numbered 1, 2, 3 and so on within each agency. Each inspection records a date and a result (pass, conditional or fail).

**People.** Riverbend keeps records of people: a person ID, a name (first and last), a date of birth, an email address and phone numbers. A person may be a volunteer, a paid staff member, or both, since some staff volunteer on weekends. Riverbend also keeps people who signed up at a community event but have never volunteered or worked. Volunteers have a background-check date. Staff have a job title. Some volunteers are drivers, who hold a licence class.

**Donors and donations.** Every donation comes from a donor. A donor is either a person or a business (a grocery store, a farm, a bakery). Riverbend gives each donor a donor number and records the date of their first gift. Businesses have a business number and a legal name. Most people and businesses in the database are not donors. Each donation has a donation number and a date received, is received at one depot, and lists the products it contained, with a quantity and a best-before date for each product. A product has a product code, a description and a category (canned, dry, fresh or frozen). Once checked, a donation is put away in one bay of the depot. A donation that has not been checked yet has no bay.

**Delivery runs.** A delivery run has a run number and a date. It is driven by one driver in one van, and it visits several agencies in a set stop order. At each stop the driver records the number of cases delivered. Vans have a van number, a plate number, a vehicle identification number (VIN) and a capacity in cases.

**Programs.** Agencies can enrol in Riverbend programs (Weekend Backpacks, Fresh Produce, Holiday Hampers). Each enrolment has a start date. For each program an agency is enrolled in, exactly one staff member coordinates that enrolment. A staff member can coordinate many enrolments.

---

## Question 1. Reading a model (12 points)

Figure 1 is a first draft of the delivery side of Riverbend's model, drawn by a volunteer.

![Figure 1](diagrams/examC_fig1.png)

**(a)** For each statement, say whether Figure 1 allows it: yes, no, or cannot tell. Then point to the part of the diagram that decides it. (6 points, 1 each)

| # | Statement | Yes, no, or cannot tell | The part of Figure 1 that decides it |
|---|---|---|---|
| 1 | A delivery run is recorded that visits no agencies. | | |
| 2 | A new depot has no agencies assigned to it. | | |
| 3 | A satellite agency collects from two different hubs. | | |
| 4 | An agency is recorded as its own hub. | | |
| 5 | The same van is used on two runs on the same day. | | |
| 6 | A driver is recorded who is not a volunteer. | | |

**(b)** Compare Figure 1 with the scenario. Find two places where the diagram does not match how Riverbend works, and say how you would correct each one. (4 points)

**(c)** The dispatcher wants every run to show how many stops it has. Say where this belongs in Figure 1, how it is drawn, and why it is drawn that way. (2 points)

---

## Question 2. Building the model (15 points)

Draw your answers in EER notation.

**(a) Agency kinds.** Model pantries, shelters and school programs. Decide between a type attribute on AGENCY and a specialization. Set the disjointness and the completeness constraint, justify each one with a sentence from the scenario, and place the number of beds and the school board. (4 points)

**(b) Hubs and satellites.** Draw the relationship type between hub agencies and satellite agencies. Show the role names and a cardinality on each role, and state each cardinality as a plain-English sentence. (3 points)

**(c) Inspections.** Model inspections and how they relate to agencies. Show the key and explain the notation you chose. (3 points)

**(d)** For each rule, decide whether an EER diagram can express it. If it can, name the construct. If it cannot, explain why not. (5 points, 1 each)

| # | Rule | Can EER express it? | How, or why not |
|---|---|---|---|
| 1 | An inspection cannot exist without its agency. | | |
| 2 | A satellite's hub must have the same home depot as the satellite. | | |
| 3 | An agency that fails an inspection must be re-inspected within 30 days. | | |
| 4 | A best-before date must be later than the date the donation was received. | | |
| 5 | A donation is put away in at most one bay. | | |

---

## Question 3. Taking a position (13 points)

A colleague modelled agencies, programs and inspections in UML (Figure 2). Table 2 shows four real enrolments.

![Figure 2](diagrams/examC_fig2.png)

**Table 2. Enrolments and their coordinators**

| Agency | Program | Coordinator | Start date |
|---|---|---|---|
| St. Mark's Pantry | Fresh Produce | Dana Okafor | 2026-01-15 |
| St. Mark's Pantry | Weekend Backpacks | Luis Ferreira | 2026-03-01 |
| Eastside Shelter | Fresh Produce | Luis Ferreira | 2025-09-01 |
| Eastside Shelter | Holiday Hampers | Dana Okafor | 2025-11-20 |

**(a)** Using Table 2, list the links that the *enrols in* association and the *coordinates* association in Figure 2 would store. Can Figure 2 answer "Who coordinates Fresh Produce at St. Mark's Pantry?" Explain. (4 points)

**(b)** Two fixes are proposed. Fix 1 is a ternary relationship type among AGENCY, PROGRAM and STAFF. Fix 2 is an aggregation ENROLMENT, built from AGENCY enrols in PROGRAM, with STAFF related to ENROLMENT. Choose one. Draw it in EER with a cardinality on every participant and the start date placed. Justify your choice, and state one thing your choice can record or enforce that the other one cannot. (5 points)

**(c)** Still in Figure 2. (4 points)

1. What does the small box labelled *inspectionNo* on the Agency end mean? Which EER construct does it stand for? State in plain English what the 1 and the 0..1 on that association say. (2 points)
2. The board wants rule 2 from Q2(d) (a satellite's hub has the same home depot as the satellite) inside the model. Name the UML feature that can hold it and write the rule in that feature. (2 points)

---

## Question 4. From model to tables (15 points)

Figure 3 is the agreed model for people, donors, donations and storage.

![Figure 3](diagrams/examC_fig3.png)

**(a)** Map Figure 3 to a relational schema. Write every relation as NAME(attributes) and underline its primary key. For every foreign key, name the relation it references and say whether it is NULL ALLOWED or NOT NULL. (10 points)

**(b)** Say which mapping option you used for the PERSON specialization, and why the other options fit worse here. (2 points)

**(c)** Name three things Figure 3 says that your schema cannot enforce with primary keys, foreign keys and NOT NULL alone. For each one, point to the part of Figure 3 that carries it. (3 points)

---

## Question 5. Keys, constraints and a mapping review (12 points)

A volunteer mapped the delivery side to tables. Assume Q1's corrections are in place: each run has exactly one driver, and the number of cases delivered belongs to each stop. Primary keys are underlined. Every foreign key was declared NULL ALLOWED or NOT NULL as the corrected cardinalities require.

- VAN(<u>van_no</u>, plate_number, vin, capacity_cases)
- DRIVER(<u>person_id</u>, licence_class), person_id references VOLUNTEER
- RUN(<u>run_no</u>, run_date, driver_id, van_no), driver_id references DRIVER, van_no references VAN
- DEPOT(<u>depot_code</u>, name, agency_no), agency_no references AGENCY
- AGENCY(<u>agency_no</u>, name, phone_numbers, hub_agency_no), hub_agency_no references AGENCY
- VISIT(<u>run_no</u>, stop_order, agency_no, cases_delivered), run_no references RUN, agency_no references AGENCY

Current rows:

| VAN | van_no | plate_number | vin | capacity_cases |
|---|---|---|---|---|
| | V1 | RFN-201 | 1FTBW3XM5HKA10001 | 120 |
| | V2 | RFN-388 | 1FTBW3XM5HKA10002 | 80 |

| RUN | run_no | run_date | driver_id | van_no |
|---|---|---|---|---|
| | R501 | 2026-11-02 | P17 | V1 |
| | R502 | 2026-11-02 | P22 | V2 |

DRIVER holds P17 and P22. One AGENCY row reads (A-12, St. Mark's Pantry, "613-555-0142, 613-555-0199", NULL).

**(a)** Every van has a unique plate number and a unique VIN. List every candidate key of VAN, choose a primary key and say what the other candidate keys become. Then explain why {plate_number, capacity_cases} is a superkey but not a key. (3 points)

**(b)** For each operation, say whether the DBMS accepts it. If it does not, name the constraint it breaks. (6 points, 1 each)

| # | Operation | Accepted? | Constraint broken, if any |
|---|---|---|---|
| 1 | Insert RUN (R503, 2026-11-03, P17, V9) | | |
| 2 | Insert VAN (NULL, RFN-450, 1FTBW3XM5HKA10003, 100) | | |
| 3 | Insert VAN (V3, RFN-201, 1FTBW3XM5HKA10004, 90) | | |
| 4 | Insert VAN (V4, RFN-512, 1FTBW3XM5HKA10005, "about 90") | | |
| 5 | Delete VAN V2 | | |
| 6 | Insert RUN (R504, 2026-11-03, NULL, V1) | | |

**(c)** The DEPOT, AGENCY and VISIT relations each contain one mapping mistake. For each, say what goes wrong, with an example, and write the corrected relation. (3 points)

---

## Question 6. Normalization (15 points)

Before the database, depot coordinators logged agency orders in one spreadsheet, one row per product on an order:

ORDER_LOG(order_no, order_date, agency_no, agency_name, depot_code, depot_phone, product_code, description, allergens, cases)

**Table 3. Sample rows of ORDER_LOG**

| order_no | order_date | agency_no | agency_name | depot_code | depot_phone | product_code | description | allergens | cases |
|---|---|---|---|---|---|---|---|---|---|
| 9001 | 2026-10-05 | A-12 | St. Mark's Pantry | D1 | 613-555-0100 | P-301 | Peanut butter 500 g | peanuts | 4 |
| 9001 | 2026-10-05 | A-12 | St. Mark's Pantry | D1 | 613-555-0100 | P-415 | Granola bars 24 ct | tree nuts, milk, soy | 2 |
| 9002 | 2026-10-05 | A-17 | Eastside Shelter | D2 | 613-555-0200 | P-301 | Peanut butter 500 g | peanuts | 6 |
| 9003 | 2026-10-06 | A-12 | St. Mark's Pantry | D1 | 613-555-0100 | P-120 | Canned beans 400 g | | 10 |
| 9004 | 2026-10-06 | A-23 | Lakeview School Breakfast | D2 | 613-555-0200 | P-415 | Granola bars 24 ct | tree nuts, milk, soy | 3 |

Business rules:

- Each order is placed by one agency on one date, and lists each product at most once.
- Each agency belongs to one home depot, and its orders are always filled by that depot.
- Each depot has one phone number.
- Each product has one description. Two different products can have the same description.
- A product can contain several allergens.
- The number of cases is recorded per product per order.

**(a)** Write the functional dependencies. (3 points)

**(b)** Find the candidate key and show that it determines every attribute. List the prime attributes. (2 points)

**(c)** State the highest normal form ORDER_LOG is in and name each violation by type. Use Table 3 to give one concrete update anomaly, one insertion anomaly and one deletion anomaly. (3 points)

**(d)** Normalize to 3NF step by step: 1NF, then 2NF, then 3NF. Show the relations after each step with primary keys and foreign keys marked. (4 points)

**(e)** A second sheet, INTAKE(depot_code, category, coordinator), follows two rules: at each depot, each food category has exactly one intake coordinator, and each coordinator handles only one category (a coordinator may work at several depots). Find all candidate keys, say whether INTAKE is in 3NF and whether it is in BCNF, and decompose it to BCNF if needed. Say what you give up. (3 points)

---

## Question 7. Why a database, and what the DBMS does (9 points)

Before the database, each of Riverbend's three depots kept its own Excel workbook of agencies. The delivery-routing app read its own CSV file of agency addresses, and the grants team kept a third copy for its funding reports.

**(a)** Name two problems of the file-based approach that show up at Riverbend. Give a concrete Riverbend example of each, and say what in the database approach removes it. (3 points)

**(b)** After the move to a DBMS: (i) the IT volunteer moves the database files to a faster disk and adds an index on agency name, and neither the routing app nor the agency portal changes. (ii) A column for dietary programs is added to the AGENCY table, and the agency portal, which reads a view of agencies, keeps working unchanged. For each, name the kind of data independence, the two layers of the three-layer architecture involved, and what the DBMS must provide for it to work. (3 points)

**(c)** Two drivers tap "Claim" on the same unclaimed pickup in the same second. Later, the power fails halfway through saving a donation with twelve product lines. For each event, name the storage-manager component or components that handle it and what they do. (3 points)

---

## Question 8. Data quality and roles (9 points)

**(a)** A review of Riverbend's data finds four problems. For each, name the data quality dimension and the category it belongs to. (4 points)

1. 18% of donation lines have no best-before date, although every product carries one.
2. Depot D1 records weights in kilograms and depot D3 in pounds, in the same column.
3. A volunteer typed 140 cases for a delivery that was 14 cases.
4. Every volunteer login can open donors' home addresses.

**(b)** For each task, name the role that should do it and explain in one sentence why it is that role and not the other one. (2 points)

1. Deciding whether agency staff may see donor phone numbers.
2. Running a monthly check of missing best-before dates, reporting the rate, and asking the depots to fill in the gaps.

**(c)** Walk problem 1 from part (a) through the four steps of the TDQM cycle, one line per step. (2 points)

**(d)** The board wants a list of every column that holds personal data, its definition, and who may read it. Where in the DBMS does this information live, and name one model you will not find there. (1 point)
