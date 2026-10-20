# Modules 6 to 8 preview: relational model, mapping, normalization, SQL Part 1

These three modules are on the midterm (Mon Nov 2 KST) but have not been taught yet. This file teaches ahead from the standard Lemahieu, vanden Broucke and Baesens (2018) conventions so the lecture content lands on something when it arrives. Chapter 6 covers the relational model, the EER to relational mapping, and normalization. Chapter 7 covers SQL. No page numbers are given here because we do not have the book in hand.

Reading order: section 1 (relational model), section 2 (mapping), section 3 (normalization), section 4 (SQL). Each section opens with the intuition, then the rules, then a HomeRelay worked example.

---

## 1. The relational model (Module 6, first half)

### Intuition
An EER diagram is the whiteboard. The relational model is the spreadsheet workbook you build from it. Every entity type becomes a table (a "relation"), every row is one real thing (a "tuple"), every column is an attribute, and relationships between tables are carried by copying a key from one table into another (a "foreign key").

Power Query version: a relation is a query result, a tuple is a row, a domain is a column's data type plus its allowed values, and a foreign key is the column you pick in Merge Queries to match on.

### Vocabulary you must have cold
| Term | Plain English | HomeRelay example |
|---|---|---|
| Relation | A table. Formally a set of tuples, so no duplicate rows and no row order. | TENANT |
| Tuple | One row. | the row for tenant 1042 |
| Attribute | One column. | phone |
| Domain | The set of legal values for a column. | ticket_status in {open, assigned, closed} |
| Degree | Number of columns. | TICKET has degree 7 |
| Cardinality (of a relation) | Number of rows. Different meaning from EER cardinality. | 3,112 tickets |
| Superkey | Any column set that uniquely identifies a row, possibly with extras. | {ticket_id, created_at} |
| Candidate key | A minimal superkey: remove any column and it stops being unique. | {ticket_id}; also {unit_id, created_at} if only one ticket per unit per second |
| Primary key (PK) | The candidate key you choose. Underlined. | ticket_id |
| Alternate key | The candidate keys you did not choose. | unit_id + created_at |
| Foreign key (FK) | A column (set) that refers to the PK of another (or the same) relation. | TICKET.unit_id refers to UNIT.unit_id |
| Entity integrity | PK cannot be NULL, in any part. | a ticket with no ticket_id is rejected |
| Referential integrity | An FK value must either match an existing PK value in the referenced table, or be NULL. | TICKET.unit_id = 77 is only allowed if unit 77 exists |
| NULL | Unknown, not applicable, or missing. Not zero, not empty string. | vendor_id on a ticket not yet dispatched |

Three things people get wrong under exam pressure:
1. A relation is a set, so two identical rows are not allowed and the order of rows means nothing. If a question says "the table has two identical rows", the answer is "then it is not a relation."
2. Candidate key means minimal. {tenant_id, name} is a superkey, not a candidate key, because tenant_id alone already works.
3. Referential integrity allows NULL in the FK. "Every ticket must have a vendor" is a NOT NULL constraint on top of the FK, not part of referential integrity itself.

### What happens on delete or update of a referenced row
Four options the book names, and the exam likes to ask which one a business rule implies:
- **Restrict** (the default): refuse to delete a UNIT that still has TICKETs.
- **Cascade**: delete the UNIT and all its TICKETs with it.
- **Set NULL**: delete the UNIT and blank out ticket.unit_id. Only possible if the FK allows NULL.
- **Set default**: point the orphaned tickets at a default unit.

HomeRelay rule of thumb: cascade for weak entities (delete the lease, its rent schedule goes too), restrict for anything with history (never cascade-delete a landlord that has tickets).

---

## 2. EER to relational mapping (Module 6, second half, and the Milestone 2 deliverable)

### Intuition
There is a fixed recipe. Walk the diagram in a set order, and each construct produces either a new table or a column added to an existing table. Do it in this order so each step has what it needs from the earlier ones.

Where the FK goes is the whole game. The rule that covers 80% of cases: **the FK goes on the "many" side, or on the side with the tighter (1..1) participation.**

### The recipe
**Step 1: strong entity types.** One table each. All simple attributes become columns. Composite attributes are flattened to their simple parts (address becomes street, city, postcode). Pick the PK. Derived attributes are NOT stored (age is computed from date_of_birth).

