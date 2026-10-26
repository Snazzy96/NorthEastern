# Practice Set 1: TUTOR'S WORKED KEY (Coastline Film Services, Valley Vines, Minor Hockey)

> **Not for Alex to read before attempting.** This is Claude's key for running tutor sessions. Reconciled against the professor's official key on 2026-10-26 (`official-practice-set1-solutions.pdf`), see the log at the bottom. Questions: `../midterm-practice-set1.md`. Diagrams: `diagrams/set1_*.png`.

## Read this first: the cardinality convention in this course

The number next to an entity type says **how many of THAT entity type go with ONE instance on the other side** (look-across). Proof from the course's own slides (`readings/lemahieu-ch03-slides-EER-UML.pdf`, slides 19 and 21):

- `ROOM 0..N  BELONGS TO  1..1 HOTEL` = a hotel has 0..N rooms, a room belongs to exactly one hotel.
- `EMPLOYEE 1..1  MANAGED BY  0..N PROJECT` = a project is managed by exactly one employee, an employee manages 0..N projects.

Every figure in the practice set reads the same way. For a ternary, the number next to entity X = how many X for one combination of the other two. Flag: HW1's diagrams were annotated with the opposite reading (participation), and the grader let it pass, but the exam will use the slide convention. Drill Alex on this until it is reflex: *"the number sits next to the thing being counted."*

The lecture notation only allows minimums of 0 or 1 and maximums of 1 or N. No 2..2, no 1..6. That matters for B8 and D2(c).

## Socratic question ladders (ask before showing anything)

**Part A, reading a model**
1. "Point at the 1..1 next to LOCATION. Which thing is being counted, locations or permits?" (locations, per one permit)
2. "What makes an entity weak: that it can't exist alone, or that it can't be *identified* alone?"
3. "If I gave you only a union membership number, could you find exactly one person in Coastline's records? Could you find anyone at all for an applicant?"

**Part B, building**
1. "Does Coastline ever need to say something *about* a department, or only *which* department someone is in?"
2. "Daily rate: is it a fact about the person, about the production, or about the two together? Test: can the same person have two different rates at the same time?"
3. "Table 2: if I only tell you Daniel Wong worked on Harbour Lights and Daniel Wong managed Steveston Village, do you know he managed Steveston *for Harbour Lights*?"
4. "Can Riley Chen be in both boxes at once? Can an applicant be in either box?"
5. "What do a person, a business and the City of Burnaby have in common, attribute-wise? What's the key of OWNER then?"

**Part C, taking a position**
1. "In Figure 1, could a permit be linked to Harbour Lights and to a location Harbour Lights never shoots at? Does Figure 2 allow that?"
2. "With one PERSON table and a role column, where does 'agent' go for crew members? Where does 'reports to' go for performers?"

**Part D, reading two models**
1. "Find the number next to TOUR DATE on BOOKED FOR. Which thing is being counted?"
2. "Why is TOUR DATE double-boxed? What is its full key?"
3. "In PLAYS ON, the 1..1 sits next to TEAM. Read it as: given one player and one season, how many teams?"
4. "HOSTS and PLAYS AWAY IN are two separate diamonds. Does either one know what the other one did?"

---

## Part A: Reading a model

### A1(a) The two cardinalities on COVERS

**Answer.**
- `1..1` next to LOCATION: one permit covers **exactly one** location. A permit cannot exist without a location, and it cannot span two.
- `0..N` next to PERMIT: one location is covered by **zero or more** permits. A location can be in the database before any production has a permit for it, and popular locations collect many permits over time.

**Justification.** The number sits next to the entity type being counted. Scenario support: "to film at a location, a production needs a permit from the municipality where the location sits," so a permit is tied to one location, and locations are recorded independently of permits ("each location has a location number, a name, and an address").

**Likely wrong answer.** Reading them the other way round ("a location has exactly one permit, a permit covers many locations"). Students who learned the participation convention elsewhere do this. The slide 21 hotel example settles it.

