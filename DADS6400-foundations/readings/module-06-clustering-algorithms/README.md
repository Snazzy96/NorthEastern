# Module 6 — Clustering Algorithms (Reading Folder)

> **Due Sun Jun 14, 11:59 p.m. ET = Mon Jun 15, 12:59 PM KST**
> **Captured 2026-06-07 live (Canvas Module Flow + all 4 Coursera lessons via Chrome MCP).**

## Good news: Module 6 is LIGHT on reading

Unlike Module 5 (which had 4 textbook chunks across 3 books), the Canvas Module 6 Module Flow has **NO textbook readings** — just the 4 Coursera lessons + lab + quiz. The heavy lift next week is the **1-hr/day review of Modules 1-6**, not Module 6 itself.

## Module Flow (prescribed order from Canvas)

1. **Coursera Lesson 1** — K-Means Clustering (video 6m)
2. **Coursera Lesson 2** — Hierarchical Clustering (video 4m)
3. **Coursera Lesson 3** — DBSCAN (video 2m)
4. **Coursera Lesson 4** — Choosing Appropriate Clustering Algorithms (video 1m)
5. **Canvas 6 — Hands-On Session Lab** (100 pts, due Jun 14)
6. **Canvas 6 — Quiz: Clustering Algorithms and Cluster Evaluation** (100 pts, due Jun 14)

**Coursera graded assessments:** 3 (one each for K-Means, Hierarchical, DBSCAN). Each ≥80%.

## What Module 6 covers

This is Module 5's deeper half — Module 5 was "what clustering is + how to measure similarity + how to validate." Module 6 is "the actual algorithms that DO the clustering":

1. **K-Means** — partitional; pick K; iterative (assign to nearest centroid → recompute centroid → repeat); minimizes within-cluster variance; local minimum so run multiple times; the **Elbow Method** (WSS vs K) to choose K. Sensitive to init, outliers, non-spherical shapes; hard clustering.
2. **Hierarchical** — agglomerative (bottom-up) vs divisive (top-down); **dendrogram** (height = merge distance); **linkage criteria** (single/complete/average/centroid); no need to pick K upfront.
3. **DBSCAN** — density-based; **core / border / noise** points; params **epsilon (radius)** + **MinPts**; no K upfront; handles noise + arbitrary shapes.
4. **Choosing** — match algorithm to data: K-means (big, spherical, known K), hierarchical (small, want hierarchy), DBSCAN (noisy, arbitrary shapes, unknown K).

## Files captured (in lectures/)

- `module06-kmeans-coursera-transcript.md` — Lesson 1 (k-means + elbow method)
- `module06-hierarchical-coursera-transcript.md` — Lesson 2 (dendrogram + linkage)
- `module06-dbscan-coursera-transcript.md` — Lesson 3 (core/border/noise, eps/MinPts)
- `module06-choosing-algorithms-coursera-transcript.md` — Lesson 4 (which algorithm when)

## Still needed

- **`Module6.ipynb`** — the lab starter, not yet downloaded. Canvas lab page + the notebook will show the required code blocks (Module 5 gave full code inside the notebook). Download when starting the lab and I'll read it.
- The quiz is titled **"Clustering Algorithms and Cluster Evaluation"** — note "Cluster Evaluation," so it likely pulls in Module 5's validation metrics (SSE/silhouette/Dunn/precision/recall) too. The review week covers this.
