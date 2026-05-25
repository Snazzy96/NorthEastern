# Module 4 — Teaching Outline (McKinney Ch 9 + Coursera EDA lessons)

> Built 2026-05-25 from actual chapter structure of McKinney 3rd ed (local at `.source-materials/textbooks/mckinney-3rd-ed/plotting-and-visualization.html`) and the two Coursera Module 4 lessons (transcripts in `lectures/`). Syllabus references 2nd ed Ch 9.
>
> Module 4 is **significantly lighter** than Module 3 — one McKinney chapter, two short Coursera lessons, one Coursera graded quiz (vs. two in Module 3). Most of the "concepts" here are familiar from any statistics or BI tool background (mean/median/IQR/correlation).
>
> Every topic below should be covered before Alex calls Module 4 done. Priority tiers at the bottom show what's must-know vs nice-to-have.

---

## Part 1 — EDA Statistical Foundations (from Coursera Lesson 1)

### What EDA is and why it matters
- **Exploratory Data Analysis** = inspect, clean, transform data to discover patterns, anomalies, and relationships BEFORE doing predictive/prescriptive work
- Why: without understanding the data, downstream analysis is built on flawed assumptions
- Maps to the **descriptive analytics flavor** from the data-analytics primer — "what does this data look like?"

### Measures of Central Tendency
- **Mean** — arithmetic average. `df['col'].mean()`. Sensitive to outliers.
- **Median** — middle value when sorted. `df['col'].median()`. Robust to outliers.
- **Mode** — most frequent value. `df['col'].mode()`. Useful for categorical data.
- **When to use which:**
  - Symmetric distribution → mean is fine
  - Skewed distribution → median is more representative (mean gets pulled by the tail)
  - Categorical column → mode is the only one that makes sense

### Measures of Dispersion (Spread)
- **Range** — max − min. `df['col'].max() - df['col'].min()`. Crude but quick.
- **Variance** — average squared deviation from the mean. `df['col'].var()`. Units are squared (annoying to interpret).
- **Standard deviation (std)** — square root of variance. `df['col'].std()`. **Units match the original data.** This is the one you actually report.
- **Mental model:** if mean = "where's the middle?", std = "how spread out is it?"

### Measures of Shape
- **Skewness** — asymmetry of distribution
  - **Right-skewed (positive skew):** tail on the right, mean > median (e.g. income data)
  - **Left-skewed (negative skew):** tail on the left, mean < median
  - **Symmetric:** mean ≈ median
- **Kurtosis** — "tailedness"
  - High kurtosis = heavy tails (more outliers than a normal distribution)
  - Low kurtosis = thin tails
- Not heavily quizzed but good to recognize.

### Measures of Position
- **Percentiles** — value below which a given % of data falls. `df['col'].quantile(0.75)` is the 75th percentile.
- **Quartiles** — Q1 (25th), Q2 = median (50th), Q3 (75th)
- **`df.describe()`** gives you all the quartiles automatically (covered in Module 3)

### Outlier Detection ← Critical for Quiz

**Method 1: IQR (Interquartile Range)** ← preferred
- `IQR = Q3 − Q1`
- **Lower bound** = `Q1 − 1.5 × IQR`
- **Upper bound** = `Q3 + 1.5 × IQR`
- Anything outside → potential outlier
- **Why preferred:** robust — doesn't depend on mean/std (which are themselves affected by outliers)

**Method 2: Z-score**
- `z = (value − mean) / std`
- Rule of thumb: `|z| > 3` is an outlier
- Less robust for skewed data (mean and std get distorted by extreme values)

**What to do with outliers:**
- Remove them (if errors or irrelevant)
- Impute (replace with median, etc.)
- Analyze separately (if meaningful — they may be the most interesting data points)
- **Don't auto-remove.** Domain knowledge matters.

---

## Part 2 — Visualization for Pattern Recognition (from Coursera Lesson 2 + McKinney Ch 9)

### Why visualize during EDA
1. Spot patterns, anomalies, clusters, outliers humans miss in numbers
2. Communicate insights to non-technical stakeholders
3. Guide hypothesis formation for deeper analysis

### Plot types — what each is for

| Plot type | Best for | pandas / seaborn syntax |
|---|---|---|
| **Histogram** | Distribution of ONE numeric variable | `df['col'].hist()` or `sns.histplot(df['col'])` |
| **Density plot** | Smooth version of histogram (no binning artifacts) | `df['col'].plot.kde()` or `sns.kdeplot(df['col'])` |
| **Box plot** | 5-number summary + outliers, often grouped by category | `df.boxplot(column='val', by='cat')` or `sns.boxplot(x='cat', y='val', data=df)` |
| **Scatter plot** | Relationship between TWO numeric variables | `df.plot.scatter(x='a', y='b')` or `sns.scatterplot(x='a', y='b', data=df)` |
| **Line plot** | Trend over an ordered axis (usually time) | `df.plot.line()` or `df['col'].plot()` |
| **Bar plot** | Compare a quantity across categories | `df.plot.bar()` or `sns.barplot(x='cat', y='val', data=df)` |
| **Heatmap** | Correlation matrix or any 2D grid of values | `sns.heatmap(df.corr())` |

