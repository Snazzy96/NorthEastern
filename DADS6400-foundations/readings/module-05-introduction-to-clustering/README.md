# Module 5 — Introduction to Clustering Techniques (Reading Folder)

> **Due Sun Jun 7, 11:59 p.m. ET = Mon Jun 8, 12:59 PM KST**
> **Captured 2026-06-07 live from Canvas Module 5 Module Flow + Coursera (via Chrome MCP).**

## ⚠️ This module is a real step up from Module 4

Module 4 (EDA) was light: one chapter "review," two short videos. **Module 5 is heavier and is the first true ML topic:**
- **4 reading chunks across TWO new textbooks** (not McKinney): Han *Data Mining: Concepts & Techniques* (Ch 10, Ch 2 §2.4) + Aggarwal *Data Mining: The Textbook* (Ch 3, Ch 6 §6.9.1–6.9.2)
- **4 Coursera lessons** (vs 2 in Module 4)
- **2 graded Coursera assessments** (Clustering Techniques + Cluster Validity) — vs 1 in Module 4
- Canvas lab + Canvas quiz

## Module Flow (prescribed order from Canvas)

1. **Read Ch 10** — Han, *Data Mining: Concepts & Techniques*, 3rd ed
2. **Coursera Lesson 1** — Introduction to Clustering Techniques (reading 30m + video 3m)
3. **Coursera Lesson 2** — Pattern Recognition using Clustering Techniques (reading 30m + video 2m)
4. **Read Ch 2, §2.4** — Han, *Data Mining: Concepts & Techniques*
5. **Read Ch 3** — Aggarwal, *Data Mining: The Textbook* (2015)
6. **Coursera Lesson 3** — Understanding Clustering Fundamentals (reading 15m + video 6m)
7. **Read Ch 6, §6.9.1 & 6.9.2** — Aggarwal, *Data Mining: The Textbook*
8. **Coursera Lesson 4** — Cluster Validity (reading 1h + video 10m)
9. **Canvas 5 — Hands-On Session Lab** (100 pts)
10. **Canvas 5 — Quiz: Introduction to Clustering Techniques** (100 pts)

## What Module 5 covers conceptually

### Four conceptual chunks (one per Coursera lesson)

1. **What clustering is + types of algorithms (Lesson 1):**
   - Clustering = grouping similar objects; finds structure in **unlabeled data**
   - 3 algorithm families: **partitioning** (k-means, globular clusters), **hierarchical** (agglomerative/divisive, tree structure), **density-based** (DBSCAN-style, arbitrary shapes, outlier-robust)

2. **Clustering as pattern recognition — k-means on Iris (Lesson 2):**
   - **Unsupervised**: the computer sees only coordinates, no labels
   - K-means minimizes within-cluster variance; often aligns with true labels but not always (overlap regions)
   - Key idea: clustering **discovers patterns**, it doesn't **know truths**

3. **Proximity measures + attribute types (Lesson 3):** ← dense
   - Similarity vs dissimilarity (distance) measures
   - Attribute types: **nominal**, **ordinal**, **binary**
   - **SMC** (simple matching coefficient) for nominal, **Jaccard** for binary
   - Distance metrics: **Euclidean**, **Manhattan**, **Minkowski** (generalizes both)

4. **Cluster validity (Lesson 4):** ← heaviest, has its own graded quiz
   - **Internal** validation (data only): cohesion vs separation, **SSE**, **Dunn index**, **silhouette** (−1 to +1)
   - **External** validation (vs ground truth): binary contingency table (TP/FP/TN/FN), **precision**, **recall**, **Jaccard**, **Rand index**, **Fowlkes–Mallows (FMI)**

## Files captured (in lectures/)

- `module05-clustering-techniques-coursera-transcript.md` — Lesson 1
- `module05-pattern-recognition-clustering-coursera-transcript.md` — Lesson 2
- `module05-clustering-fundamentals-coursera-transcript.md` — Lesson 3 (proximity/distance)
- `module05-cluster-validity-coursera-transcript.md` — Lesson 4 (validation metrics)

## Textbook access (SOLVED)

All textbook chapters are read via the **O'Reilly Learning Platform**: log in, choose **"Institution not listed"**, enter Alex's **Northeastern email** for full access. Books needed (none in local repo — only McKinney is): Han *Data Mining: Concepts & Techniques* (Ch 10, Ch 2 §2.4), Aggarwal *Data Mining: The Textbook* (Ch 3, Ch 6 §6.9), Xiong & Li *Data Clustering* (Ch 23). Full map in `lectures/module05-coursera-readings.md`. For the quiz + lab, the 4 captured video transcripts + teaching outline cover the testable concepts; the chapters add formula depth if wanted.

## Still needed

- **`Module5.ipynb`** — the lab starter. ⚠️ Canvas only gave the three block HEADERS (Similarity Matrix / Jaccard Coefficient / Contingency Matrix), NOT the code (Module 4 gave full code; this one doesn't). Download `Module5.ipynb` and I'll read the actual blocks before we build the lab.
