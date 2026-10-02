# DADS6700 Module 4 — Conceptual Data Modeling, Part 2 (EER + UML)

Captured 2026-10-02 from Coursera Part 1 Module 4 (EER reading, UML reading + video, Week 4 Summary) and Canvas M4 Overview/Flow/Summary/Look Ahead. Textbook Ch. 3 (Lemahieu) not on file.

Canvas learning objectives: build an EER model and know its limits · UML class diagram vs EER · **advanced UML: changeability property, OCL, dependency relationship** (these three are textbook-only, not in the Coursera material).
Due M4: Disc 4 (EER for Sober) + Homework #1. Look Ahead: M5 = Quiz #2, M6 = Homework #2.

## EER = ER + 3 enhancements

### 1. Specialization / generalization ("IS A")
- **Specialization** = top-down, define subclasses of an entity type (ARTIST → SINGER, ACTOR). **Generalization** (a.k.a. abstraction) = bottom-up, the reverse.
- Subclass **inherits all** attribute types and relationship types of the superclass, and can add its own (SINGER gets music style, ACTOR gets ACTS_IN movies).
- Two independent constraints, so 4 combos:
  - **Disjointness:** *disjoint* (an entity is in at most one subclass) vs *overlap* (can be in several).
  - **Completeness:** *total* (every superclass entity must be in some subclass) vs *partial* (can be in none).
- Reading's example: ARTIST is **overlapping + partial** (an artist can be singer, actor, both, or neither).

### 2. Categorization (union type)
- A **category** = a subclass with **several possible superclasses of different entity types**. Drawn with a circle containing **"u"**.
- Category entities are a subset of the **union** of the superclasses.
- **Selective inheritance:** each entity inherits only from the superclass it actually belongs to (an ACCOUNT HOLDER that's a PERSON inherits PERSON stuff, not COMPANY stuff).
- Total ("t") vs partial ("p"). Example: ACCOUNT HOLDER from PERSON ∪ COMPANY is **partial**.
- Trap: if a categorization is **total**, you can remodel it as a plain specialization (ACCOUNT HOLDER superclass, PERSON and COMPANY subclasses).

### 3. Aggregation
- Treat entity types + the relationship between them as **one higher-level aggregate entity type**.
- Useful when the aggregate needs **its own attributes or relationships**. Example: CONSULTANT works on PROJECT → aggregate PARTICIPATION (attribute: start date) → relates (1,1) to CONTRACT; a contract covers (1,M) participations.

## UML class diagram (alternative conceptual model)
| UML | EER |
|---|---|
| Class | Entity type |
| Object | Entity |
| Variable | Attribute type |
| Variable value | Attribute |
| Method | — (no ER equivalent) |
| Association | Relationship type |
| Link | Relationship |
| Qualified association | Weak entity type |
| Specialization/generalization | same |
| Aggregation (shared / composite) | Aggregation |
| OCL | — (no ER equivalent) |

Multiplicity ↔ cardinality: `*` = 0..N · `0..1` = 0..1 · `1..*` = 1..N · `1` = 1..1. (Note UML writes multiplicity on the **far** end of the association.)

Key differences from the video:
- Classes have **variables AND methods**. Encapsulation/information hiding (access only via getters/setters), inheritance, method overloading. Variables/methods can be private/public/protected.
- **No key attribute in UML.** (Objects have their own identity.)
- Primitive types (string, integer, boolean) + user-defined types. Multi-valued and derived variables allowed; **composite variables usually decomposed**.
- Multiple associations between the same classes allowed.
- **Association class** = when the association itself has variables (and methods). Think "quantity on the purchase order" or "fee on the shared ride".
- **Navigability:** unidirectional (only one way, e.g. student → course) vs bidirectional.
- **Qualified association:** a qualifier (index key) refines the association and **reduces its multiplicity**. NBA player + position on a team. **This is how UML represents a weak entity** (classroom qualified by building).
- **Shared aggregation** (hollow diamond): loose; part can belong to several composites or none (consultant with company A, company B, or freelancing).
- **Composite aggregation / composition** (filled diamond): tight; part must belong to exactly one composite (account belongs to one bank, dies with it).
- **UML has no categorization.**
- Summary says UML is **semantically richer** than EER (methods, OCL).

## Quiz traps
- Disjoint/overlap = *how many* subclasses; total/partial = *whether at least one*. Don't mix them up.
- Weak entity ↔ qualified association (not association class).
- Categorization exists in EER only; UML can't do it.
- Specialization = top-down; generalization = bottom-up.
- OCL is UML-only and is how you'd write constraints like "max 6 passengers" (that's the classic EER limitation).
