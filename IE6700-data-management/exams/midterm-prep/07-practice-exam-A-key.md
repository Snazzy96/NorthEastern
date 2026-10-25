# Practice Exam A: Answer key and marking notes

Format per question: **Answer**, then **Why** (the justification the marker wants), then **Common wrong answer** (what loses the marks). Cardinalities read look-across, as in the professor's practice set.

---

## Part A

### A1(a) The two cardinalities on RECEIVED BY
**Answer.** The 1..1 next to STORE: every delivery is received by exactly one store, never none and never two. The 0..N next to DELIVERY: a store may have received no deliveries yet, or any number.
**Why.** Read each number as "how many of this entity type for one of the other." Minimum says optional or mandatory; maximum says at most one or many.
**Common wrong answer.** Reading the 0..N as "a delivery goes to many stores." Under the professor's placement the number next to DELIVERY counts deliveries per store.

### A1(b) Is DELIVERY weak?
**Answer.** No.
**Why.** Weak means no key of its own, so it borrows the owner's key through an identifying relationship. DELIVERY has delivery number underlined as a full key, and neither SENDS nor RECEIVED BY is drawn as an identifying (double) diamond. It is existence dependent on a store and a supplier (both 1..1 minimums), but existence dependence is not weakness.
**Common wrong answer.** "Yes, because it cannot exist without a store." That is existence dependence. The practice-set reading is identical for PERMIT.

### A1(c) Invoice total derived?
**Answer.** Only if the model also records the delivery lines (items with quantities and unit prices). Figure 1 has no lines, so there is nothing to derive it from, and it must be stored. If Part B's delivery-line construct is added, invoice total becomes derivable and should be dashed or dropped.
**Why.** Derived means computable from other attribute types or relationships in the model. The decision depends on what else is modelled, not on the name of the attribute.
**Common wrong answer.** "Yes, totals are always derived." Derivation needs a source inside the model.

### A2 Attribute table
| Attribute | Simple or composite | Single or multi | Stored or derived | Key? |
|---|---|---|---|---|
| Staff number | simple | single | stored | **Yes.** Assigned by head office to be unique and stable; never null; never changes. The natural choice. |
| Name | composite (first, family) | single | stored | No. Two staff can share a name; names change; not guaranteed unique. |
| Date of birth | simple (or composite d/m/y if you argue it) | single | stored | No. Many people share one; alone it cannot identify. Could be part of a composite candidate key with name, but weaker than staff number. |
| Years of service | simple | single | **derived** (from hire date and today) | No. Changes every year and is shared by many; derived attributes are never keys. |
| Phone numbers | simple | **multi-valued** | stored | No. A multi-valued attribute cannot be a key: a key must be one value per entity. Also shared (home phone) and changes. |
| Home address | **composite** (street, city, postcode) | single | stored | No. Shared by housemates; changes; composite and long. |
| Certification level | simple | single | stored | No. Many baristas share each level; not even an attribute of STAFF, it belongs to BARISTA. |

**Common wrong answer.** Calling years of service "stored" (it is derived from hire date); calling phone numbers single-valued; saying date of birth "could be the key because everyone has one." Having a value is not the same as being unique.

---

## Part B

### B1 Store type: attribute or specialization?
**Answer.** Specialization: STORE specializes (disjoint, total) into COMPANY_STORE and FRANCHISE_STORE.
**Why.** The scenario attaches something to one subclass only: a franchise store has a franchisee (a relationship to the categorization of PERSON and COMPANY). An attribute "type" cannot carry a relationship that applies to only some stores; a subclass can. Disjoint because a store is one or the other; total because those are the only two kinds.
**What would change it.** If the only difference were the label itself, with nothing else depending on it, an attribute would do. The reverse trigger: if company stores later get their own attributes (a cost-centre code), the specialization is already in place.
**Common wrong answer.** "Attribute, because there are only two values." The number of values is irrelevant; what matters is whether anything hangs off one of them. This is the HW1 supervisor lesson in a new coat.

