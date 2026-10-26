# ER / EER / UML cheatsheet (Lemahieu notation, as used in DADS 6700)

Everything here is from Lemahieu, vanden Broucke and Baesens (2018), chapter 3, plus the Coursera Module 3 and 4 lessons. Checked line by line against the book on 2026-10-25 (see `AUDIT-2026-10-25.md`), page numbers are PDF pages. Every concept gets a HomeRelay example because that is the model you already know in your gut. Diagrams referenced as (a) through (i) are in `diagrams/`.

The whole chapter is about one thing: drawing the structure of the data so that a database can be built from it later. Entity types are the nouns, relationship types are the verbs, attributes are the facts you store about each. Everything else is detail on top of that.

---

## 1. Entity types

**Entity type** = a kind of thing you keep records about. Rectangle. TENANT, UNIT, TICKET, VENDOR. An **entity** is one instance: tenant 4471. In Power Query terms, an entity type is a table, an entity is a row.

**Weak entity type** = a thing that cannot be identified on its own. It borrows part of its key from an owner. Double rectangle, connected to the owner through an **identifying relationship type** (double diamond). Each weak entity has exactly one owner, and in this course's look-across notation that **1..1 is drawn next to the OWNER** (read: each unit has 1..1 property). Diagram (b).

HomeRelay: UNIT is weak under PROPERTY. "Unit 2B" exists in a hundred buildings. UnitNumber only means something once you know which property. So UnitNumber is a **partial key** (solid underline), PropertyID is copied onto UNIT with a **dashed** underline (borrowed from PROPERTY), and the full key is PropertyID plus UnitNumber. (Course notation per professor's Wk4 slide 3: partial key = SOLID underline; the owner's key copied onto the weak entity = DASHED underline, "borrowed from". Corrected 2026-10-21.)

Same pattern in the practice set: TOUR DATE is weak under TOUR (date alone does not identify a tour date, two tours can both run on 12 August), GOAL is weak under GAME (goals are numbered within a game).

**Weak versus just existence dependent.** These get confused. An entity is existence dependent if it cannot exist without another one. Weak means it also cannot be *identified* without the other one. Every weak entity is existence dependent, but not the other way around. A MESSAGE in HomeRelay cannot exist without its TICKET (existence dependent) AND its sequence number only makes sense inside that ticket (weak). An INVOICE cannot exist without its VENDOR (existence dependent) but InvoiceNo identifies it on its own, so it is NOT weak. The test: does it have a key of its own? If yes, not weak, even if it is dependent.

Practice set A1(b): PERMIT has its own permit number, so it is not weak, even though it is 1..1 to a production and 1..1 to a location.

---

## 2. Attribute types

Ellipses hanging off an entity or a relationship. Diagram (a).

| Kind | Notation | Meaning | HomeRelay |
|---|---|---|---|
| Simple (atomic) | plain ellipse | one value, no parts | Rent, Bedrooms |
| Composite | ellipse with sub-ellipses | made of parts you might query separately | Name = FirstName + LastName; Address = Street + City + Postcode |
| Single-valued | plain | one value per entity | BirthDate |
| Multi-valued | double ellipse | several values per entity | PhoneNumbers (a tenant has a mobile and a work number) |
| Stored | plain | you type it in | BirthDate |
| Derived | dashed ellipse | computed from other data | Age (from BirthDate), OpenTicketCount (from the tickets) |
| Key | underlined | uniquely identifies the entity | TenantID |
| Partial key | SOLID underline; the borrowed owner key on the weak entity gets the DASHED underline | identifies only within the owner | UnitNumber inside a PROPERTY |

Rules of thumb for the "could it be the key?" column (practice set A2, the column that "carries the most weight"):
- A key must be **unique** for every entity, **always present** (never null), and ideally **stable** (does not change).
- Name fails on uniqueness (two Priya Sandhus).
- Date of birth fails on uniqueness.
- Age fails twice: not unique AND derived, it changes every year.
- Phone numbers fail because they are multi-valued (a key must be one value), they change, and people share phones.
- Home address fails because it changes and roommates share one.
- Union membership number: unique when present, but NOT every person has one (the scenario says "union members also have"), so it can be null. That kills it as the key. It is at best a candidate key for the UNION MEMBER subset.
- Person number: unique, always present, never changes, assigned by the organisation for exactly this purpose. That is the key.

