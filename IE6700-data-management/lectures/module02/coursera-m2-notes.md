# 6700 Module 2 — Architecture and Categorization of DBMSs

Captured 2026-09-27 from Coursera `data-management-for-analytics-part-1` Week 2 (2 readings + Module 2 Summary, no videos this module). Textbook = Lemahieu et al. (2018) Ch. 2. Coursera AYL quizzes (Architecture 100%, Categorization 100%) and Canvas Quiz #1 (10/10) already done 2026-09-19.

**Why it matters later:** the storage manager parts (transaction / lock / recovery manager) come back hard in the SQL and transactions modules, and the category list (relational vs NoSQL flavors) is the map for Modules 12–13 (MongoDB, Neo4j). Your Disc 2 post already used the lock manager (HomeRelay Postgres row lock).

## Lesson 1 — Architecture of a DBMS (reading)
Think of the DBMS as a restaurant: the host checks you in (connection + security manager), the kitchen reads and plans your order (query processor), the pantry and fridge staff move the actual food (storage manager).

**Who talks to the DBMS and how:**
- **DDL statements** create data definitions, which get stored in the **catalog**.
- **Interactive queries** come from a front-end tool (command line, simple GUI, forms).
- **Applications** use **embedded DML**.
- The **DBA** uses database tools to maintain and tune it.

**The components (memorize the grouping):**
| Component | Job |
|---|---|
| Connection manager | sets up the connection, checks login credentials, returns a connection handle |
| Security manager | verifies the user and their access privileges (read, write) |
| DDL compiler | parses DDL, checks syntax, translates to internal format, **registers definitions in the catalog**. Ideally makes three DDLs (internal / logical / external model) |
| Query processor | runs retrieval, insert, update, delete. Made of 5 parts, below |
| Storage manager | governs physical file access. Made of 4 managers, below |
| DBMS utilities | loading, reorganization, performance monitoring (KPIs like storage used, response time, throughput), user management, backup and recovery |

**Query processor = 5 parts, in order a query flows through:**
1. **DML compiler.** Two kinds of DML:
   - *Procedural* = **record-at-a-time**, you spell out HOW to navigate to the data. Old way. A DBMS with procedural DML has **no query processor**, and the developer has to know all the DBMS details.
   - *Declarative* = **set-at-a-time**, you say WHAT you want, the DBMS figures out the access path. SQL is this. PQ analogy: you describe the steps you want in the Applied Steps pane, you don't write the scan loop yourself.
2. **Query parser:** turns the query into an internal format, checks syntax and semantics.
3. **Query rewriter:** simplifies the query **independent of the current database state** (e.g., flattens nested queries).
4. **Query optimizer:** optimizes **based on the current database state** (e.g., which indexes exist), builds several execution plans, costs them in I/O, CPU, and time. "A key competitive asset of a DBMS."
5. **Query executor:** runs the final plan by calling the storage manager.

Quiz trap: rewriter = state-**independent**, optimizer = state-**dependent**.

**Storage manager = 4 managers:**
| Manager | Job |
|---|---|
| Transaction manager | schedules interleaved reads/writes, **guarantees ACID**, issues COMMIT on success, ROLLBACK on failure |
| Buffer manager | caches data in memory. Strategies: data locality (recently read gets read again), **20/80 law** (80% of transactions touch 20% of the data). Needs a replacement strategy when full, works with the lock manager |
| Lock manager | **concurrency control**, read locks and write locks, recorded in the catalog, follows a locking protocol + lock table |
| Recovery manager | keeps a **log file** of all operations, undoes aborted transactions, handles crash recovery |

**What's in the database itself:** the raw data (**database state**) and the **catalog** (database model + metadata, including indexes from the internal data model).

## Lesson 2 — Categorization of DBMSs (reading)
The intro says four criteria: **data model, simultaneous access, architecture, usage**. A DBMS can sit in several categories at once. ⚠️ The Coursera reading never actually covers "simultaneous access" (in Lemahieu that's single-user vs multi-user). If a quiz asks, that's the answer.

**By data model:**
| Type | Key facts |
|---|---|
| Hierarchical | one of the first, **tree** structure, procedural record-oriented DML, **no query processor**, logical and internal models intertwined |
| Network | network data model, procedural record-oriented DML, **no query processor** |
| Relational | most popular in industry, **SQL as both DDL and DML**, declarative + set-oriented, has a query processor. Oracle, SQL Server, DB2, MySQL |
| Object-oriented | OO data model, **no impedance mismatch** with Java/C++ apps, complex, so niche markets |
| Object-relational (= extended relational) | relational + OO concepts (user-defined types and functions, inheritance, behavior), still SQL. Most big relational DBMSs have these extensions |
| XML | maps XML document structure to physical storage, Oracle and DB2 bolt it on. Can also count as NoSQL |
| NoSQL | big and unstructured data, scalability, irregular or volatile structures. Flavors: **key-value, document, column-oriented, graph** |

**By architecture:**
- **Client-server:** active clients request services from passive servers. **n-tier** = extension with separate application, database, and web servers.
- **Cloud:** hosted by a third-party provider, data may be spread across nodes.
- **Federated:** one uniform interface over multiple underlying sources (other DBMSs, file systems). PQ analogy: a query that pulls from SQL, SharePoint, and a folder of CSVs behind one front end.
- **In-memory:** all data in internal memory instead of disk.

**By usage:**
- **OLTP:** operational/transactional data, lots of real-time transactions from many users. (HomeRelay's live database is OLTP.)
- **Multimedia:** text, images, audio, video, 3D games, content-based querying.
- **Spatial:** 2D and 3D objects. (Your GEOINT world.)
- **Sensor:** wearable biometrics, telemetric driving data.
- **Mobile:** always online, small footprint, limited processing.
- **Open-source:** publicly available code anyone can extend.
- (The reading stops here. Lemahieu's list also has OLAP / analytical DBMSs and big data DBMSs. If a quiz offers OLAP as the "analysis" counterpart to OLTP, that's the textbook answer.)

## Module 2 Summary (Coursera, verbatim gist)
Reviewed the DBMS architecture and its components (connection + security manager, DDL compiler, query processor, storage manager, utilities, interfaces), how they work together, and the categories of DBMS by data model, simultaneous access, architecture, and usage.

## Canvas M2 pages (captured 2026-09-27)
- **Overview objectives:** identify the key DBMS architecture components, describe how they work together, categorize DBMSs by data model, **degree of simultaneous access**, and usage. Coursera ~1 hr, Canvas 4–5 hrs.
- **Module Flow:** Ch. 2 "Architecture and Categorization of DBMSs" (90 min) → L1 Architecture → L2 Categorization → Disc 2 Sober Use Case → Quiz #1. Canvas cites the book as: Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). *Principles of Database Management: The Practical Guide to Storing, Managing and Analyzing Big and Small Data.* Cambridge University Press. ISBN 978-1-107-18612-5.
- **Summary:** same as the Coursera summary above.
- **A Look Ahead:** start the Project Proposal now (background, business problems, requirements, Sample #1 linked). Due M3: Disc 3 Building an ER Model + Milestone #1. Due M4: Disc 4 Designing an EER Conceptual Model + Homework #1.
