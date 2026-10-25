# Flashcards: Modules 1 to 5

Built 2026-10-11. 130 cards plus 24 multiple-choice items at the end. Cover the answer, say it out loud, then check. Mark the ones you miss and re-run only those the next day.

---

## Module 1: Fundamental Concepts (26)

**Q:** Define a database.
**A:** A collection of related data items within a specific business or problem setting, designed for particular users and applications.

**Q:** Define a DBMS.
**A:** The software package used to define, create, use and maintain a database. Oracle, SQL Server, DB2, MySQL.

**Q:** What is a database system?
**A:** The DBMS plus the databases it manages.

**Q:** Which of these is open-source: Oracle, SQL Server, MySQL, DB2?
**A:** MySQL.

**Q:** In the file-based approach, where do the data definitions live?
**A:** Inside each application, separately. The files hold only the data.

**Q:** Name the problems of the file-based approach (book 1.3.1).
**A:** Duplicate (redundant) data, inconsistent data, strong coupling between applications and data, hard concurrency control, hard and expensive integration.

**Q:** When is the file-based approach acceptable?
**A:** Single user, single application, no sharing. A lone researcher's data. (Coursera framing, the book does not say this.)

**Q:** In the database approach, how many copies of a data item exist?
**A:** One. Stored centrally and managed by the DBMS.

**Q:** What two things does the DBMS store?
**A:** The raw data and the catalog (data definitions, metadata).

**Q:** What does "applications are decoupled from the data" mean?
**A:** Applications ask the DBMS for data instead of reading their own files, so changing the data structure does not force every application to change.

**Q:** Define metadata.
**A:** Data about data: definitions, types, relationships, constraints, storage details.

**Q:** Name the four data models that make up a database model.
**A:** Conceptual, logical, internal, external.

**Q:** Which data model is DBMS-independent?
**A:** The conceptual model.

**Q:** Which data model describes physical storage?
**A:** The internal model.

**Q:** What is an external model?
**A:** A view: a subset of the logical model tailored to one application or user group.

**Q:** Name the three layers of the three-layer architecture, top to bottom.
**A:** External layer (views), conceptual/logical layer, internal layer.

**Q:** Besides tailoring, what else do views do?
**A:** Control access and enforce security by hiding the rest of the database.

**Q:** Define physical data independence.
**A:** The physical storage can be reorganized without affecting the logical or external layers.

**Q:** Define logical data independence.
**A:** The conceptual/logical model can change with minimal impact on the external layer (views and applications).

**Q:** What is the catalog?
**A:** The heart of the DBMS. Stores metadata: definitions of the external, logical and internal models and keeps them consistent.

**Q:** Which data model is typically NOT stored in the catalog?
**A:** The conceptual model.

**Q:** In what order does the book introduce these roles (1.4.5): DBA, information architect, business user, application developer, database designer?
**A:** Information architect → database designer → DBA → application developer → business user.

**Q:** Who designs the conceptual model?
**A:** The information architect, from business user requirements.

**Q:** What is DDL and who uses it?
**A:** Data Definition Language, used by the DBA to express the external, logical and internal models.

**Q:** What is DML?
**A:** Data Manipulation Language: retrieve, insert, delete, modify. Embedded in programs or used interactively.

**Q:** Does SQL offer DDL, DML, or both?
**A:** Both.

---

## Module 2: Architecture and Categorization (22)

**Q:** What does the connection manager do?
**A:** Sets up the connection, checks login credentials, returns a connection handle.

**Q:** What does the security manager do?
**A:** Verifies the user and their access privileges (read, write).

**Q:** What does the DDL compiler do?
**A:** Parses DDL, checks syntax, translates to internal format, registers the definitions in the catalog.

**Q:** Name the five parts of the query processor in order.
**A:** DML compiler, query parser, query rewriter, query optimizer, query executor.

**Q:** Procedural DML: record-at-a-time or set-at-a-time?
**A:** Record-at-a-time. You specify how to navigate to the data.

**Q:** Declarative DML: record-at-a-time or set-at-a-time?
**A:** Set-at-a-time. You specify what you want, the DBMS finds the access path. SQL.

**Q:** Which DBMS types have no query processor?
**A:** Hierarchical and network, because they use procedural DML.

**Q:** What does the query parser do?
**A:** Translates the query into an internal format and checks syntax and semantics.

**Q:** Query rewriter vs query optimizer: which one depends on the current database state?
**A:** The optimizer. The rewriter simplifies independent of state.

