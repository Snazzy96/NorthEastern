# Milestone #2: Conceptual + Logical Model, Canvas spec + rubric

Captured 2026-10-25 from Canvas assignment 3261713. Due Sun Oct 25 11:59 pm ET = **Mon Oct 26 12:59 pm KST**. 100 pts.

## Key tasks
- Conceptual design via (E)ER model AND UML model, based on the business requirements from the proposal.
- Key attributes, cardinalities, and any unsupported business requirements documented.
- Map the conceptual model to a relational model. All relations declared and normalized, PKs and FKs specified with NOT NULL/NULL ALLOWED.
- Unsupported cardinalities and constraints documented.
- 6-9 pages (excluding citation/reference page). Word or PDF. 12-pt Arial, 1 in margins, double spaced, APA.
- Not copied from the Sober case, peers, or online. Turnitin. AI line on the page (Alex's call: no AI disclosure, not re-litigated).

## Rubric (100)
| Criterion | Pts | Top band |
|---|---|---|
| Conceptual Models (EER + UML) | 30 | clear, complete, accurately reflect all business requirements, keys/entities/relationships/cardinalities right |
| Logical (Relational) Model | 30 | all relations correctly mapped, normalized, PK/FK/NULL fully defined |
| Constraints and Unsupported Requirements | 30 | clearly documents unsupported requirements, cardinalities, limitations |
| Submission Quality | 10 | |

Milestone 1 was 99/100. Only note: "a few additional relationship details could make it fully complete," so M2 spells out every relationship in a numbered list.

## Build
`draw_eer.py` / `draw_uml.py` (Anaconda python, matplotlib, `diagram_lib.py` copy with M2 helpers) then `build_m2_docx.py` (system python, python-docx). Word page check 2026-10-25: 10 pages total, title p1, body p2-9, references p10.
