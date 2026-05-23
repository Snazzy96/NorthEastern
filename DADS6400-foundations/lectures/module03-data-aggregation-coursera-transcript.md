# Module 3 — Lesson 3: Data Aggregation (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/8jOGd/data-aggregation
**Duration:** 4 min 47 sec
**Captured:** 2026-05-23

---

**Data merging** is an important process in data analysis. It's like bringing together pieces of a puzzle to see the whole picture. Merging helps us avoid repetition and ensures that related data is in one place.

Imagine you have sales data in one dataset and customer information in another. Merging these creates a unified set with both sales and customer details, making it easier to analyze and gain meaningful insights. In a nutshell, data merging simplifies our data, reduces duplication, and makes it more efficient for thorough analysis.

---

**Three methods to combine DataFrames in pandas:**

1. **`pd.merge()`** — combine DataFrames by matching a common key or column. Offers flexibility through inner, outer, left, or right joins.
2. **`df.join()`** — combine DataFrames based on the indices, supporting various types of join.
3. **`pd.concat()`** — concatenation that stacks DataFrames either vertically or horizontally, effectively appending them together without performing any join operations.

---

**The four primary types of joins** — each serves a specific purpose:

- **Inner join** — keep only rows where the key exists in both DataFrames.
- **Outer join** — keep all rows from both, filling missing matches with NaN.
- **Left join** — keep all rows from the left DataFrame; matching rows from the right where they exist.
- **Right join** — keep all rows from the right DataFrame; matching rows from the left where they exist.

The **`how`** parameter in `merge()` specifies how the two DataFrames should be joined. It determines which keys will be included in the output table.

---

**`groupby` — the cornerstone of split-apply-combine analysis.**

Data analysis often requires inspecting subsets of data to investigate patterns or extract insights. By invoking `groupby`, we instruct pandas to segment the data based on distinct values in one or multiple columns. Once grouped, you can apply a plethora of aggregate functions — `mean`, `sum`, `count`, or any other metric — to compute summaries or statistics for each group.

**Quick example:** Imagine a DataFrame representing employee salaries across various departments. If we want the average salary in each department:

```python
df.groupby('department')['salary'].mean()
```

A simple `groupby` on the department column followed by `.mean()` gives us the result. This grouping mechanism empowers you to derive granular insights from your data.

---

**`aggregate` (or `agg` for short) — when one metric isn't enough.**

Sometimes a single metric doesn't suffice — you want a holistic view capturing various dimensions of your data. The `aggregate` function lets you apply multiple operations to your columns in one elegant step. Whether you need the mean and the max of salaries, or the median years of experience, `aggregate` can deliver multiple results concurrently.

**Illustrated example:** A DataFrame showing salaries and experience across different departments. With the power of `agg`, we group by department and simultaneously calculate the mean and maximum salary, along with the median experience:

```python
df.groupby('department').agg({
    'salary': ['mean', 'max'],
    'experience': 'median'
})
```

The output is a summarized table offering diverse insights about each department. `aggregate` amplifies your data analysis prowess, enabling comprehensive summaries from your datasets effortlessly.