**Step 2: weak entity types.** One table each. Columns are its own attributes PLUS the PK of the owner as an FK. The PK of the new table is owner PK + partial key, combined. Delete cascades from the owner.

**Step 3: 1:1 relationship types.** Do not make a new table. Put the PK of one side as an FK in the other. Choose the side that must have a partner (the entity type whose OPPOSITE number reads 1..1) to hold the FK, so the FK can be NOT NULL. If both sides are 1..1, either works, or consider merging the two tables. Relationship attributes go wherever the FK went.

**Step 4: 1:N relationship types.** No new table. Put the PK of the "1" side as an FK in the "N" side table. Relationship attributes go on the N side. (A landlord owns many properties, so PROPERTY gets landlord_id.)

**Step 5: M:N relationship types.** New table. Columns = PK of side A + PK of side B + any relationship attributes. PK of the new table = the two FKs together. (Power Query: this is the bridge table you had to build to avoid a many-to-many relationship in the data model.)

**Step 6: multi-valued attributes.** New table. Columns = owner PK as FK + the value. PK = both together. (Three phone numbers for one tenant become three rows in TENANT_PHONE.)

**Step 7: n-ary relationship types (ternary and up).** New table with one FK per participating entity type plus relationship attributes. PK = the FKs of the sides that have an N cardinality. If one side is 1..1, its FK can be left out of the PK (it is determined by the others).

**Step 8: specialization.** Four options. Know when each fits.
- **Option a, one table per class (superclass AND subclasses):** PERSON(person_id, name...), LANDLORD(person_id, ...), TENANT(person_id, ...). Subclass PK = superclass PK as FK. Works for any d/o, t/p. Most general, needs joins to see a whole landlord.
- **Option b, subclass tables only:** LANDLORD(person_id, name, ..., landlord stuff), TENANT(person_id, name, ..., tenant stuff). Superclass attributes repeated in each. Only valid when the specialization is **total** (every person is in a subclass) and makes sense when **disjoint** (overlap would duplicate the person).
- **Option c, one table with a type column:** PERSON(person_id, name, ..., landlord_cols, tenant_cols, person_type). Lots of NULLs. Good for **disjoint** with few subclass attributes.
- **Option d, one table with a flag column per subclass:** PERSON(person_id, name, ..., landlord_cols, tenant_cols, is_landlord, is_tenant). Handles **overlapping**. Even more NULLs.

Decision in one line: many subclass attributes or relationships hanging off subclasses, use option a; few attributes and disjoint, option c; overlapping and few attributes, option d; option b only when total.

**Step 9: categorization (the union type).** The category gets its own table with a surrogate key, and each superclass table gets that surrogate key as an FK (or, if the superclasses share a key domain, reuse the key). Think OWNER in the practice set: OWNER(owner_id, owner_type), and PERSON/BUSINESS/MUNICIPALITY each carry owner_id.

**Step 10: aggregation.** Map the inner relationship first (it becomes a table if M:N). Then treat that table as an entity when mapping the outer relationship: its PK gets used as an FK by whatever relates to the aggregate. Practice set Figure 2: SHOOT(production_id, location_id) is the aggregate table and PERMIT gets both columns as an FK.

### Worked example: HomeRelay mini model, EER to tables

The EER model, written out. Cardinalities read look-across, as in the course slides and the professor's practice set: the min..max written next to an entity type says how many of THAT entity type one instance on the other side relates to. For a weak entity the 1..1 sits next to the OWNER.

- PERSON(person_id [key], name, email, phone numbers [multi-valued]) specializes **o, p** (overlapping, partial: an owner-occupier is both; applicants are neither) into LANDLORD(tax_id) and TENANT(emergency_contact).
- LANDLORD 1..1 OWNS 1..N PROPERTY(property_id [key], address: composite(street, city, postcode)). Each property has exactly one landlord; each landlord owns one or more properties.
- PROPERTY 1..1 HAS 1..N UNIT, where UNIT is **weak** (partial key unit_number, attribute bedrooms); identifying relationship HAS. Each unit belongs to exactly one property; a property has one or more units.
- UNIT 1..1 COVERED_BY 0..N LEASE(lease_id [key], start_date, end_date, monthly_rent): each lease covers exactly one unit, a unit has 0..N leases over time. TENANT 1..N SIGNS 0..N LEASE: each lease has one or more tenants (co-tenants), a tenant has 0..N leases.
- LANDLORD 0..N APPROVES 0..N VENDOR(vendor_id [key], company, trade), relationship attribute approved_on. Symmetric, so placement does not matter. This is the many-to-many that HomeRelay keeps on purpose.
- UNIT 1..1 RAISES 0..N TICKET(ticket_id [key], created_at, category, description, status): each ticket is about exactly one unit. TENANT 1..1 FILES 0..N TICKET: each ticket is filed by exactly one tenant.
- TICKET 1..1 DISPATCHED_AS 0..N WORK_ORDER(wo_id [key], scheduled_for, cost, outcome): each work order belongs to exactly one ticket. VENDOR 1..1 PERFORMS 0..N WORK_ORDER: each work order has exactly one vendor.