**Q:** On what does the optimizer cost its candidate execution plans?
**A:** I/O, CPU and time.

**Q:** Name the four managers inside the storage manager.
**A:** Transaction manager, buffer manager, lock manager, recovery manager.

**Q:** Which manager guarantees ACID and issues COMMIT and ROLLBACK?
**A:** The transaction manager.

**Q:** What is the 20/80 rule and which manager uses it?
**A:** 80% of transactions touch 20% of the data. The buffer manager, for caching.

**Q:** Which manager keeps the log file and undoes aborted transactions?
**A:** The recovery manager.

**Q:** Which manager handles read and write locks?
**A:** The lock manager (concurrency control).

**Q:** Name four DBMS utilities.
**A:** Loading, reorganization, performance monitoring, user management, backup and recovery (any four).

**Q:** Name the four criteria for categorizing DBMSs.
**A:** Data model, degree of simultaneous access, architecture, usage.

**Q:** What does "degree of simultaneous access" split into?
**A:** Single-user vs multi-user DBMSs.

**Q:** Name the four NoSQL flavors.
**A:** Key-value, document, column-oriented, graph.

**Q:** What is an object-relational DBMS?
**A:** A relational DBMS extended with OO concepts (user-defined types and functions, inheritance), still using SQL.

**Q:** What is a federated DBMS?
**A:** One uniform interface over multiple underlying data sources (other DBMSs, file systems).

**Q:** OLTP vs OLAP in one line each.
**A:** OLTP = operational, many real-time transactions from many users. OLAP = analytical, queries over history for decisions.

---

## Module 3: Design Phases and the ER Model (28)

**Q:** Name the four phases of database design in order.
**A:** Requirements collection and analysis, conceptual design, logical design, physical design.

**Q:** What are the five properties a good conceptual model should have?
**A:** Readable by business users, formal enough for designers, graphical, flexible, DBMS-independent.

**Q:** Which mapping can lose semantics, and what do you do about it?
**A:** Conceptual to logical is the main case, and the book says the same of logical to internal (p151). Semantics can also be added. Document every loss and follow it up in application code.

**Q:** In which phase is the DDL generated and loaded into the catalog?
**A:** Physical design.

**Q:** Chen notation: what shape is an entity type, an attribute type, a relationship type?
**A:** Rectangle, ellipse, diamond.

**Q:** How is a key attribute drawn?
**A:** Underlined.

**Q:** How is a multi-valued attribute drawn?
**A:** Double ellipse.

**Q:** How is a derived attribute drawn?
**A:** Dashed ellipse.

**Q:** How is a composite attribute drawn?
**A:** An ellipse with smaller ellipses hanging off it for the parts.

**Q:** How are a weak entity and its identifying relationship drawn?
**A:** Double rectangle and double diamond.

**Q:** How is a partial key drawn?
**A:** Solid underline. The DASHED underline goes on the owner's key copied onto the weak entity ("borrowed from"). Professor's Wk4 slide 3: LineNo solid, OrderID dashed. Corrected 2026-10-21.

**Q:** Entity type vs entity.
**A:** The concept (CUSTOMER) vs one instance (customer 42).

**Q:** What is a domain?
**A:** The set of allowed values for an attribute type, e.g. blood type in {A, B, AB, O}.

**Q:** Give an example of a composite attribute.
**A:** Name (first, last) or address (street, city, zip).

**Q:** Give an example of a derived attribute and what it derives from.
**A:** Age from date of birth. Ride duration from pick-up and drop-off time.

**Q:** Can a key be made of more than one attribute?
**A:** Yes, e.g. train number + departure date.

**Q:** What is the degree of a relationship type?
**A:** The number of entity types taking part: unary (1), binary (2), ternary (3).

**Q:** What are roles and when are they required?
**A:** The directions in which a relationship type can be read (supplies / is supplied by). The book names them on any relationship type. They are essential on a unary relationship (supervises vs supervised by), where both lines touch the same box.

**Q:** What does cardinality min = 0 mean?
**A:** Optional participation. The entity may take part in no relationship instance.

**Q:** What does cardinality min = 1 mean?
**A:** Mandatory participation. The entity must take part in at least one.

**Q:** In Lemahieu notation, where is the min..max written and what does it count?
**A:** LOOK-ACROSS. The min..max next to entity X counts how many X one instance of the OTHER entity relates to. Slide 21: Room 0..N, BELONGS TO, 1..1 Hotel = each room belongs to exactly one hotel; each hotel has zero to N rooms. (Corrected 2026-10-21; this card used to say the opposite.)

