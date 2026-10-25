# Practice Exam A: Hangang Coffee
DADS 6700 midterm rehearsal. Closed book, 90 minutes, pen and paper. (The real midterm: 8 written questions, 120 minutes, Modules 1 to 7, no SQL, a 2-page cheat sheet allowed. This rehearsal has no SQL either.) Figures are in `diagrams/examA_fig1.png` to `examA_fig4.png`.

**How this works.** Work by hand. Draw every diagram in the ER and EER notation from the lecture. An answer with no justification scores nothing, even if the conclusion is correct. Where you are unsure, say what you are unsure about and why.

**Cardinality placement.** Same as the professor's practice set: the min..max written next to an entity type says how many instances of that entity type one instance on the other side of the relationship relates to. So in Figure 1, the 1..1 next to SUPPLIER means "each delivery comes from exactly one supplier."

**Weighting.** Part A 10, Part B 30, Part C 15, Part D 20, Part E 15, Part F 10. Total 100.

---

## Scenario: Hangang Coffee

Hangang Coffee runs a chain of cafes in Seoul. Head office keeps records of its stores, staff, suppliers, deliveries and menu.

**Stores.** Each store has a store code, a name, an address and a type: company-owned or franchise. A franchise store has a franchisee, who is either a private person or a registered company.

**Staff.** Head office records everyone it employs or has interviewed: a staff number, name, date of birth, phone numbers and home address. Staff work as baristas or as managers, and a manager may also pick up barista shifts. Baristas hold a certification level; managers have a bonus rate. Head office also keeps records of trainees who have completed training but not yet been placed in a store.

**Management.** Every store has exactly one manager. A manager runs at most one store; some managers are between stores.

**Shifts.** Each store plans its day as numbered shift slots (slot 1, slot 2, slot 3) on each date. A staff member working a shift records the hours worked on it.

**Mentoring.** Each barista is mentored by a more senior barista at the same store, except head baristas, who have no mentor.

**Menu.** Head office keeps a master menu of items, each with an item code, name and base price. Each store carries a subset of the menu, and may set its own store price for an item.

**Suppliers and deliveries.** Suppliers deliver goods to stores. Each delivery has a delivery number, a date and an invoice total, and lists the items delivered with a quantity for each.

---

## Part A: Reading a model (10 marks)

**A1.** Figure 1 is part of a first draft of Hangang Coffee's model.

(a) State in plain language what each of the two cardinalities on RECEIVED BY means. (4)

(b) Is DELIVERY a weak entity type? Explain, using Figure 1. (3)

(c) A colleague says the invoice total is a derived attribute type and should be drawn with a dashed line. Do you agree? What would you need to know to decide? (3)

**A2.** Complete the table for the attribute types of a staff member. The final column carries the most weight. (10, counted in Part B)

| Attribute type | Simple or composite | Single or multi-valued | Stored or derived | Could it be the key? Why or why not? |
|---|---|---|---|---|
| Staff number | | | | |
| Name | | | | |
| Date of birth | | | | |
| Years of service | | | | |
| Phone numbers | | | | |
| Home address | | | | |
| Certification level | | | | |

---

## Part B: Building the Hangang model (30 marks, including A2)

**B1.** Would you model the store type (company-owned or franchise) as an attribute type of STORE, or as a specialization of STORE? Decide, justify using the scenario, and describe what new information would make you change your decision. (5)

**B2.** Draw the relationship type that records staff working shifts. Show its cardinalities and place the hours worked in your diagram. Justify where you put the hours. (5)

**B3.** Model shift slots and how they relate to stores. Show the key and explain the notation you chose. (4)

**B4.** Model the mentoring structure among baristas. Show the roles and the cardinalities and explain what each cardinality means. (4)

**B5.** The table shows what three deliveries contained.

| Delivery | Supplier | Store | Item | Quantity |
|---|---|---|---|---|
| D-101 | Busan Beans | Gangnam | Espresso beans 1 kg | 20 |
| D-101 | Busan Beans | Gangnam | Oat milk 1 L | 48 |
| D-102 | Busan Beans | Hongdae | Espresso beans 1 kg | 12 |
| D-103 | Seoul Dairy | Gangnam | Oat milk 1 L | 24 |

A colleague proposes recording this with three binary relationship types: a supplier delivers to a store, a store receives an item, and a supplier supplies an item.

(a) Say whether the three binary relationship types can answer: how many litres of oat milk did Busan Beans deliver to Gangnam? Explain by listing the pairs each binary relationship type would store. (4)

(b) Draw how you would model delivery contents instead, with a cardinality on every participating entity type. Place the quantity. (4)

**B6.** Head office wants to model baristas and managers as kinds of staff. One record shows that Ji-woo Kim manages the Hongdae store and also worked two barista shifts there last week.

