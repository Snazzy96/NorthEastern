# DADS6700 Coursera Part 1 — Module 1: Fundamental Concepts of Database Management (captured 2026-09-12)

Coursera: https://www.coursera.org/learn/data-management-for-analytics-part-1/home/module/1
Graded (all due Mon Sep 14 12:59 pm KST, ≥80% each, unlimited attempts): **3 Assess Your Learning quizzes**, one per lesson (Database Technology · File-Based vs Database Approach · Elements of a Database System). Plus an ungraded "Check Your Prior Knowledge" practice.
Textbook: Lemahieu/vanden Broucke/Baesens *Principles of Database Management* ch. 1 (this content is lifted from it).

## Lesson 1 — Database Technology (reading)
- Data (Oxford): quantities/characters/symbols a computer operates on, stored/transmitted as electrical signals on magnetic/optical/mechanical media. Data management is the precondition for any analytics.
- Databases aren't just numbers/text: multimedia (YouTube/Spotify querying by artist/genre), biometrics (fingerprints, retina scans at border control), wearables (Fitbit/Apple Watch), GIS spatial data (Google Maps).
- **Volatile data** too: high-frequency trading (algorithmic order processing at extreme speed), nuclear-reactor sensor thresholds triggering shutdown.
- Big Data example: **Walmart** POS system, 11,000+ locations, 100M+ customers/week, stores who bought what/where/when → analytical modeling finds products bought together, predicts who responds to promotions.
- **Definitions (memorize):**
  - **Database** = a collection of related data items within a specific business or problem setting. Designed for a particular problem, target users and applications; don't use beyond intended scope.
  - **DBMS** = the software package used to define, create, use, and maintain a database; several software modules with their own functionality. Vendors: Oracle, Microsoft, IBM; **MySQL = well-known open-source DBMS**.
  - **Database system** = DBMS + databases.

## Lesson 2 — File-Based vs Database Approach (reading + 4-min video)
- **File-based approach:** each application stores its data in its own dedicated files; files hold only the data, while the data *definitions/descriptions* live inside each application separately. Example: invoicing, CRM, GIS each with their own file; CustomerNr and CustomerName appear in all three = duplication.
- Video walk-through of the problems (company with customer relations, billing, marketing each holding customer name + address):
  1. **Duplication** → wasted storage.
  2. **Inconsistency** → customer moves, customer relations updates their file, billing still invoices the old address. Operational + strategic impact.
  3. **Concurrency control problem** → two apps modifying the same file at once, apps see inconsistent data.
  4. **Integration is very hard** → every application must be updated because files are **tightly coupled** to applications.
  - File-based is fine for a single researcher/engineer whose data is used by one app and no one else; inappropriate for multi-application organizations.
- **Database approach:** all data stored and managed centrally by a DBMS. Applications interface with the DBMS, not their own files; DBMS serves data on request. **One and only one copy** of the data; update the address once, every app sees consistent data. Applications are **decoupled** from data.
- DBMS holds both **raw data** and the **catalog** (data definitions = metadata). Example entities: CustomerInfo(CustomerNr, CustomerName, ZipCode, VATcode), CustomerRl(CustomerNr, Turnover). Key difference: data definitions are managed by the DBMS, not embedded in applications. Superior for efficiency, consistency, maintenance.
- Think-about questions the reading poses: shortcomings besides duplication? (inconsistency, concurrency, integration, tight coupling.) When is file-based appropriate? (single app / single user, no sharing.)

## Lesson 3 — Elements of a Database System (reading)
- Distinguish **data definitions** (description) from the **actual data**. A **database model / schema** describes the data at different levels: items, characteristics, relationships, constraints, storage details.
- **Four data models** in a database model (a good data model = start of every successful DB application):
  1. **Conceptual** — high-level description of data items, characteristics, relationships (business view, implementation-independent).
  2. **Logical** — maps the conceptual model to a specific implementation environment (e.g. relational).
  3. **Internal** — physical storage details.
  4. **External (views)** — subsets of the logical model tailored to specific applications/user groups.
- **Three-layer architecture** (top → bottom): **external layer** (views per department: Finance sees invoice/product/price; Customer Service sees customer/ordered product/delivery address; Logistics sees delivery/date/address/product) → **conceptual/logical layer** (Product, Customer, Invoice, Delivery with their attributes and relationships) → **internal layer** (physical storage devices, e.g. London/Washington/Moscow). Views control access and enforce security; hide the rest of the DB; a view can serve one or more apps.
- **Data independence:** changes in one layer have minimal impact on others.
  - **Physical data independence** = reorganize physical storage without touching the logical/external layers.
  - **Logical data independence** = change the conceptual/logical model with minimal impact on the external layer (apps/views).
- **Catalog** = heart of the DBMS, stored in the DBMS; holds metadata: definitions of view, logical, and internal models and keeps them consistent. ⚠️ **The conceptual model is typically NOT stored in the catalog** (classic quiz trap).
- **Users (in pipeline order):** information architect (designs conceptual model from business-user requirements) → database designer (conceptual → logical + internal) → DBA (implements in a DBMS, monitors, maintains) → application developers (Java/Python apps) → business users (run apps / analytics).
- **Languages:** **DDL** (Data Definition Language, used by the DBA to express external/logical/internal models) · **DML** (Data Manipulation Language: retrieve, insert, delete, modify; embedded in a program or interactive front-end). **SQL offers both DDL and DML** for relational DBMSs.
- **Advantages of database systems:** manage structured, semi-structured, and unstructured data; data independence (physical + logical); database modeling; managing data redundancy; integrity rules; concurrency control; backup and recovery; data security; performance utilities.

## Canvas Week 1 objectives: differentiate file vs database approach; explain the key elements of a database system; identify advantages of database systems/management.
## Canvas deliverables: Discussion "1 — Data management and data analytics" (100 pts, due Sep 13, locked until intro unlock) + Attestation.
