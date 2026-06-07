# Module 6 — Teaching Outline (Clustering Algorithms)

> Built 2026-06-07 from the 4 Coursera transcripts (in `lectures/`). No textbook readings this module. Module 6 = the algorithms that DO the clustering Module 5 set up.

---

## The mental model (ties M5 → M6)

Module 5 taught: what clustering is, how to measure similarity (distance metrics), how to validate (SSE/silhouette/etc.). **Module 6 = the three actual algorithms**, each a different family from M5 Lesson 1:
- **K-means** = the partitioning family
- **Hierarchical** = the hierarchical family
- **DBSCAN** = the density-based family

**PQ analogy:** still "Group By where you don't define the groups," but now you're picking the *engine* that decides the groups — and each engine has different rules and quirks.

---

## 1. K-Means ← biggest quiz target

**Algorithm (memorize the loop):**
1. Pick K initial centroids (randomly)
2. Assign each point to its nearest centroid (Euclidean)
3. Move each centroid to the mean of its assigned points
4. Repeat 2-3 until centroids stop moving (convergence)

**Key facts:**
- Goal: minimize **within-cluster variance**
- Finds a **local** minimum, not global → run multiple times
- **Must specify K in advance**
- **Hard clustering** (each point in exactly one cluster)

**Weaknesses:** sensitive to initial centroids, sensitive to outliers, bad at non-spherical / varying-size / varying-density clusters.

**Choosing K — Elbow Method:** plot WSS (within-cluster sum of squares = SSE) vs K; the "elbow" where the curve flattens is the right K.

---

## 2. Hierarchical Clustering

- **Agglomerative** (bottom-up): each point starts alone, merge closest pairs up to one big cluster. ← the common one
- **Divisive** (top-down): start with everything in one, split down.
- **No need to pick K upfront** (big advantage over k-means).
- **Dendrogram** = tree diagram; **branch height = distance/dissimilarity at which clusters merge.** Cut the tree at a height to get clusters.

**Linkage criteria** (how to measure distance between two clusters):
| Linkage | Uses | Produces |
|---|---|---|
| Single | closest points | long chain-like clusters |
| Complete | furthest points | compact, even clusters |
| Average | avg of all pairs | balance |
| Centroid | cluster centers | good for separated data, outlier-sensitive |

---

## 3. DBSCAN (Density-Based)

- **No K upfront**, handles **noise/outliers**, finds **arbitrary shapes**.
- **Three point types:** **core** (≥ MinPts neighbors within radius), **border** (near a core but not enough neighbors), **noise** (neither = outlier).
- **Two parameters:** **epsilon (ε)** = neighborhood radius; **MinPts** = min neighbors to be a core point.

---

## 4. Choosing the right algorithm

| If you... | Use |
|---|---|
| have big data, spherical clusters, know K | **K-means** |
| have small data, want the hierarchy | **Hierarchical** |
| have noisy data, weird shapes, don't know K | **DBSCAN** |

Examples: K-means → customer segmentation; Hierarchical → genetic data; DBSCAN → environmental/geospatial.

---

## Priority tiers

**Highest (quiz + lab almost certain):**
1. K-means algorithm steps + "minimize within-cluster variance" + must pick K + local minimum
2. Elbow method (WSS vs K) for choosing K
3. Dendrogram (height = merge distance) + agglomerative vs divisive
4. DBSCAN core/border/noise + epsilon/MinPts
5. Which algorithm for which situation (the choosing lesson)

**Medium:**
- Linkage criteria (single/complete/average/centroid)
- K-means weaknesses (outliers, non-spherical, hard clustering)
- Quiz is "Clustering Algorithms AND Cluster Evaluation" → expect Module 5 validation metrics mixed in (silhouette, SSE, precision/recall)

**Lower:**
- Exact distance/centroid formula notation
- Divisive mechanics (rare in practice)

---

## Lab connection

`Module6.ipynb` not downloaded yet. Likely uses `sklearn.cluster` (KMeans, AgglomerativeClustering, DBSCAN) on a sample/iris-style dataset, probably with the elbow method and/or a dendrogram. The 100/100 formula still applies: run clean in order, complete/fix anything left open with a why-comment, 2 examples each explained, 1 HomeRelay synthetic example (e.g. **k-means on synthetic tickets by cost + response time to find natural service-tier groups** — a real clustering use case for the product). Keep it course-level ([[feedback_match_course_level]]).

---

## Carryover for the review week

This is where the 1-hr/day review pays off — Module 6's quiz ("Algorithms AND Cluster Evaluation") reaches back into Module 5's validation metrics, and Project 1 (Jun 21) is a full clustering project. Solidify M5 + M6 together.
