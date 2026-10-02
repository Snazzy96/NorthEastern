# DADS6600 Module 5 — Handling Missing Values and Data Integration (Week 5, due Mon Oct 12 12:59 KST)

Captured 2026-10-02 from Coursera Part 1 Module 5 (3 videos + resource pages; slide PDF and lesson zips linked, not downloaded). Deliverables: **Lab 5 Python Data Handling (100)** + Coursera Module 5 Assess Your Learning (Alex's).

## Lesson 1: Handling missing data (employee dataset, 6 cols × 11 rows)
- pandas turns empty cells into **NaN** automatically, but **placeholder values** like `'na'` text or `0` salary aren't NaN, so `dropna()` won't catch them. Clean those first.
- Easiest fix: at import time, `pd.read_csv(..., na_values={'Salary': [0], 'Team': ['na']})` per column, or a **list** for every column (`na_values=['na', ...]`).
- **Drop:** `df.dropna(axis=0, how='any', inplace=False)`
  - `axis=0` rows, `axis=1` columns. `how='any'` (default) drops a row with any NaN, `how='all'` only if every value is NaN.
  - `inplace=False` returns a new DataFrame and leaves the original alone.
  - Dropping can throw away good data in the other columns and skew results.
- **Fill:** `df['Salary'].fillna(df['Salary'].mean())`, `.median()`, `.mode()[0]` (mode returns a Series, take the first), or a constant (`50000`).
- **Forward fill** = copy the last non-missing value **before** it (Jerry gets Thomas's salary). **Backward fill** = copy the next non-missing value **after** it (Thomas gets Jerry's team, Finance). Modern pandas: `df.ffill()` / `df.bfill()` (`fillna(method='ffill')` is deprecated).

## Lesson 2: Iterating + combining DataFrames
- `df.items()` → (column name, column Series) pairs, **column-wise**.
- `df.iterrows()` → (index, row Series), **row-wise**.
- `df.itertuples()` → a **namedtuple per row**, access by attribute (`row.first_name`), **faster and lighter** than iterrows.
- `pd.merge(df1, df2, on='user_id', how=...)`: **default how='inner'** (only ids in both, demo: 7 rows → 5). `left` keeps all left rows (NaN where no match), `right` all right, `outer` everything.
- `df1.join(df2)`: a DataFrame method, joins on the **index**; if both have the same column name you get suffixes like `user_id_right` (use `lsuffix/rsuffix`, or set `user_id` as the index on both first).
- `append`: stacks rows. **Removed in pandas 2.0**, use `pd.concat([df1, df2])` instead. (Likely deprecated-code fix in the lab.)
- `pd.concat([a, b])`: vertical by default (`axis=0`), `axis=1` side by side; repeated index labels unless `ignore_index=True`; unmatched cells become NaN.

## Quiz traps
- `how='any'` is the default for dropna, `'inner'` is the default for merge.
- ffill looks backward in the data (uses previous value); bfill uses the next value.
- `itertuples` faster than `iterrows`.
- `join` is index-based, `merge` is column-based by default.
