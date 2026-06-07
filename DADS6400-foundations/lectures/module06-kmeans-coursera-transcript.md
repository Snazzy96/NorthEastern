# Module 6 — Lesson 1: K-Means Clustering (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/WhrOJ/k-means-clustering
**Duration:** ~6 min
**Captured:** 2026-06-07 (Module 6 prep)

---

## What K-means is

K-means is a **partitional** clustering method that organizes data into **K distinct groups** based on their characteristics, where K = the number of clusters. Used in market segmentation, data compression, pattern recognition.

Celebrated for **simplicity and efficiency**, especially with **well-separated, round (spherical) clusters.**

---

## The algorithm (iterative) ← quiz target

1. Randomly select **K points as initial centroids**
2. Assign each data point to the **nearest centroid** (typically by **Euclidean distance**)
3. Recalculate each centroid as the **mean (center) of the points assigned to it**
4. Repeat assignment + recalculation until **centroids stabilize** (convergence — no further significant movement)

**Key caveat:** K-means finds a **local minimum, not a global one**. The result depends on the initial random centroid placement → **run K-means multiple times** to get a good result.

**Core objective:** minimize the **within-cluster variance** (group similar points, keep different groups apart).

---

## Limitations ← likely quiz content

- **Sensitive to initial centroid choice** — different starts → different (sometimes sub-optimal) results
- **Struggles with non-spherical shapes** — works best on circular clusters, bad at arbitrary shapes
- **Struggles with clusters of varying density and size** — can misclassify points in dense areas, miss small clusters next to big ones
- **Sensitive to outliers** — outliers drag centroids around, hurting accuracy
- **Hard clustering** — each point is strictly assigned to exactly ONE cluster (can't capture points that could belong to multiple)
- **K must be specified in advance** — not always practical when natural groupings are unknown

---

## Choosing K — the Elbow Method ← quiz target

A heuristic for picking the number of clusters:
1. Run K-means for a **range of K values**
2. For each K, compute the **Within-cluster Sum of Squares (WSS)** (a.k.a. SSE from Module 5)
3. Plot WSS vs number of clusters → produces a curve
4. Find the **"elbow"** — the point where the rate of decrease in WSS **sharply changes** (flattens out)
5. The K at that elbow is the appropriate choice

**Rationale:** as K increases, WSS keeps dropping (smaller clusters). But after the elbow, the reduction becomes marginal — extra clusters stop meaningfully explaining variance. The elbow is where the benefit of more clusters starts to diminish.

> Ties directly to Module 5's SSE. WSS = SSE. Elbow method = the "find optimal k" use of SSE mentioned in the Cluster Validity lesson.
