# Module 5 — Teaching Outline (Clustering)

> Built 2026-06-07 from the four Coursera Lesson transcripts (in `lectures/`) + the Canvas Module Flow. Textbook chapters (Han, Aggarwal) not yet in repo — outline covers the testable concepts from Coursera; deepen against textbooks if/when available.
>
> **Module 5 is the first real ML topic and is heavier than Module 4.** Two graded Coursera assessments, four lessons, a lab testing Lesson 3+4 material. Budget more time than EDA took.

---

## Part 1 — What clustering IS (Lesson 1)

### The one-sentence definition
Clustering groups objects so that items in the same group (cluster) are **more similar to each other** than to items in other groups. It finds structure in **unlabeled data** → this makes it **unsupervised learning**.

**PQ/BI analogy:** like a "Group By" where you DON'T already know the groups — the algorithm discovers the categories instead of you defining them. (Contrast: in Power Query you group by a column you already have; clustering invents the grouping column.)

### Applications
Market segmentation, social network analysis (communities), medical imaging, risk grouping, athlete categorization.

### Three families of clustering algorithms ← quiz target
| Family | How it groups | Good for | Classic algorithm |
|---|---|---|---|
| **Partitioning** | Splits into non-overlapping subsets | Globular/hyperspherical clusters; efficient | **K-means** |
| **Hierarchical** | Builds a tree (dendrogram) at multiple granularities | Seeing nested relationships | Agglomerative (bottom-up), Divisive (top-down) |
| **Density-based** | Finds high-density regions | Arbitrary shapes, outlier-robust | DBSCAN |

---

## Part 2 — Clustering as pattern recognition (Lesson 2)