**Candidate key** = any attribute (or combination) that could serve as the key. **Primary key** = the candidate you pick. Email on TENANT is a candidate (unique) but a poor primary key (changes, may be missing), so TenantID wins.

---

## 3. Relationship types

Diamond. Connects two or more entity types. A **relationship** is one instance: tenant 4471 opened ticket 9002.

**Degree** = how many entity types take part.
- **Unary / recursive**: the same entity type on both ends. Write the **roles** on the two lines, or nobody can read it. (The book defines roles as the directions you can read any relationship type in, and names them even on binaries, like supprod and prodsup in Fig 3.9, p159. On a unary one they are the only way to tell the two lines apart, so never skip them there.) Diagram (c): TICKET reopens TICKET, roles "original" and "follow-up". Practice set B3: CREW MEMBER reports to CREW MEMBER, roles "reports to" and "supervises".
- **Binary**: two entity types. Most of them. Diagram (d).
- **Ternary**: three entity types in ONE relationship. Diagram (e). Practice set B5(b): location manager = (PRODUCTION, LOCATION, CREW MEMBER). The hockey model's PLAYS ON = (PLAYER, SEASON, TEAM).

**Attributes on a relationship.** If a fact describes the *pair* (or triple), not either entity alone, it goes on the diamond. Diagram (d): Preferred and Since describe this landlord's relationship with this vendor. Practice set B2: daily rate and screen credit describe this person on this production, not the person in general (their rate differs per production), so they go on HIRED, not on PERSON. The hockey model's jersey number sits on PLAYS ON because it is per player per team per season.

---

## 4. Cardinalities: how to read one (where you fumble)

> **HOW TO READ A CARDINALITY (look-across, the course convention)**
>
> The min..max written next to entity X answers: **"each [other entity] has how many X?"**
>
> Sentence template: **each [other entity] has [min..max] [this entity].**
>
> Slide 21 of the Chapter 3 deck draws `ROOM 0..N BELONGS TO 1..1 HOTEL`.
> - The `1..1` is next to HOTEL, so: **each room has exactly one hotel.**
> - The `0..N` is next to ROOM, so: **each hotel has zero to many rooms.**
>
> You read the number next to X by looking ACROSS from the other side. Thumb over X's own box, look at the other entity, and ask "how many X does one of those have?" The answer is the number sitting next to X.

This is the single most-tested mechanic on the exam, and the one HW1 got backwards (the grader let it slide; the midterm will not). Lemahieu's text describes the same idea in words, and the course slides and every figure in the practice set use this placement.

For LANDLORD 1..N WORKS_WITH 0..N VENDOR (diagram (d)):
- The 0..N next to VENDOR: each landlord has 0 to many vendors. A new landlord has none yet.
- The 1..N next to LANDLORD: each vendor has 1 to many landlords. A vendor is only in HomeRelay because a landlord added them, and several landlords can share one.

Practice set A1(a), COVERS. Figure 1 draws PERMIT 0..N COVERS 1..1 LOCATION, with 0..N beside PERMIT and 1..1 beside LOCATION. Template: the 1..1 next to LOCATION means **each permit has exactly one location**. The 0..N next to PERMIT means **each location has zero to many permits**. Check against the scenario: a permit is for the municipality where the location sits, so one location per permit; a location nobody has filmed at yet has no permits. The figure is consistent. Your answer is those two sentences plus the scenario check.

Min = **participation**. Min 1 means mandatory: the thing on the other side cannot exist without one of these. Min 0 means optional. The book's words (3.2.4.2, p161, same as the professor's Wk3 slide 25): min 0 = **partial participation**, min 1 = **total participation or existence dependency**. Max is only ever 1 or N.
Max = the **1:1 / 1:N / M:N** shape. Max 1 on both sides = one-to-one. Max 1 on one side, N on the other = one-to-many. N on both = many-to-many.

**Weak entity check:** the 1..1 sits next to the owner (each unit has exactly one property), and the N sits next to the weak entity (each property has 1..N units).

**UML uses the same placement.** Multiplicities in a class diagram are written at the far end, which is exactly where the look-across EER number sits. So an EER `0..N` next to VENDOR becomes a `*` next to Vendor in UML, both read as "each landlord has many vendors". Diagram (i) shows the same model both ways; the numbers sit in the same places. If a question gives you one notation and asks for the other, the numbers stay put, only the symbols change (N becomes *).

