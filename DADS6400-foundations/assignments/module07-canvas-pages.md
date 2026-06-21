# Module 7 — Canvas Pages (captured verbatim)

**Captured:** 2026-06-21 via Chrome MCP. Module title: **Introduction to Time Series Analysis.**
**Everything due Sun Jun 21, 11:59 p.m. ET = Mon Jun 22, 12:59 PM KST.** (Assignments available through Jun 24 11:59pm — there is a grace window, but the official due date is Jun 21.)

> ⚠️ Naming note: the **Module Flow** and **Overview** pages both call the project "Project 1: Clustering **Algorithms and Cluster Evaluation**" — that's a copy-paste error from Module 6. The actual assignment is titled **"Project 1: Clustering for Global Insight"** and uses the Economist Democracy Index dataset. Trust the assignment page.

---

## 7 — Overview
**Learning Objectives**
- Identify time series data: characteristics, components (trend, seasonality, noise), common sources across domains
- Visualize time series data; recognize patterns and trends using plots and descriptive statistics
- Demonstrate the concept of **time series decomposition**

**Associated Skills:** Time series fundamentals, Statistics

**Navigation / time budget:**
- **Coursera content:** ~1–2 hrs (4 lessons + 3 Assess Your Learning quizzes)
- **Canvas content:** ~5–6 hrs (Textbook Reading, Hands-on Lab, Quiz, Project 1)

---

## 7 — Module Flow (prescribed order)
1. Lesson 1: Time Series Analysis — Coursera
2. Lesson 2: Components of Time Series — Coursera
3. Lesson 3: Visual Analytics of Time Series — Coursera
4. Lesson 4: Time Series Data Techniques — Coursera
5. Hands-On Lab — Canvas
6. 7 — Quiz: Time Series Analysis I — Canvas
7. Project 1 — Canvas

---

## 7 — Hands-On Session Lab (100 pts)
**File:** `Module7.ipynb` (download from Canvas). Run all provided cells, then ADD the two code blocks below (with print statements + why-comments). Rename to `Houston.Module 7 Lab.ipynb`, Restart+Run All, download, submit.

**Rubric:** Code Execution 50 / Rationale 40 / Additional Examples 10. (Same rubric as every prior lab — the full-marks formula applies: fix any deprecated code with a why-comment, 2+ explained examples, why-not-what comments.)

### Code Block #1 — Generate Examples (Applying ACF)
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import acf
from matplotlib.ticker import MaxNLocator
# Create a time series with a trend
np.random.seed(0)
time = pd.date_range(start='2000-01-01', periods=100, freq='M')
trend = np.linspace(0, 10, 100)
noise = np.random.normal(0, 1, 100)
time_series = trend + noise
# Calculate ACF
acf_values = acf(time_series, nlags=20)
# Create the plot
fig, axs = plt.subplots(2, 1, figsize=(10, 8))
# Time Series Plot
axs[0].plot(time, time_series, label='Time Series with Trend')
# ACF Plot
axs[1].stem(range(len(acf_values)), acf_values, use_line_collection=True)
plt.tight_layout()
# Adjust DPI for high quality
plt.show()
```

### Code Block #2 — Multiplicative Decomposition (Applying Multiplicative Decomposition)
```python
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.tsa.seasonal import seasonal_decompose
# Load the flight data
flights = sns.load_dataset("flights")
ts = flights['passengers']
# Perform multiplicative decomposition
result = seasonal_decompose(ts, model="multiplicative", period = 12)
# Create subplots for each component
fig, (ax1, ax2, ax3, ax4) = plt.subplots(4, 1, figsize=(10, 10))
fig.dpi = 300 # Set the figure DPI to 300

