# Modules 1 to 5 Review for the Midterm

Built 2026-10-11 from the Coursera notes in `lectures/module01` to `module05` and your own Disc 2 to 4 posts. Audited against the textbook (Ch 1 to 4) on 2026-10-25, page numbers are PDF pages, see `AUDIT-2026-10-25.md`. This is the "everything that is not ER/EER drawing" half of the exam. ER/EER itself has its own cheat sheet in this folder; this file covers M3 and M4 only at the fact level, so you can quiz yourself on vocabulary.

How to use: read one module a day, cover the right-hand side, say the fact out loud, then do the matching block in `05-flashcards.md`. The "confusable pairs" table at the end is the single most useful thing here. Read it the morning of the exam.

Topics to Revisit for Fall is empty in progress.md, so nothing is flagged as a known weak spot yet. Treat anything marked TRAP as a weak spot by default, since those are the questions people get wrong.

---

## Module 1: Fundamental Concepts

| # | Fact | Why it matters on the exam | HomeRelay / Power Query hook |
|---|---|---|---|
| 1 | **Database** = a collection of related data items within a specific business or problem setting. Built for a specific purpose and set of users. | Definition recall. They like asking "which of these is a database". | HomeRelay's Postgres is one database: tenants, units, tickets, messages, all related. |
| 2 | **DBMS** = the software package used to define, create, use and maintain a database. Oracle, SQL Server, DB2, MySQL (open source). | TRAP: DBMS is the software, the database is the data. "MySQL is a database" is wrong wording. | Postgres is the DBMS. Your schema plus rows is the database. |
| 3 | **Database system** = DBMS + the databases it manages. | Third term in the trio, easy to confuse. | Supabase project = database system. |
| 4 | **File-based approach**: each application keeps its own files and its own data definitions inside the application code. | The book's list (1.3.1, p67): duplicate (redundant) data, inconsistent data, strong coupling between applications and data (change a file's structure and every program using it must change), hard concurrency control, and hard, expensive integration. Coupling and integration are two separate problems. | Your old Power Query world: each workbook pulled its own copy of vendors, and when a vendor's phone changed you updated three files. |
| 5 | **Database approach**: data stored once, centrally, managed by a DBMS. Applications are decoupled from the data. The DBMS holds both the raw data and the catalog. | Advantages list is a classic MC question. | One vendors table, every HomeRelay screen reads it. Update once. |
| 6 | **When file-based is fine**: single user, single application, nothing shared. (Coursera framing. The book never says when file-based is acceptable, it only lists the problems.) | They ask "when is file-based appropriate". | A one-off analysis CSV on your laptop. |
| 7 | **Data vs information vs metadata.** Data = raw facts. Information = data with meaning in context. Metadata = data about data (definitions, types, constraints). Book wording (p68): metadata = the data definitions, now stored in the catalog of the DBMS instead of in each application. The book does not define "information" in Ch 1. | Metadata is what the catalog stores. | Column names and types in the PQ query editor are metadata; the rows are data. |
| 8 | **Four data models**: conceptual (business view, DBMS-independent), logical (mapped to a DBMS type like relational), internal (physical storage), external (views per user group). | They ask which one is DBMS-independent (conceptual) and which one is physical (internal). | Conceptual = your whiteboard EER. Logical = the Postgres tables. Internal = indexes and disk pages. External = the landlord dashboard view versus the vendor view. |
| 9 | **Three-layer architecture**: external layer (views) on top, conceptual/logical layer in the middle, internal layer at the bottom. | Order matters. Top to bottom: external, logical, internal. | Landlord sees tickets for their units (external), the ticket table (logical), the disk (internal). |
| 10 | **Physical data independence**: change physical storage (indexes, file organization, disk) without touching logical or external layers. | TRAP pair with #11. "Physical" = storage. | Add an index to tickets, no app code changes. |
| 11 | **Logical data independence**: change the logical model (add an attribute, split a table) with minimal impact on external views and applications. | "Logical" = schema. | Add a column to messages, the landlord dashboard view still works. |
| 12 | **Catalog** = the heart of the DBMS, stores metadata: definitions of the external, logical and internal models, keeps them consistent. | TRAP: the **conceptual** model is typically NOT stored in the catalog. | `information_schema` in MySQL. |
| 13 | **User roles** (1.4.5, p81, in the order the book lists them): information architect (conceptual model, with the business user) → database designer (logical and internal) → DBA (implements, monitors) → application developer (writes apps, gives data requirements that become views) → business user (runs apps, queries directly). The book does not call it a pipeline, it is just the order it introduces them. | Appears in M1 and again in M5. Know who does which model. | You are the information architect and business user for HomeRelay; Claude Code is roughly your DBA. |
| 14 | **DDL** defines structure (external, logical, internal models). **DML** manipulates data (retrieve, insert, update, delete). SQL does both. | "Which language does the DBA use to define the schema?" DDL. | `CREATE TABLE` = DDL. `SELECT`, `INSERT` = DML. |
| 15 | **Advantages of a database system**: structured, semi-structured and unstructured data; physical and logical data independence; database modeling; managed redundancy; integrity rules; concurrency control; backup and recovery; security; performance utilities. | Nine items. Any one can be the "which is NOT an advantage" question. | Supabase gives you backups, row-level security, concurrency, for free. |

