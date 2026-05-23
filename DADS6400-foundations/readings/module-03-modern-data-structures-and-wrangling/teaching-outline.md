# Module 3 — Teaching Outline (McKinney Ch 5, 6, 7, 8, 10)

> Built 2026-05-23 from actual chapter structure of McKinney 3rd ed (local at `.source-materials/textbooks/mckinney-3rd-ed/pandas-basics.html`, `accessing-data.html`, `data-cleaning.html`, `data-wrangling.html`, `data-aggregation.html`). Syllabus references 2nd ed Ch 5, 6, 7, 8, 10 — same content with minor reorganization in 3rd ed (noted where relevant).
>
> Module 3 is the first heavily-pandas module. **This is the most material in any single module of the course so far** — five McKinney chapters + three Coursera lessons + lab + quiz, all due in ~36 hours from outline date. Triage will matter.
>
> Every topic below should be covered before Alex calls Module 3 done. Priority tiers at the bottom show what's must-know vs nice-to-have.

---

## Chapter 5 — Getting Started with pandas

### Introduction to pandas Data Structures

#### Series
- What a Series is (1D labeled array — like a NumPy array, but every value has a label)
- Creating a Series — `pd.Series([4, 7, -5, 3])`, with explicit index, from a dict
- The **index** — what makes pandas different from NumPy; values can be looked up by label, not just position
- Selecting by label vs position — `s['a']` (label-based) vs `s.iloc[0]` (position-based)
- Boolean indexing on Series — `s[s > 0]` (same pattern as NumPy)
- Arithmetic on Series — **alignment by index label** (NOT position) — this trips everyone up
- The `name` attribute — Series has a name, and so does its index
- Missing data on a Series — `NaN`; check with `s.isna()` / `s.notna()`

#### DataFrame
- What a DataFrame is (2D labeled table — like a spreadsheet, like a SQL table)
- Creating a DataFrame — `pd.DataFrame({'col1': [...], 'col2': [...]})`, from list of dicts, from NumPy array
- The row index and the column index — both are pandas `Index` objects
- Selecting a column — `df['col']` or `df.col`; returns a Series
- Selecting multiple columns — `df[['col1', 'col2']]`; returns a DataFrame
- Selecting rows — preview of `loc` and `iloc` (full coverage below)
- `df.values` (returns NumPy array — drops the labels)
- `df.shape`, `df.columns`, `df.index`, `df.dtypes`
- `df.head()`, `df.tail()` — quick peek at the data

