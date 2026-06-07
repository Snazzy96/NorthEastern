# Module 5 — Canvas Pages (Hands-On Lab)

**Captured:** 2026-06-07 (live, via Chrome MCP)
**Module due:** Sun Jun 7, 11:59 p.m. ET (= Mon Jun 8, 12:59 PM KST)
**Lab assignment available until:** Jun 10, 11:59 PM ET (late window per syllabus penalties)

---

## 5 — Hands-On Session Lab (100 pts)

**Submission format:** `.ipynb` file upload
**File name format:** `[YourName.Module 5 Lab.ipynb]` → `Houston.Module 5 Lab.ipynb`

**Files to download from Canvas:**
- `Module5.ipynb` (the starter notebook)

---

### Tasks

**Step 1**
- Download `Module5.ipynb` from Canvas
- Upload into Jupyter, open it, run all the existing code blocks
- Follow along, experiment, run all provided cells

**Step 2** — Add the three code blocks below with print statements + rationale comments. Run each after writing it.

- **Code Block #1 — Similarity Matrix**
- **Code Block #2 — Jaccard Coefficient**
- **Code Block #3 — Contingency Matrix**

> ⚠️ **IMPORTANT difference from Module 4:** the Canvas page does NOT paste the actual code for these three blocks (Module 4 gave the full code; this one only gives the headers). The actual starter code + any scaffolding for these blocks must be inside `Module5.ipynb`. **We need that notebook downloaded before we can build the lab.** Drop it in Downloads and I'll read it.

---

### What the three blocks map to (from the Coursera lessons)

This lab is testing the **Lesson 3 + Lesson 4** material specifically, NOT the visualization/k-means intro:

- **Similarity Matrix** → proximity measures (Lesson 3). A matrix of pairwise similarity/distance between objects.
- **Jaccard Coefficient** → binary-attribute similarity (Lesson 3): shared present attributes ÷ total unique present attributes. Also reappears in Lesson 4 external validation.
- **Contingency Matrix** → external validation (Lesson 4): the binary contingency table (TP / FP / TN / FN) comparing clusters to ground truth. `sklearn.metrics.cluster.contingency_matrix` or `pd.crosstab` are the likely tools.

---

### Rubric (100 pts — identical to Modules 2/3/4)

| Criterion | Pts | Standard |
|---|---|---|
| **Code Execution** | 50 | Successfully executed all code in proper sequence |
| **Rationale / Purpose** | 40 | Clearly explained the rationale and purpose behind each change |
| **Additional Examples** | 10 | Incorporated additional examples from practice materials |

---

### Winning playbook (confirmed 100/100 on Modules 3 + 4 — see feedback_lab_grading_formula memory)

1. **Run starter clean, in proper sequence** — Restart Kernel + Run All before download so execution counts are strictly increasing.
2. **Find ≥1 deprecation/modernization** to fix with a why-comment (the move Swetha explicitly praises). Watch for `sklearn` API changes, or `contingency_matrix` import paths.
3. **2+ additional examples**, each running clean with a one-sentence explanation.
4. **Frame at least one example as a real HomeRelay use case** with clearly-labeled synthetic data — this drew the strongest praise on Module 4 ("made the analysis feel practical and relevant"). For clustering: e.g. cluster synthetic maintenance tickets by (cost, response_time) to find natural service-tier groupings, or a Jaccard similarity between vendors based on which trades they cover.
5. **Comments in Alex's plain voice** — commas not em-dashes, "Precautions:" over "Note:", concise (not verbose — calibrated 2026-05-31).
