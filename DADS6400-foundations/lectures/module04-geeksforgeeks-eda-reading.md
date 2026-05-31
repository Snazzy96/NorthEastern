# Module 4 — Lesson 1 Reading: "Exploratory Data Analysis in Python" (GeeksforGeeks)

**Source:** https://www.geeksforgeeks.org/data-analysis/exploratory-data-analysis-in-python/
**This is the actual "Reading, 1h 40m" linked from Coursera Module 4 Lesson 1.**
**Captured + distilled:** 2026-05-31

> **Two different wine datasets — don't get them confused:**
> - **Coursera's "Dataset" link** → Kaggle *Red Wine Quality* (Cortez et al. 2009): https://www.kaggle.com/datasets/uciml/red-wine-quality-cortez-et-al-2009 — **1,599 rows**, 11 features + `quality`.
> - **The GeeksforGeeks article itself** uses `WineQT.csv` — **1,143 rows, 13 columns** (a different Kaggle wine file). Same idea, different file. The article's row counts below refer to WineQT.

---

## What this reading is

A hands-on, code-along EDA walkthrough in Python. It's the practical companion to the Lesson 1 video: the video gives you the *vocabulary* (central tendency, dispersion, outliers), this article shows you the *workflow* on a real dataset. Structured as 8 steps, ~2,500–3,000 words, all-numeric wine data.

This maps directly onto our teaching outline and the Canvas lab — same `seaborn`/`pandas` toolkit, just on wine instead of `tips`.

---

## The 8-step EDA workflow (the article's spine)

### Step 1 — Import libraries
`pandas`, `numpy`, `matplotlib.pyplot`, `seaborn`. The standard EDA stack.

### Step 2 — Read the dataset
`pd.read_csv("WineQT.csv")`. (Carryover from Module 3 file I/O.)

### Step 3 — Analyze / inspect the data
The "get your bearings" step before any plotting:
- `df.shape` → dimensions (1143 rows × 13 cols)
- `df.info()` → column names, dtypes, non-null counts, memory
- `df.describe().T` → count/mean/std/min/quartiles/max per column (the `.T` transposes so each variable is a row — easier to read with many columns)
- `df.columns.tolist()` → column names as a plain list

### Step 4 — Check missing values
`df.isnull().sum()` → count of nulls per column. (WineQT has zero — but the point is you always check.)

### Step 5 — Check duplicates
`df.duplicated().sum()` → count of duplicate rows. (WineQT has zero.)

### Step 6 — Univariate analysis (ONE variable at a time)
- **Bar plot** — counts of each `quality` rating (frequency distribution)
- **Histogram + KDE** — `sns.histplot(..., kde=True)` for each numeric column, with `df.skew()` to quantify asymmetry:
  - skew = 0 → symmetric
  - skew > 0 → right- (positive-) skewed, tail on the right
  - skew < 0 → left- (negative-) skewed, tail on the left
- **Swarm plot** — `sns.swarmplot()` — every data point shown; dense clusters = where most values sit, isolated far-away points = outliers

### Step 7 — Bivariate analysis (TWO variables)
- **Pair plot** — `sns.pairplot()` — matrix of all variable pairs: histograms on the diagonal, scatter plots off-diagonal. Fast way to eyeball every relationship at once.
- **Violin plot** — `sns.violinplot()` — e.g. alcohol content across quality levels; wider = higher density, a bulge = the most common value
- **Box plot** — `sns.boxplot()` — box = IQR (longer box = more spread), line = median, whiskers = the bulk of the data, points beyond whiskers = outliers

### Step 8 — Multivariate analysis (THREE+ variables)
- **Correlation heatmap** — `sns.heatmap(df.corr())` — every pairwise correlation in one colored grid:
  - near +1 = strong positive, near −1 = strong negative, ~0 = no linear relationship
  - darker = stronger correlation, lighter = weaker

---

## Functions worth memorizing from this article

| Function | What it does |
|---|---|
| `df.shape` | dimensions (rows, cols) |
| `df.info()` | dtypes + non-null counts + memory |
| `df.describe().T` | summary stats, transposed for readability |
| `df.columns.tolist()` | column names as a list |
| `df.isnull().sum()` | missing values per column |
| `df.duplicated().sum()` | duplicate row count |
| `df.select_dtypes()` | filter columns by dtype (e.g. numeric only) |
| `df.skew()` | skewness per column |
| `df.corr()` | correlation matrix |
| `sns.histplot(kde=True)` | histogram + density curve |
| `sns.swarmplot()` | all points, by category |
| `sns.pairplot()` | all-pairs scatter matrix |
| `sns.violinplot()` | distribution shape by category |
| `sns.boxplot()` | 5-number summary + outliers |
| `sns.heatmap(df.corr())` | correlation heatmap |

---

## ⚠️ Gap in the article (don't get caught out)

The article **does NOT give the IQR outlier *formula* or any outlier-*removal* code.** It only identifies outliers visually as "points beyond the whiskers" on a box plot. The actual IQR math —

```
IQR = Q3 − Q1
lower bound = Q1 − 1.5 × IQR
upper bound = Q3 + 1.5 × IQR
```

— comes from the **Lesson 1 video** (`module04-data-exploration-coursera-transcript.md`), which is the more likely quiz source. So: video for the formula, this article for the workflow. Together they cover it.