**HomeRelay.** `UNIT 0..N  LOCATED IN  1..1 PROPERTY`: a unit sits in exactly one property; a property has zero or more units.

### A1(b) Is PERMIT a weak entity type?

**Answer.** No, not as drawn in Figure 1.

**Justification.** A weak entity type is one with no key of its own, so it borrows the owner's key through an identifying relationship (slide 21). Figure 1 shows `permit number` with a solid underline (a full key), a single-bordered PERMIT box, and single-bordered diamonds on both REQUESTS and COVERS. All three say "strong." The 1..1 cardinalities toward PRODUCTION and LOCATION mean a permit *depends on* both for existence, but existence dependency is not the same as identification dependency. Total participation does not make an entity weak.

**Defensible alternative.** If permit numbers were only unique *within a municipality* (plausible in real life), then PERMIT would be weak with `permit number` as partial key and MUNICIPALITY as owner. Say that, but say Figure 1 does not show it.

**Likely wrong answer.** "Yes, because a permit cannot exist without a production." That confuses the 1 minimum (mandatory participation) with a missing key. Ask: "Can I find a specific permit if you only tell me the permit number?" If yes, it is strong.

**HomeRelay.** TICKET has its own ticket id, so it is strong even though every ticket must belong to a unit. A `MESSAGE` numbered 1, 2, 3 *within* a ticket thread would be weak.

### A2 Attribute types of a person

