# Module 5 — Lesson 4: Cluster Validity (Internal and External Validation) (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/9K3yi/cluster-validity
**Duration:** 10 min 34 sec
**Captured:** 2026-06-07

> ⚠️ The heaviest lesson in the module (10 min video + a 1-HOUR reading + its OWN graded Coursera assessment). Lots of named metrics with formulas. Very likely the bulk of the quiz comes from here.

---

## The core question

We found clusters — but **how do we know if they're any good?** That's cluster validity: a measure of how well the clustering algorithm performed.

**Two main types of validation:**
1. **Internal validation** — assesses the clustering using only the **data itself** (intrinsic information). No outside labels.
2. **External validation** — compares the clustering result to an **external known truth** (labeled data / benchmark / "ground truth").

---

## Internal validation

Two fundamental concepts:
- **Cohesion** — how **near** data points within a single cluster are to each other = **compactness**. High cohesion = points closely related = desired.
- **Separation** — how **distinct / well-parted** the clusters are from one another. High separation = clearly differentiated, little ambiguity.

**The goal: high cohesion WITHIN clusters + high separation BETWEEN clusters.**

### Internal metrics

**SSE (Sum of Squared Errors)**
- Quantifies variance within each cluster by summing the **squared distances from each data point to its cluster's centroid**.
- Formula uses: K = number of clusters, Ci = set of points in cluster i, x = a point in Ci, μi = centroid of Ci.
- **Lower SSE = points closer to their centroids = higher cohesion.** We minimize it.
- Key use: **finding the optimal number of clusters** — the point where adding more clusters doesn't significantly improve SSE. (This is the elbow-method idea.)

**Dunn index**
- Aims to identify clusters that are **compact AND well-separated**.
- Numerator = smallest distance between any two points NOT in the same cluster (inter-cluster **separation**).
- Denominator = largest distance between any two points WITHIN the same cluster (intra-cluster **cohesion**).
- **Higher Dunn index = better** (maximizes inter-cluster distance, minimizes intra-cluster distance).

**Silhouette index** ← very likely quiz target
- High value = data point is well matched to its own cluster and distinctly separated from others.
- **a(i)** = average distance from point i to other points in its **own** cluster (cohesion).
- **b(i)** = smallest average distance from point i to points in a **different** cluster (separation).
- **Interpreting the average score:**
  - close to **+1** → high quality clustering
  - close to **0** → overlapping clusters; points could belong to multiple clusters
  - close to **−1** → poor clustering
- Captures both tightness within and separation between clusters.

---

## External validation

Compares clustering results to a **pre-defined external standard (ground truth)**. Useful when the true classification is known (supervised learning / labeled datasets). Provides a quantitative benchmark so the clustering aligns with real-world classifications.

### The binary contingency table (cornerstone of external validation)
Contrasts clustering outcomes against ground truth, four quadrants:
- **TP (True Positive)** — clustering correctly puts items in the same group
- **FP (False Positive)** — items mistakenly grouped together
- **TN (True Negative)** — items correctly identified as NOT belonging together
- **FN (False Negative)** — clustering fails to group items that should be together

### External metrics ← likely quiz targets
- **Precision (P)** = TP / (TP + FP). Of all positive predictions, how many were correct?
- **Recall** (a.k.a. sensitivity / true positive rate) = TP / (TP + FN). Of all actual positives, how many did we correctly find?
- **Jaccard coefficient** — similarity / "intersection over union"; how well positive predictions align with actual positives. *(Carryover from Lesson 3.)*
- **Rand index** — measures how many pairs of elements are correctly assigned to the same or different clusters in BOTH predicted and true clusterings. Ranges **0 to 1**; **1 = perfect agreement**, higher = more similar.
- **Fowlkes–Mallows Index (FMI)** — the **geometric mean of precision and recall** (focuses on true-positive pairs). Useful when true labels are known. Ranges **0 to 1**; **1 = perfect agreement**, higher = stronger concordance. Balances precision and recall.

---

## Quick reference — every named metric in this lesson

| Metric | Type | Higher is better? | One-line |
|---|---|---|---|
| **SSE** | Internal | No (minimize) | Squared distance of points to their centroid; find optimal k |
| **Dunn index** | Internal | Yes | min inter-cluster dist / max intra-cluster dist |
| **Silhouette** | Internal | Yes (+1 best) | balances a(i) cohesion vs b(i) separation per point |
| **Precision** | External | Yes | TP / (TP+FP) |
| **Recall** | External | Yes | TP / (TP+FN) |
| **Jaccard** | External | Yes | intersection over union of positives |
| **Rand index** | External | Yes (0–1) | fraction of pairs assigned consistently |
| **Fowlkes–Mallows (FMI)** | External | Yes (0–1) | geometric mean of precision & recall |