Now the recipe, step by step. PK underlined with `__`, FK marked with `(FK -> TABLE)`.

Step 1, strong entities:
```
PERSON   (__person_id__, name, email)
PROPERTY (__property_id__, street, city, postcode)          -- composite flattened
LEASE    (__lease_id__, start_date, end_date, monthly_rent)
VENDOR   (__vendor_id__, company, trade)
TICKET   (__ticket_id__, created_at, category, description, status)
WORK_ORDER (__wo_id__, scheduled_for, cost, outcome)
```
Step 2, weak entity UNIT:
```
UNIT (__property_id__ (FK -> PROPERTY), __unit_number__, bedrooms)   -- PK is both columns
```
Step 3, 1:1: none in this model.

Step 4, 1:N: FK on the N side.
```
PROPERTY   gets landlord_id (FK -> LANDLORD)        -- OWNS
LEASE      gets property_id, unit_number (FK -> UNIT)   -- COVERED_BY, note the composite FK
TICKET     gets property_id, unit_number (FK -> UNIT)   -- RAISES
TICKET     gets tenant_id (FK -> TENANT)              -- FILES
WORK_ORDER gets ticket_id (FK -> TICKET)              -- DISPATCHED_AS
WORK_ORDER gets vendor_id (FK -> VENDOR)              -- PERFORMS
```
Step 5, M:N: new tables.
```
LANDLORD_VENDOR (__landlord_id__ (FK -> LANDLORD), __vendor_id__ (FK -> VENDOR), approved_on)   -- APPROVES
LEASE_TENANT    (__lease_id__ (FK -> LEASE), __tenant_id__ (FK -> TENANT))                        -- SIGNS
```
Step 6, multi-valued phone numbers:
```
PERSON_PHONE (__person_id__ (FK -> PERSON), __phone__)
```
Step 8, specialization. It is overlapping and partial with relationships hanging off both subclasses, so option a:
```
LANDLORD (__person_id__ (FK -> PERSON), tax_id)
TENANT   (__person_id__ (FK -> PERSON), emergency_contact)
```
Final schema (11 tables):
```
PERSON          (__person_id__, name, email)
PERSON_PHONE    (__person_id__ FK, __phone__)
LANDLORD        (__person_id__ FK, tax_id)
TENANT          (__person_id__ FK, emergency_contact)
PROPERTY        (__property_id__, street, city, postcode, landlord_id FK)
UNIT            (__property_id__ FK, __unit_number__, bedrooms)
LEASE           (__lease_id__, start_date, end_date, monthly_rent, property_id FK, unit_number FK)
LEASE_TENANT    (__lease_id__ FK, __tenant_id__ FK)
VENDOR          (__vendor_id__, company, trade)
LANDLORD_VENDOR (__landlord_id__ FK, __vendor_id__ FK, approved_on)
TICKET          (__ticket_id__, created_at, category, description, status, property_id FK, unit_number FK, tenant_id FK)
WORK_ORDER      (__wo_id__, scheduled_for, cost, outcome, ticket_id FK, vendor_id FK)
```
Check against the cardinalities. TICKET.tenant_id is NOT NULL because the 1..1 next to TENANT says every ticket has exactly one tenant. WORK_ORDER.vendor_id is NOT NULL for the same reason. PROPERTY.landlord_id NOT NULL (1..1 next to LANDLORD). What the tables CANNOT enforce: the 1..N next to PROPERTY on OWNS, i.e. every landlord owns at least one property. A minimum of 1 on the "many" side of a 1:N is lost in the mapping. The exam asks this as "which cardinality is lost when you map?" Answer: the minimum on the N side (the side that holds the FK) cannot be enforced by PK/FK constraints alone; the FK's NOT NULL only enforces the minimum on the 1 side.