**Ternary cardinalities** read the same way, but "the other side" is now the *pair* of the other two. In the hockey model PLAYS ON = (PLAYER, SEASON, TEAM):
- TEAM 1..1: each (player, season) pair has exactly one team. That is the rule "a player plays for exactly one team each season". Practice set D2(a) asks which of the three enforces it: this one.
- PLAYER 1..N: each (season, team) pair has one or more players. A team's roster in a season is not empty.
- SEASON 1..N: each (player, team) pair has one or more seasons. If a player is on a team at all, it is for at least one season.
Cover two boxes, ask how many of the third one pair has.

---

## 5. Specialization (EER)

A superclass splits into subclasses that inherit everything from the superclass and add their own attributes or relationships. Circle on the line with **d** (disjoint) or **o** (overlapping). The letter **t** (total) or **p** (partial) sits beside the line from the superclass to the circle, and each subclass line gets a subset arc. Lemahieu Figs 3.24 and 3.25 (p177) draw exactly this. No double lines in this book, that is Elmasri's style. Diagram (f).

- **Disjoint**: an entity is in at most ONE subclass. **Overlapping**: it can be in several.
- **Total**: every superclass entity is in at least one subclass. **Partial**: some are in none.

HomeRelay: PERSON specializes into LANDLORD, TENANT, VENDOR_CONTACT. Overlapping (a landlord who rents an apartment elsewhere is also a tenant; a vendor's owner could be a landlord) and partial (an applicant who has not signed anything yet is a person in no subclass). TICKET into REPAIR and INSPECTION: disjoint and total.

Practice set B6: Riley Chen was a performer on one production and a camera assistant on another. That one sentence forces **overlapping**. "Coastline also keeps a record of people who have applied for work but have never been hired" forces **partial**. Both answers are in the scenario text; the question is whether you can find them.

**Why specialize instead of a role attribute** (practice set C2): a role attribute on PERSON cannot carry subclass-only attributes (department, agent) without leaving them null for everyone else, cannot attach subclass-only relationships (REPORTS_TO only makes sense for crew), and cannot express overlapping (one role value per person). Specialization does all three. The cost is more boxes. You say "I disagree, and here are the three things the role attribute loses".

When you DO use an attribute: when the kinds have no attributes or relationships of their own. Production type (feature film / series / commercial) is just a label, so it stays an attribute of PRODUCTION.

---

## 6. Categorization (union type)

The reverse shape: ONE subclass that draws from SEVERAL unrelated superclasses. Circle with **u**. Diagram (g). The superclasses have different keys, so the category gets a surrogate key of its own. Total or partial is the letter t or p beside the line from the circle to the category, which also carries the subset arc (Fig 3.28, p180). Inheritance is **selective**: each member inherits only from the superclass it actually belongs to. The professor's Wk5 point: a **total** categorization can be redrawn as a total, disjoint specialization with the category as superclass, a **partial** one cannot.

HomeRelay: PAYER is a PERSON or a COMPANY. Practice set B7: OWNER of a location is a PERSON, a BUSINESS, or a MUNICIPALITY. The colleague's proposal (OWNER with those as subclasses) is specialization, which would say every person IS an owner, every business IS an owner, and that they share one key. Wrong. A location owner is either a person or a business or a municipality that already exists for other reasons. That is categorization: OWNER is a category of those three. Partial, because most people are not owners.

Test to tell them apart: do the superclasses share a key and attributes? Specialization. Are they different things that only happen to play the same role here? Categorization.

---

## 7. Aggregation

Treat a relationship (plus its entities) as an entity so something else can relate to it. Draw a box around the relationship. Diagram (h). Practice set C1, Figure 2: SHOOT = (PRODUCTION shoots at LOCATION) boxed, and PERMIT is issued for a SHOOT.

HomeRelay: WORK_ORDER = (TICKET dispatched to VENDOR), and INVOICE is billed against the work order. Without aggregation the invoice relates to a ticket and separately to a vendor, and nothing in the model ties the two together: the invoice could point at a vendor who never touched that ticket.

That is the argument for Figure 2 in C1: permits are for a production at a location, so Figure 1 cannot stop a permit from being linked to a location where that production never shoots. Figure 2 makes the (production, location) pair exist first, then issues permits against it. The cost: it is more to draw and to explain, and if Coastline ever issues a permit before deciding which production will use it, Figure 2 cannot store that permit.

---

## 8. What EER CANNOT express (practice set B8, D1(b), D2(b)(c))

EER can say: which things exist, what facts they carry, how they connect, min/max counts of connections, which kinds of a thing exist and whether they overlap, and which things cannot exist alone. It cannot say the four families the book lists (3.2.8, p172, repeated for EER on p184 and in the Sober case on p211): **temporal constraints**, **consistency across multiple relationship types**, **domains**, and **functions**. Learn those four names, they are the vocabulary the marker wants. The rows below are examples of each.

| Rule | Why not | What you do instead |
|---|---|---|
| End date must be on or after start date | **Temporal**, in the book's terms: Sober's "pick-up-date-time should always precede the drop-off-date-time" is its own example of a temporal constraint (p211). EER only names attributes. | Document it, or in UML write an OCL constraint. |
| Permit must be requested 10 business days before the first shooting day | Cross-entity, temporal, computed. | Document it. |
| Location manager must be a crew member hired on that production | A rule that links two different relationship types (HIRED and MANAGES). EER cardinalities only count, they do not compare. | Document it, or restructure so the rule becomes a cardinality (e.g., manager chosen from the HIRING aggregate). |
| Reports-to must stay within the same department | Compares an attribute across the two ends of a recursive relationship. | Document; OCL `self.department = self.supervisor.department`. |
| Exactly two referees per game | CANNOT be drawn. The course notation only allows minimum 0 or 1 and maximum 1 or N (slide 18, professor's Week 4 session), so there is no 2..2. Best you can draw is 1..N next to REFEREE; the "exactly two" goes in a written note. (Corrected 2026-10-21; this row used to say 2..2 was legal.) | Say "no, min is 0 or 1 and max is 1 or N", then document the rule. |
| A team cannot play itself | HOSTS and PLAYS AWAY IN are two separate relationship types; nothing in EER stops the same team appearing in both for one game. | Document; OCL `self.homeTeam <> self.awayTeam`. |
| Domain / value constraints (rent > 0, status in {open, closed}) | EER has no domains. | Document. |
| Derived attribute formulas | EER marks Age as derived but not how. | Document. |
| Functions (an employee's salary, top 5 customers) | The book's fourth family: EER has no methods (p172). | UML methods, like Sober's CalcDuration (p212). |

Things EER CAN express that look like rules: "every production has at least one shooting day" = 1..N written next to SHOOTING DAY (each production has 1..N shooting days). "A shooting day cannot exist without its production" = weak entity with identifying relationship. "A person can be crew on one production and performer on another" = overlapping specialization. The grader's trap from Discussion 4: if a rule CAN be drawn, draw it. "Documented outside the diagram" only earns credit for rules that truly cannot be drawn.

---

## 9. UML class diagrams (Module 4)

Same ideas, different drawing, and the exam may ask you to translate.

| EER | UML |
|---|---|
| Entity type | Class (box with name / attributes / methods) |
| Attribute | Attribute line `- rent: Decimal` (with a type; `-` means private) |
| Multi-valued attribute | A multiplicity on the variable: `email: String[0..4]` or `email: String[*]` (p191), or an aggregation |
| Derived attribute | A forward slash in front: `/age` (p191) |
| Composite attribute | Decompose into parts, or define a new domain like `Address_Domain` (p191) |
| Key | No keys in UML. Every object gets an immutable object identifier (OID), and uniqueness of a variable is forced with OCL if needed (p190). |
| Relationship type / relationship | Association (line), optionally named / link |
| Cardinality min..max (look-across, next to the entity being counted) | Multiplicity at the far end (`1`, `*`, `0..1`, `1..*`), same placement, N becomes * |
| Relationship attributes | **Association class** hung off the line with a dashed tie. Diagram (i). |
| Weak entity | **Qualified association**: small box with the partial key on the owner's end, `Property[unitNumber] -> 0..1 Unit`. Book Fig 3.37 (p197): a hotel plus a room number gives **0..1** room, and a room belongs to exactly **1** hotel. Table 3.2 pairs the weak entity type with the qualified association only. |
| (kit extra, not a Table 3.2 row) part dies with the whole | **Composition** (filled diamond on the whole's end): a part belongs to at most one composite (max 1, min 0 or 1) and is removed with it. **Shared aggregation** (hollow diamond): a part can belong to several wholes or none and survives deletion (3.4.7, p199). |
| Specialization | Hollow triangle with the characteristics written next to it in braces, book style `{partial; overlap}` or `{total; disjoint}` (Fig 3.38, p198) |
| Aggregation | Table 3.2 (p206) pairs EER aggregation with UML aggregation (composite/shared). See the warning below. |
| (nothing) | Access modifiers: `-` private, `+` public, `#` protected (the class and its subclasses). Changeability: default, addOnly, frozen. Dependency: a dashed line with an arrow, a "using" relationship (p205). |
| Ternary | n-ary diamond, or (what people really do) a class with three associations |
| Rules EER cannot hold | **OCL** invariant: `context Lease inv: self.endDate >= self.startDate` |

Watch the word collision: UML "aggregation" (hollow or filled diamond, part-of) is drawn nothing like EER aggregation (a box around a relationship). The book still lists them as counterparts in Table 3.2 (p206) and opens 3.4.7 with "Similar to EER, aggregation represents a composite to part relationship". So on a matching question ("UML counterpart of EER aggregation?") answer aggregation (shared or composite). On a drawing question, check which notation you are in.

---

## 10. Ten traps the grader looks for

Built from the HW1 and Discussion 4 feedback (97 and 97, every lost point was one of these):

1. **A thing that is appointed, assigned, or changes over time is an entity, not an attribute.** HW1 lost a point for "supervisor" as an attribute of PHARMACY. Supervisor is a person, with a start date, who gets replaced. Entity plus relationship. Practice set B1 (department) is the same question, but note the professor's key (2026-10-26): his model answer keeps department as an attribute because the scenario records nothing about departments, and accepts entity if you cite the heads of department. The test he grades: does the business need to record facts *about* it? Name that test and either answer scores.
2. **If a rule CAN be modelled, model it.** Discussion 4 lost two points for "the tree rule is only documented, not modelled". A min of 1, a weak entity, a disjoint/total flag, a derived attribute: use the construct. Documentation is the last resort, and you say why the diagram cannot hold it.
3. **Ternary versus three binaries.** If the fact is about a triple, three binaries lose it (practice set B5, diagram (e)). Show the lost information with actual rows, that is what the question asks for.
4. **Relationship attributes go on the diamond**, not on either entity. Daily rate per production: on HIRED. Jersey number: on PLAYS ON. Tasting fee: on VISITS.
5. **Weak is about identification, not just dependence.** Own key = not weak. See section 1.
6. **Role attribute versus specialization.** Subclass-only attributes, subclass-only relationships, or overlapping roles = specialize. A plain label = attribute.
7. **Read the cardinality by looking across.** The number next to X = how many X each entity on the other side has. "Each room has 1..1 hotel" is the 1..1 next to HOTEL. Write the sentence out before you trust your reading. HW1 had this backwards.
8. **Every rule needs a justification from the scenario text.** The practice set says it out loud: no justification, no marks. Quote the sentence that forces your choice ("the scenario says Riley Chen was both, so overlapping").
9. **Name roles on recursive relationships** and name every relationship type with a verb. An unnamed diamond between CREW MEMBER and CREW MEMBER is unreadable.
10. **Say what the model cannot do.** Every build question gets a short limitations list: the rules EER cannot express, and the one assumption you made. HW1 earned clarity marks for this; the practice set asks for it in B8, D1(b), D2(b)(c).

Bonus: on written homework, add a plain Reference list (Lemahieu et al., 2018) once at the end. Not an AI line, just the reference.


## Quiz-key traps (from graded Canvas quizzes)
- **Quiz #2 Q3 (2026-10-13):** the correct answer was "In an aggregation, the aggregate can have its own attribute types and relationship types," which matches the book. Multiple superclasses ARE allowed (specialization lattice / shared subclass), and domains are NOT drawn in an ER diagram. The point was lost to a broken answer option: "Domains ... displayed in an" and "ER model" rendered as two separate bubbles, so the aggregation option was the 4th bubble, not the 3rd. On the exam, pick by the full text of the option, never by letter.
- **Quiz #2 Q5 pattern:** read the diagram, not the wording. An underlined attribute is the key. Check which subclass the relationship actually attaches to (only COMMERCIAL FLIGHT had customers, not PRIVATE FLIGHT).

---

## Reference
Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). *Principles of database management: The practical guide to storing, managing and analyzing big and small data.* Cambridge University Press. Chapter 3.
