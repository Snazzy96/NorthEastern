# DADS6700 Module 5 — Organizational Aspects of Data Management (Week 5, due Mon Oct 12 12:59 KST)

Captured 2026-10-02 from Coursera Part 1 Module 5 (4 readings + summary). **Quiz #2 (10 pts, 14 min, closed-book) is this module** and likely covers M3–M5. Alex takes it himself. 4 Coursera Assess Your Learning quizzes too (Catalog, Data Quality, Data Governance, Roles). No discussion or homework this week.

## 1. Database catalog (a.k.a. data dictionary, data repository)
- Stores the **definitions of the view (external), logical, and internal data models** and keeps them in sync. Those definitions = **metadata**.
- Trap: the **conceptual** model is typically **NOT** stored in the catalog.
- "Heart of the database system." Metadata needs modeling and managing just like raw data.
- What's in it: physical data location, data owner, access privileges, data definitions, data items in a transaction, replication info, integrity rules, plus **statistics** about the data and its usage.
- Who uses it: end users, app developers, and the DBMS itself. The **DDL compiler** generates the definitions. The **DML compiler + query processor** read the metadata (and statistics) to pick the optimal access path. DBAs use the statistics for tuning.
- Integrated catalog (part of the DBMS) is preferred over standalone (manually updated).
- Should support: an extensible metamodel, import/export of definitions, metadata reuse, continuous enforcement of integrity rules, user access control on metadata.
- Vendor names: **Oracle = data dictionary · SQL Server = system catalog · DB2 = DB2 catalog / system catalog · MySQL = information schema.**

## 2. Data quality (DQ)
- Definition: **"fitness for use."** Relative, so the same data can be fine for finance reporting and poor for trading.
- **GIGO** (garbage in, garbage out): good tech + bad data = bad decisions. Example: stale customer addresses → lost bills → lost revenue.
- Hits operations (customer satisfaction, costs, employee satisfaction) and strategy (decision quality). Gets worse as databases grow.
- **Wang et al. (1996) framework, 4 categories:**
  - **Intrinsic:** accuracy, objectivity, reputation
  - **Contextual:** completeness, appropriate amount, value-added, relevance, timeliness, actionable
  - **Representation:** interpretable, easily understandable, consistency, concisely represented, alignment
  - **Access:** accessibility, security, traceability
  - Traps: **timeliness and completeness are contextual** (not intrinsic). **Consistency is representation.** **Security and traceability are access.** Reputation is intrinsic.
- Common causes: multiple data sources (inconsistency), subjective judgment in data production (bias), limited computing resources (forced aggregation), large volumes (hurts accessibility), changing data needs (relevance, e.g. COVID), different processes updating the same data (duplicates/inconsistency).

## 3. Data governance
- Goal: manage and safeguard DQ by **measuring, monitoring, improving** the DQ dimensions. Clear roles; treat data as an **asset, not a liability**.
- Frameworks: **TDQM**, TQM, CMMI, ISO 9000, CobiT, DMBOK, ITIL, Six Sigma.
- **TDQM cycle = Define → Measure → Analyze → Improve** (iterative).
  - Define: pick the relevant DQ dimensions.
  - Measure: metrics, e.g. % records with wrong address (accuracy), % missing birth dates (completeness), last-updated indicator (timeliness).
  - Analyze: find root causes.
  - Improve: e.g. periodic address verification, make birth date mandatory, alert when data not updated in 6 months.
- Reality: most firms are **reactive and ad hoc** because they don't see the added value.

## 4. Roles in data management
| Role | Does |
|---|---|
| **Information architect** (information analyst) | Designs the **conceptual** model, bridges business and IT, works with the DB designer on EER vs UML and tooling |
| **Database designer** | Translates conceptual → **logical + internal** models, helps devs define external views, sets **naming conventions** |
| **Data owner** | **Final authority on access and usage** of the data; can be producer, consumer, or third party; can insert/update; can be asked to check/complete a field |
| **Data steward** | **DQ expert** for business data AND metadata; runs regular DQ checks, starts corrective measures and root-cause work, helps design preventive measures |
| **DBA** | **Implements and monitors** the database; works with network/system managers and DB designers |
| **Data scientist** | Analyzes data with advanced techniques for new insights; multidisciplinary (ICT + quant + business + communication + creativity) |

Traps: owner = *authority/decides access*; steward = *quality*; architect = *conceptual*; designer = *logical/internal*; DBA = *implementation/monitoring*.

## Module 5 summary
Catalog role, DQ importance + dimensions, governance as a culture that protects DQ. Next (M6): the relational model as the logical/internal model.