**Q:** Classify binary relationships by their max cardinalities.
**A:** 1:1, 1:N, M:N.

**Q:** What is a relationship attribute? Give an example.
**A:** An attribute that belongs to the pairing, not either side. Quantity on PURCHASE ORDER contains PRODUCT.

**Q:** Define a weak entity type.
**A:** An entity type with no key of its own; it borrows part of its key from its owner via an identifying relationship. Example: ROOM keyed by building + room number.

**Q:** Define existence dependency.
**A:** Minimum cardinality 1: the entity must always be connected to at least one other entity through that relationship type. The book calls it total participation or existence dependency (p161). Example: a purchase order and its supplier (p165).

**Q:** Complete the sentence: a weak entity is always ___, but an ___ entity is not always weak.
**A:** existence dependent; existence-dependent.

**Q:** What information is lost when a ternary SUPPLY(supplier, product, project) is split into three binaries?
**A:** You can no longer tell which supplier supplied which product to which project. The triple is gone.

**Q:** If the DBMS cannot handle a ternary, how do you model it?
**A:** As a weak entity type whose key combines the keys of all three owners, existence dependent on each.

---

## Module 4: EER and UML (38)

**Q:** What three constructs does EER add to ER?
**A:** Specialization/generalization, categorization, aggregation.

**Q:** Specialization: top-down or bottom-up?
**A:** Top-down. Generalization is bottom-up. Same diagram.

**Q:** What does a subclass inherit?
**A:** All attribute types and all relationship types of the superclass.

**Q:** Define the disjointness constraint.
**A:** Whether an entity can be in more than one subclass: disjoint (at most one) or overlapping (several allowed).

**Q:** Define the completeness constraint.
**A:** Whether every superclass entity must be in at least one subclass: total (must) or partial (may be in none).

**Q:** How is "total" drawn?
**A:** The letter "t" beside the line from the superclass to the circle (Lemahieu Fig 3.25). Partial = "p". Double lines are Elmasri's notation, not this course's.

**Q:** The reading's ARTIST → SINGER, ACTOR example: which constraints?
**A:** Overlapping and partial.

**Q:** Your Disc 4 RIDE → RIDE_HAILING, RIDE_SHARING: which constraints and why?
**A:** Disjoint (a ride is one or the other) and total (Sober offers no other kind).

**Q:** A person who is a crew member on one production and a performer on another: disjoint or overlapping?
**A:** Overlapping. The same PERSON entity is in both subclasses.

**Q:** A company keeps records of applicants who were never hired as crew or performer. Total or partial?
**A:** Partial. Some PERSON entities are in no subclass.

**Q:** Where does an attribute go if it only applies to some entities of a type?
**A:** On the subclass it applies to, not the superclass.

**Q:** Define categorization.
**A:** A subclass (category) whose entities come from several superclasses of DIFFERENT entity types. Drawn with a circle "u". Entities are a subset of the union.

**Q:** What is selective inheritance?
**A:** A category entity inherits only from the superclass it actually belongs to.

**Q:** Can a categorization be total or partial?
**A:** Yes. ACCOUNT HOLDER from PERSON ∪ COMPANY is partial.

**Q:** What can you do with a total categorization?
**A:** Remodel it as a plain specialization with the category as superclass and the former superclasses as subclasses.

**Q:** Define aggregation in EER.
**A:** Treat entity types plus the relationship between them as one higher-level aggregate entity type, so the aggregate can have its own attributes or relationships.

**Q:** When do you need aggregation?
**A:** When something must relate to the pair (or triple) as a unit, e.g. a CONTRACT that covers a consultant's PARTICIPATION on a project.

**Q:** UML class, object, variable, method: the EER equivalents?
**A:** Entity type, entity, attribute type, none.

**Q:** UML association and link: the ER equivalents?
**A:** Relationship type and relationship.

**Q:** Which UML construct represents a weak entity?
**A:** A qualified association.

**Q:** Which UML construct represents a relationship type with attributes?
**A:** An association class.

**Q:** Translate UML multiplicities `*`, `0..1`, `1..*`, `1` to EER cardinalities.
**A:** 0..N, 0..1, 1..N, 1..1.

**Q:** Where does UML write multiplicity?
**A:** On the far end of the association (opposite the class it describes).

**Q:** Where does Lemahieu EER write cardinality?
**A:** Look-across, same as UML: the min..max next to entity X says how many X one instance on the other side relates to. Slide 21: Room 0..N BELONGS TO 1..1 Hotel means a room belongs to exactly one hotel.

