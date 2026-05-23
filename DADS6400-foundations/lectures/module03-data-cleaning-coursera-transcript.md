# Module 3 — Lesson 2: Data Cleaning and Transformation (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/K5nRI/data-cleaning-and-transformation
**Duration:** 5 min 24 sec
**Captured:** 2026-05-23

---

**Data cleaning** is vital for effective data analysis. It ensures that our data is accurate and reliable, forming the foundation for meaningful insights. When we work with unclean data, it can lead us down the wrong path, causing errors in our analysis and ultimately poor decision-making.

As you dwell into the realm of data analytics and processing, a term that frequently emerges is **unclean data**. But what does it signify?

- **Missing values.** Blank spaces representing the absence of data. These gaps can occur for various reasons — data not being recorded, lost during transmission, etc.
- **Inconsistencies.** Data isn't always standardized. You might stumble upon variations in format or representation, like `01 Jan` in one place and `January 1` in another. These inconsistencies can throw off analytical processes.
- **Duplicates.** Repeated data between rows or columns. Not only does this bloat the dataset, but it can skew the results of analysis by giving undue weight to duplicated information.
- **Errors.** Plain incorrect data arising from typos, misrecordings, and even system errors.

---

**Handling missing values with pandas:**

- `df.isnull()` — illuminates the missing data by returning a DataFrame of the same shape, marking missing values as `True`.
- `df.isnull().sum()` — combining `isnull()` with `sum()` gives a count of missing values per column, helping you gauge the extent of the issue.
- `df.fillna(value)` — if you have a default value or can compute a replacement (mean, median, etc.), this method fills the void with the value or method you specify.
- `df.dropna()` — if missing data is too sparse or non-imperative, this lets you remove rows or columns containing nulls, ensuring a consistent dataset.

---

**Filtering data** — selectively viewing or extracting specific rows and columns:

- **Approach 1: Condition-based row filtering.** To get rows where `age` exceeds 30, filter by `df[df['age'] > 30]`.
- **Approach 2: Column subset extraction.** By passing a list of column names, you can zero in on those columns: `df[['col1', 'col2']]`.
- **Approach 3: `.query()` method.** For a more expressive syntax, especially for complex conditions, use `df.query("age > 30 and income > 50000")`.
- **Combining conditions.** You can combine multiple conditions using `and`, `or`, and `not` operators (or `&`, `|`, `~` in boolean indexing).

---

**Data transformation** — converting data from wide to long format and vice versa:

- **Wide format** has separate columns for each time period or category. Can be bulky and challenging to manage.
- **Long format** stacks the data vertically, with a dedicated column for the variable name and its corresponding value.

**Wide → Long with `melt()`:**
Consider a dataset where we have scores for Alice and Bob for the years 2021 and 2022. In wide format, each year has its own column. Using `pd.melt()`, we transition this data into long format — the years and scores align vertically under `year` and `score` columns.

**Long → Wide with `pivot()`:**
The inverse — reshaping data from a stacked elongated format back into a more tabulated structure. Pandas equips us with the `pivot()` function to achieve this transition seamlessly.
