# Module 3 — Modern Data Structures and Data Wrangling (Reading Folder)

> **Due Sun May 24, 11:59 p.m. ET = Mon May 25, 12:59 PM KST**
> **Captured 2026-05-23 from Canvas Module 3 Module Flow page.**

## Module Flow (prescribed order from Canvas)

1. **Read McKinney Ch 5 & 6** — *Python for Data Analysis*, 2nd Edition (Getting Started with pandas + Data Loading)
2. **Coursera Lesson 1** — Introduction to DataFrames *(reading + video)*
3. **Read McKinney Ch 7** — Data Cleaning and Preparation
4. **Coursera Lesson 2** — Data Cleaning & Transformation *(reading + video)*
5. **Read McKinney Ch 8 & 10** — Data Wrangling: Join, Combine, Reshape + Data Aggregation and Group Operations *(Ch 9 on plotting is skipped — comes back in Module 4)*
6. **Coursera Lesson 3** — Data Aggregation *(reading + video)*
7. **Canvas 3 — Hands-On Session Lab** *(100 pts)*
8. **Canvas 3 — Quiz: Modern Data Structures and Data Wrangling** *(100 pts)*

## What Module 3 covers conceptually

### From McKinney Ch 5 — Getting Started with pandas
- The `Series` (1D labeled array) and the `DataFrame` (2D labeled table)
- The pandas `Index` object — what makes pandas different from NumPy
- Selecting and filtering rows/columns — `loc` vs `iloc`
- Arithmetic and **data alignment** (operations match on index labels, not position)
- Applying functions to rows/columns (`.apply()`, `.map()`)
- Sorting, ranking, descriptive stats (`mean`, `sum`, `describe`)
- `value_counts()`, `unique()`, `isin()` — workhorses for exploration

### From McKinney Ch 6 — Data Loading, Storage, and File Formats
- `pd.read_csv` (and its 20 most-used parameters)
- Writing back out: `to_csv`, `to_excel`
- Reading JSON, Excel, HDF5
- Hitting web APIs with `requests` and parsing into DataFrames
- Reading from SQL databases

### From McKinney Ch 7 — Data Cleaning and Preparation
- **Missing data** — `NaN`, `isna()`, `dropna()`, `fillna()`
- **Removing duplicates** — `drop_duplicates()`
- Transforming columns — `.map()`, `.replace()`
- Renaming index/columns
- **Binning continuous data** — `pd.cut`, `pd.qcut` (turn ages into age brackets, etc.)
- Detecting outliers
- Random sampling / permutation
- **Dummy variables** — `pd.get_dummies` (one-hot encoding categoricals)
- String operations — regex, vectorized string methods (`.str.contains` etc.)
- **Categorical data type** — memory-efficient encoding for repeated string values

### From McKinney Ch 8 — Data Wrangling: Join, Combine, Reshape
- **Hierarchical indexing** (`MultiIndex`) — multiple levels of row/column labels
- **Database-style joins** — `pd.merge` (inner, outer, left, right joins)
- Merging on index vs on column
- **Concatenating** DataFrames — `pd.concat` (stack rows, or paste columns side-by-side)
- **Reshaping** — pivoting long-to-wide and back (`pivot`, `melt`)
- Stacking and unstacking (turn columns into rows and vice versa)

### From McKinney Ch 10 — Data Aggregation and Group Operations
- **`groupby`** — the single most important pandas operation
- The **split-apply-combine** mental model
- Aggregations — `mean`, `sum`, `count`, `agg` with multiple functions at once
- `apply` — general-purpose split-apply-combine
- **Pivot tables** — `pd.pivot_table` (Excel-style summaries in code)
- **Cross-tabulations** — `pd.crosstab`

### What's new vs Module 2
Module 2 was Python's built-in collections (lists, dicts, etc.) plus NumPy arrays. Module 3 is **pandas built on top of NumPy** — labeled tables with named columns. Pandas is what data analysts actually use day-to-day. Everything from EDA → clustering → time series → text analysis lives in pandas.

## Files in this folder

- `teaching-outline.md` — full topic list for what to cover before declaring Module 3 done
- Lesson summaries, transcripts, cheat sheets, working examples (populated as we go)