**Q:** Does UML have key attributes?
**A:** No. Objects have their own identity.

**Q:** What happens to composite attributes in UML?
**A:** Two options (p191): decompose into separate variables, or define a new domain (e.g. Address_Domain).

**Q:** What is navigability?
**A:** Whether an association can be traversed one way (unidirectional) or both ways (bidirectional).

**Q:** Hollow diamond vs filled diamond in UML.
**A:** Hollow = shared aggregation (loose, part can belong to several wholes or none, survives deletion). Filled = composition (part belongs to at most one composite, max 1 and min 0 or 1, removed with the composite).

**Q:** Which EER construct has no UML equivalent?
**A:** Categorization.

**Q:** Why is UML called semantically richer than EER?
**A:** It has methods and OCL (Object Constraint Language) for rules EER cannot draw.

**Q:** What is OCL for?
**A:** Writing constraints on classes, e.g. "a hailed ride has at most 6 passengers".

**Q:** What is encapsulation?
**A:** Variables accessed only through methods (getters, setters); information hiding.

**Q:** What are the UML changeability properties?
**A:** Default (any edit), addOnly (values or links can be added, not removed) and frozen (no change once set).

**Q:** How is a dependency drawn in UML?
**A:** A dashed line (drawn with an arrow) from the class that uses to the class it uses. A "using" relationship (p205).

**Q:** Can two classes have more than one association between them in UML?
**A:** Yes.

**Q:** Name three things EER cannot express that must be documented.
**A:** The book's four: temporal constraints, consistency across multiple relationship types (e.g. the manager must be hired on that production), domains, and functions. Also any count other than 0, 1 or N.

**Q:** Which of these can EER express: "every production has at least one shooting day"?
**A:** Yes, a minimum of 1 next to SHOOTING DAY (look-across: each production has 1..N shooting days).

