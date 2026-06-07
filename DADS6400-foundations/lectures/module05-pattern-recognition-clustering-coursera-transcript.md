# Module 5 — Lesson 2: Pattern Recognition using Clustering Techniques (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/btfyY/pattern-recognition-using-clustering-techniques
**Duration:** 2 min 47 sec
**Captured:** 2026-06-07

---

## The Iris dataset (the running example)

The **Iris dataset** is a classic in machine learning. It contains **150 samples** from **three species** of Iris flowers: *setosa*, *versicolor*, and *virginica*. Each sample has **four features**: sepal length, sepal width, petal length, and petal width.

Goal: categorize these flowers into clusters that correspond to the species, based on these features.

---

## The key insight — what the computer "sees"

Take a scatter plot from the Iris data where each point is an iris flower plotted by two measurements (petal length and petal width).

**Unlike us, a computer does not recognize the concept of species at first glance.** It sees the plot as just a collection of data points in two-dimensional space — nothing more. Each point is defined solely by its coordinates (x, y). There are no colors or markers to differentiate one type from another. Just a sea of black dots.

**Before any clustering, the computer does not understand the inherent structure or grouping in the data.** Clustering lets the computer partition the data into distinct groups, which we — with our domain knowledge — can then interpret and label, possibly aligning them with known species.

---

## K-means on Iris

K-means is an **unsupervised learning algorithm** that identifies clusters based on the **proximity of data points to each other**, striving to **minimize the variance within a cluster**.

- K-means has **no knowledge of the true labels**, but it often aligns closely with them — demonstrating its effectiveness.
- **Differences can occur**, especially in areas where species overlap.

This underscores the beauty and challenge of machine learning: the nuance between **discovering patterns** (what clustering does) and **knowing truths** (the actual labels). Clustering finds structure; it doesn't know ground truth.