---

## Module 2: Architecture and Categorization of DBMSs

Mental model from your notes: the DBMS is a restaurant. Host checks you in (connection and security managers), the kitchen reads and plans your order (query processor), pantry staff move the food (storage manager).

| # | Fact | Why it matters on the exam | HomeRelay / Power Query hook |
|---|---|---|---|
| 1 | **Connection manager** sets up the connection, checks credentials, returns a connection handle. **Security manager** checks privileges (read, write). | Two separate components. Connection = can you log in. Security = what can you do. | Supabase auth = connection; row-level security policies = security manager. |
| 2 | **DDL compiler** parses DDL, checks syntax, translates to internal format, registers definitions in the catalog. | The DDL compiler is what writes the catalog. | Running a migration. |
| 3 | **Query processor** has five parts in order: DML compiler, query parser, query rewriter, query optimizer, query executor. | Order and job of each is a prime MC target. | Power Query: you write steps, the engine decides how to fold them to SQL. |
| 4 | **Procedural DML** = record-at-a-time, you say HOW to navigate. Used by hierarchical and network DBMSs, which have NO query processor. **Declarative DML** = set-at-a-time, you say WHAT. SQL. | TRAP: "which DBMS type has no query processor" → hierarchical and network. | SQL `WHERE status = 'open'` is declarative. A Python loop over rows is procedural. |
| 5 | **Query rewriter** simplifies the query independent of database state. **Query optimizer** picks a plan based on the current state (indexes, statistics). | TRAP: rewriter = state-independent, optimizer = state-dependent. | Optimizer is why adding an index speeds things up without changing the query. |
| 6 | The optimizer builds several execution plans and costs them on I/O, CPU, time. Called "a key competitive asset of a DBMS". | Quote-level recall. | |
| 7 | **Storage manager** has four managers: transaction, buffer, lock, recovery. | Know all four and their job. | |
| 8 | **Transaction manager**: schedules interleaved reads and writes, guarantees ACID, issues COMMIT or ROLLBACK. | ACID = Atomicity, Consistency, Isolation, Durability. | A ticket plus its first message get created together or not at all. |
| 9 | **Buffer manager**: caches data in memory. Uses data locality and the 20/80 rule (80% of transactions hit 20% of data). Needs a replacement strategy. | The 20/80 number is quizzable. | Open tickets are the hot 20%. |
| 10 | **Lock manager**: concurrency control via read locks and write locks, recorded in the catalog, uses a locking protocol. | Your Disc 2 post used a Postgres row lock. | Two vendors accepting the same job at once: the row lock makes one wait. |
| 11 | **Recovery manager**: keeps a log file of all operations, undoes aborted transactions, handles crash recovery. | Log file = recovery manager, not buffer manager. | Postgres write-ahead log. |
| 12 | **DBMS utilities**: loading, reorganization, performance monitoring (storage used, response time, throughput), user management, backup and recovery. | "Which is a utility" question. | |
| 13 | **Four categorization criteria**: data model, degree of simultaneous access (single-user vs multi-user), architecture, usage. | TRAP: Coursera never explains "simultaneous access". The answer is single-user vs multi-user. | |
| 14 | **By data model**: hierarchical (tree, procedural, no query processor), network (procedural, no query processor), relational (SQL, declarative, most popular), object-oriented (no impedance mismatch, niche), object-relational (relational plus OO extensions, still SQL), XML, NoSQL (key-value, document, column-oriented, graph). | The NoSQL four flavors come back in M12 and M13. | Postgres = relational (the book lists PostgreSQL as an open-source relational DBMS, p134). MongoDB = document. Neo4j = graph. |
| 15 | **By architecture** (2.2.3, p130): centralized (one host, e.g. a mainframe), client-server (active clients ask passive servers, fat client vs fat server), n-tier (separate GUI client, app, DB and web servers joined by middleware), cloud, federated (one uniform interface over many sources), in-memory (all data in internal memory, e.g. SAP Hana). | Federated is the one people forget. | Your PQ pipeline pulling SQL plus SharePoint plus CSVs behind one query = federated feel. |
| 16 | **By usage** (2.2.4, p132): OLTP (lots of short, simple, real-time transactions from many users), OLAP (a few users running complex queries over lots of operational data for tactical or strategic decisions), Big Data and analytics (NoSQL), multimedia, spatial, sensor, mobile, open-source. | OLTP vs OLAP is the classic pair. | HomeRelay live DB = OLTP. Your weekly ticket analytics = OLAP. |

