# Practice Exam B: 60 multiple-choice questions, Modules 1 to 8 (Q59 and Q60 are SQL: SKIP for the midterm, score out of 58)

Timed run: 60 minutes, closed book. Cardinalities read look-across (the number next to an entity type says how many of that entity type one instance on the other side relates to). Answer key with a one-line why at the bottom. Coverage: M1 x10, M2 x8, M3 x10, M4 x14, M5 x6, M6 x6, M7 x4, M8 x2 (skip, the midterm has no SQL). Audited against the textbook 2026-10-25: Q13, Q46 and Q47 were replaced because they were not in the book.

---

## Module 1: Fundamentals (Q1 to Q10)

**1.** A landlord's spreadsheet of tenants is copied by three staff who each edit their own version. The resulting mismatches are an example of
A. referential integrity
B. data redundancy and inconsistency
C. physical data independence
D. a data lake

**2.** Which is the best description of a DBMS?
A. A collection of related data files
B. Software that defines, creates, stores and manages a database and controls access to it
C. A SQL query interpreter
D. A hard-drive partition reserved for tables

**3.** In the file-based approach, the structure of the data is embedded in
A. the catalog
B. each application program
C. the external schema
D. the DBMS kernel

**4.** The three-layer architecture (the book's name, some books say three-schema), from the user inward, is
A. internal, conceptual, external
B. external, conceptual/logical, internal
C. logical, physical, operational
D. view, table, index

**5.** Changing from a B-tree index to a hash index on TICKET without touching any application illustrates
A. logical data independence
B. physical data independence
C. schema evolution
D. normalization

**6.** Metadata is best described as
A. data collected from the web
B. a backup copy of the database
C. data about the data, stored in the catalog
D. the external views of a database

**7.** Which is NOT an advantage of the database approach over file-based systems?
A. Enforcing integrity rules in one place
B. Concurrency control for multiple users
C. Every application keeps its own private data definition
D. Backup and recovery facilities

**8.** The person who sets up the physical storage, security and performance of the DBMS is the
A. data owner
B. business analyst
C. database administrator
D. end user

**9.** A view that shows a vendor only the tickets assigned to them is defined at which level?
A. internal
B. conceptual
C. external
D. physical

**10.** Which statement about the conceptual data model is correct?
A. It specifies indexes and file organisation
B. It is implementation-independent and describes entities, relationships and constraints
C. It is written in SQL DDL
D. It is specific to one DBMS vendor

## Module 2: DBMS architecture and categorisation (Q11 to Q18)

**11.** The DBMS component that chooses the cheapest execution plan for a query is the
A. transaction manager
B. query optimiser
C. storage manager
D. lock manager

**12.** The transaction manager guarantees the ACID properties. The "I" stands for
A. integrity
B. independence
C. isolation
D. indexing

**13.** A DBMS that keeps all its data in internal memory instead of on disk, often for real-time telco or defense use, is a(n)
A. federated DBMS
B. in-memory DBMS
C. n-tier DBMS
D. centralized DBMS

**14.** Hangang Coffee's point-of-sale system handles thousands of small inserts per hour. This workload is
A. OLAP
B. OLTP
C. batch ETL
D. data mining

**15.** A document store such as MongoDB is best suited for data that is
A. highly structured with fixed columns
B. semi-structured, nested and variable in shape
C. purely numeric time series
D. graph-shaped with many relationships

**16.** Which DBMS category organises data as nodes and edges and is strongest for "friends of friends" style queries?
A. relational
B. key-value
C. graph
D. columnar

**17.** The hierarchical and network (CODASYL) models are called legacy mainly because
A. they could not store text
B. navigation and structure were hard-coded into programs, giving low data independence
C. they had no transactions
D. they were open source

**18.** In a classic client-server (two-tier) architecture, the SQL is sent from
A. the DBMS to the client
B. the client application to the DBMS server
C. the catalog to the optimiser
D. the storage manager to the buffer manager

## Module 3: ER model (Q19 to Q28)

**19.** In an ER diagram a rectangle, a diamond and an ellipse represent, respectively,
A. attribute, entity type, relationship type
B. entity type, relationship type, attribute type
C. relationship type, entity type, attribute type
D. entity type, attribute type, relationship type

**20.** A tenant has several phone numbers. In ER this attribute type is
A. composite
B. derived
C. multi-valued
D. a key

**21.** Age computed from date of birth is drawn as
A. a double ellipse
B. a dashed ellipse
C. an underlined ellipse
D. a rectangle

**22.** A relationship type with cardinalities `TENANT 1..1 FILES 0..N TICKET` (look-across) means
A. a tenant files at most one ticket
B. every ticket is filed by exactly one tenant, and a tenant may have filed none or many
C. every tenant has filed at least one ticket
D. a ticket can be filed by many tenants

**23.** The number of entity types taking part in a relationship type is its
A. cardinality
B. degree
C. role
D. domain

**24.** UNIT is identified by property plus unit number and cannot exist without its property. UNIT is
A. a strong entity type with a composite key
B. a weak entity type with a partial key, linked by an identifying relationship type
C. a derived entity type
D. a relationship attribute

**25.** "A weak entity type is always existence dependent, but an existence-dependent entity type is not always weak." The second half is true because
A. existence-dependent entity types never have keys
B. an entity type can have its own key and still be required to participate in a relationship
C. weak entity types have no attributes
D. existence dependence only applies to unary relationships

**26.** A quote amount that belongs to a specific ticket-and-vendor pairing should be modelled as
A. an attribute of TICKET
B. an attribute of VENDOR
C. an attribute of the relationship type between TICKET and VENDOR
D. a separate weak entity with no key

**27.** Replacing a ternary relationship SUPPLIER-ITEM-STORE with three binary relationship types
A. is always equivalent
B. loses which supplier delivered which item to which store
C. adds redundant attributes
D. is required by the relational model

**28.** Which rule can an ER diagram NOT express?
A. every ticket is about exactly one unit
B. a unit cannot exist without its property
C. a ticket's closed date must be after its created date
D. a landlord may own many properties

## Module 4: EER and UML (Q29 to Q42)

**29.** In a specialization the letter d in the circle means
A. derived
B. disjoint: an entity belongs to at most one subclass
C. default
D. dependent

**30.** A specialization is total when
A. every subclass has every attribute of the superclass
B. every superclass entity must belong to at least one subclass
C. no entity belongs to two subclasses
D. subclasses have no attributes of their own

**31.** A person can be both a landlord and a tenant, and some people are neither. The specialization is
A. disjoint, total
B. disjoint, partial
C. overlapping, total
D. overlapping, partial

**32.** Subclasses inherit from the superclass
A. only the key
B. attributes and relationship types
C. only relationship types
D. nothing; they are independent

**33.** An OWNER that is drawn from the union of PERSON, BUSINESS and MUNICIPALITY, belonging to exactly one of them, is a
A. generalization
B. categorization (union type)
C. aggregation
D. weak entity type

**34.** Aggregation in EER is used when
A. a relationship type with its entity types must itself participate in another relationship type
B. two entity types share a key
C. an attribute has many values
D. a subclass has two superclasses

**35.** Generalization is the bottom-up counterpart of
A. aggregation
B. categorization
C. specialization
D. normalization

**36.** In a UML class diagram, the equivalent of an EER entity type is
A. an object
B. a class
C. an association
D. a package

**37.** UML multiplicity `1..*` corresponds to EER cardinality
A. 0..1
B. 1..1
C. 1..N
D. 0..N

**38.** In UML, the multiplicity is written
A. next to the class it constrains, as in EER participation notation
B. at the far end of the association, next to the class whose count it gives
C. inside the class box
D. on the generalization triangle

**39.** An EER weak entity type is represented in UML by
A. an association class
B. a qualified association
C. a composition only
D. an abstract class

**40.** A filled diamond on a UML association denotes
A. shared aggregation: a part may belong to several wholes
B. composition: the part belongs to at most one whole and is removed with it
C. an association class
D. navigability

**41.** A UML feature that lets you write the rule "a hailed ride has at most six passengers" directly on the model is
A. a qualifier
B. OCL constraints
C. a stereotype
D. an abstract class

**42.** Which construct exists in EER but NOT in UML class diagrams?
A. specialization
B. aggregation
C. categorization
D. multiplicity

## Module 5: Data management, quality, governance (Q43 to Q48)

**43.** Two tables spell the same supplier differently, so a join misses rows. The data-quality dimension violated is
A. timeliness
B. consistency
C. completeness
D. accessibility

**44.** A ticket row with no created date violates
A. accuracy
B. completeness
C. uniqueness
D. interpretability

**45.** The role responsible for the meaning and quality of a data domain, as opposed to its technical storage, is the
A. database administrator
B. data steward
C. query optimiser
D. end user

**46.** A data steward computes that 8% of customer records have a missing birth date. In the TDQM cycle, this belongs to which step?
A. Define
B. Measure
C. Analyze
D. Improve

**47.** In the book's roles, who is typically expected to correct a wrong value in a data field once a quality check flags it?
A. The data steward
B. The data owner
C. The database designer
D. The data scientist

**48.** Data governance is best described as
A. the SQL privileges table
B. the organisational policies, roles and processes that ensure data is managed as an asset
C. a backup schedule
D. the ER model of the enterprise

## Module 6: Relational model and mapping (Q49 to Q54)

**49.** A minimal set of attributes that uniquely identifies a tuple is a
A. superkey
B. candidate key
C. foreign key
D. domain

**50.** Entity integrity states that
A. foreign keys must match an existing primary key
B. no part of a primary key may be NULL
C. every relation must have a foreign key
D. attribute values must be atomic

**51.** Mapping a 1:N relationship type to tables, the foreign key is placed
A. in a new table
B. on the N side, referencing the 1 side
C. on the 1 side, referencing the N side
D. on both sides

**52.** Mapping an M:N relationship type with an attribute produces
A. a foreign key on one side
B. a new relation whose primary key is the combination of both foreign keys, plus the attribute
C. a multi-valued column
D. a view

**53.** Mapping a weak entity type, its primary key is
A. a new surrogate key
B. the owner's primary key combined with the partial key
C. the partial key alone
D. the owner's primary key alone

**54.** Which constraint from the EER diagram is lost when mapping a 1:N relationship type with PK/FK only?
A. the maximum of 1 on the one side
B. the minimum of 1 on the many side (every "one" must have at least one "many")
C. the key of the one side
D. referential integrity

## Module 7: Normalization (Q55 to Q58)

**55.** A table where hourly_rate depends on cert_level, which depends on staff_number (the key), has a
A. partial dependency
B. transitive dependency
C. multi-valued dependency
D. trivial dependency

**56.** A relation is in 2NF when it is in 1NF and
A. every non-prime attribute is fully functionally dependent on every candidate key (no partial dependencies)
B. no transitive dependencies exist
C. all determinants are superkeys
D. it has a single-column key

**57.** The anomaly where a vendor's details disappear when their last ticket is deleted is
A. an insertion anomaly
B. a deletion anomaly
C. an update anomaly
D. a join anomaly

**58.** BCNF requires that for every non-trivial functional dependency X -> Y
A. Y is a prime attribute
B. X is a superkey
C. X is a single attribute
D. Y is multi-valued

## Module 8: SQL Part 1 (Q59 to Q60). SKIP: NOT ON THE MIDTERM

**59.** Which clause filters groups after aggregation?
A. WHERE
B. GROUP BY
C. HAVING
D. ORDER BY

**60.** `SELECT v.company, COUNT(w.wo_id) FROM VENDOR v LEFT JOIN WORK_ORDER w ON w.vendor_id = v.vendor_id GROUP BY v.company;` For a vendor with no work orders the count column shows
A. NULL
B. 0
C. 1
D. the row is omitted

---

## Answer key

| # | Ans | Why |
|---|---|---|
| 1 | B | Multiple copies drifting apart is the classic file-based redundancy and inconsistency problem. |
| 2 | B | A DBMS is the software layer; the data files are the database. |
| 3 | B | File-based: each program carries its own data definitions, so structure changes break programs. |
| 4 | B | External (views), conceptual/logical, internal (storage). The book calls it the three-layer architecture with four data models (p77, footnote 3). |
| 5 | B | Storage change with no conceptual change is physical data independence. |
| 6 | C | Metadata lives in the catalog: definitions, constraints, users, statistics. |
| 7 | C | Private per-application definitions are the file-based disadvantage the DBMS removes. |
| 8 | C | DBA owns installation, storage, security and performance. |
| 9 | C | Views are external schemas. |
| 10 | B | Conceptual model is DBMS- and implementation-independent (ER, EER, UML). |
| 11 | B | Optimiser picks the plan; the transaction manager handles ACID. |
| 12 | C | Atomicity, Consistency, Isolation, Durability. |
| 13 | B | In-memory DBMS (e.g. SAP Hana), with periodic snapshots to disk for persistence (2.2.3, p131). Replaced 2026-10-25: the old embedded-DBMS question was not in the book. |
| 14 | B | Many short transactions: online transaction processing. |
| 15 | B | Documents fit nested, schema-flexible data. |
| 16 | C | Graph DBMS stores nodes and edges and traverses relationships natively. |
| 17 | B | Navigational access tied structure to code, poor data independence. |
| 18 | B | Client sends SQL, server executes and returns results. |
| 19 | B | Rectangle entity type, diamond relationship type, ellipse attribute type. |
| 20 | C | Several values per entity: multi-valued, double ellipse. |
| 21 | B | Derived attribute type is a dashed ellipse. |
| 22 | B | Look-across: 1..1 next to TENANT counts tenants per ticket; 0..N next to TICKET counts tickets per tenant. |
| 23 | B | Degree is the number of participating entity types. |
| 24 | B | No key of its own, identified via the owner: weak. |
| 25 | B | A strong entity can still be forced to participate (min 1). The book's example: PURCHASE ORDER has its own PONR but cannot exist without its supplier (p165). |
| 26 | C | The fact belongs to the pairing, so it is a relationship attribute. |
| 27 | B | Pairs cannot reconstruct the triple; information is lost. |
| 28 | C | Closed date after created date is a temporal constraint in the book's terms (p211), which ER cannot model. The others are cardinalities or a weak entity. |
| 29 | B | d = disjoint, o = overlapping. |
| 30 | B | Total (t) = every superclass entity is in some subclass; partial (p) allows none. |
| 31 | D | Both at once means overlapping; neither allowed means partial. |
| 32 | B | Inheritance covers attributes and relationship types. |
| 33 | B | Union of different superclasses with exactly-one membership is categorization. |
| 34 | A | Aggregation wraps a relationship type so it can be treated as an entity type elsewhere. |
| 35 | C | Generalization abstracts upward; specialization refines downward. |
| 36 | B | Class = entity type; object = entity. |
| 37 | C | 1..* is at least one, many: 1..N. |
| 38 | B | UML writes multiplicity at the far end, same look-across reading as the course cardinalities. |
| 39 | B | Qualified association: the qualifier plays the partial key. |
| 40 | B | Filled diamond = composition; hollow = shared aggregation. |
| 41 | B | OCL attaches invariants to classes. |
| 42 | C | UML has no categorization. |
| 43 | B | Same fact represented two ways across sources is inconsistency. |
| 44 | B | Missing required value is incompleteness. |
| 45 | B | The data steward is the DQ expert for the data and the metadata (p254). The DBA handles implementation and monitoring. The data owner, not the steward, decides access and corrects values. |
| 46 | B | Measure turns the chosen dimensions into metrics, e.g. % of records with a missing birth date (completeness), p248. Replaced 2026-10-25: master data management is not in Ch 4. |
| 47 | B | The steward runs the checks and starts corrective action, but correcting the data is typically the data owner's job (p253, p254). Replaced 2026-10-25: data lakes are not in Ch 4. |
| 48 | B | Governance is organisational, not technical. |
| 49 | B | Minimal superkey = candidate key. |
| 50 | B | PK not NULL, no part of it. Referential integrity is the FK rule. |
| 51 | B | FK on the many side pointing to the one side. |
| 52 | B | Bridge table, composite PK of both FKs, relationship attribute as a column. |
| 53 | B | Owner key plus partial key. |
| 54 | B | NOT NULL on the FK enforces the minimum on the one side; nothing enforces "at least one child." |
| 55 | B | Key to non-key to non-key: transitive. |
| 56 | A | 2NF removes partial dependencies; 3NF removes transitive. |
| 57 | B | Losing unrelated facts on delete is a deletion anomaly. |
| 58 | B | BCNF: every determinant is a superkey. |
| 59 (skip) | C | HAVING filters after GROUP BY; WHERE filters rows before. |
| 60 (skip) | B | LEFT JOIN keeps the vendor; COUNT(column) ignores the NULL, giving 0. COUNT(*) would give 1. |