### B2 Staff working shifts
**Answer.** STAFF 1..N WORKS 0..N SHIFT with hours as an attribute of the relationship type WORKS. Reading: each shift is worked by 1..N staff (a shift with no one on it is not a worked shift; 0..N is defensible if you say empty shifts are planned ahead), each staff member works 0..N shifts (trainees have none).
**Why hours is on the relationship.** Hours belong to the pairing. The same staff member works different hours on different shifts, and different staff work different hours on the same shift, so hours is a fact about (staff, shift), not about either alone.
**Common wrong answer.** Putting hours on SHIFT (then every worker on the shift must have identical hours) or on STAFF (then a person has one hours value for life).

### B3 Shift slots
**Answer.** SHIFT is a weak entity type (double rectangle) with partial key (date, slot) (solid underline, with the borrowed store key dashed), owned by STORE through the identifying relationship SCHEDULES (double diamond). Cardinalities: STORE 1..1 next to STORE (each shift belongs to exactly one store), SHIFT 0..N next to SHIFT (a store has any number of shifts).
**Why.** "Slot 1 on 12 October" exists in every store, so date and slot cannot identify a shift on their own. The full key is store code plus date plus slot, which is exactly what a weak entity expresses.
**Common wrong answer.** Giving SHIFT its own shift number and calling it strong. Allowed, but then you must say why you invented a key the scenario does not have, and you lose the "numbered within each store" semantics.

### B4 Mentoring
**Answer.** A unary (recursive) relationship type MENTORS on BARISTA with two roles, mentor and mentee. Next to the mentor role: 0..1 (each barista has at most one mentor; head baristas have none). Next to the mentee role: 0..N (a barista mentors zero or many others).
**Why each.** The 0 minimum on mentor is forced by head baristas. The 1 maximum is "is mentored by a more senior barista," singular. The 0..N on mentees is because nothing limits how many a senior barista mentors, and juniors mentor no one.
**Common wrong answer.** Drawing MENTORS between STAFF and STAFF (loses the fact that only baristas mentor), or 1..1 on mentor (then head baristas cannot exist).

### B5 Delivery contents
**(a) Answer.** No.
The three binaries would store:
- supplier delivers to store: (Busan Beans, Gangnam), (Busan Beans, Hongdae), (Seoul Dairy, Gangnam)
- store receives item: (Gangnam, beans), (Gangnam, oat milk), (Hongdae, beans)
- supplier supplies item: (Busan Beans, beans), (Busan Beans, oat milk), (Seoul Dairy, oat milk)
From these you can see that Busan Beans delivers to Gangnam, that Gangnam receives oat milk, and that Busan Beans supplies oat milk. You cannot tell whether Busan Beans' oat milk went to Gangnam or whether Gangnam's oat milk came from Seoul Dairy, and there is nowhere to put a quantity. The fact is three-way; splitting it into pairs loses it.
**(b) Answer.** DELIVERY is already an entity type that ties supplier and store together (1..1 to each). So model contents as a binary M:N between DELIVERY and ITEM: DELIVERY 0..N CONTAINS 1..N ITEM, with quantity on CONTAINS. (Corrected 2026-10-25: the inline numbers used to be swapped and contradicted the next sentence.) Cardinalities: next to ITEM 1..N (a delivery contains at least one item), next to DELIVERY 0..N (an item may appear in no deliveries yet). Equivalent alternative: a ternary SUPPLIER-STORE-ITEM with quantity, PK of all three, but then two deliveries of the same item from the same supplier to the same store on different days collapse, so the DELIVERY route is better.
**Common wrong answer.** Drawing the ternary and stopping. The marker wants you to notice the scenario already gives you a delivery number, which turns the ternary into a strong entity plus an M:N.

### B6 Baristas and managers
**(a) Answer.** Overlapping, partial.
Overlapping because Ji-woo is both a manager and a barista at once (and the scenario says "a manager may also pick up barista shifts"). Partial because head office records interviewees and unplaced trainees who are neither.
**(b) Answer.** Certification level belongs on BARISTA, not STAFF. If placed on STAFF, every interviewee and manager would carry a meaningless NULL, and the model would stop saying that certification is a barista fact. Same argument for bonus rate on MANAGER, and for the MANAGED BY relationship, which only managers take part in.
**Common wrong answer.** Disjoint, "because a person has one job." The scenario gives a counterexample on purpose. Also "total, because everyone is one or the other": the trainees and interviewees are the counterexample.