---

## Module 3: Database Design Phases and the ER Model

| # | Fact | Why it matters on the exam | HomeRelay / Power Query hook |
|---|---|---|---|
| 1 | **Four phases**: requirements collection and analysis → conceptual design → logical design → physical design. | Order question. | Interview landlords → whiteboard EER → Postgres tables → indexes. |
| 2 | The **conceptual model** must be readable by business users, formal enough for designers, graphical, flexible, and DBMS-independent. Its limitations get written down. | "DBMS-independent" is the tell. | |
| 3 | Mapping can **lose semantics**, and the loss is documented and followed up in application code. The book says it for conceptual → logical AND again for logical → internal ("any semantics lost or added during this mapping step should be documented", p151). Semantics can also be added. | TRAP: conceptual → logical is the headline case, but not the only step. | Your ternary "vendor quotes on ticket" becomes a plain table and loses the "exactly one quote per vendor per ticket" rule unless you add a constraint. |
| 4 | **Logical design** (p150): the database designer maps to the DBMS *type* (relational, OO), the product is not chosen yet, external views can be designed here. **Physical design**: the database designer maps logical → internal, the DBA gives performance recommendations, the product is now known, DDL is generated, definitions land in the catalog. | Type vs product is the trap. | |
| 5 | **Chen notation**: entity type = rectangle, attribute type = ellipse, relationship type = diamond. Key attribute = underlined. Weak entity = double rectangle. Identifying relationship = double diamond. Multi-valued = double ellipse. Derived = dashed ellipse. Partial key = solid underline; owner key borrowed onto the weak entity = dashed underline. | You must read these cold on the exam. | |
| 6 | **Entity type** = a business concept with one clear meaning (CUSTOMER). **Entity** = one instance (customer 42). Same split for attribute type vs attribute, relationship type vs relationship. | TRAP: the textbook is strict about "type" vs instance. | TENANT is the type; Priya in unit 3B is the entity. |
| 7 | **Attribute kinds**: key, simple vs composite, single vs multi-valued, derived vs stored. Values come from a **domain**. | A2 on the practice set is exactly this table. | Address is composite. Phone numbers is multi-valued. Days-open on a ticket is derived. |
| 8 | **Key** = uniquely identifies an entity; can be a combination (train number + departure date). A **candidate key** is any attribute set that could serve; you pick one as primary. | "Could name be the key?" No, not unique. | Unit number alone is not a key; building + unit number is. |
| 9 | **Relationship degree**: unary (recursive, employee supervises employee), binary, ternary. | Roles = the directions you read a relationship type in (supplies / is supplied by). The book names them on any relationship type, and they are essential on a unary one. | Vendor "refers" another vendor = unary. |
| 10 | **Cardinality (min, max)** per role. Min 0 = optional, min 1 = mandatory. Max 1 or N. Lemahieu writes min..max next to an entity and you read it LOOK-ACROSS: the number next to X is how many X one instance on the other side relates to (Ch 3 slide 21: Room 0..N BELONGS TO 1..1 Hotel = a room belongs to exactly one hotel, a hotel has 0..N rooms). | Reading cardinalities in plain English is half the practice set. | TENANT 0..N RENTS 1..1 UNIT: each tenant rents exactly one unit (1..1 sits next to UNIT), a unit has 0..N tenants over time (0..N sits next to TENANT). |
| 11 | **Relationship attribute**: belongs to the pairing, not either side (quantity on PO contains PRODUCT). | Practice set B2: daily rate goes on the hiring relationship. | Quote amount lives on ticket × vendor, not on vendor. |
| 12 | **Weak entity type**: no key of its own, borrows part of its key from the owner through an identifying relationship. Partial key = solid underline, borrowed owner key = dashed underline. Always 1..1 next to its owner. | Practice set A1(b), B4, D1 and D2 all test this. | Unit is weak on Building if unit numbers repeat across buildings. |
| 13 | **Existence dependent** = minimum cardinality 1: the entity must always be connected to at least one other entity through that relationship type ("total participation or existence dependency", p161). | KEY LINE: a weak entity is always existence dependent, but an existence-dependent entity is not always weak. | An ACCIDENT with its own AccidentID is existence dependent on CAR but not weak (Xindi Zhao's Disc 3 point). |
| 14 | **Ternary vs three binaries**: splitting a ternary into three binaries loses information (you cannot tell who supplied the pens to Project 1). If the DBMS cannot do ternaries, use a weak entity whose key combines all three owners. | Practice set B5 is exactly this. | Which vendor quoted which ticket for which landlord. |
| 15 | **ER limitations**, the book's four (p172): temporal constraints (start before end counts, p211), consistency across multiple relationship types, domains (which also covers "passengers between 0 and 6"), and functions. Counts other than 0, 1 and N cannot be drawn either. All of it is documented as business rules and followed up in application code. | Practice set B8. Week 4 grading lesson: model what you can, document only what you truly cannot. | "Vendor must be licensed for the ticket's trade" is documented, not drawn. |

---

## Module 4: EER and UML

| # | Fact | Why it matters on the exam | HomeRelay / Power Query hook |
|---|---|---|---|
| 1 | **EER = ER + three enhancements**: specialization/generalization, categorization, aggregation. | Name all three. | |
| 2 | **Specialization** = top-down (ARTIST → SINGER, ACTOR). **Generalization** = bottom-up, same picture built the other way. | TRAP: direction of thought, same diagram. | USER → LANDLORD, TENANT, VENDOR. |
| 3 | Subclass **inherits all** attribute types and relationship types of the superclass and may add its own. | Where you put an attribute (super or sub) is practice set B6(b). | Email on USER; license number only on VENDOR. |
| 4 | **Disjointness**: disjoint (d, at most one subclass) vs overlapping (o, may be several). | TRAP: this is about HOW MANY subclasses one entity can be in. | A person who is both landlord and tenant = overlapping. |
| 5 | **Completeness**: total (letter "t", must be in at least one subclass) vs partial (letter "p", may be in none). The letter sits beside the superclass-to-circle line (Figs 3.24, 3.25, p177). Double lines are Elmasri's notation, not this book's. | TRAP: this is about WHETHER AT LEAST ONE. | Every HomeRelay USER has a role = total. |
| 6 | The two constraints are independent, so four combos exist. Reading example: ARTIST is overlapping and partial. Your Disc 4: RIDE is disjoint and total. | Practice set B6(a) and D2 Figure 4 (o, p). | |
| 7 | **Categorization (union type)**: one subclass with several superclasses of DIFFERENT types, drawn with a circle "u". Entities are a subset of the union. **Selective inheritance**: inherit only from the superclass you actually came from. Can be total or partial. | Practice set B7 (OWNER from PERSON, BUSINESS, MUNICIPALITY) is textbook categorization. | PAYER could be TENANT or COMPANY. |
| 8 | TRAP: a **total** categorization can be remodeled as a plain specialization (ACCOUNT HOLDER superclass with PERSON and COMPANY subclasses, p181). The professor's Wk5 wording: a total, disjoint specialization. A partial categorization cannot be redrawn this way. | Classic trick question. | |
| 9 | **Aggregation**: treat entity types plus the relationship between them as one higher-level entity, so the aggregate can have its own attributes or relationships. Drawn as a box around the relationship. | Practice set C1 Figure 2 (SHOOT). Your Disc 4 said Sober does not need it. | TICKET × VENDOR as ASSIGNMENT, which then relates to INVOICE. |
| 10 | **UML ↔ EER mapping** (Table 3.2, p206): class = entity type, object = entity, variable = attribute type, variable value = attribute, method = nothing in EER, association = relationship type, link = relationship, qualified association = weak entity type, specialization = specialization, aggregation = aggregation (composite/shared), OCL = nothing in EER. | Table-style MC question. | |
| 11 | **Multiplicity ↔ cardinality**: `*` = 0..N, `0..1`, `1..*` = 1..N, `1` = 1..1. Both UML multiplicity and Lemahieu EER cardinality sit on the FAR end, next to the thing being counted, so they read the same way. | Relief: one reading rule for both diagrams. TRAP: HW1 footnoted the opposite (participation) reading; the exam uses look-across. | |
| 12 | **UML has no key attribute**: every object gets an immutable OID, and uniqueness can be forced with OCL (p190). Composite variables: decompose them OR define a new domain (Address_Domain). Multi-valued: a multiplicity on the variable (`email: String[0..4]`). Derived: a forward slash (`/age`). | | |
| 13 | **Association class**: an association with its own variables (quantity, fee). **Qualified association**: a qualifier reduces multiplicity, this is how UML does a weak entity. | TRAP: weak entity ↔ qualified association, NOT association class. | Room[number] on Building. |
| 14 | **Shared aggregation** (hollow diamond) = loose, part can belong to several or none. **Composition** (filled diamond) = tight, part belongs to at most one composite (max 1 at the composite side, min 0 or 1, the book's engine in a car or a boat) and is removed when the composite is removed (p199). | Hollow vs filled. | Unit is composed in Building. Vendor is shared-aggregated across landlords (on purpose, see project memory). |
| 15 | **UML has no categorization.** UML is "semantically richer" because of methods and OCL. OCL expresses the constraints EER cannot (max 6 passengers). | | |
| 16 | **Advanced UML (textbook only)**: changeability property (default, addOnly, frozen), dependency relationship (a "using" relationship, dashed line with an arrow, Fig 3.43), OCL (declarative: class invariants, pre- and post-conditions). | Canvas objective lists these three. Expect at least a definition question. | |

---

## Module 5: Organizational Aspects (catalog, quality, governance, roles)

| # | Fact | Why it matters on the exam | HomeRelay / Power Query hook |
|---|---|---|---|
| 1 | **Catalog** = data dictionary = data repository. Stores definitions of external, logical, internal models (metadata) and keeps them in sync. Conceptual model is typically NOT in it. | Same trap as M1, asked again here. | |
| 2 | Catalog contents: physical location, data owner, access privileges, definitions, replication info, integrity rules, **statistics** on data and usage. | Statistics feed the optimizer and DBA tuning. | |
| 3 | Catalog users: end users, developers, the DBMS itself (DML compiler and query processor read it). The DDL compiler writes it. | Who writes vs who reads. | |
| 4 | **Integrated catalog** (inside the DBMS) beats **standalone** (manually updated). | | |
| 5 | Vendor names: Oracle = data dictionary, SQL Server = system catalog, DB2 = DB2 catalog, MySQL = information schema. | Pure recall. | |
| 6 | **Data quality** = "fitness for use". Relative to the use. GIGO. | Definition. | Vendor phone numbers fine for dispatch, useless for marketing if half are landlines. |
| 7 | **Wang et al. 1996, four categories**: intrinsic (accuracy, objectivity, reputation), contextual (completeness, appropriate amount, relevance, timeliness, value-added, actionable), representation (interpretable, understandable, consistency, concise, alignment), access (accessibility, security, traceability). | TRAP: timeliness and completeness are CONTEXTUAL. Consistency is REPRESENTATION. Security is ACCESS. Reputation is INTRINSIC. Book traps (p243): an obsolete address looks like accuracy but the root cause is timeliness, and a US vs European date format is representation. Completeness has three views: schema, column, population. | Missing unit square footage = completeness (contextual). Two spellings of the same vendor = consistency (representation). |
| 8 | Common DQ causes, each tied to a dimension (p245): multiple sources (consistency), subjective judgment (objectivity), limited computing resources (accessibility), large volumes (accessibility), changing needs (relevance), different processes updating the same data (consistency). | The cause-to-dimension pairing is quizzable. | Your PQ merges from three systems created duplicates = multiple sources. |
| 9 | **Data governance**: measure, monitor, improve DQ; clear roles; data as an asset not a liability. | | |
| 10 | Frameworks: TDQM, TQM, CMMI, ISO 9000, CobiT, DMBOK, ITIL, Six Sigma. | "Which is a DQ framework" MC. | |
| 11 | **TDQM cycle = Define → Measure → Analyze → Improve**, iterative. | Order question. Measure example: % records with a wrong address. | |
| 12 | Most firms are **reactive and ad hoc** about DQ. | | |
| 13 | **Information architect** (also called information analyst) designs the conceptual model, bridges business and IT. **Database designer** translates to logical and internal, sets naming conventions, helps define views. | TRAP pair. | |
| 14 | **Data owner** = final authority on access and usage; can be asked to check or complete a field. **Data steward** = DQ expert for both the data and the metadata, runs checks and DQ metrics, starts corrective and preventive measures, but does NOT correct the data personally. Fixing the value is typically the data owner's job (p253, p254). | TRAP pair. Owner = decides access and fixes values. Steward = measures quality and asks the owner to fix. | The landlord owns their unit data. A HomeRelay ops person who audits vendor records and asks landlords to fix bad phone numbers is the steward. |
| 15 | **DBA** implements and monitors. **Data scientist** analyzes with advanced techniques; multidisciplinary (ICT, quant, business, communication, creativity). | | |

---

## Most confusable pairs (read this the morning of the exam)

| Pair | The split | One-line memory hook |
|---|---|---|
| Database vs DBMS vs database system | data collection vs software vs both together | Postgres is the DBMS, your rows are the database, Supabase is the system |
| Physical vs logical data independence | storage changes vs schema changes, both without breaking the layer above | physical = disk, logical = schema |
| External vs conceptual/logical vs internal layer | views per user vs the whole model vs physical storage | top, middle, bottom |
| Conceptual vs logical model | DBMS-independent vs DBMS-type-dependent (relational) | conceptual = whiteboard, logical = tables |
| What is in the catalog | external, logical, internal definitions. NOT the conceptual model | the whiteboard never goes in the catalog |
| DDL vs DML | define structure vs manipulate data | CREATE vs SELECT |
| Procedural vs declarative DML | record-at-a-time HOW vs set-at-a-time WHAT | loop vs SQL |
| Query rewriter vs optimizer | state-independent vs state-dependent | rewriter never looks at indexes |
| Buffer vs recovery manager | cache in memory (20/80) vs log file and undo | buffer = speed, recovery = safety |
| Lock vs transaction manager | locks for concurrency vs ACID, COMMIT and ROLLBACK | lock = who waits, transaction = all or nothing |
| Hierarchical and network vs relational | procedural, no query processor vs declarative SQL with query processor | old = no optimizer |
| OLTP vs OLAP | many small real-time transactions vs analysis over history | live app vs weekly report |
| Client-server vs federated | clients ask one server vs one interface over many sources | federated = many backends |
| Entity vs entity type | one instance vs the concept | Priya vs TENANT |
| Stored vs derived attribute | kept vs computed (dashed ellipse) | age from date of birth |
| Simple vs composite attribute | cannot split vs splits meaningfully | SSN vs address |
| Single vs multi-valued | one value vs many (double ellipse) | SSN vs phone numbers |
| Key vs partial key | unique alone vs unique only within the owner (partial key solid underline; borrowed owner key dashed) | room number needs the building |
| Weak vs existence dependent | no own key, borrows from owner vs minimum cardinality 1 (must always be connected through that relationship) | weak ⇒ existence dependent, not the reverse |
| Identifying vs regular relationship | double diamond, links weak entity to owner vs single diamond | |
| Lemahieu cardinality vs UML multiplicity | same placement (far end, next to the thing counted); UML uses * and 1..*, EER uses 0..N and 1..N | Same reading, different symbols |
| Min 0 vs min 1 | optional vs mandatory participation | 0 = may, 1 = must |
| Ternary vs three binaries | keeps the triple vs loses who-did-what-for-whom | three binaries cannot answer "who managed Steveston for Harbour Lights" |
| Specialization vs generalization | top-down vs bottom-up, same diagram | |
| Disjoint vs overlapping | at most one subclass vs several allowed | how many |
| Total vs partial | must be in at least one subclass vs may be in none | whether any |
| Specialization vs categorization | one superclass, many subclasses vs one subclass, many DIFFERENT superclasses (circle u) | fan out vs fan in |
| Total categorization | can be remodeled as a plain specialization | |
| Aggregation (EER) vs aggregation (UML) | boxing a relationship into a higher-level entity vs whole-part association (hollow or filled diamond) | drawn differently, but Table 3.2 pairs them, so on a matching question they are counterparts |
| Shared aggregation vs composition (UML) | hollow diamond, loose vs filled diamond, part in at most one whole and removed with it | hollow = shared |
| Qualified association vs association class | weak entity in UML vs relationship with attributes in UML | qualifier = key, class = attributes |
| OCL | UML-only, writes the rules EER cannot draw | max 6 passengers |
| Accuracy vs completeness vs consistency vs timeliness | intrinsic vs contextual vs representation vs contextual | wrong, missing, two spellings, stale |
| Security vs accessibility | both ACCESS category | |
| Information architect vs database designer | conceptual vs logical and internal | |
| Data owner vs data steward vs DBA | decides access and fixes values vs measures quality (does not fix it) vs runs the system | authority, quality, operations |
| The four EER limitations | temporal, consistency across relationship types, domains, functions | start before end = temporal |
| TDQM order | Define, Measure, Analyze, Improve | DMAI |