# Plot the original data
ax1.set_title("Original Data")
ts.plot(ax=ax1)
# Plot the trend component
ax2.set_title("Trend Component")
result.trend.plot(ax=ax2)
# Plot the seasonal component
ax3.set_title("Seasonal Component")
result.seasonal.plot(ax=ax3)
# Plot the residual component
ax4.set_title("Residual Component")
result.resid.plot(ax=ax4)
plt.tight_layout()
plt.show()
```

> **🔧 TWO deprecation landmines in CB#1 — these are the Rationale (40 pt) gold.** Both will error or warn on Alex's current pandas/matplotlib:
> 1. **`use_line_collection=True`** — removed from `matplotlib` ≥3.7. `axs[1].stem(...)` will throw `TypeError` if the arg is passed. Fix: drop the argument (stem uses a line collection by default now). Why-comment it.
> 2. **`freq='M'`** — deprecated in pandas ≥2.2 (FutureWarning), removed in 3.0. Modern form: `freq='ME'` (month-end). Why-comment it.
> CB#1 also imports `MaxNLocator` but never uses it, and sets a `label` without calling `.legend()` — minor, can leave or note.
> This is the exact pattern that earned 100/100 on Modules 3 and 4: spot the deprecated call, fix it, explain *why* in a comment.

---

## 7 — Quiz: Time Series Analysis I (100 pts)
Canvas quiz. Alex takes it himself; verify answers via AI before submit (the established routine). Title says "I" → Module 8 is "Time Series Analysis II." Expect: time series definition, the 3 components (trend/seasonality/noise), ACF behavior by series type, additive vs multiplicative, decomposition, SMA vs EMA, centered/order-of moving averages. (See the visual-analytics + data-techniques transcripts — most quiz-dense.)

---

## 7 — Project 1: Clustering for Global Insight (100 pts) — 20% of grade
**NOTE: this project is CLUSTERING, not time series.** It's the capstone for the clustering block (Modules 5–6). Apply K-Means + Hierarchical to a real dataset.

**File:** `Project1.ipynb`. **Dataset:** Economist Democracy Index (EIU) — CSV downloadable from the assignment page.

**Dataset background:** Annual index by The Economist Intelligence Unit rating the state of democracy by country, on **five categories**:
1. Electoral Process and Pluralism
2. Functioning of Government
3. Political Participation
4. Political Culture
5. Civil Liberties

Countries classified into **four regime types**: Full democracies / Flawed democracies / Hybrid regimes / Authoritarian regimes.

### Tasks
**Task 1 | Variable selection and scaling (10 pts)**
- Load the dataset; filter to the five category columns above.
- Reason about scaling: *why* do K-Means and Hierarchical need a uniform scale across variables? Do we need to scale THIS dataset? If yes, apply preprocessing.

**Task 2 | K-Means implementation (40 pts)**
- Use the **elbow method** to determine number of clusters; fit K-Means with that K.
- Check whether the elbow's K matches the actual number of regimes (4).
- Reflect: did we really *need* the elbow method here? (We already know there are 4 regimes.)

**Task 3 | Hierarchical clustering (40 pts)**
- Apply hierarchical clustering with an appropriate **linkage** method; produce the **dendrogram**.
- Try a **different linkage criterion** and repeat.

**Task 4 | Density plots (10 pts)**
- Generate the clustering solution for each method (print/visualize as lists, arrays, or tabular form).
- Pick ONE solution; plot **density plots of democracy index values per group** (one density plot per cluster).

### Submission
Rename to `Houston.Project 1.ipynb` (or `[YourName.Assignment Name.ipynb]`), all cells run in sequence with outputs showing, well-commented, all visualizations included. Submit .ipynb only.

**Rubric:** Task 1 = 10 / Task 2 = 40 / Task 3 = 40 / Task 4 = 10. (Most weight on K-Means and Hierarchical *implementation + justification depth*. The Module 5/6 lab feedback applies: explain the *why* behind each choice, especially scaling and linkage selection.)

---

## 7 — Summary
This module covered time-dependency and applications (finance, meteorology), the blend of visual + quantitative approaches, the fundamental components (trend, seasonality, randomness), lag plots and ACF for identifying patterns/outliers, and time series decomposition (additive, multiplicative, advanced/STL).