**Q:** Which of these can EER express: "end date must be on or after start date"?
**A:** No. The book files this as a temporal constraint (Sober's pick-up before drop-off, p211). Document it (or OCL in UML).

---

## Module 5: Catalog, Data Quality, Governance, Roles (16)

**Q:** Give two other names for the database catalog.
**A:** Data dictionary, data repository.

**Q:** Name five things stored in the catalog.
**A:** Physical location, data owner, access privileges, data definitions, integrity rules, replication info, statistics on data and usage (any five).

**Q:** Which component writes the catalog, and which read it?
**A:** The DDL compiler writes it. The DML compiler and query processor read it (and the DBA reads the statistics).

**Q:** Integrated vs standalone catalog: which is preferred and why?
**A:** Integrated (part of the DBMS), because a standalone one must be updated manually.

**Q:** Name the catalog in Oracle, SQL Server, MySQL.
**A:** Data dictionary, system catalog, information schema.

**Q:** Define data quality.
**A:** Fitness for use. Relative to the intended use.

**Q:** What does GIGO stand for and why does it matter?
**A:** Garbage in, garbage out. Good technology with bad data still produces bad decisions.

**Q:** Name the four DQ categories of Wang et al. (1996).
**A:** Intrinsic, contextual, representation, access.

**Q:** Which category holds accuracy, objectivity and reputation?
**A:** Intrinsic.

**Q:** Which category holds completeness and timeliness?
**A:** Contextual.

**Q:** Which category holds consistency?
**A:** Representation.

**Q:** Which category holds security and traceability?
**A:** Access.

**Q:** Name the four steps of the TDQM cycle.
**A:** Define, Measure, Analyze, Improve.

**Q:** Data owner vs data steward.
**A:** Owner has final authority on access and usage, and fills in or corrects the value. Steward is the data quality expert who runs checks and starts corrective and preventive measures, but does not correct data personally.

**Q:** Information architect vs database designer.
**A:** Architect builds the conceptual model and bridges business and IT. Designer translates it to logical and internal models and sets naming conventions.

**Q:** What makes a data scientist "multidisciplinary"?
**A:** ICT skills, quantitative skills, business understanding, communication, creativity.

---

## Multiple choice (24)

1. Which of the following is NOT a problem of the file-based approach?
   A. Data duplication
   B. Inconsistency after updates
   C. Logical data independence
   D. Tight coupling of applications to files
   **Answer: C.** Logical data independence is an advantage of the database approach.

2. Which data model is typically NOT stored in the catalog?
   A. External
   B. Logical
   C. Internal
   D. Conceptual
   **Answer: D.**

3. A DBA adds an index to speed up a slow query. No application changes. This illustrates:
   A. Logical data independence
   B. Physical data independence
   C. Declarative DML
   D. Existence dependency
   **Answer: B.**

4. Which component registers data definitions in the catalog?
   A. Query optimizer
   B. DDL compiler
   C. Recovery manager
   D. Connection manager
   **Answer: B.**

5. Which part of the query processor works independently of the current database state?
   A. Query rewriter
   B. Query optimizer
   C. Query executor
   D. Buffer manager
   **Answer: A.**

6. Which manager keeps the log file used for crash recovery?
   A. Lock manager
   B. Buffer manager
   C. Recovery manager
   D. Transaction manager
   **Answer: C.**

7. Which DBMS types have no query processor?
   A. Relational and object-relational
   B. Hierarchical and network
   C. NoSQL and XML
   D. Object-oriented and federated
   **Answer: B.** They use procedural, record-at-a-time DML.

8. A DBMS that presents one interface over several underlying databases and file systems is:
   A. In-memory
   B. Client-server
   C. Federated
   D. Cloud
   **Answer: C.**

9. Which is NOT one of the four NoSQL flavors from the reading?
   A. Key-value
   B. Document
   C. Hierarchical
   D. Graph
   **Answer: C.**

10. Which statement about semantics in database design is correct?
    A. Only requirements analysis can lose semantics
    B. Mapping the conceptual model to a logical model can lose semantics, and the loss must be documented
    C. Mapping never loses semantics if the EER model is correct
    D. Lost semantics are stored automatically in the catalog
    **Answer: B.** (Rewritten 2026-10-25: the old version offered "logical to physical" as a wrong option, but the book says that step can lose or add semantics too, p151.)

11. "Age" computed from "date of birth" is a:
    A. Composite attribute
    B. Multi-valued attribute
    C. Derived attribute
    D. Partial key
    **Answer: C.**

12. A relationship type in which the same entity type appears twice with different roles is:
    A. Binary
    B. Ternary
    C. Unary
    D. Identifying
    **Answer: C.**

13. In Lemahieu notation, "0..N" next to ORDER on the PLACES relationship with CUSTOMER means:
    A. An order can have 0 to N customers
    B. A customer places 0 to N orders
    C. A customer must place at least one order
    D. An order belongs to at most N customers
    **Answer: B.** Look across from CUSTOMER: each customer has 0..N orders. (Corrected 2026-10-25: the stem used to put the 0..N next to CUSTOMER, which under look-across would mean option A.)

14. Which statement is correct?
    A. Every existence-dependent entity type is weak
    B. Every weak entity type is existence dependent
    C. Weak entity types have their own full key
    D. Existence dependency requires a partial key
    **Answer: B.**

15. Replacing a ternary relationship with three binary relationships:
    A. Preserves all information
    B. Loses which triple of entities went together
    C. Is required by the ER model
    D. Removes the need for cardinalities
    **Answer: B.**

16. ARTIST specializes into SINGER and ACTOR; an artist can be both, or neither. The constraints are:
    A. Disjoint, total
    B. Disjoint, partial
    C. Overlapping, total
    D. Overlapping, partial
    **Answer: D.**

17. A subclass whose members come from several superclasses of different entity types is a:
    A. Specialization
    B. Categorization
    C. Aggregation
    D. Composition
    **Answer: B.**

18. A total categorization can be remodeled as:
    A. An aggregation
    B. A weak entity
    C. A plain specialization
    D. A ternary relationship
    **Answer: C.**

19. In UML, a weak entity type is represented by:
    A. An association class
    B. A qualified association
    C. A composition
    D. A generalization
    **Answer: B.**

20. A UML multiplicity of `1..*` corresponds to the EER cardinality:
    A. 0..1
    B. 0..N
    C. 1..1
    D. 1..N
    **Answer: D.**

21. Which EER construct has no UML counterpart?
    A. Specialization
    B. Aggregation
    C. Categorization
    D. Relationship attribute
    **Answer: C.**

22. In the Wang et al. (1996) framework, timeliness belongs to:
    A. Intrinsic
    B. Contextual
    C. Representation
    D. Access
    **Answer: B.**

23. The person with final authority over who may access a data item is the:
    A. Data steward
    B. DBA
    C. Data owner
    D. Information architect
    **Answer: C.**

24. The correct order of the TDQM cycle is:
    A. Measure, Define, Improve, Analyze
    B. Define, Measure, Analyze, Improve
    C. Define, Analyze, Measure, Improve
    D. Analyze, Define, Measure, Improve
    **Answer: B.**