(a) Decide the disjointness constraint and the completeness constraint for this specialization, and justify each one from the scenario. (3)

(b) Name one attribute type or relationship type that belongs to a subclass rather than to STAFF, and explain why it should not be placed on STAFF. (2)

**B7.** For each rule, decide whether an EER diagram can express it. If it can, name the construct. If it cannot, explain why not. (7, one each)

| # | Rule | Can it be expressed? | How, or why not |
|---|---|---|---|
| 1 | Every store carries at least one menu item. | | |
| 2 | A store price may not be lower than the item's base price. | | |
| 3 | A barista's mentor must work at the same store. | | |
| 4 | A manager may also work barista shifts. | | |
| 5 | A shift slot cannot exist without its store. | | |
| 6 | No staff member may work more than six shifts in a week. | | |
| 7 | A franchisee is either a person or a company, never both. | | |

---

## Part C: Taking a position (15 marks)

**C1.** Figure 1 relates each delivery separately to a supplier and to a store. Figure 2 shows a second way: the fact that a supplier supplies a store is aggregated into SUPPLY, with a contract start date, and each delivery is made under a supply. Which of the two would you choose for Hangang Coffee? Justify your choice, and state one thing each model can record that the other cannot. (8)

**C2.** A teammate argues that the franchisee of a franchise store should be modelled as a single FRANCHISEE entity type with a "kind" attribute (person or company) and a name, because a categorization with PERSON and COMPANY as superclasses "is overkill for two values." Do you agree? Take a position and defend it using the scenario. (7)

---

## Part D: A model to read (20 marks)

**D1. Hangang Bike Share.** The city runs a bike-share scheme along the Han river. Riders are either members, who join for a year, or casual riders, who pay by card per ride. A rental starts at one station and, once the bike is returned, ends at a station; a rental in progress has no end station yet. Every bike is docked at a station when it is not out on a rental. Mechanics service bikes, and each service record notes which mechanic did the work. Figure 3 is the EER model.

(a) For each statement, say what Figure 3 allows: yes, no, or cannot tell. Then point to the part of the diagram that decides it. (10)

| # | Statement | Yes, no, or cannot tell | The part of the diagram that decides it |
|---|---|---|---|
| 1 | One rental uses two different bikes. | | |
| 2 | A station exists with no bikes docked at it. | | |
| 3 | A rider is recorded as both a member and a casual rider. | | |
| 4 | Two bikes have a service numbered 1. | | |
| 5 | A bike is docked at a station while it is also out on a rental. | | |

(b) Compare Figure 3 with the description. Find two places where the diagram does not match how Hangang Bike Share works, and say how you would correct each one. (6)

(c) The city wants to charge casual riders by the minute. Say where the rental's duration belongs in Figure 3, how it is drawn, and why it is drawn that way. (4)

---

## Part E: From model to tables (15 marks)

**E1.** Figure 4 is the agreed model of Hangang Coffee's staff, stores, shifts and menu.

(a) Map Figure 4 to a relational schema. Write every relation as NAME(attributes), underline primary keys, and mark each foreign key with the relation it references. State which option you used for the STAFF specialization and why. (9)

(b) Name two constraints in Figure 4 that your schema cannot enforce with primary and foreign keys alone, and say for each what in the diagram carries that rule. (3)

**E2.** A store manager keeps shift pay in one spreadsheet:

```
SHIFT_PAY(staff_number, staff_name, cert_level, store_code, store_name, shift_date, slot, hours, hourly_rate, pay)
```
Each row is one staff member on one shift. hourly_rate depends on the staff member's certification level. pay = hours x hourly_rate.

List the functional dependencies, state the highest normal form the table is in, and decompose it to 3NF. Show primary keys and foreign keys in the result. (3)

---

## Part F: Short answers (10 marks, 2 each)

**F1.** Hangang Coffee's reporting team builds dashboards on the same database the stores use. The DBA changes how the DELIVERY table is physically indexed and the dashboards keep working unchanged. Name the principle at work and the layer of the three-layer architecture that makes it possible.

**F2.** Head office wants to add a column to the STORE table. The ordering app, which only reads a view of stores, keeps working. Which kind of data independence is this? One sentence on how it differs from F1.

**F3.** Give one example each, from the Hangang scenario, of a data-quality problem in the dimensions accuracy, completeness and consistency.

**F4.** The catalog of Hangang's DBMS stores the definition of the STORE table and who may read it. Name the kind of data stored in a catalog, and say why it matters that the DBMS, not the applications, holds it.

**F5.** Hangang stores its menu as JSON documents in a document store, and its sales transactions in a relational DBMS. Give one reason each choice fits, in terms of the data's structure.
