# Milestone #3: MySQL implementation + Python app, Canvas spec + rubric

Captured 2026-11-07 from Canvas assignment 3261706. Due Sun Nov 22 11:59 pm ET = **Mon Nov 23 12:59 pm KST**. 100 pts. Text entry or file upload. Page says "You will not receive a grade for this assignment at this time, but you will receive feedback" (still has a 100-pt rubric).

## Key tasks
1. Create the database in MySQL: full DDL script (CREATE DATABASE + all tables), run it, **screenshot of successful creation** (Workbench or terminal).
2. Populate: INSERT scripts (or documented loading), **around 20 rows in each table**.
3. **5-8 SQL queries**, easier to more complex, some with JOINs, query text + result (screenshot or copied output) for each.
4. Jupyter notebook connecting to MySQL (e.g. mysql connector, "provide your username, password and other details"), run 3-4 queries, results into DataFrames, **at least 3 readable labeled plots**.

Submission includes: the SQL script (CREATE DATABASE, CREATE TABLE), screenshot of creation, data insertion, 5-8 queries in MySQL Workbench, entire notebook.
Word or PDF, **8-10 pages excluding references**, 12-pt Arial, 1 in margins, double spaced, APA, cite assigned readings. Turnitin. AI line on the page (Alex's standing call: no AI disclosure).

## Rubric (100, 5 x 20)
| Criterion | Top band (20) |
|---|---|
| MySQL Database Creation | full DDL correct, runs without errors, all tables/keys/constraints created, screenshot clearly shows creation |
| Data Population | sufficient valid sample data (~20 rows/table), clear INSERT scripts or documented loading |
| SQL Queries | 5-8 correct queries, increasing complexity, multiple JOINs, results shown clearly for each |
| Application (Python or R) | notebook connects, runs 3-4 queries, DataFrames, at least 3 clear labeled plots |
| Submission Quality | well organized, clearly written, meets page length, high readability |

## Lessons carried from M2 (96/100)
- EER/UML 28/30: "improve the visual readability ... make some attributes and relationship details easier to distinguish."
- Relational 29/30: "slightly more explicit clarification of a few mapping decisions and their corresponding relational constraints."
- Submission quality 9/10: "improve diagram resolution and presentation."
So for M3: crisp full-resolution screenshots cropped to what matters, and spell out how each M2 constraint (Table 2 rules 1-11) became DDL.

## M2 promise to keep
"Milestone 3 builds these 14 tables in MySQL with the CHECK and UNIQUE constraints from Table 2 and triggers for rules 3 through 6."
