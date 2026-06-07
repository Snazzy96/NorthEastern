# Module 6 — Lesson 4: Choosing Appropriate Clustering Algorithms (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/kqesd/choosing-appropriate-clustering-algorithms
**Duration:** 1 min 45 sec
**Captured:** 2026-06-07 (Module 6 prep)

> The "which algorithm when" summary lesson. Likely quiz content — pairing each algorithm to its best use case.

---

## The three algorithms at a glance

- **K-means** — efficient on **large datasets**; best for **well-separated, spherical clusters**
- **Hierarchical** — reveals **data hierarchies**; preferable for **smaller datasets**
- **DBSCAN** — handles **noise** and discovers **arbitrary-shaped (non-linear) clusters**

---

## Factors to consider when choosing ← quiz target

1. **Dataset size and dimensionality**
2. **Expected shape and size** of clusters
3. **How the data deals with noise and outliers**
4. **Whether you already know the number of clusters** you're looking for

---

## Algorithm strengths

| Algorithm | Strength | Best for |
|---|---|---|
| **K-means** | Fast and efficient | Well-separated spherical clusters, large data |
| **Hierarchical** | Detailed data insights | Small datasets, seeing hierarchy |
| **DBSCAN** | Handles noise + non-linear shapes | Complex datasets with noise/arbitrary shapes |

---

## Practical scenarios (matching examples) ← likely quiz content

- **K-means** → customer segmentation with larger datasets
- **Hierarchical** → genetic data analysis
- **DBSCAN** → environmental studies where data patterns are irregular and contain noise

---

## Decision cheat-sheet

- Know K + spherical + big data → **K-means**
- Want the hierarchy / small data → **Hierarchical**
- Don't know K + weird shapes + noisy → **DBSCAN**