### B7 Rules table
| # | Rule | Expressible? | How, or why not |
|---|---|---|---|
| 1 | Every store carries at least one item | Yes | Minimum cardinality 1 next to ITEM on CARRIES (1..N) |
| 2 | Store price not below base price | No | A comparison between two attribute values; EER has no constraint language. Document it (or OCL in UML). |
| 3 | Mentor at the same store | No | A constraint across two relationship types (MENTORS and the barista's store), the book's "consistency across multiple relationship types" (p172). EER cannot say that two paths must agree. |
| 4 | A manager may also work barista shifts | Yes | Overlapping specialization (o) of STAFF into BARISTA and MANAGER |
| 5 | A shift cannot exist without its store | Yes | Weak entity type with identifying relationship, minimum 1 next to STORE |
| 6 | At most six shifts a week | No | A numeric limit other than 1 or N, and time-windowed (a temporal constraint). Cardinalities only express 0, 1 and N. |
| 7 | Franchisee is a person or a company, never both | Yes | Categorization (union type): FRANCHISEE as a category of PERSON and COMPANY; an instance belongs to exactly one superclass |

**Common wrong answer.** Trying to express 2 or 6 with cardinalities. Anything that compares values or counts beyond N is out of reach, and saying so clearly is the mark.

---

## Part C

### C1 Figure 1 vs Figure 2
**Answer.** Prefer Figure 2 (aggregation) for Hangang, with a stated condition.
**Why.** The scenario says suppliers deliver to stores under arrangements that have their own facts: Figure 2 gives the supplier-store pairing a place to hold contract start (and later terms, lead time, minimum order). Figure 1 cannot record a supply arrangement that has no deliveries yet, because the pairing only exists inside a DELIVERY. Figure 2 also guarantees a delivery's supplier and store agree with an approved pairing: a delivery is made under one SUPPLY, so a store cannot receive from a supplier it has no arrangement with. Figure 1 allows any supplier-store combination on a delivery.
What Figure 1 records that Figure 2 cannot: a one-off delivery from a supplier the store has no contract with (an emergency order). If Hangang does those, Figure 2 needs a SUPPLY row created on the fly, or Figure 1 is the honest model.
**Common wrong answer.** Choosing Figure 2 "because it is more advanced" or Figure 1 "because it is simpler" without tying the choice to a fact in the scenario. The marker is grading the justification.

### C2 Franchisee as one entity type with a kind attribute
**Answer.** Disagree, on this scenario.
**Why.** The franchisee is drawn from two populations that already exist elsewhere in the model with different attributes and keys: a PERSON (person number, date of birth) and a COMPANY (registration number). A single FRANCHISEE table with a kind column would either duplicate those attributes or leave half of them NULL for every row, and it could not share identity with the PERSON records head office already keeps (a staff member who becomes a franchisee would be two unrelated records). Categorization says: a franchisee is a member of the union of PERSON and COMPANY, keeps its superclass's key and attributes, and the "exactly one of the two" rule comes free. The teammate is right that it is heavier to draw; they are wrong that two values makes it unnecessary. Rule 7 in B7 is the same point.
When the teammate would be right: if franchisees were a closed list with no attributes of their own beyond a name, and never overlapped with other PERSON or COMPANY records.
**Common wrong answer.** Agreeing because "simpler is better." Simplicity that loses identity and forces NULLs is not simpler at the table level.

---

## Part D: Hangang Bike Share

### D1(a)
| # | Statement | Answer | Deciding part |
|---|---|---|---|
| 1 | One rental uses two bikes | **No** | 1..1 next to BIKE on USES: each rental uses exactly one bike |
| 2 | A station with no bikes docked | **Yes** | 0..N next to BIKE on DOCKED AT: a station may have zero bikes |
| 3 | A rider both member and casual | **No** | The d (disjoint) in the specialization circle |
| 4 | Two bikes each have a service numbered 1 | **Yes** | SERVICE is weak with partial key service number; the full key is bike ID plus service number, so number 1 repeats across bikes |
| 5 | A bike docked while out on a rental | **Cannot tell** | DOCKED AT (0..1) and USES are independent relationship types; nothing links "currently rented" to "not docked." Also there is no attribute marking a rental as in progress. |

**Common wrong answer.** On 5, answering "no, because it is docked at 0..1 stations." The 0..1 limits stations per bike, not the combination with rentals.

### D1(b) Two mismatches
1. **ENDS AT is 1..1 next to STATION**, so every rental must have an end station. The description says a rental in progress has none. Correct: 0..1 next to STATION on ENDS AT (and end time becomes optional).
2. **SERVICE has no link to a mechanic.** The description says each service record notes the mechanic. Correct: add MECHANIC (or a MECHANIC subclass of a STAFF entity type) and a relationship SERVICE 0..N PERFORMED BY 1..1 MECHANIC (the 1..1 next to MECHANIC: each service has exactly one mechanic. The 0..N next to SERVICE: a mechanic does zero or more services). Corrected 2026-10-25, the numbers used to be on the wrong sides. A third acceptable find: the description says every bike is docked when not on rental, but 0..1 allows a bike to be neither docked nor rented; the model cannot enforce "docked unless rented" (see 5 above), so note it as a documented rule.
**Common wrong answer.** Listing things that are merely missing (no address on STATION) rather than contradictions with the stated way the business works.

### D1(c) Duration
**Answer.** On RENTAL, drawn as a dashed ellipse: a derived attribute type, computed from start time and end time, which are both already on RENTAL. It is drawn dashed to say "do not store this, compute it," which prevents the stored copy drifting from the two times it depends on. It stays NULL (undefined) while the rental is in progress, consistent with the fix in (b).
**Common wrong answer.** Putting duration on CASUAL "because only casual riders pay by the minute." Billing uses it for casual riders, but the fact itself belongs to every rental.

---

## Part E

### E1(a) Mapping Figure 4
Specialization option: **option 1 (book 6.4.1, p347): a relation for STAFF and one each for BARISTA and MANAGER, with the subclass PK also the FK to STAFF**. Why: the specialization is overlapping and partial, which option 1 handles directly (p348), and both subclasses have their own relationships (MENTORS on BARISTA, MANAGED BY on MANAGER) that need a relation to point at. Option 2 (subclass relations only) is out because it only works for a total specialization, and trainees belong to no subclass. Option 3 (one STAFF relation with a discipline attribute) would work too, but MENTORS' FK could then point at a row that is not a barista.

```
STAFF       (__staff_number__, name, date_of_birth, street, city, postcode)
STAFF_PHONE (__staff_number__ FK->STAFF, __phone__)
BARISTA     (__staff_number__ FK->STAFF, cert_level, mentor_number FK->BARISTA NULL allowed)
MANAGER     (__staff_number__ FK->STAFF, bonus_rate)
STORE       (__store_code__, name, type, manager_number FK->MANAGER NOT NULL UNIQUE)
SHIFT       (__store_code__ FK->STORE, __date__, __slot__)
WORKS       (__staff_number__ FK->STAFF, __store_code__, __date__, __slot__ FK->SHIFT, hours)
ITEM        (__item_code__, name, base_price)
CARRIES     (__store_code__ FK->STORE, __item_code__ FK->ITEM, store_price)
```
Notes the marker wants to see: phone numbers to their own table (multi-valued); SHIFT PK is owner key plus partial key (weak); WORKS and CARRIES are M:N bridge tables with composite PKs and the relationship attribute on them; MANAGED BY is 1:1 so no table, the FK goes NOT NULL in the existence-dependent relation STORE (it needs exactly one manager), and UNIQUE is the SQL way to keep a manager to at most one store (the book's PK/FK mapping counts that max as lost, see E1(b)); MENTORS is 1:N unary so a nullable self-referencing FK on BARISTA.
**Common wrong answer.** Making a MANAGED_BY table (1:1 does not need one); putting store_price on ITEM (then every store charges the same); forgetting the composite FK from WORKS to SHIFT has three columns.

### E1(b) Constraints the keys cannot enforce
- **1..N next to ITEM on CARRIES** (every store carries at least one item): a minimum on the "many" side of an M:N is not enforceable by PK/FK; the diagram carries it in the min cardinality. Same for 1..N on WORKS (every shift has at least one worker).
- **0..1 next to STORE on MANAGED BY** (a manager runs at most one store): with manager_number on STORE, nothing stops one manager number appearing on two store rows. The book counts this max as lost in a 1:1 mapping (3 of 4 cardinalities kept, p329). Adding UNIQUE fixes it in SQL, so say both: lost under the book's PK/FK mapping, recoverable with UNIQUE.
- Do NOT list the o and p of the specialization. Option 1 already allows a staff member in both subclass relations (overlap) or in neither (partial), which is exactly what o and p say. What option 1 cannot enforce is d and t, and Figure 4 has neither. (Corrected 2026-10-25, this bullet used to list o and p as lost.)

### E2 Normalizing SHIFT_PAY
PK: (staff_number, store_code, shift_date, slot).
FDs:
```
staff_number -> staff_name, cert_level                       partial (depends on part of the PK)
cert_level   -> hourly_rate                                   transitive via cert_level
store_code   -> store_name                                    partial
{staff_number, store_code, shift_date, slot} -> hours         full
hours, hourly_rate -> pay                                     derived, transitive
```
Highest normal form: **1NF**. Partial dependencies on staff_number and store_code break 2NF.
Decomposition to 3NF:
```
STAFF      (__staff_number__, staff_name, cert_level FK->CERT)
CERT       (__cert_level__, hourly_rate)
STORE      (__store_code__, store_name)
WORKS      (__staff_number__ FK->STAFF, __store_code__ FK->STORE, __shift_date__, __slot__, hours)
```
pay is dropped and computed (hours times the rate reached through STAFF to CERT). Anomaly removed: changing the barista pay rate no longer means editing every shift row, and a new certification level can exist before anyone holds it.
**Common wrong answer.** Stopping at 2NF (removing the partials) and leaving hourly_rate on STAFF; it depends on cert_level, not on the staff member.

---

## Part F

**F1.** Physical data independence (1.5.1, p84): the internal data model changed, so neither the applications, the views nor the logical data model had to change. It works because the DBMS provides an interface between the logical and internal data models, so the conceptual/logical layer in the middle shields everything above it.

**F2.** Logical data independence: the conceptual/logical layer changed (a column added) and the app, which reads a view in the external layer, was minimally affected. The views act as "a protective shield" (p84), backed by an interface between the conceptual/logical and external layers. Difference from F1: F1 changes the internal layer, F2 changes the conceptual/logical layer. (Other textbooks add that logical independence is harder to achieve. Lemahieu does not say so, so do not claim it as the book's point.)

**F3.** Accuracy: a store's phone number typed with a wrong digit, or a delivered quantity entered as 200 instead of 20 (a wrong value). Do not use an out-of-date address here: the book (p243) says an obsolete address usually turns out to be a timeliness problem after root-cause analysis. Completeness: a delivery row with no invoice total. Consistency: the master menu says base price 4,500 won and a store's CARRIES row says 4,500 but the receipt system says 4,800; or the same supplier spelled two ways in two tables.

**F4.** Metadata: data about the data (table definitions, data types, constraints, views, users and privileges, statistics). Held in the DBMS catalog so that every application sees one definition, integrity rules are enforced centrally rather than re-coded in each program, and the DBMS can optimise and secure access using it. This is the file-based versus database difference from Module 1.

**F5.** Menu as JSON: a menu item is a nested, variable-shape document (sizes, options, allergens that differ by item), schema-less storage fits and is read as a whole. Sales transactions relational: fixed structure, many small writes, need ACID guarantees, joins to store, staff and item, aggregation in SQL. Structured and transactional goes relational; semi-structured and document-shaped goes NoSQL.
