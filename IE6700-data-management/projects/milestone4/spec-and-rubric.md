# Milestone #4: NoSQL implementation (MongoDB), Canvas spec

Canvas text as relayed 2026-11-27 (condensed but complete). Due **Sun Dec 13, 2026** (11:59 pm ET = Mon Dec 14 12:59 pm KST). Rubric table not captured yet, check Canvas before submitting.

Implement the case study in NoSQL (MongoDB chosen). Fourth step of the Use Case Project.

1. **Environment Setup:** briefly describe how you installed and configured MongoDB. Include one screenshot showing a successful connection (MongoDB to Compass connection screen).
2. **Database Setup:** database name, collections, screenshot of the created database structure.
3. **Data Import:** dataset source (e.g., CSV exported from SQL); show the import window where you review fields (Compass import dialog); one screenshot after import showing documents visible in a collection.
4. **Queries (minimum 3):** each with a short description, the query itself, a screenshot of the output. The set must demonstrate: sorting/filtering; condition-based retrieval (date, numeric threshold); projection of selected fields; one aggregation/analytical query ($group, $lookup, $unwind, $project, $switch etc.).

**What to submit:** Word or PDF covering all of the above. **3-5 pages excluding citation/reference page.** 12-pt Arial (sans serif), 1-inch margins, double-spaced, APA style, cite assigned readings (textbook Chapter 11) where applicable. Original work (HomeRelay, not Sober). No AI-use section (Alex's standing call).

## How this folder maps to the spec
| Spec item | Where |
|---|---|
| Install/config + connection screenshot | paper "Environment Setup", Figure 1 (`screenshots/fig_connect.png`) |
| DB name, collections, structure screenshot | "Database Setup", Figure 2 (`fig_database.png`) |
| Dataset source, import dialog, documents after import | "Data Import", `export_csv.py`, `data/*.csv`, Figures 3-4 |
| 4 queries (filter/sort/projection, date+numeric, 2 aggregations) | "Queries", `queries.js`, Figures 5-8 |

Build: `python export_csv.py data <DAE>/Milestone4/data` → Compass GUI import → `python crop_figs.py` → `python build_m4_docx.py <out.docx>`.
Raw Compass captures are in `screenshots/raw/`. The MongoDB `homerelay` database is left populated on localhost:27017 for the Milestone 5 demo.