Second thing to say in any mapping answer: name what you lost. Lost in this mapping: the "at least one property per landlord" rule, the "at least one tenant per lease" rule (M:N minimums), and every derived attribute.

---

## 3. Normalization (Module 7)

### Intuition
Normalization is a quality check on tables, done with rules instead of taste. A badly designed table stores the same fact in many rows, so updating one fact means hunting down every copy. The symptoms have names:
- **Update anomaly:** vendor Hank changes his phone, you must edit it on 40 ticket rows, and you miss one.
- **Insertion anomaly:** you cannot record a new vendor until he has a ticket, because vendor facts only live on ticket rows.
- **Deletion anomaly:** you close and purge the last ticket Hank ever had, and his phone number disappears with it.

Power Query version: you already did this instinctively when you split a wide export into Vendors, Units, Tickets and merged them back. Normalization is the theory that says which splits are required and why. "Remove duplicates" after selecting a column subset is literally projecting out a relation.

### Functional dependency (FD)
`X -> Y` means: if two rows agree on X, they must agree on Y. X determines Y. Examples:
- `ticket_id -> created_at, status` (the ticket number tells you the ticket's own facts)
- `vendor_id -> vendor_name, vendor_phone` (the vendor id tells you vendor facts)
- `{property_id, unit_number} -> bedrooms`

Three flavours you must be able to label:
- **Full dependency:** Y depends on the whole key, not part of it. `{lease_id, tenant_id} -> signed_on` is full if neither lease_id alone nor tenant_id alone determines signed_on.
- **Partial dependency:** Y depends on part of a composite key. `{lease_id, tenant_id} -> monthly_rent` is partial because `lease_id -> monthly_rent` already.
- **Transitive dependency:** Y depends on a non-key attribute that depends on the key. `ticket_id -> vendor_id` and `vendor_id -> vendor_phone`, so `ticket_id -> vendor_phone` is transitive. vendor_phone is a vendor fact sitting in a ticket table.

A "prime attribute" is one that is part of any candidate key. Everything else is non-prime.

### The normal forms, as a ladder
| Form | Rule, plain English | The test |
|---|---|---|
| 1NF | Every cell holds one atomic value. No lists in a cell, no repeating groups of columns (phone1, phone2, phone3). | Can you see a comma-separated list or numbered columns? |
| 2NF | 1NF, plus no partial dependencies: every non-prime attribute depends on the WHOLE of every candidate key (usually stated with the primary key; "prime" = part of ANY candidate key). | Only matters when the PK is composite. Does any column depend on just part of it? |
| 3NF | 2NF, plus no transitive dependencies: non-prime attributes depend on the key, the whole key, and nothing but the key. | Does any non-key column depend on another non-key column? |
| BCNF | For every FD X -> Y, X is a superkey. Stricter 3NF; the difference shows up only with overlapping candidate keys. | Is every determinant a key? |
| 4NF | BCNF plus no multi-valued dependencies: do not store two independent lists (a tenant's phones and a tenant's vehicles) in one table, because every combination gets a row. | Are two independent multi-valued facts crossed together? |

Mnemonic for 3NF: "the key, the whole key, and nothing but the key." 1NF is "the key" (there is one), 2NF is "the whole key", 3NF is "nothing but the key."

### Worked example: the tickets spreadsheet from 0NF to 3NF

The bad starting point. A landlord's tracking sheet, one row per ticket, exported as a single table:

```
TICKETS_SHEET
ticket_id | created_at | unit | property_addr          | tenant_name | tenant_phones        | vendor_id | vendor_name | vendor_trade | vendor_phone | cost
T001      | 2026-09-02 | 3B   | 12 Elm St, Burnaby     | Min-ji Park | 604-555-0101, 0199   | V7        | Hank Handy  | general      | 604-555-0777 | 180
T002      | 2026-09-04 | 3B   | 12 Elm St, Burnaby     | Min-ji Park | 604-555-0101, 0199   | V2        | Pipe Pros   | plumbing     | 604-555-0222 | 420
T003      | 2026-09-05 | 1A   | 12 Elm St, Burnaby     | Dan Wong    | 604-555-0150         | V7        | Hank Handy  | general      | 604-555-0777 | 95
T004      | 2026-09-09 | 2    | 40 Oak Ave, Richmond   | Priya S.    | 604-555-0133         | V2        | Pipe Pros   | plumbing     | 604-555-0222 | 310
```

**Is it 1NF?** No. tenant_phones holds a list. Also "unit" only means something inside a property, so the real unit identifier is (property, unit). Fix the list by pulling phones into their own table, or in the first pass just split into rows (which would duplicate everything else, so the table route is better).

After 1NF (phones removed to TENANT_PHONE; we also give tenants an id since names are not safe keys):
```
TICKET_1NF (ticket_id, created_at, property_addr, unit, tenant_id, tenant_name, vendor_id, vendor_name, vendor_trade, vendor_phone, cost)
TENANT_PHONE (tenant_id, phone)     PK = both
```

**Write the FDs** for TICKET_1NF. PK is ticket_id (single column, so 2NF is automatically satisfied; partial dependencies need a composite key).
```
ticket_id   -> created_at, property_addr, unit, tenant_id, vendor_id, cost
tenant_id   -> tenant_name
vendor_id   -> vendor_name, vendor_trade, vendor_phone
{property_addr, unit} -> tenant_id          (the current tenant lives in the unit; assume one tenant per unit for this exercise)
```

**Is it 2NF?** Yes, trivially, the key is one column.

**Is it 3NF?** No. `ticket_id -> vendor_id -> vendor_name` is transitive. Same for tenant_name via tenant_id. Vendor facts and tenant facts are living in the ticket table, which is exactly where the Hank-changes-his-phone update anomaly comes from. Pull each determinant and its dependents into its own table:

```
TICKET (__ticket_id__, created_at, property_addr, unit, tenant_id FK, vendor_id FK, cost)
TENANT (__tenant_id__, tenant_name)
VENDOR (__vendor_id__, vendor_name, vendor_trade, vendor_phone)
TENANT_PHONE (__tenant_id__ FK, __phone__)
```
Now every non-key column in TICKET depends on ticket_id only. 3NF.

**One step further, because the exam may push:** `{property_addr, unit} -> tenant_id` is still in TICKET, and property_addr + unit is not a key of TICKET. tenant_id is non-prime and depends on ticket_id only through property_addr + unit, so this is a transitive dependency and TICKET is NOT actually in 3NF yet. (Corrected 2026-10-21: this used to call it "3NF but not BCNF", which is wrong. The real 3NF-but-not-BCNF case needs overlapping candidate keys, e.g. R(property, trade, vendor) with {property, trade} -> vendor and vendor -> trade: every attribute is prime, so 3NF holds, but vendor is not a superkey, so BCNF fails. See podcast episode 7.) Split out the unit:

```
UNIT   (__property_addr__, __unit__, tenant_id FK)
TICKET (__ticket_id__, created_at, property_addr FK, unit FK, vendor_id FK, cost)
```
And you have, by rules alone, rebuilt the UNIT / TENANT / VENDOR / TICKET structure that the EER model would have given you. That is the point the lecture will make: a well-built EER model maps to tables that are already in 3NF; normalization is the safety net for when the model was skipped or the data arrived as a spreadsheet.

**What to write in an exam normalization answer, every time:**
1. State the PK.
2. List the FDs (that is where the marks are).
3. Name the violation by type: "partial dependency on lease_id" or "transitive via vendor_id".
4. Show the decomposition with PKs and FKs.
5. One sentence on which anomaly it removes.

---

## 4. SQL Part 1 (Module 8)

### Intuition
SQL is Power Query's Advanced Editor with the steps written as one sentence instead of a chain. `SELECT` is Choose Columns, `WHERE` is Filter Rows, `JOIN` is Merge Queries, `GROUP BY` is Group By, `ORDER BY` is Sort. The difference that bites: SQL is declarative, you say what you want and the engine picks the order; and the clauses run in a fixed logical order that is NOT the order you write them.

Logical evaluation order: `FROM` (and `JOIN`) -> `WHERE` -> `GROUP BY` -> `HAVING` -> `SELECT` -> `ORDER BY`. This is why you cannot use a column alias from SELECT inside WHERE, and why WHERE cannot contain an aggregate (the groups do not exist yet) but HAVING can.

### DDL: making the tables
Three of the HomeRelay tables, as MySQL would take them:

```sql
CREATE TABLE VENDOR (
  vendor_id   INT          NOT NULL,
  company     VARCHAR(80)  NOT NULL,
  trade       VARCHAR(40)  NOT NULL,
  phone       VARCHAR(20),
  PRIMARY KEY (vendor_id)
);

CREATE TABLE TICKET (
  ticket_id    INT          NOT NULL,
  created_at   DATETIME     NOT NULL,
  category     VARCHAR(40)  NOT NULL,
  description  TEXT,
  status       VARCHAR(12)  NOT NULL DEFAULT 'open',
  property_id  INT          NOT NULL,
  unit_number  VARCHAR(6)   NOT NULL,
  tenant_id    INT          NOT NULL,
  PRIMARY KEY (ticket_id),
  FOREIGN KEY (property_id, unit_number) REFERENCES UNIT (property_id, unit_number)
      ON DELETE RESTRICT ON UPDATE CASCADE,
  FOREIGN KEY (tenant_id) REFERENCES TENANT (person_id),
  CHECK (status IN ('open', 'assigned', 'closed'))
);

CREATE TABLE WORK_ORDER (
  wo_id          INT           NOT NULL AUTO_INCREMENT,
  scheduled_for  DATE,
  cost           DECIMAL(9,2)  CHECK (cost >= 0),
  outcome        VARCHAR(200),
  ticket_id      INT           NOT NULL,
  vendor_id      INT           NOT NULL,
  PRIMARY KEY (wo_id),
  FOREIGN KEY (ticket_id) REFERENCES TICKET (ticket_id) ON DELETE CASCADE,
  FOREIGN KEY (vendor_id) REFERENCES VENDOR (vendor_id)
);
```
Things to notice, because they are the exam questions: the composite FK to UNIT has two columns in both lists; `ON DELETE CASCADE` on WORK_ORDER means killing a ticket kills its work orders (weak-ish dependence), while `RESTRICT` on the unit means you cannot delete a unit with tickets; `CHECK` is how a domain constraint is written; `DEFAULT` fills a value when the INSERT leaves it out.

Other DDL you should recognise: `ALTER TABLE TICKET ADD COLUMN priority INT;`, `DROP TABLE WORK_ORDER;`, `CREATE INDEX idx_status ON TICKET(status);`. And the DML trio: `INSERT INTO ... VALUES (...)`, `UPDATE ... SET ... WHERE ...`, `DELETE FROM ... WHERE ...`. An UPDATE or DELETE with no WHERE hits every row.

### Sample data for the queries

```
VENDOR
vendor_id | company      | trade     | phone
2         | Pipe Pros    | plumbing  | 604-555-0222
7         | Hank Handy   | general   | 604-555-0777
9         | Sparky Ltd   | electrical| NULL

TICKET
ticket_id | created_at          | category   | status   | property_id | unit_number | tenant_id
1         | 2026-09-02 09:10:00 | plumbing   | closed   | 10          | 3B          | 1042
2         | 2026-09-04 14:00:00 | plumbing   | closed   | 10          | 3B          | 1042
3         | 2026-09-05 08:30:00 | general    | closed   | 10          | 1A          | 1055
4         | 2026-09-09 17:45:00 | plumbing   | assigned | 11          | 2           | 1060
5         | 2026-09-10 11:00:00 | electrical | open     | 11          | 2           | 1060

WORK_ORDER
wo_id | scheduled_for | cost   | outcome        | ticket_id | vendor_id
100   | 2026-09-03    | 180.00 | fixed          | 1         | 7
101   | 2026-09-05    | 420.00 | fixed          | 2         | 2
102   | 2026-09-06    |  95.00 | fixed          | 3         | 7
103   | 2026-09-11    | NULL   | NULL           | 4         | 2
```

### Eight queries with expected output

**Q1. Projection and filter.** Open or assigned tickets, newest first.
```sql
SELECT ticket_id, category, status
FROM TICKET
WHERE status <> 'closed'
ORDER BY created_at DESC;
```
```
ticket_id | category   | status
5         | electrical | open
4         | plumbing   | assigned
```

**Q2. Aggregate.** How many tickets, and the earliest one.
```sql
SELECT COUNT(*) AS n_tickets, MIN(created_at) AS first_ticket
FROM TICKET;
```
```
n_tickets | first_ticket
5         | 2026-09-02 09:10:00
```

**Q3. GROUP BY.** Tickets per status.
```sql
SELECT status, COUNT(*) AS n
FROM TICKET
GROUP BY status
ORDER BY n DESC;
```
```
status   | n
closed   | 3
assigned | 1
open     | 1
```

**Q4. Inner join.** Each work order with the vendor's company.
```sql
SELECT w.wo_id, v.company, w.cost
FROM WORK_ORDER AS w
JOIN VENDOR AS v ON v.vendor_id = w.vendor_id;
```
```
wo_id | company    | cost
100   | Hank Handy | 180.00
101   | Pipe Pros  | 420.00
102   | Hank Handy |  95.00
103   | Pipe Pros  | NULL
```
Sparky Ltd does not appear: inner join keeps only matches. That is the Power Query "Inner" join kind.

**Q5. Left join to find the gap.** Every vendor, with their work-order count, including vendors with none.
```sql
SELECT v.company, COUNT(w.wo_id) AS n_orders
FROM VENDOR AS v
LEFT JOIN WORK_ORDER AS w ON w.vendor_id = v.vendor_id
GROUP BY v.company;
```
```
company    | n_orders
Hank Handy | 2
Pipe Pros  | 2
Sparky Ltd | 0
```
`COUNT(w.wo_id)` counts non-NULL values, so the unmatched Sparky row counts 0. `COUNT(*)` would have said 1, the classic trap.

**Q6. HAVING.** Vendors whose completed work cost more than 200 in total.
```sql
SELECT v.company, SUM(w.cost) AS total_cost
FROM VENDOR AS v
JOIN WORK_ORDER AS w ON w.vendor_id = v.vendor_id
GROUP BY v.company
HAVING SUM(w.cost) > 200;
```
```
company    | total_cost
Hank Handy | 275.00
Pipe Pros  | 420.00
```
SUM ignores NULL, so wo 103 contributes nothing. WHERE could not have done this filter because the sum does not exist until after grouping.

**Q7. Subquery in WHERE.** Tickets that have no work order yet.
```sql
SELECT ticket_id, status
FROM TICKET
WHERE ticket_id NOT IN (SELECT ticket_id FROM WORK_ORDER);
```
```
ticket_id | status
5         | open
```
Caution the book will give: `NOT IN` with a subquery that can return NULL returns nothing at all. Here ticket_id is NOT NULL so it is safe. `NOT EXISTS` is the safer habit.

**Q8. Multi-table join with a date filter.** Plumbing tickets in unit 3B of property 10, with vendor and cost.
```sql
SELECT t.ticket_id, t.created_at, v.company, w.cost
FROM TICKET AS t
JOIN WORK_ORDER AS w ON w.ticket_id = t.ticket_id
JOIN VENDOR AS v ON v.vendor_id = w.vendor_id
WHERE t.property_id = 10 AND t.unit_number = '3B' AND t.category = 'plumbing'
ORDER BY t.created_at;
```
```
ticket_id | created_at          | company    | cost
1         | 2026-09-02 09:10:00 | Hank Handy | 180.00
2         | 2026-09-04 14:00:00 | Pipe Pros  | 420.00
```

### SQL facts that show up as MC questions
- `SELECT DISTINCT` removes duplicate rows from the result; plain SELECT does not (a result is a bag, not a set, unlike a relation).
- `WHERE x = NULL` is never true. Use `IS NULL` / `IS NOT NULL`.
- `LIKE 'P%'` is prefix match, `_` is one character.
- `BETWEEN 100 AND 200` is inclusive on both ends.
- Aggregates ignore NULL except `COUNT(*)`.
- Every non-aggregated column in SELECT must appear in GROUP BY (MySQL in strict mode, and the exam).
- A correlated subquery references the outer query's row and runs once per outer row; a non-correlated one runs once.
- `UNION` removes duplicates, `UNION ALL` keeps them.
- Set operations and joins are not the same thing: UNION stacks rows (same columns), JOIN widens rows (match on a key). Power Query: Append vs Merge.

---

## 5. How the three modules connect (likely essay-style question)

EER (what the business means) -> relational schema (tables with PKs and FKs, built by the mapping recipe) -> normalization (check the tables hold each fact once) -> SQL DDL (declare the tables and constraints) -> SQL DML (ask questions of the data). If the exam gives you a scenario and says "take it to a database," that chain is the skeleton of the answer. State what each step enforces and what it cannot: EER cannot express cross-entity rules like "the location manager must be hired on that production"; the mapping loses minimum cardinalities on the 1 side; CHECK constraints cover single-row rules only; anything else is application code or triggers (Module 11 territory).