| Attribute type | Simple or composite | Single or multi-valued | Stored or derived | Could it be the key? Why or why not |
|---|---|---|---|---|
| Person number | Simple | Single | Stored | **Yes.** Assigned by Coastline to everyone it deals with, including applicants, so it is unique, never missing, and never changes. The only safe candidate. |
| Name | Composite (first, last) | Single | Stored | No. Two Daniel Wongs are likely in a city-wide talent pool; names also change. Not unique. |
| Date of birth | Composite (day, month, year) or simple, either is accepted | Single | Stored | No. Many people share a birthday. Unique only in combination with other attributes, and even then not guaranteed. |
| Age | Simple | Single | **Derived** (from date of birth and today's date) | No. Derived values are not stored, and age changes every year and is shared by thousands of people. |
| Phone numbers | Simple (each number) | **Multi-valued** | Stored | No. A person can have several, a household can share one, and numbers get reassigned. Multi-valued attributes cannot be keys. |
| Home address | Composite (street, city, postal code) | Single | Stored | No. Roommates and families share an address, and people move. Not unique, not stable. |
| Union membership number | Simple | Single | Stored | **No, with a reason that carries the marks.** It is unique *among union members*, but applicants and non-union people have none, so it would be null for part of PERSON. A key must exist for every instance. It could be the key of a UNION MEMBER subclass, or a secondary identifier. |

**Likely wrong answer.** Picking union membership number as a key "because it is unique." Uniqueness is necessary but not sufficient; it also has to be present for every instance.

**HomeRelay.** Tenant: tenant id is the key; phone is multi-valued; "months in unit" is derived from move-in date; a government ID number is unique but optional, same trap as the union number.

---

## Part B: Building the Coastline model

### B1 Department: attribute or entity type?

**Professor's key (2026-10-26):** his model answer keeps department as an **attribute** of CREW MEMBER (domain camera, lighting, sound), "because the scenario names departments but records nothing about them", and switches to an entity type only if Coastline needs facts about departments (head, budget, who approves hiring). He lists **entity type as also acceptable**, if you point out that the Reporting paragraph mentions heads of department. So both earn full marks; what carries the marks is naming the deciding test. Our original recommendation follows.

**Answer (our original, still accepted).** An entity type, DEPARTMENT, with CREW MEMBER `0..N  BELONGS TO  1..1` DEPARTMENT. The 1..1 next to DEPARTMENT: a crew member belongs to exactly one department. The 0..N next to CREW MEMBER: a department has 0..N crew members. (Corrected 2026-10-25, the two numbers used to sit on the wrong sides.)

**Justification.** The scenario uses departments as things in their own right, not just labels: the reporting rule is scoped "in the same department," and "heads of department" exist, which is a relationship between a department and one crew member. If department were only an attribute, "head of department" would have nowhere to live, and the same department name could be spelled three ways across crew members. Per the HW1 lesson (supervisor was marked down for being an attribute): when something is *assigned*, has its own facts, or is referred to by other rules, it is an entity.

**What would change the decision.** If Coastline confirmed that a department is only one of a fixed list of labels (camera, lighting, sound), has no attributes of its own, no head, and is never queried as a thing ("list all departments and their budgets"), then an attribute `department` on CREW MEMBER is simpler and acceptable. Conversely, if departments had budgets, contact details, or existed per production, entity is the only option.

**Likely wrong answer.** "Attribute, because the scenario says 'belong to a department, such as camera, lighting or sound,' so it's just a category." Defensible, but it must mention the head-of-department and same-department rules to earn the marks, and say what would flip it.

**HomeRelay.** Vendor trade (plumbing, electrical). As a tag it is an attribute. The moment you dispatch by trade, require trade licences, or report "tickets per trade," TRADE becomes an entity type.

### B2 Hiring (diagram `set1_b2_hiring.png`)

**Answer.** `PERSON 1..N  HIRED ON  0..N PRODUCTION`, with `daily rate`, `screen credit` and `capacity` (crew or performer) as attribute types of the relationship type. (Corrected 2026-10-26 to match the professor's key: he puts **1..N next to PERSON**, every production hires at least one person, and adds **capacity** on HIRED ON because Riley Chen is a performer on one production and crew on another. Our 0..N there is still defensible for a production in planning if you say so, but use his version.)

**Justification.**
- `0..N` next to PRODUCTION: one person is hired on zero or more productions. Zero is required by the scenario: "Coastline also keeps a record of people who have applied for work but have never been hired."
- `0..N` next to PERSON: one production hires zero or more people. Zero covers a production in planning. `1..N` is defensible if you argue a production is not recorded until someone is hired; say which you chose and why.
- `daily rate` is "agreed for that production," and `screen credit` is "the title shown for them in the credits" of that production. Neither is a fact about the person alone (the same person has different rates on different productions) nor about the production alone (different people get different rates on one production). A fact about the *pair* goes on the relationship type (slide 20, `hours` on WORKS ON).

**Likely wrong answer.** Putting `daily rate` on PERSON ("their rate"). Test with Riley Chen: stunt performer on one show, camera assistant on another, surely at different rates. One attribute on PERSON can hold only one value.

**Limitation to mention.** An M:N relationship type holds one instance per (person, production) pair, so a person hired twice on the *same* production in two roles cannot be recorded. If that mattered, HIRE would become an entity type.

**HomeRelay.** `ticket_quotes`: the quoted amount belongs to ticket × vendor, not to either alone.

### B3 Reporting structure (diagram `set1_b3_reporting.png`)

**Answer.** A unary (recursive) relationship type REPORTS TO on CREW MEMBER with two roles, *supervisor* and *subordinate*.
- `0..1` on the supervisor role: one crew member reports to **at most one** supervisor. Minimum 0 because heads of department report to no one.
- `0..N` on the subordinate role: one crew member has **zero or more** people reporting to them. Most crew have none; department heads have many.

**Justification.** Both ends are the same entity type, so roles are mandatory to tell the two lines apart (slide: degree and roles). The "except heads of department" sentence is what makes the minimum 0, not 1. "More senior" and "same department" cannot be drawn; they are documented business rules (see B8.7).

**Likely wrong answer.** `1..1` on the supervisor role, forgetting the heads. Or drawing it as two entity types (SUPERVISOR and CREW MEMBER), which breaks the fact that a supervisor is also a crew member who may report upward.

**HomeRelay.** A property manager who oversees other managers: `MANAGER reports-to MANAGER`, 0..1 above, 0..N below.

### B4 Shooting days (diagram `set1_b4_shooting_days.png`)

**Answer.** SHOOTING DAY as a **weak entity type** (double box) with partial key `day number` (solid underline, with the borrowed production key dashed), owned by PRODUCTION through the **identifying relationship** PLANS (double diamond). `1..1` next to PRODUCTION: a shooting day belongs to exactly one production. `1..N` next to SHOOTING DAY: a production has at least one shooting day (0..N if you do not want to enforce B8 rule 1; say which).

**Justification.** "Day 1, Day 2, and so on" exists in every production, so `day number` cannot identify a day on its own. The full key is production number + day number, borrowed through PLANS, which is the textbook definition of a weak entity (slide 21, ROOM inside HOTEL). Add a `date` attribute if you want the calendar date; it is not the key because two productions can shoot on the same date.

**Likely wrong answer.** A strong SHOOTING DAY with its own invented `shooting day id`. Works, but ignores the question's hint "show the key, and explain the notation you chose," which is fishing for weak entity and partial key. Also wrong: making `shooting days` a multi-valued attribute of PRODUCTION; that loses the ability to attach anything (locations, crew calls) to a day.

**HomeRelay.** Lease periods numbered within a unit (period 1, 2, 3) are weak on UNIT.

### B5(a) Three binaries instead of one ternary

**Table 3.**

| Production and location | Location and manager | Production and manager |
|---|---|---|
| (Harbour Lights, Water Street) | (Water Street, Priya Sandhu) | (Harbour Lights, Priya Sandhu) |
| (Harbour Lights, Steveston Village) | (Steveston Village, Daniel Wong) | (Harbour Lights, Daniel Wong) |
| (North Shore Mystery, Water Street) | (Water Street, Daniel Wong) | (North Shore Mystery, Daniel Wong) |
| (North Shore Mystery, Steveston Village) | (Steveston Village, Priya Sandhu) | (North Shore Mystery, Priya Sandhu) |

**Can the three binaries answer "who managed Steveston Village for Harbour Lights?"** **No.** From column 2, Steveston Village was managed by Daniel Wong *and* Priya Sandhu. From column 3, Harbour Lights employed Daniel Wong *and* Priya Sandhu as location managers. Both candidates are consistent with every pair stored, so the three tables cannot tell Daniel (the true answer) from Priya. The fact "Daniel managed Steveston *for Harbour Lights*" is a fact about three things at once, and splitting it into pairs throws it away. (Joining the three pair tables back together even produces a wrong extra row: Harbour Lights, Steveston, Priya.)

**Likely wrong answer.** "Yes, you join the three tables." The join returns both names. Have Alex do the join by hand with the four rows; it is the fastest way to make this stick.

**HomeRelay.** Landlord–vendor, vendor–unit, landlord–unit pairs cannot tell you which vendor did the job at which unit for which landlord. The work order has to hold all three.

### B5(b) The right model (diagrams `set1_b5_location_managers.png`, `set1_b5_alt_aggregation.png`)

**Answer (primary).** One **ternary relationship type** MANAGES AT among PRODUCTION, LOCATION and CREW MEMBER.
- `1..1` next to CREW MEMBER: for one (production, location) pair there is exactly one location manager. This is the scenario sentence "one crew member is the location manager for that production at that location."
- `0..N` next to LOCATION: one (production, crew member) pair can involve many locations (Daniel managed two locations for North Shore Mystery... well, one each here, but nothing stops it).
- `0..N` next to PRODUCTION: one (location, crew member) pair can recur across many productions (Priya managed Water Street for Harbour Lights and Steveston for North Shore Mystery).

**Answer (stronger alternative).** Aggregate `PRODUCTION 0..N USES 0..N LOCATION` into **SHOOT**, then `SHOOT 0..N  MANAGED BY  1..1 CREW MEMBER`. Same meaning, and SHOOT becomes reusable: Figure 2 already hangs PERMIT off it. Mention it as the version you would pick if C1 goes the aggregation way, so the model is consistent.

**Likely wrong answer.** Ternary with 0..N on all three corners. That allows two managers for the same production at the same location and loses the "one" in the scenario.

### B6 Crew members and performers as kinds of PERSON

**(a) Disjointness: overlapping (o).** Riley Chen was a stunt performer on one production and a camera assistant on another, so one person is in both subclasses. Disjoint would make Riley impossible.

**(a) Completeness: partial (p).** "Coastline also keeps a record of people who have applied for work but have never been hired." Those are PERSON instances that are neither crew nor performer, so not every person falls into a subclass.

**(b) Subclass-only attributes/relationships.** `agent` belongs to PERFORMER only; `department` (B1) and REPORTS TO (B3) belong to CREW MEMBER only. Putting `agent` on PERSON would leave it empty for every crew member and every applicant, and would let an applicant have an agent, which the scenario does not describe. Attributes and relationships go at the level where they apply to every instance.

**Likely wrong answer.** Disjoint and total, because "people are hired either as crew members or as performers." The word "either" reads as exclusive, but the Riley Chen sentence is in the question precisely to overrule that reading, and the applicants sentence kills total.

**HomeRelay.** PERSON specialized into LANDLORD and TENANT: overlapping (a landlord can rent elsewhere), partial (a vendor contact is neither).

### B7 Ownership (diagram `set1_b7_ownership.png`)

**Evaluation of the proposal.** OWNER with subclasses PERSON, BUSINESS, MUNICIPALITY is the wrong construct. Specialization means "every subclass instance *is an* OWNER and inherits OWNER's key and attributes." But a person, a business and a municipality share no common identifier (person number vs business number vs municipality name) and almost no common attributes, and PERSON already exists elsewhere in the model with its own key. Worse, specialization would say every person is an owner, which is false. The three are different kinds of thing that happen to play the same role.

**Right construct: categorization (union type).** OWNER is a **category** of PERSON, BUSINESS and MUNICIPALITY: circle with `u`, lines from each superclass to the circle, line from the circle to OWNER with the subset arc on the OWNER side. **Partial** (the letter p beside the line from the circle to OWNER, Lemahieu Fig 3.28, p180) because not every person, business or municipality owns a location. Then `LOCATION 1..N  OWNS  1..1 OWNER`: a location has exactly one owner, and every owner owns **at least one** location. (Corrected 2026-10-26 to the professor's key, which has 1..N next to LOCATION. That's logical: OWNER only contains the persons, businesses and municipalities that own something, so an owner with zero locations isn't an owner.) His key also accepts three separate relationship types to LOCATION, as long as you say that cannot ensure exactly one owner. Note MUNICIPALITY is needed as an entity type anyway because it issues permits.

**Likely wrong answer.** Three optional relationship types from LOCATION (OWNED BY PERSON 0..1, OWNED BY BUSINESS 0..1, OWNED BY MUNICIPALITY 0..1). Works but cannot force "exactly one of the three," so a location could have no owner or two. Say why the category is better.

**HomeRelay.** The payer on a work order is a LANDLORD or a TENANT: PAYER as a category.

### B8 Which rules can an EER diagram express?

| # | Rule | Can it be expressed? | How, or why not |
|---|---|---|---|
| 1 | Every production has at least one shooting day | **Yes** | Minimum cardinality 1: `1..N` next to SHOOTING DAY on PLANS (B4). |
| 2 | A permit's end date must be on or after its start date | **No** | A comparison between two dates of one entity. The book calls this kind of rule a **temporal constraint** (Sober: pick-up must precede drop-off, p211), and EER cannot model temporal constraints. Document it, or use OCL on a UML diagram. |
| 3 | The location manager must be a crew member hired on that production | **No, not directly** | It links two different relationship types (MANAGES AT and HIRED ON). EER cannot constrain one relationship by another (the book's "consistency across multiple relationship types", p172). Closest: aggregate HIRED ON into HIRE and make the location manager a relationship from SHOOT to HIRE instead of to CREW MEMBER; then the manager is by construction a hire on some production, though still not necessarily *that* production without a further rule. |
| 4 | A person can be crew on one production and performer on another | **Yes** | Overlapping specialization (`o` in the circle) of PERSON into CREW MEMBER and PERFORMER (B6). |
| 5 | Permit requested at least ten business days before the first shooting day at that location | **No** | Arithmetic on dates across two entity types plus a business calendar. Far outside EER. Business rule, application logic, or OCL. |
| 6 | A shooting day cannot exist without its production | **Yes** | Weak entity type with identifying relationship (B4), or more minimally, `1..1` next to PRODUCTION on PLANS (existence dependency). Either is accepted; the weak entity is the stronger statement because it also says the day is *identified* by its production. |
| 7 | A crew member must report to someone in the same department | **No** | A constraint that two participants of one relationship instance agree on an attribute value. EER cannot compare attributes of related instances. Documented business rule. Making DEPARTMENT an entity type does not fix it either. |

**Likely wrong answers.** Rule 6 as "No" (students think "cannot exist without" is always a business rule). Rule 3 as "Yes, 1..1 cardinality" (cardinality counts instances; it cannot say *which* instances).

**Grading lesson.** The Disc 4 grader docked points for rules that were "documented, not modeled." For rules 1, 4 and 6, *draw* the construct. Only 2, 3, 5 and 7 go to documentation, and say why in one line each.

---

## Part C: Taking a position

### C1 Figure 1 vs Figure 2 (diagram `set1_c1_choice.png`)

**Recommended position: Figure 2 (aggregation).**

**Justification.**
1. A permit is for a production *at* a location. Figure 1 records "permit P is for production X" and "permit P covers location L" as two unrelated facts, so nothing stops a permit from naming a production and a location that never shoot together. Figure 2 ties the permit to the (production, location) pair as one unit, SHOOT.
2. Figure 2 enforces `1..N` next to PERMIT: a shoot has at least one permit, which is exactly the scenario rule "to film at a location, a production needs a permit." Figure 1 cannot express that a production filming at a location must hold a permit for it, because it never records the filming itself.
3. SHOOT is reusable: the location manager (B5), shooting-day schedules and crew call sheets all hang naturally off "this production at this location."
4. Cost: aggregation is one more construct for the reader to know, and relational mapping of an aggregation is slightly more work (a SHOOT table with a composite key). Worth it here.

**The defensible case for Figure 1.** Simpler, no aggregation, and if Coastline's real rule is "permits are per production and per location, independently" (for example a blanket city permit for a production regardless of location), Figure 2 over-constrains. State the assumption either way; the marks are for the reasoning.

**Likely wrong answer.** Picking Figure 2 "because it is more advanced." The professor said more than one answer can be defensible and no justification scores zero.

**HomeRelay.** A vendor's insurance certificate is per vendor; a work order is per (ticket, vendor). The second is the aggregation case.

### C2 Specialization vs a role attribute on PERSON

**Position: disagree.** A role attribute cannot do the same job.

**Justification, from the scenario.**
1. **Subclass-specific attributes.** `agent` applies only to performers, `department` only to crew. On one PERSON, those are null for everyone else, and nothing stops an applicant from having an agent. Specialization places each attribute where it is always valid.
2. **Subclass-specific relationships.** REPORTS TO must connect crew members to crew members. With a single PERSON, a performer could report to an applicant.
3. **Overlap.** Riley Chen is both. A single-valued `role` cannot hold two values; a multi-valued `role` can, but then the attribute-level nulls in point 1 get worse.
4. **Partial coverage.** Applicants are neither. `role` would need a third value "none," which is a flag pretending to be a category.

**Concede the point that is true.** If the *only* difference between crew and performers were the label, with no distinct attributes or relationships, a role attribute would indeed be simpler and specialization would be over-modeling. The scenario gives two distinct attributes and one distinct relationship, so it is not that case.

**HomeRelay.** USER with `role in {landlord, tenant, vendor}` versus three subclasses: the moment landlords get bank details and vendors get trade licences, the attribute version fills with nulls.

---

## Part D: Two more models to read

### D1 Valley Vines Tours

**(a) Table 5.**

| # | Statement | Yes, no, or cannot tell | The part of the diagram that decides it |
|---|---|---|---|
| 1 | One booking covers two different tour dates | **No** | `1..1` next to TOUR DATE on BOOKED FOR: one booking is for exactly one tour date. |
| 2 | A tour exists with no tour dates scheduled yet | **Yes** | `0..N` next to TOUR DATE on SCHEDULED: one tour has zero or more tour dates. |
| 3 | Two different tours each have a tour date on 12 August | **Yes** | TOUR DATE is weak (double box) with partial key `date` and identifying relationship SCHEDULED, so its full key is tour code + date. The same date under two different tours gives two different keys. |
| 4 | A customer is recorded as both an individual and a company | **No** | The `d` (disjoint) in the specialization circle under CUSTOMER. |
| 5 | A winery is in the database although no tour visits it | **Yes** | `0..N` next to TOUR on VISITS: one winery is visited by zero or more tours. (The `1..N` next to WINERY says a tour visits at least one winery, which is the other direction.) |

**(b) Two mismatches and fixes** (diagram `set1_d1_corrected.png`).
1. **LEADS.** `1..1` next to TOUR DATE means one guide leads exactly one tour date. Scenario: "guides lead many tour dates over a season." Fix: `0..N` next to TOUR DATE (a guide leads zero or more dates; zero covers a new guide). Keep `1..1` next to GUIDE (each tour date has exactly one guide), which matches "each tour date is led by one guide."
2. **`tasting fee` hangs off WINERY.** In the PDF figure the tasting fee ellipse is attached to WINERY, not to VISITS. The scenario says "each tour negotiates its own tasting fee with every winery it visits", so the fee is a fact about the (tour, winery) pair. On WINERY, one winery could only have one fee for every tour. Fix: move tasting fee onto the VISITS diamond, next to stop order.

   (Corrected 2026-10-25. This key used to call `tour code` on TOUR DATE a redundant derived attribute. Look again at the PDF: it is a plain ellipse with a DASHED underline, which is exactly how Lemahieu draws the owner's key borrowed onto a weak entity (p165) and how the professor's Wk4 slide 3 draws OrderID on the order line. GOAL in Figure 4 shows `game number` the same way. It is correct notation, not a mismatch. Our text transcription `../midterm-practice-set1.md` also put tasting fee on VISITS, now fixed.)

Other defensible findings if Alex spots them: `price` on TOUR assumes every date of a tour has the same price (the scenario is silent, so "cannot tell," not a mismatch). Good check question: "Where should tasting fee live, and why is WINERY wrong?"

**(c) Age for the 65+ discount.** A **derived attribute** (dashed oval) named `age` on **INDIVIDUAL**, computed from `date of birth`. Not on CUSTOMER: a corporate customer has no age, so it would be null for half the superclass. Not stored: it changes daily and would drift from the birth date.

**Likely wrong answer.** Stored `age` on CUSTOMER. Two errors in one: wrong level, and a derived value stored.

**HomeRelay.** `months_in_unit` is derived on TENANCY, not stored, and not on PERSON.

### D2 Coast Minor Hockey League

**(a) The three cardinalities on PLAYS ON** (read each number against the other two).
- `1..1` next to TEAM: for one player in one season, exactly one team. **This is the one that enforces "a player plays for exactly one team in a season."**
- `1..N` next to PLAYER: for one team in one season, at least one player (a team cannot be fielded empty).
- `1..N` next to SEASON: for one player on one team, at least one season (the pairing only exists if it happened in some season).

**Likely wrong answer.** Pointing at `1..N` next to PLAYER, reading it as "a player plays on at least one team." Counting the wrong thing. Drill: the number sits next to the thing being counted.

**(b) Can a team play itself?** **Yes, she is right.** HOSTS and PLAYS AWAY IN are two independent relationship types. Each says a game has exactly one home team and exactly one away team, but nothing says those two teams differ. The same TEAM instance can be linked to one GAME through both. **No ER or EER construct prevents it**: it is a constraint *across* two relationship types ("the home team is not the away team"), and EER has no cross-relationship constraints (same family as B8 rules 3 and 7). Document it as a business rule; in UML you would write an OCL constraint on Game: `self.home <> self.away`.

**Partial credit trap.** Merging HOSTS and PLAYS AWAY IN into one relationship type PLAYS IN with cardinality 2..2. That loses which team was home, and 2..2 is not legal in the lecture notation anyway.

**(c) Exactly two referees.** **No**, Figure 4 cannot express it. The notation allows minimum 0 or 1 and maximum 1 or N only, so there is no "2..2." The current `1..N` next to REFEREE says a game has at least one referee, which is as close as one relationship type gets; its cost is that it also allows one or seven. The other way to get closer is two relationship types, HEAD REFEREE (`1..1`) and SECOND REFEREE (`1..1`), each from GAME to REFEREE; that forces exactly two but costs you artificial roles the league does not use, nothing stops the same person filling both, and it does not scale if the rule changes to three. (If the examiner's notation allowed arbitrary min..max, `2..2` next to REFEREE would do it; say that in one line.)

**(d) Which player scored each goal** (diagram `set1_d2d_scoring.png`). Add `GOAL 0..N  SCORED BY  1..1 PLAYER`. `1..1` next to PLAYER: every goal is scored by exactly one player (own goals are credited to a player too). `0..N` next to GOAL: a player scores zero or more goals. GOAL stays weak on GAME through SCORED IN, unchanged.

**Stronger version worth saying.** The scorer should be the player *as a member of a team in a season*, otherwise a goal could be credited to a player who was not on either team that game. Aggregate PLAYS ON into ROSTER SPOT and relate GOAL to that instead of to PLAYER. Mention it; do not necessarily draw it under time pressure.

**HomeRelay.** A message in a ticket thread is sent by exactly one user, and should really be sent by a user *in their role on that ticket*, which is the same aggregation argument.

---

## Reconciliation log

- 2026-10-25: audited against the textbook PDF and the professor's slides, see `AUDIT-2026-10-25.md` (B1 cardinality sides, B7 partial notation, B8 rule 2 wording, D1(b) second mismatch).
- Professor's key received: 2026-10-26 (`official-practice-set1-solutions.pdf`, "Whiteboard Exercise 3, Sample Solutions", 9 pages, marks per question).
- Matched on every yes/no and every construct: A1, A2, B3, B4, B5, B6, B8 (all 7 rows), C1 (Figure 2), C2 (disagree), D1 (a)(b)(c), D2 (a) to (d).
- Differences, now fixed above: **B1** his model answer is attribute (entity also accepted); **B2** 1..N next to PERSON and a `capacity` attribute on HIRED ON; **B7** 1..N next to LOCATION.
- Wording to borrow from his key: B8 rule 2 "it compares two attribute values, and the ER model does not show domains or value rules"; rules 3 and 7 "a consistency rule across parts of the model"; D2(b) "it would have to be enforced later, in the database or the application".
- His key states the cardinality convention in one line, matching ours: "the number next to an entity type says how many of that entity type relate to one instance at the other end of the line."
