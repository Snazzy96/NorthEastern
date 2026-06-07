# Module 6 — Lesson 3: DBSCAN (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/aqM8A/dbscan
**Duration:** 2 min 3 sec
**Captured:** 2026-06-07 (Module 6 prep)

> DBSCAN = Density-Based Spatial Clustering of Applications with Noise. The "density-based" family from Module 5 Lesson 1.

---

## What makes DBSCAN different ← quiz target

- **Does NOT require the number of clusters specified in advance** (unlike k-means). The data's density determines the clusters.
- **Robust to noise / handles outliers well** — it explicitly labels outliers as noise instead of forcing them into a cluster.
- Great for **geospatial clustering** (regions of high activity) and **anomaly detection** (isolating irregular patterns).

Operates on the ideas of **density, reachability, and connectivity.**

---

## Three types of points ← quiz target

1. **Core points** — have at least a minimum number of other points within a specified radius. These form the **heart of a cluster.**
2. **Border points** — within the radius of a core point, but **don't have enough neighbors** to be core points themselves. Edge of a cluster.
3. **Noise points** — fit into neither category. These are the **outliers** (DBSCAN's ability to handle them is the key strength).

---

## Two parameters ← likely quiz content

- **Epsilon (ε)** — the **radius** of the neighborhood around each point. The maximum distance at which two points count as being in the same neighborhood.
- **Minimum points (MinPts)** — the **minimum number of points** required within a neighborhood to form a dense region. A point needs at least MinPts within its ε-radius to qualify as a **core point.**

---

## Quick contrast with the other two (for the "choosing" lesson)
- **K-means:** must pick K, struggles with non-spherical shapes + outliers, hard assignment.
- **Hierarchical:** no K upfront, dendrogram, but computationally heavier.
- **DBSCAN:** no K upfront, finds arbitrary shapes, labels noise — but sensitive to its ε/MinPts settings and struggles when clusters have very different densities.