### K-means, intuitively
- **Unsupervised**: the algorithm sees only coordinates (e.g. petal length vs width), NOT the species labels. "A sea of black dots."
- It partitions points into k groups, **minimizing the variance within each cluster** (points pulled toward their cluster's center).
- On Iris it often recovers the true species groupings — but **not perfectly**, especially where species overlap.

### The big conceptual takeaway ← likely quiz framing
Clustering **discovers patterns**; it does **not know ground truth**. The labels we attach afterward come from our domain knowledge, not the algorithm. "The nuance between discovering patterns and knowing truths."

---

## Part 3 — Proximity measures + attribute types (Lesson 3) ← dense, quiz-heavy

### Similarity vs dissimilarity
- **Similarity** = how alike. **Dissimilarity** = how different = **distance**.
- They're inverses: similarity is a function of dissimilarity.
- Data layout: **rows = objects**, **columns = attributes**.

### Attribute types ← memorize
- **Nominal** — names/labels, no order (colors, vehicle types)
- **Ordinal** — ranked order, but gaps between ranks undefined (grades A–F)
- **Binary** — two states, **0 = absent, 1 = present**

### Similarity coefficients
- **SMC (Simple Matching Coefficient)** — for nominal: (# matching attributes) / (total attributes). Counts ALL matches including 0–0.
- **Jaccard coefficient** — for binary: (attributes present in BOTH) / (total UNIQUE attributes present in EITHER). **Ignores 0–0 matches.**
  - 0 = nothing in common, 1 = identical, between = partial overlap.
  - **SMC vs Jaccard is THE classic trap:** SMC counts 0–0 agreement, Jaccard doesn't. Use Jaccard when 0 = "absence" and absence isn't meaningful (e.g. shopping baskets, sparse data).

### Distance metrics (for numeric attributes) ← memorize
- **Euclidean** — straight-line distance ("as the crow flies"). Most common.
- **Manhattan** — city-grid distance; sum of absolute coordinate differences (no diagonals).
- **Minkowski** — the **generalization**: parameter *p* dials between them. **p = 1 → Manhattan, p = 2 → Euclidean.**

---

## Part 4 — Cluster validity (Lesson 4) ← heaviest, own graded quiz

### The two-way split ← the #1 thing to nail
- **Internal validation** — uses ONLY the data itself (no labels). "Is this clustering well-structured?"
- **External validation** — compares to a known **ground truth** (labels). "Does this clustering match reality?"

### Internal: cohesion + separation
- **Cohesion** = how tight points are WITHIN a cluster (compactness). Want HIGH.
- **Separation** = how distinct clusters are FROM each other. Want HIGH.
- Goal = **high cohesion + high separation**.

**Internal metrics:**
| Metric | Better when | What it does |
|---|---|---|
| **SSE** (sum of squared errors) | LOW | sum of squared distances of points to their centroid; used to find optimal k (elbow) |
| **Dunn index** | HIGH | min inter-cluster distance ÷ max intra-cluster distance |
| **Silhouette** | HIGH (→+1) | per point: a(i)=own-cluster dist, b(i)=nearest-other-cluster dist; +1 great, 0 overlapping, −1 poor |

### External: contingency table + metrics
**Binary contingency table** (cluster pairs vs ground-truth pairs):
- **TP** — correctly grouped together
- **FP** — wrongly grouped together
- **TN** — correctly kept apart
- **FN** — wrongly kept apart

**External metrics:**
| Metric | Formula / idea | Range |
|---|---|---|
| **Precision** | TP / (TP + FP) | 0–1 |
| **Recall** (sensitivity) | TP / (TP + FN) | 0–1 |
| **Jaccard** | intersection / union of positives | 0–1 |
| **Rand index** | fraction of pairs assigned consistently in both | 0–1, 1=perfect |
| **Fowlkes–Mallows (FMI)** | geometric mean of precision & recall | 0–1, 1=perfect |

---

## Priority tiers — what to nail

**Highest priority (very likely quiz + lab):**
1. Clustering = unsupervised, groups by similarity in unlabeled data
2. The 3 algorithm families (partitioning/hierarchical/density) + k-means as partitioning
3. Attribute types: nominal / ordinal / binary
4. **SMC vs Jaccard** (the 0–0 distinction)
5. **Euclidean vs Manhattan vs Minkowski** (Minkowski generalizes; p=1/p=2)
6. **Internal vs external validation** (data-only vs ground-truth)
7. **Silhouette** interpretation (+1/0/−1)
8. Contingency table TP/FP/TN/FN → precision & recall

**Medium priority:**
- SSE and the elbow method for choosing k
- Dunn index (high = good)
- Rand index, FMI (both 0–1, 1 = perfect agreement)
- Cohesion vs separation as the internal-validation goal

**Lower priority (recognize, don't memorize formulas):**
- Exact SSE / Dunn / silhouette formula notation
- Divisive vs agglomerative mechanics (that's more Module 6 — Clustering Algorithms)

---

## Lab connection (Module 5 Hands-On)

The lab's three required blocks map straight onto Lessons 3–4:
- **Similarity Matrix** → proximity measures (Lesson 3)
- **Jaccard Coefficient** → binary similarity (Lesson 3)
- **Contingency Matrix** → external validation (Lesson 4)

Likely tooling: `scipy.spatial.distance` (pdist/squareform), `sklearn.metrics` (jaccard_score, pairwise distances), `sklearn.metrics.cluster.contingency_matrix` or `pd.crosstab`. **Confirm against `Module5.ipynb` once downloaded** — Canvas didn't give the code this time.

---

## Carryover from Modules 1–4 — Topics to Revisit (mix ~30% into practice quizzes)

- **`df.describe()` / `df.corr()`** — EDA carryover, clustering often starts with EDA
- **Standardizing/scaling features** — NEW but critical: distance metrics are scale-sensitive, so features usually need scaling before clustering (flag this — it's a common real-world gotcha not always stressed in intro material)
- **`.loc` vs `.iloc`**, wrapped-vs-bare dimension rule — still resurfacing
- **NumPy arrays** — clustering works on numeric arrays; boolean indexing for filtering clusters

---

## How I'll teach this (per Alex's workflow)

1. Coursera-first (done — all 4 transcripts captured). Start tutoring from concepts, not textbook.
2. Multiple-choice concept checks with PQ/BI analogies + the SMC-vs-Jaccard and Euclidean-vs-Manhattan traps front and center.
3. ~70% Module 5 + ~30% carryover.
4. Lab in JupyterHub once `Module5.ipynb` is downloaded; apply the 100/100 formula (deprecation fix + why-comments + 2 examples + a HomeRelay synthetic-data example — e.g. cluster synthetic tickets or Jaccard-similar vendors).
5. This is harder than Module 4 — don't rush it; the two Coursera quizzes + the validity metrics need real sit-down time.
