# 6700 Module 3 — Conceptual Data Modeling, Part 1 (ER model)

Captured 2026-09-25 from Coursera `data-management-for-analytics-part-1` Week 3 (3 readings + 1 video + ternary reading + summary) and the Canvas M3 pages. Textbook for this module = Lemahieu Ch. 3 (not on file).

**Module Flow (Canvas):** Ch. 3 reading (200 min) → L1 Phases of Database Design → L2 ER Model (reading + video + Ternary reading) → L3 Examples of the ER → Disc 3 → Milestone #1. Coursera quizzes: 3 Assess Your Learning (one per lesson), none taken yet.

## Lesson 1 — Phases of database design
Think of it like building a house: interview the owner → sketch → blueprints → pour concrete.

1. **Requirements collection & analysis:** interviews, surveys, look at the forms/documents people already use. Output = what the business process needs.
2. **Conceptual design → conceptual data model.** The sketch. Must be: easy for business users to read, formal enough for the designer, graphical, flexible, and **DBMS-independent** (no "this is MySQL" yet). **Its limitations get written down.**
3. **Logical design → logical data model.** Now it *does* depend on the DBMS type (relational → tables). Mapping conceptual → logical can **lose semantics**, and that loss gets documented for developers. External views (what each user sees) also get designed here.
4. **Physical design → internal data model.** DBA tunes for performance, picks the actual product, DDL gets generated, definitions land in the **catalog**. Then populate and go live.

Quiz trap: "Which model is DBMS-independent?" → conceptual. "Which step can lose semantics?" → conceptual → logical mapping.

## Lesson 2 — ER model building blocks
Three pieces. Notation (Chen style): **entity type = rectangle, attribute type = ellipse, relationship type = diamond (rhombus).**

**Entity type:** a business concept with one clear meaning to users (PRODUCT, CUSTOMER, EMPLOYEE). PQ analogy: roughly "a table you'd eventually have."

**Attribute type:** a property of an entity. Takes values from a **domain** (blood type ∈ {A, B, AB, O}).
| Kind | Meaning | Example |
|---|---|---|
| Key | unique per entity, identifies it | Student ID; or a combo like train number + departure date |
| Simple | can't be split meaningfully | SSN |
| Composite | splits into meaningful parts | Name → first + last; Address |
| Single-valued | one value per entity | SSN |
| Multi-valued | many values per entity | phone numbers |
| Derived | calculated from another attribute | age from date of birth; ride duration from pick-up/drop-off time |

**Relationship type:** an association between entities, maps to a business process ("customer places order").
- **Degree** = how many entity types take part. 1 unary (employee supervises employee), 2 binary, 3 ternary.
- **Roles** = the part each entity plays (supervisor vs supervisee).
- **Cardinalities** = (min, max) per role. Min is 0 or 1, max is 1 or N.
  - min 0 = optional (an employee may have no supervisor)
  - min 1 = mandatory (a student must take ≥1 course)
  - max 1 = at most one (an employee manages ≤1 department)
  - max N = many
  - Binary types by max: **1:1, 1:N, M:N.**
- **Relationship attributes:** an attribute that belongs to the *pairing*, not either side. Wine example: quantity ordered sits on PO-contains-PRODUCT. (Same idea as your HomeRelay `ticket_quotes`: amount belongs to ticket × vendor.)

**Weak entity type:** has no key of its own, borrows part of its key from its "owner" entity. Classroom number means nothing without the building → key = building + room number.
**Existence dependent:** must take part in exactly one instance of a relationship (an employee must belong to exactly one department).
**Key line to memorize:** *a weak entity is always existence dependent, but an existence-dependent entity is not always weak.* (Xindi Zhao used this on Disc 3: an ACCIDENT with its own AccidentID is existence dependent on CAR but not weak.)

**Ternary relationships:** SUPPLIER–PRODUCT–PROJECT via SUPPLY. Splitting it into three binaries (supplies / can supply / uses) **loses information**: you can no longer tell *who* supplied the pens to Project 1. Fix when the DBMS can't do ternaries: a **weak entity SUPPLY** whose key = SUPNR + PRODNR + PNR, existence dependent on all three.

## Lesson 3 — worked examples
- **Wine purchase orders:** SUPPLIER supplies PRODUCT (M:N, with price + delivery date on the relationship). PURCHASE ORDER has exactly one supplier, contains many products (quantity on the relationship).
- **HR admin:** employee works in exactly 1 dept (dept has 1..N employees); dept managed by exactly 1 employee (employee manages 0..1 depts); dept in charge of 1..N projects (project → exactly 1 dept); employee works on 0..N projects and vice versa; employee supervises 0..N, is supervised by 0..1 (unary).

## Limitations of the ER model (these show up in quizzes + your Disc 3 post)
ER can't express everything: numeric limits beyond 1/N (max 6 passengers), temporal rules, "after 20 rides plant a tree." Those get **documented** as business rules alongside the diagram. Module 4 (EER) fixes some of it with specialization/generalization (e.g., RIDE → HAILED / SHARED subtypes).