#### Index Objects
- The `Index` is immutable — can't change a label by reassigning
- Index can have duplicates (it's allowed, though sometimes a smell)
- Index supports many of the same operations as sets (union, intersection)
- Why this matters: alignment depends on the index, so understanding it is non-optional

---

### Essential Functionality

#### Reindexing
- `s.reindex(['a', 'b', 'c'])` — conform a Series to a new index; missing labels get `NaN`
- DataFrames have row and column reindexing — pass `index=...` and `columns=...`
- Use `fill_value=0` to control what fills the new slots
- Forward/back fill for ordered data — `method='ffill'`
- Common use case: aligning two datasets that almost match

#### Dropping Entries from an Axis
- `s.drop('a')` — drop by label; returns a new Series
- DataFrame: `df.drop('col1', axis=1)` (drop column) vs `df.drop('row1', axis=0)` or just `df.drop('row1')` (drop row)
- The `axis=` argument is everywhere in pandas — get fluent with `axis=0` (rows / "down columns") vs `axis=1` (columns / "across rows"). **Mnemonic:** `axis=0` is the direction values vary as you move down rows; `axis=1` is the direction values vary as you move across columns.
- `inplace=True` mutates instead of returning a copy — generally avoid (less predictable)

#### Indexing, Selection, and Filtering ← Critical
- `df['col']` — get a column
- `df[boolean_series]` — filter rows (e.g., `df[df['age'] > 30]`)
- `df[start:stop]` — by integer position OR by label (depends on context — confusing, prefer loc/iloc)

##### Selection on DataFrame with loc and iloc ← Must learn well
- `df.loc[row_label, col_label]` — **label-based** selection
- `df.iloc[row_position, col_position]` — **integer position-based** selection
- `df.loc['a':'c']` — INCLUSIVE on both ends (different from Python slicing!)
- `df.iloc[0:3]` — exclusive of stop (like Python)
- `df.loc[df['age'] > 30, ['name', 'age']]` — boolean mask + column subset in one call
- This is the bread-and-butter row/column selection idiom

##### Integer indexing pitfalls
- If a Series has integer labels, `s[0]` is label-based, not position-based — confusing
- Always use `.loc` / `.iloc` explicitly when the index is numeric

##### Pitfalls with chained indexing
- `df['col'][df['col'] > 5] = 0` — may or may not modify the original (the dreaded `SettingWithCopyWarning`)
- **Rule:** use `.loc` for assignment — `df.loc[df['col'] > 5, 'col'] = 0`
- Carryover from Module 2 NumPy: same view-vs-copy confusion, just with labels added

#### Arithmetic and Data Alignment
- Adding two Series aligns by index label, NOT position — labels in only one get `NaN`
- DataFrames align on both row index AND column index
- This is powerful (no need to manually align before doing math) but surprising the first time

##### Arithmetic methods with fill values
- `s1.add(s2, fill_value=0)` — treat missing labels as 0 instead of NaN
- Same for `sub`, `mul`, `div` — explicit alternatives to `+`, `-`, `*`, `/`

##### Operations between DataFrame and Series
- `df - s` — by default, broadcasts the Series across rows (Series index matches df columns)
- To broadcast down columns instead, use `df.sub(s, axis=0)`

#### Function Application and Mapping
- `df.apply(func)` — apply function to each column (or row with `axis=1`)
- `df.applymap(func)` / `df.map(func)` (3rd ed renamed) — element-wise on every cell of a DataFrame
- `s.map(func)` — element-wise on a Series (also accepts a dict for value-to-value mapping)
- These are the bridge between "Python functions" and "pandas operations"

#### Sorting and Ranking
- `df.sort_values('col')` — sort by column value
- `df.sort_values(['col1', 'col2'], ascending=[True, False])` — multi-column, mixed direction
- `df.sort_index()` — sort by index labels
- `s.rank()` — assign ranks (1, 2, 3...) instead of sorting

#### Axis Indexes with Duplicate Labels
- Indexes can have repeats; `df.loc['a']` returns multiple rows if `'a'` repeats
- `df.index.is_unique` — check
- Mostly a footnote unless it bites; flag the concept and move on

---

### Summarizing and Computing Descriptive Statistics
- `df.sum()`, `df.mean()`, `df.median()`, `df.std()`, `df.min()`, `df.max()`, `df.count()`
- All default to `axis=0` (operate down each column, return a Series per column)
- `df.describe()` — five-number summary + count, mean, std for all numeric columns at once. The first thing to run on any new dataset.
- `df.cumsum()`, `df.cumprod()` — running totals
- `df.idxmax()`, `df.idxmin()` — labels of the max/min (vs `argmax/argmin` which give positions)
- Most methods ignore `NaN` by default — different from NumPy where `NaN` propagates

#### Correlation and Covariance
- `df.corr()` — correlation matrix between all numeric columns
- `df.cov()` — covariance matrix
- `s1.corr(s2)` — pairwise on two Series
- **From the data-analytics primer**: correlation is a relationship measure, not causation. Watch for spurious correlations.

#### Unique Values, Value Counts, and Membership
- `s.unique()` — array of distinct values
- `s.value_counts()` — counts of each unique value, sorted descending. Workhorse for categorical exploration.
- `s.isin(['a', 'b'])` — boolean mask of whether each value is in a list. Use for filtering: `df[df['country'].isin(['US', 'CA'])]`

---

## Chapter 6 — Data Loading, Storage, and File Formats

> This chapter is wide but shallow. Most of it is reference material — you don't memorize every parameter of `read_csv`, you look them up when needed. Goal: know what's possible, know the few you'll use 90% of the time.

### Reading and Writing Data in Text Format

#### `pd.read_csv` — must learn well
- Default — `pd.read_csv('file.csv')` returns a DataFrame
- **Key parameters Alex will use repeatedly:**
  - `sep=','` (or `'\t'` for TSV)
  - `header=0` vs `header=None` (does the file have a header row?)
  - `names=['a', 'b', 'c']` (provide your own column names)
  - `index_col='id'` (use a specific column as the row index)
  - `usecols=['col1', 'col3']` (only load some columns — memory saver on big files)
  - `dtype={'col1': str}` (force a column to a specific type — fixes those leading-zero-stripping bugs)
  - `na_values=['', 'N/A', 'NULL']` (which strings to treat as missing)
  - `parse_dates=['date_col']` (parse date strings into actual datetime values — critical for time series later)
  - `nrows=1000` (just read the first N rows — useful for poking at huge files)
  - `skiprows=[0, 2]` (skip metadata rows at the top)
  - `encoding='utf-8'` (or `'latin-1'`, etc. — for non-ASCII files)

#### Reading Text Files in Pieces
- `pd.read_csv('big.csv', chunksize=10000)` — iterate over the file in chunks. Lets you process files that don't fit in memory.
- Pattern: process each chunk → aggregate → never load full file

#### Writing Data to Text Format
- `df.to_csv('out.csv', index=False)` — `index=False` is the most-forgotten argument (skip the index column in output)
- `sep`, `na_rep`, `header`, `columns` parameters mirror `read_csv`

#### Working with Other Delimited Formats
- Python's built-in `csv` module — for irregular files where pandas chokes. Mostly background.

#### JSON Data
- `pd.read_json('file.json')` — usually works for simple JSON
- For nested JSON, use the `json` module to load, then `pd.json_normalize(data)` to flatten
- `df.to_json('out.json')`

#### XML and HTML: Web Scraping
- `pd.read_html(url)` — pulls ALL `<table>` elements off a web page into a list of DataFrames. Wikipedia tables, etc.
- XML parsing with `lxml` — mostly background, unlikely on the quiz

### Binary Data Formats

#### Reading Microsoft Excel Files
- `pd.read_excel('file.xlsx', sheet_name='Sheet1')` — requires `openpyxl` package installed
- For multiple sheets: `pd.read_excel('file.xlsx', sheet_name=None)` returns a dict of DataFrames keyed by sheet name
- Writing: `df.to_excel('out.xlsx', sheet_name='results', index=False)`
- For multiple sheets in one file: `ExcelWriter` context manager

#### Using HDF5 Format
- `pd.read_hdf` / `df.to_hdf` — binary format for large numerical datasets. Mostly skip for now; comes up in big-data work.

### Interacting with Web APIs
- Use the `requests` library: `r = requests.get(url)` → `data = r.json()` → `pd.DataFrame(data)`
- Pattern is `requests` for the HTTP, pandas for the data structure
- Skim — unlikely to be tested but useful to know exists

### Interacting with Databases
- `pd.read_sql(query, connection)` — runs SQL, returns DataFrame
- `df.to_sql('table', connection)` — writes DataFrame to a DB table
- `sqlalchemy` is the usual connection layer
- This is the bridge between SQL world and pandas world. Big deal at work, less likely on Module 3 quiz.

---

## Chapter 7 — Data Cleaning and Preparation

> The most practically important chapter in Module 3. Real data is messy; this is the chapter that teaches you to deal with that.

### Handling Missing Data
- `NaN` (Not a Number) is pandas' missing-value sentinel for numeric data
- `None` for object-dtype columns becomes `NaN` in pandas
- Detection: `s.isna()` / `s.notna()` — returns boolean Series/DataFrame
- `df.isna().sum()` — count missing values per column (run this every time you load new data)

#### Filtering Out Missing Data
- `s.dropna()` — drop missing values from a Series
- `df.dropna()` — by default drops any row that has ANY missing value (aggressive)
- `df.dropna(how='all')` — drops only rows where ALL values are missing
- `df.dropna(subset=['col1', 'col2'])` — only consider these columns
- `df.dropna(axis=1)` — drop columns instead of rows
- `df.dropna(thresh=2)` — keep rows with at least 2 non-null values

#### Filling In Missing Data
- `s.fillna(0)` — fill all NaNs with a value
- `df.fillna({'col1': 0, 'col2': 'unknown'})` — different fill values per column
- `s.fillna(method='ffill')` — forward-fill (use previous valid value); `'bfill'` backward
- `s.fillna(s.mean())` — fill numeric missing with the mean (common imputation strategy; flag the bias risk per the primer)
- **From the data-analytics primer:** missing data isn't always missing at random. Filling without thinking can mask the very problem you should investigate.

### Data Transformation

#### Removing Duplicates
- `df.duplicated()` — boolean Series flagging duplicate rows
- `df.drop_duplicates()` — drop them, keeping first occurrence
- `df.drop_duplicates(subset=['name'])` — only consider some columns when defining "duplicate"
- `df.drop_duplicates(keep='last')` — keep the last instead of the first

#### Transforming Data Using a Function or Mapping
- `s.map({'old': 'new', 'another_old': 'another_new'})` — value-to-value translation via dict
- `s.map(func)` — apply a function to every value
- Common pattern: normalize text (lowercase a name column, strip whitespace)

#### Replacing Values
- `s.replace(-999, np.nan)` — swap one value for another
- `s.replace([-999, -1000], np.nan)` — multiple values at once
- `s.replace({-999: np.nan, -1000: 0})` — different replacements via dict

#### Renaming Axis Indexes
- `df.rename(columns={'old_name': 'new_name'})`
- `df.rename(index=str.upper)` — apply a function to all labels
- `inplace=True` available but prefer the returned copy

#### Discretization and Binning ← Important
- `pd.cut(ages, bins=[0, 18, 65, 100])` — chop a continuous variable into intervals (turn ages into age brackets)
- `pd.cut(ages, bins=4)` — 4 equal-width bins
- `pd.qcut(income, q=4)` — quartiles (equal COUNT per bin, not equal width)
- `labels=['low', 'mid', 'high']` — give the bins names
- Returns a Categorical, which can then be used with `value_counts`, `groupby`, etc.
- This is how you turn numeric data into categories for analysis

#### Detecting and Filtering Outliers
- Set thresholds and use boolean indexing — `df[df['col'].abs() > 3]`
- For z-score detection: `(df - df.mean()) / df.std()`
- Decisions: drop outliers? Cap them? Investigate them? Depends on the analysis goal (primer's Rule 1)

#### Permutation and Random Sampling
- `df.sample(n=5)` — random sample of N rows
- `df.sample(frac=0.1)` — 10% random sample
- `df.sample(n=5, replace=True)` — with replacement (bootstrap sampling)
- `np.random.permutation(len(df))` then `df.take(...)` — manual shuffle
- Set `random_state=42` (or any int) for reproducibility — same trick as Module 2's `np.random.seed`

#### Computing Indicator/Dummy Variables ← Important
- `pd.get_dummies(df['category'])` — one-hot encoding; turns one categorical column into N binary columns
- `pd.get_dummies(df, columns=['cat1', 'cat2'])` — applies to the whole DataFrame
- `drop_first=True` — drop the first level to avoid multicollinearity (relevant in regression later)
- Essential for prepping data for ML models that don't accept strings

### Extension Data Types
- Newer pandas types like `Int64` (capital I, nullable integer), `string` (dedicated string dtype)
- Solves the "all integers become floats because of one NaN" problem
- Mostly background for Module 3; flag the existence

### String Manipulation

#### Python Built-In String Object Methods
- `.lower()`, `.upper()`, `.strip()`, `.split(',')`, `.replace('a', 'b')`
- These work on a single Python string. Carryover from Module 1.

#### Regular Expressions (regex)
- `import re`; `re.search(pattern, string)`, `re.findall(pattern, string)`
- Patterns: `\d` (digit), `\w` (word char), `\s` (whitespace), `.` (any char), `+` (one or more), `*` (zero or more)
- Quick taste in module — full regex mastery is a lifetime career. Goal: recognize when regex is the right tool.

#### String Functions in pandas ← Important
- `s.str.lower()` — apply a string method to every value in the Series
- `s.str.contains('pattern')` — boolean mask of values containing pattern (accepts regex)
- `s.str.split(',', expand=True)` — split a column of CSV-like strings into multiple columns
- `s.str.replace('a', 'b')` — replace within each string
- `s.str.extract(r'(\d+)')` — pull regex group out of each string
- This is THE pattern for text cleanup in pandas

### Categorical Data
- Memory-efficient encoding of repeating string values (think "country" column with 5 values repeated 1M times)
- `s.astype('category')` — convert
- `s.cat.categories`, `s.cat.codes` — see the levels and the integer codes
- `s.cat.set_categories([...], ordered=True)` — make it an ordered category (Low < Med < High)
- Useful for `groupby` performance and for ordinal data; mostly background for the quiz

---

## Chapter 8 — Data Wrangling: Join, Combine, and Reshape

### Hierarchical Indexing (MultiIndex)
- An index with multiple levels — e.g., `(country, year)` as a compound row label
- Created automatically by some operations (`groupby` with multiple keys, `pivot`, `stack`)
- Selecting: `df.loc[('US', 2020)]`, `df.loc['US']` (returns all years for US)
- `df.loc[('US', 2020), 'gdp']` — full label-based selection
- Flatten back: `df.reset_index()` (move levels to columns) and `df.set_index(['a', 'b'])` (turn columns into levels)
- This is the foundation that makes `groupby` results look the way they do

#### Reordering and Sorting Levels
- `df.swaplevel(0, 1)` — swap two levels
- `df.sort_index(level=0)` — sort by a specific level

#### Summary Statistics by Level
- `df.sum(level='country')` (deprecated in newer pandas; modern syntax is `df.groupby(level='country').sum()`)

#### Indexing with a DataFrame's columns
- `df.set_index(['col1', 'col2'])` — make these columns the (multi-)index
- `df.reset_index()` — push the index back to being regular columns

### Combining and Merging Datasets ← Critical

#### Database-Style DataFrame Joins
- `pd.merge(left, right, on='key')` — inner join on `key` column (default)
- `pd.merge(left, right, on='key', how='outer')` — keep all rows from both, fill missing with NaN
- `how='left'`, `how='right'` — keep all rows from one side
- `pd.merge(left, right, left_on='id', right_on='customer_id')` — keys named differently
- `pd.merge(left, right, on=['a', 'b'])` — join on multiple keys
- `suffixes=('_x', '_y')` — what to add to overlapping column names that aren't being joined on
- **The 4 joins (memorize):** inner (only matches), outer (everything), left (all left + matches), right (all right + matches)
- SQL analogy is exact — if Alex knows SQL joins, this is the same thing

#### Merging on Index
- `pd.merge(left, right, left_index=True, right_index=True)` — join on the index instead of a column
- Or use `df1.join(df2)` — convenience method, defaults to index-based left join

#### Concatenating Along an Axis
- `pd.concat([df1, df2])` — stack vertically (rows); default axis=0
- `pd.concat([df1, df2], axis=1)` — paste horizontally (columns side-by-side)
- `ignore_index=True` — renumber the index instead of keeping the original ones
- `keys=['a', 'b']` — give each piece a label in the resulting hierarchical index
- Use when you have multiple datasets with the SAME columns (concat) vs DIFFERENT columns to align (merge)

#### Combining Data with Overlap
- `df1.combine_first(df2)` — take from df1 where it has values, fall back to df2 for NaN. Patching one dataset with another.

### Reshaping and Pivoting

#### Reshaping with Hierarchical Indexing (stack/unstack)
- `df.stack()` — turn columns into a new row-index level (wide → long)
- `df.unstack()` — turn a row-index level into columns (long → wide)
- Inverse operations of each other

#### Pivoting "Long" to "Wide" Format ← Important
- "Long" data: one row per observation, with a column saying what type of observation it is
- "Wide" data: one row per entity, with columns for each observation type
- `df.pivot(index='date', columns='item', values='value')` — long to wide
- This is what Excel pivot tables do, but in code

#### Pivoting "Wide" to "Long" Format
- `pd.melt(df, id_vars=['date'])` — wide to long
- Useful when you have columns like `jan_sales`, `feb_sales`, `mar_sales` and want one `month` column

---

## Chapter 10 — Data Aggregation and Group Operations

> The big one. `groupby` shows up in EVERY pandas analysis. Spend the most time here in the home stretch.

### How to Think About Group Operations: split-apply-combine ← Mental model
- **Split** the data into groups based on some criterion (e.g., "group by country")
- **Apply** a function to each group independently (e.g., "compute the mean of GDP")
- **Combine** the results back into a single DataFrame
- This is the model. Every `.groupby()` call follows it.

### Basic groupby
- `df.groupby('country')['gdp'].mean()` — mean GDP by country (returns Series indexed by country)
- `df.groupby(['country', 'year'])['gdp'].mean()` — multi-key groupby, returns Series with MultiIndex
- `df.groupby('country').size()` — count rows per group
- `df.groupby('country')['gdp'].sum()` — total GDP per country
- Returns a `GroupBy` object (lazy — doesn't compute until you call an aggregation)

#### Iterating over Groups
- `for name, group_df in df.groupby('country'):` — name is the key, group_df is the slice
- Useful for inspection or for doing something custom per group

#### Selecting a Column or Subset of Columns
- `df.groupby('country')[['gdp', 'population']].mean()` — multiple columns, return DataFrame
- Equivalent to `df.groupby('country').mean()[['gdp', 'population']]` but faster

#### Grouping with Dictionaries and Series
- `df.groupby(mapping_dict).sum()` — group rows by what the dict maps each index value to
- Used for mapping individual values into super-categories

#### Grouping with Functions
- `df.groupby(len).sum()` — group by `len(index_value)` for each row
- Group by any callable

#### Grouping by Index Levels
- `df.groupby(level='country').mean()` — when grouping key is in the index, not a column

### Data Aggregation
- Built-in aggregations: `mean`, `sum`, `count`, `min`, `max`, `std`, `var`, `median`, `first`, `last`, `size`, `nunique`
- `count` ignores NaN; `size` doesn't (counts every row)

#### Column-Wise and Multiple Function Application
- `df.groupby('country').agg(['mean', 'sum'])` — multiple aggregations at once → MultiIndex columns
- `df.groupby('country').agg({'gdp': 'sum', 'population': 'mean'})` — different agg per column
- `df.groupby('country').agg(total_gdp=('gdp', 'sum'), avg_pop=('population', 'mean'))` — named aggregations (modern preferred syntax)

#### Returning Aggregated Data Without Row Indexes
- `df.groupby('country', as_index=False)['gdp'].mean()` — keep `country` as a regular column instead of moving it to the index
- Useful when you want to merge/concat the result with something else

### Apply: General split-apply-combine
- `df.groupby('country').apply(custom_function)` — apply any function to each group's DataFrame
- The function returns whatever — pandas tries to stitch it back together
- Slower than built-in aggregations; use when nothing else fits

#### Quantile and Bucket Analysis
- Pattern: bin a column with `pd.qcut`, then `groupby` the bin labels to compute stats within each bin

#### Example: Filling Missing Values with Group-Specific Values
- `df.groupby('country')['gdp'].apply(lambda s: s.fillna(s.mean()))` — fill missing GDP with each country's mean
- Powerful idiom — group-aware imputation

#### Example: Random Sampling and Permutation
- Per-group sampling: `df.groupby('country').apply(lambda g: g.sample(n=5))`

#### Example: Group Weighted Average and Correlation
- Custom aggregations like weighted average — show the apply pattern

#### Example: Group-Wise Linear Regression
- Run a regression per group with `statsmodels` inside an `apply`. Beyond Module 3 scope but instructive.

### Group Transforms and "Unwrapped" GroupBys
- `df.groupby('country')['gdp'].transform('mean')` — returns a Series the SAME LENGTH as input (broadcasts the group mean back to every row)
- vs `agg` which collapses each group to a single value
- Use case: subtract each row's value from its group mean → group-centered data
- Modern syntax: `df.groupby('country', group_keys=False)` to control how keys appear in output

### Pivot Tables and Cross-Tabulation

#### Pivot Tables ← Important
- `df.pivot_table('gdp', index='country', columns='year', aggfunc='mean')` — Excel-style pivot
- `margins=True` — add row/column totals
- `fill_value=0` — what to put in cells with no data
- Default `aggfunc='mean'` — change to 'sum', 'count', etc.
- Equivalent to groupby + unstack, but with a cleaner API

#### Cross-Tabulations: Crosstab
- `pd.crosstab(df['gender'], df['party'])` — frequency table (counts by default)
- `pd.crosstab(df['gender'], df['party'], normalize='index')` — row proportions
- `pd.crosstab(df['gender'], df['party'], values=df['age'], aggfunc='mean')` — like pivot_table but with a different default

---

## Priority tiers — what to nail down

**Highest priority (definitely on quiz / Hands-On Lab):**
1. **DataFrame / Series creation and basic attributes** (`shape`, `columns`, `index`, `dtypes`)
2. **`loc` vs `iloc`** — the #1 pandas selection topic
3. **Boolean filtering** — `df[df['col'] > x]` patterns
4. **`pd.read_csv` + common arguments** (`sep`, `header`, `index_col`, `na_values`, `parse_dates`)
5. **Missing data handling** — `isna`, `dropna`, `fillna`
6. **`value_counts` and `unique`** — exploration workhorses
7. **`pd.merge`** — the four join types (inner/outer/left/right)
8. **`pd.concat`** — when to use vs merge
9. **`groupby` + aggregation** — the split-apply-combine model
10. **`pivot_table` and `crosstab`** — Excel-pivot equivalents

**Medium priority (cover well, possible on quiz):**
- `apply`, `map`, `applymap` (renamed to `map` for DataFrame in 3rd ed)
- `sort_values`, `sort_index`
- Data alignment in arithmetic (Series + Series matches on index)
- `pd.get_dummies` for one-hot encoding
- `pd.cut` / `pd.qcut` for binning continuous data
- `drop_duplicates`
- `df.rename(columns=...)`
- Vectorized string methods (`s.str.lower`, `s.str.contains`)
- `df.describe()`
- `df.corr()` and what correlation means (per primer)
- Reshape with `pivot` / `melt`
- `transform` vs `agg` (broadcast back vs collapse)

**Lower priority (mention briefly, file away):**
- Hierarchical indexing / MultiIndex (mechanics — important concept but rarely tested directly)
- HDF5, web APIs, SQL integration
- Categorical dtype
- Extension data types (nullable Int64, string dtype)
- Regular expressions (just know `s.str.contains` accepts regex)
- `combine_first`
- Custom `.apply()` over groups for things like group-wise regression

---

## Carryover from Module 1 & Module 2 — Topics to Revisit
*(mix into Module 3 quizzes ~30% per Alex's cumulative-quiz preference)*

### From Module 1
- **`range(N)` exclusivity** — produces 0 through N-1. KEY REVIEW TARGET.
- **`5 = x` syntax error** — assignment target must be a name. KEY REVIEW TARGET.
- **String immutability** — `.upper()` returns new, doesn't mutate. Pandas string methods do the same.
- **`=` vs `==`** — assignment vs equality.
- **Slice exclusivity** — `s[0:3]` gives indices 0, 1, 2 — DIFFERENT FROM `df.loc['a':'c']` which is INCLUSIVE. This will trip Alex up.
- **`break` vs `continue`** — break exits; continue skips one iteration.
- **Floor division `//`** — int result; `/` always returns float.
- **Escape characters** — `\\`, `\'`, `\"`, `\n`.

### From Module 2 — extra relevant now
- **Aliasing trap** — `b = a` for mutable objects → same reference. **NumPy slices are views (not copies). Pandas has the same gotcha — `df['col']` may return a view; `SettingWithCopyWarning` is pandas' way of warning about it.**
- **NumPy boolean indexing** — `arr[arr > 5]` → same pattern in pandas → `df[df['col'] > 5]`.
- **`np.where`** — vectorized if/else → same role in pandas, often used to create new columns.
- **`.add()` vs `.append()`** — sets vs lists. Now pandas adds: `df.append()` is DEPRECATED in modern pandas, use `pd.concat`.
- **`.shallow()` doesn't exist** — copy method is just `.copy()`. Pandas DataFrames have `.copy()` too (and shallow vs deep matters when avoiding `SettingWithCopyWarning`).
- **Dict keys must be hashable** — pandas indexes also require hashable values.
- **Tuple unpacking** — `for i, row in df.iterrows()` and `for name, group in df.groupby('x')` use the same pattern.

### Lab grading rules (from Module 2 — Swetha)
- **Always include 2+ additional examples**, not just one — rubric says "examples" plural.
- **Comments must explain *why*, not just *what*** — the `.pop()` comment from Module 2 was the gold standard ("Removes the 'age' key AND stores its value in a new variable").

---

## How I'll handle teaching sessions for Module 3

1. Start each session by reading the relevant subsection from the 3rd-ed file:
   - Ch 5 → `pandas-basics.html`
   - Ch 6 → `accessing-data.html`
   - Ch 7 → `data-cleaning.html`
   - Ch 8 → `data-wrangling.html`
   - Ch 10 → `data-aggregation.html`
2. Synthesize a plain-English version (per Alex's stated preference — no jargon dumps, no transcript-echoing)
3. Tutor format: concept → multiple-choice question → his answer → my feedback
4. **Cumulative quizzes:** ~70% Module 3 content + ~30% review of Module 1 / Module 2 Topics to Revisit
5. After each major section, surface anything from the Hands-On Lab content that might apply and walk through it early
6. **Workload triage:** Module 3 has 5 McKinney chapters in a single week. Realistically, Ch 5, Ch 7, and Ch 10 are the high-value ones; Ch 6 (file I/O) and Ch 8 (joins/reshape) can be skimmed if time gets tight. The lab and quiz will lean on Ch 5 and Ch 10 hardest.
7. **JupyterLab from the start:** unlike Module 2 where we did some discussion-only work, every pandas concept needs a tiny live example. Open Jupyter early.

---

## Suggested attack plan given the ~36-hour deadline

| When (KST) | What | Why |
|---|---|---|
| Tonight (Sat May 23, evening) | McKinney Ch 5 distillation + Coursera Lesson 1 | Pandas mental model — everything builds on this |
| Sunday morning (May 24, before work — wait, Sunday is off) | Ch 6 skim + Ch 7 (cleaning) + Coursera Lesson 2 | Cleaning is the practical core |
| Sunday afternoon/evening | Ch 8 (joins/reshape) + Ch 10 (groupby) + Coursera Lesson 3 | The two chapters most likely to drive the lab/quiz |
| Sunday evening | Hands-On Lab — **2+ additional examples, *why* comments** | Apply the Module 2 lessons learned |
| Late Sunday or Monday morning before 12:59 PM KST | Quiz | Verify answers via AI before submit (per established pattern) |

If anything slips, the order to drop in: Ch 6 web APIs/HDF5/SQL → Ch 8 hierarchical indexing → Ch 7 regex / categorical → Ch 10 transform/apply examples.