### Histogram details
- Each bar represents the COUNT of values in a bin
- Bin choice matters — too few bins hides detail, too many is noisy
- Use to spot: skewness, multiple modes, gaps, outliers at the edges

### Box plot anatomy ← classic quiz topic
- **Box** = Q1 to Q3 (middle 50% of data)
- **Line in the box** = median
- **Whiskers** = extend to data within 1.5 × IQR of Q1 / Q3
- **Points beyond whiskers** = outliers
- One box plot per group makes comparing categories easy

### Scatter plot interpretation
- **Upward trend** → positive correlation
- **Downward trend** → negative correlation
- **No pattern** → no correlation
- **Curved/nonlinear pattern** → correlation might be misleading
- **Clusters** → subgroups in your data
- **Outliers** → individual points far from the rest

### Pearson Correlation Coefficient (r)
- Quantifies the **linear** relationship between two continuous variables
- **Range:** -1 to +1
  - r = +1 → perfect positive linear
  - r = -1 → perfect negative linear
  - r ≈ 0 → no linear relationship (could still have a nonlinear pattern)
- **Computed via:** `df['col1'].corr(df['col2'])` for one pair, or `df.corr()` for all pairs
- **Caveats:**
  - Only LINEAR (nonlinear patterns can give r ≈ 0 despite being strong)
  - Sensitive to outliers
  - Assumes roughly normal distribution
- **Best practice:** always pair Pearson r with a scatter plot — never report r in isolation

### Correlation Matrix + Heatmap
- `df.corr()` returns a DataFrame where row i, col j = correlation between column i and column j
- Diagonal is always 1 (every column correlates perfectly with itself)
- `sns.heatmap(df.corr(), annot=True, cmap='coolwarm')` for a colored grid
- **Reading the heatmap:**
  - Deep red = strong positive correlation
  - Deep blue = strong negative correlation
  - Pale = weak correlation
- **Why it matters:**
  - Spot redundant features (very high correlation = one might be removable)
  - Find unique features
  - Critical for feature selection in ML

---

## Part 3 — McKinney Ch 9 (HOW to code the plots)

### matplotlib API Primer (9.1)

#### Figures and Subplots
- Every plot lives in a **Figure** (the canvas) and one or more **Axes** (the actual plot area)
- `import matplotlib.pyplot as plt`
- `fig, ax = plt.subplots()` — one figure, one axes (the standard starter)
- `fig, axes = plt.subplots(2, 2)` — 4 subplots in a 2×2 grid; `axes` is a NumPy array

#### Colors, Markers, Line Styles
- Pass as kwargs: `ax.plot(x, y, color='red', marker='o', linestyle='--')`
- Or shorthand: `ax.plot(x, y, 'r--o')` (color + style + marker in one string)

#### Ticks, Labels, Legends
- `ax.set_title('My Plot')`
- `ax.set_xlabel('X axis')` / `ax.set_ylabel('Y axis')`
- `ax.set_xticks([...])` / `ax.set_xticklabels([...])`
- `ax.legend(loc='best')` — show legend (needs `label=` on each plot call)

#### Saving Plots
- `plt.savefig('plot.png', dpi=300, bbox_inches='tight')`
- Common formats: png, pdf, svg

### Plotting with pandas (9.2)
- pandas wraps matplotlib for one-liner plots
- `df.plot.line()`, `.bar()`, `.hist()`, `.scatter(x=, y=)`, `.box()`, `.kde()`
- All return a matplotlib Axes object you can further customize
- Default styling is OK but not great — use seaborn for nicer defaults

### Plotting with seaborn
- `import seaborn as sns`
- Statistical plots with cleaner defaults
- Common functions:
  - `sns.histplot(data=df, x='col')` — histogram
  - `sns.boxplot(data=df, x='cat', y='val')` — box plot per category
  - `sns.scatterplot(data=df, x='a', y='b', hue='cat')` — scatter with color-coded categories
  - `sns.heatmap(df.corr(), annot=True)` — correlation heatmap
  - `sns.pairplot(df)` — scatter plot matrix for ALL numeric column pairs (great for EDA)

### Other Python Visualization Tools (9.3)
- **Plotly** — interactive plots (hover, zoom). Mention only, not Module 4 priority.
- **Bokeh** — similar interactive lib. Mention only.

---

## Priority tiers — what to nail down

