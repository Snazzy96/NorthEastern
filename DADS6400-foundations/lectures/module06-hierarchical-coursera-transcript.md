# Module 6 — Lesson 2: Hierarchical Clustering (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/gUI2V/hierarchical-clustering
**Duration:** 4 min 28 sec
**Captured:** 2026-06-07 (Module 6 prep)

---

## The core idea

Hierarchical clustering groups similar data points into a **family tree** structure, where each branch is a cluster of closely related data.

**Two styles:**
- **Agglomerative** — bottom-up (each point starts alone, closest clusters merge step by step)
- **Divisive** — top-down (all data starts as one cluster, splits down)

---

## Key advantage over K-means

- **No need to define the number of clusters upfront.** With k-means you specify K; hierarchical clustering evolves naturally and lets the data guide the process.
- Produces a **multilevel taxonomy** of data → more granular insight.

---

## The Dendrogram ← quiz target

A **tree-like diagram** illustrating the arrangement of clusters formed during hierarchical clustering.
- Each **branch** = a possible cluster
- Branches show how clusters are **linked**
- The **height of a branch = the distance / dissimilarity between clusters** (the height at which two clusters merge = how far apart they are)
- Examining branch length/depth shows the strength of relationships between points

---

## Agglomerative process (the common one)
1. Each data point starts as its **own standalone cluster**
2. Step by step, the **closest clusters merge** into larger ones
3. Continues until all points unite into a **single comprehensive cluster**

Example: 5 individuals by income + age, using **Euclidean distance**. Similar people (e.g. Alice & Bob) cluster first at low distance; distinct ones (Charlie) join at higher distance.

---

## Linkage criteria ← likely quiz content

The linkage criterion defines **how you measure distance between two clusters** (not just two points), which changes how data gets grouped:

| Linkage | Measures | Tends to produce |
|---|---|---|
| **Single** | closest points between clusters | long, chain-like clusters; good for elongated distributions |
| **Complete** | furthest points between clusters | compact, evenly-sized clusters; good for spherical clusters |
| **Average** | average distance across all points | balance between single and complete |
| **Centroid** | distance between cluster center points | effective for well-separated data, but sensitive to outliers |

Right choice depends on your data and goals (single = elongated shapes, complete = compact spherical).
