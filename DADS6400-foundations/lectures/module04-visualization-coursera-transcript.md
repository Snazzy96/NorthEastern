# Module 4 — Lesson 2: Visualization Methods for Pattern Recognition (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/mvan4/visualization-methods-for-pattern-recognition
**Duration:** 9 min
**Captured:** 2026-05-25

---

**Why data visualization matters in EDA:**

1. **Uncover patterns, relationships, and trends** that might be hidden in raw data. By creating charts, graphs, and plots, we can spot anomalies, clusters, and outliers more easily.
2. **Communicate effectively.** Visualizations are a universal language that bridges the gap between technical experts and non-technical stakeholders.
3. **Exploration and discovery.** Analysts use visualizations to dive into the data, form hypotheses, and guide further analysis.

---

## Histograms

A histogram offers a quick visual snapshot of data distribution. Each bar represents the **count** of values within a certain bracket (bin).

- The **height** of each bar shows how many data points fall into that bin
- Patterns reveal: evenly spread, skewed, or clustered around certain values
- Helps spot outliers or unusual patterns

**Bin choice matters:** too many or too few bins can mislead. This is a known weakness — leads to the next chart type.

---

## Density Plots

Density plots provide a **smooth curve** that represents the distribution more accurately than histograms (no binning artifacts).

- X-axis: the variable of interest
- Y-axis: probability density
- **Total area under the curve = 1** (aligns with total probability)

Construction requires choosing:
- A **bandwidth** (controls smoothness)
- A **kernel function** (mathematical estimator for the probability density)

**Interpreting a density plot:**
- **Peaks (modes)** show where values are concentrated
- **Width** indicates variance: narrow peak = low variance, wide peak = high variance

Especially useful when comparing distributions of different groups, or visualizing the probability distribution of a single variable.

---

## Box Plots (Box-and-Whisker Plots)

A box plot provides a **five-number summary**:
- Minimum
- First quartile (Q1)
- Median
- Third quartile (Q3)
- Maximum

**Anatomy:**
- The **box** stretches from Q1 to Q3, encapsulating the middle 50% of the data (the IQR)
- A **line across the box** marks the median
- **Whiskers** extend from the box edges to capture the bulk of remaining data, stopping at defined distances from Q1 and Q3 (typically 1.5 × IQR)
- **Outliers** appear as individual points beyond the whiskers

**Strength:** observes central tendencies, dispersion, AND outliers in one chart across different categories of data.

---

## Scatter Plots

Scatter plots show **relationships between two variables**. Each point on the plot corresponds to one observation.

**What they reveal:**
- **Positive correlation:** variables move together
- **Negative correlation:** variables move in opposite directions
- **No correlation:** no pattern
- **Clusters:** subgroups within the data
- **Outliers:** points that stand apart from the overall trend

**Use case:** regression analysis — check whether data fits a model's predictions or shows deviations.

---

## Pearson Correlation Coefficient (r)

Measures the **strength and direction of a linear relationship** between two continuous variables.

**Range:** -1 to +1
- **r = +1** → perfect positive linear relationship (one increases, the other increases)
- **r = -1** → perfect negative linear relationship (one increases, the other decreases)
- **r ≈ 0** → no linear relationship

**Applications:**
- Finance: how stocks move in relation to each other
- Healthcare: correlating different health indicators

**Important caveats:**
- Only captures **linear** relationships (a strong nonlinear pattern can still give r ≈ 0)
- **Influenced by outliers**
- Assumes the variables involved are **normally distributed**

**Best practice:** use Pearson correlation in conjunction with a scatter plot to get a comprehensive view.

---

## Correlation Matrix (Heatmap)

A correlation matrix presents a table of how each pair of features relates to one another, with coefficients ranging from -1 to +1.

**Visualized as a heatmap:**
- **Deep red** → strong positive correlation
- **Deep blue** → strong negative correlation
- **Lighter colors** → weaker relationships

**Example:** in the Iris dataset, you might observe strong correlation between petal length and petal width, suggesting an underlying biological relationship.

**Why it matters:**
- Quickly identify which variables are closely related
- Spot redundancy (correlated features might be removed)
- Find unique features that offer distinct information

Especially crucial in **machine learning**, where selecting the right features greatly impacts model performance.