**Highest priority (definitely on quiz / Hands-On Lab):**
1. **Mean vs median vs mode** — when to use each
2. **Standard deviation** — what it means in plain English
3. **IQR formula for outliers** — `Q1 − 1.5×IQR` and `Q3 + 1.5×IQR`
4. **Pearson correlation interpretation** — -1, 0, +1
5. **Identify the right plot type** for a given question (histogram for distribution, scatter for relationship, box for outliers + summary, heatmap for correlation matrix)
6. **`df.describe()`** for quick stats (carryover from Module 3)
7. **`df.corr()`** for correlation matrix
8. **Box plot anatomy** — box = Q1-Q3, line = median, whiskers = 1.5×IQR, points beyond = outliers

**Medium priority (cover well, possible on quiz):**
- Skewness — right-skewed vs left-skewed and how it affects mean vs median
- Z-score for outliers (`|z| > 3` rule)
- `plt.subplots()` and the Figure/Axes mental model
- `df.plot.*` methods (one-liner pandas plotting)
- seaborn basics — `histplot`, `boxplot`, `scatterplot`, `heatmap`
- Variance vs std dev (variance is std²; std is what you report)

**Lower priority (mention briefly, file away):**
- Kurtosis details
- matplotlib annotations, custom ticks
- Saving plots to specific formats
- Density plot bandwidth/kernel choice
- Plotly / Bokeh

---

## Power Query / Power BI ↔ pandas + matplotlib mapping

| Power BI | pandas + matplotlib/seaborn |
|---|---|
| Histogram visual | `df['col'].hist()` or `sns.histplot()` |
| Scatter chart | `df.plot.scatter(x=, y=)` or `sns.scatterplot()` |
| Box plot visual | `sns.boxplot(x='cat', y='val', data=df)` |
| Matrix visual with conditional formatting | `sns.heatmap(df.corr(), annot=True, cmap='coolwarm')` |
| Card visual showing average | `df['col'].mean()` |
| DAX `CORREL()` function | `df['a'].corr(df['b'])` |
| Built-in summary stats in Column Profile | `df.describe()` |
| Quick measure → Standard Deviation | `df['col'].std()` |

**Where pandas wins:** correlation matrices, programmatic plot generation, reproducible analysis.
**Where Power BI wins:** interactivity, dashboard sharing, non-coders. (Different tools for different audiences.)

---

## Carryover from Modules 1–3 — Topics to Revisit
*(mix into Module 4 quizzes ~30% per Alex's cumulative-quiz preference)*

### From Module 1
- **`range(N)` exclusivity** — KEY REVIEW TARGET
- **String immutability** — `.upper()` returns new, doesn't mutate
- **`=` vs `==`** — assignment vs equality
- **Slice exclusivity** — `s[0:3]` gives indices 0, 1, 2

### From Module 2
- **NumPy boolean indexing** — `arr[arr > 5]` (becomes `df[df['col'] > 5]` in pandas)
- **`np.where`** — vectorized if/else
- **Aliasing trap** — `b = a` shares the reference for mutable objects

### From Module 3 — extra relevant now (most likely cumulative content)
- **`.loc` (inclusive) vs `.iloc` (exclusive)** — `.loc['a':'c']` includes 'c', `.iloc[0:3]` stops at index 2
- **Wrapped vs bare dimension rule** — single label drops a dim, list/slice keeps it. Alex wobbled on this multiple times in Module 3.
- **Single bracket string vs list of strings** — `df['col']` is Series, `df[['col']]` is DataFrame
- **`df.describe()`** — already taught, will keep showing up
- **`df['col'].mean()` etc.** — column aggregates
- **`pd.cut` vs `pd.qcut`** — binning related to histograms (cut = equal width, qcut = equal count)
- **`groupby` + agg** — for grouped statistics (mean salary BY department, etc.)
- **`pd.merge` 4 join types** — inner, outer, left, right

### Lab grading rules (from Module 2 + 3 — Swetha)
- **Always include 2+ additional examples**, not just one
- **Comments must explain *why*, not just *what***
- **Modifying given code is fine if you explain the change** (Module 3 lab: changed `inplace=True` → reassignment, called it out → earned full Rationale points)

---

## How I'll handle teaching sessions for Module 4

1. Start with the EDA Statistics half (Coursera Lesson 1 territory) — central tendency + dispersion + outliers. Alex already knows mean/median/std from `describe()` so this is mostly tightening definitions and adding the IQR outlier rule.
2. Move to Visualization (Coursera Lesson 2 + McKinney Ch 9 territory) — what each plot type is FOR, then HOW to make them with pandas/seaborn.
3. Multiple-choice question format with PQ/Power BI analogies where helpful.
4. ~70% Module 4 content + ~30% Module 3 carryover (especially `.loc`/`.iloc` and the dimension rule, which are likely to resurface in selection-heavy EDA work).
5. **JupyterLab from cell 1** — visualization REQUIRES running code to see plots; can't tutor this in plain text alone.
6. **Workload:** much lighter than Module 3. One McKinney chapter + 13 min of Coursera video. Should comfortably fit in 1-2 focused sessions before the lab.
