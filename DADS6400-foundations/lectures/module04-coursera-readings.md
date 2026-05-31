# Module 4 — Coursera Readings (supplements)

**Captured:** 2026-05-25

Module 4 only has ONE graded Coursera assignment ("Module 4 Assess Your Learning: Visualization Methods for Pattern Recognition") — less Coursera-grading load than Module 3.

---

## Lesson 1 — Data Exploration Techniques (Reading, 1h 40m)

**URL:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/supplement/Iz4gs/data-exploration-techniques

In this lesson we begin by exploring **Central Tendencies**, which includes understanding the mean, median, and mode. These measures are fundamental in identifying the average or most typical values in a dataset, with the mean representing the arithmetic average, the median indicating the middle value in ordered data, and the mode identifying the most frequent value. Moving on, we examine the spread of our data, focusing on the range, variance, and standard deviation. These are key in understanding the distribution of data points around the central tendency, with the range showing the gap between the highest and lowest values, and the variance and standard deviation measuring how much data varies from the mean. Lastly, we delve into **Outlier Detection** using Z-score and the Interquartile Range (IQR).

### Lesson Resources

> **Correction (2026-05-31):** the May 25 capture wrongly logged these as an embedded text-only reading "with no separate URL." They are actually two EXTERNAL links on the Coursera supplement page:

- **"Exploratory Data Analysis" reading** → GeeksforGeeks article: https://www.geeksforgeeks.org/data-analysis/exploratory-data-analysis-in-python/ — this is the real "1h 40m" reading body. **Fully distilled into `module04-geeksforgeeks-eda-reading.md`.**
- **"Dataset"** → Kaggle *Red Wine Quality* (Cortez et al. 2009): https://www.kaggle.com/datasets/uciml/red-wine-quality-cortez-et-al-2009 — 1,599 red-wine samples, 11 physicochemical features + a `quality` score 0–10. (Note: the GeeksforGeeks article itself codes against a *different* file, `WineQT.csv`, 1,143 rows — see the distill for the distinction.)
- The `Pandas`/`Numpy` cheat-sheet PDFs referenced in the May 25 capture were NOT on this page — that was part of the same mistaken capture. Ignore unless they resurface elsewhere.

---

## Lesson 2 — Visualization Methods for Pattern Recognition (Reading, 2m)

**URL:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/supplement/YK7St/visualization-methods-for-pattern-recognition

Data visualization is a powerful tool in Exploratory Data Analysis (EDA), unraveling patterns and facilitating effective communication in the data realm. It serves as a universal language, translating complex insights into understandable visuals. This lesson dives into essential visualizations like **histograms**, offering quick snapshots of data distribution, **density plots** providing accurate distribution curves, and **boxplots** presenting a five-number summary. **Scatter plots** unveil relationships between variables, while the **Pearson Correlation Coefficient** quantifies the strength and direction of linear connections. The **Correlation Matrix**, represented through a heatmap, paints a comprehensive picture of feature relationships.

As you are watching the video, think about how these visualizations can guide your data exploration and decision-making processes.

### Lesson Resources

- **McKinney Ch 9** — *Python for Data Analysis*: Plotting and Visualization. Local 3rd-ed equivalent at `.source-materials/textbooks/mckinney-3rd-ed/plotting-and-visualization.html`. Note: Canvas Module Flow says "Review" Ch 9 (not "Read") — lighter chapter load than Module 3.

---

## Coursera-only quirks to remember

- Lesson 1 lists 1h 40m of "reading" — the on-page Coursera text is just the short framing paragraph (captured above). The "1h 40m" is the linked **GeeksforGeeks EDA article**, which is the substantive reading. Captured separately in `module04-geeksforgeeks-eda-reading.md`.
- Lesson 2 lists only 2m of reading — basically just the framing paragraph. The video (9 min) is where the actual content is.
- ONE Coursera graded assignment in Module 4 (vs. TWO in Module 3): "Module 4 Assess Your Learning: Visualization Methods for Pattern Recognition" — needs ≥80% for the Coursera Part 1 certificate.
