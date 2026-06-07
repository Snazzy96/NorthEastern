# Module 5 — Lesson 1: Clustering Techniques (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/seYey/clustering-techniques
**Duration:** 3 min 31 sec
**Captured:** 2026-06-07

---

Clustering is a fundamental technique in data analysis, where we group a set of objects in such a way that the objects in the same group, called a cluster, are more similar to each other than those in other [groups]. Its power lies in its ability to help us find patterns and structure in **unlabeled data**.

**Applications of clustering** are vast and varied, including:
- **Market segmentation** — helps businesses tailor their strategies to different customer groups
- **Social network analysis** — can uncover communities and influences
- **Medical imaging** — can assist in identifying regions of interest automatically

---

**Worked example (weight vs height):**

Imagine we have a collection of data points, each representing an individual with their respective weight and height measurements. We aim to group these individuals into clusters, where those within the same cluster have similar weight and height characteristics.

- Scatterplot: x-axis = weight, y-axis = height
- Apply the **K-means clustering algorithm**, which identifies two distinct groups (shown by different colors)
- Data points in the same cluster tend to be close together — shows the algorithm's effectiveness in grouping similar instances

Useful in fields like **health sciences** (categorizing individuals into risk groups based on biometric data) or **sports** (categorizing athletes for certain sports based on their physique).

The table shows weight, height, and the cluster each data point was assigned to — lets us quickly interpret the natural groupings within the data.

---

## Types of clustering algorithms (broad categories)

Clustering algorithms are categorized based on their approach to grouping data points:

1. **Partitioning methods** — partition the dataset into non-overlapping subsets or clusters. Relatively efficient, widely used when the cluster structure is **hyperspherical / globular** in nature. *(K-means is the classic example.)*

2. **Hierarchical methods** — create a **tree-like structure** of the data, revealing relationships between data points at different levels of granularity. Two common techniques: **agglomerative** (bottom-up) and **divisive** (top-down).

3. **Density-based methods** — identify clusters as areas of **higher density** compared to the rest of the dataset. Particularly good for clusters of **arbitrary shape** and **robust against outliers**. *(DBSCAN is the classic example.)*
