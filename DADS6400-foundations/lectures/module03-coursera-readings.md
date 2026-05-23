# Module 3 — Coursera Readings (supplements)

**Captured:** 2026-05-23

The "2h 40m" duration on Lesson 1 is misleading — these "readings" are short framing paragraphs plus pointers to external resources (McKinney chapters, an embedded ~1-hour Keith Galli YouTube video, Coursera-hosted PDF cheat sheets). The bulk of the time is supposed to be spent on those externals.

---

## Lesson 1 — Introduction to DataFrames (Reading, 2h 40m)

**URL:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/supplement/lPGCn/introduction-to-dataframes

In this lesson, we will introduce DataFrames, two-dimensional table-like structures in Python, emphasizing their labeling and efficient data manipulation. We will review alternative terms for rows and columns, highlighting their fundamental role in organized data. We introduce the pandas library, featuring DataFrames and Series, showcased for its versatility in data manipulation, analysis, and integration with the broader Python ecosystem. This lesson will detail various methods to create DataFrames, including using dictionaries, lists of lists, and importing data from external sources. We will also cover the distinction between Index Labels and Index Positions within DataFrames. You will learn the importance of data types in describing DataFrame information with examples of common types — providing insight into data trends, central values and anomalies.

### Lesson Resources

- **Keith Galli — Complete Python Pandas Data Science Tutorial** (YouTube, ~1 hour): https://www.youtube.com/watch?v=vmEHCJofslg
  - Covers reading CSV/Excel files, sorting, filtering, groupby — exactly the Module 3 surface area.
- **`Pandas_Cheat_Sheet.pdf`** — official Pandas cheat sheet (download via Coursera, gated link, not stored locally).
- **`Pandas_Python_Cheat_Sheet.pdf`** — DataCamp-style cheat sheet (download via Coursera, gated link).

---

## Lesson 2 — Data Cleaning and Transformation (Reading, 10m)

**URL:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/supplement/NWiuH/data-cleaning-and-transformation

Data cleaning is crucial for reliable analysis, ensuring accuracy and foundational integrity. Unclean data, riddled with missing values, inconsistencies, duplicates, and errors, can lead to flawed insights. Addressing missing values with pandas involves identification, quantification, and resolution using functions like `isnull()`, `sum()`, and `fillna()`. Filtering data, a common necessity, is achieved through various approaches, including condition-based filtering and column subset extraction. Data transformation, shifting between wide and long formats, is streamlined with pandas' `melt()` for wide-to-long and `pivot()` for long-to-wide. As we clean and transform data, consider: How does data quality influence the reliability of our analyses, and what measures can enhance the integrity of our datasets?

### Lesson Resources

- **McKinney Ch 7** — *Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython* (O'Reilly Learning Platform via Northeastern). Local 3rd-ed equivalent at `.source-materials/textbooks/mckinney-3rd-ed/data-cleaning.html`.

---

## Lesson 3 — Data Aggregation (Reading, 25m)

**URL:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/supplement/y7gAT/data-aggregation

In this lesson, the focus is on the pivotal process of data merging in data analysis, likened to assembling puzzle pieces for a complete picture. Demonstrating its significance, we explain how merging enhances efficiency by consolidating related data, such as sales and customer information. Three methods in pandas — `merge()`, `join()`, and `concat()` — are clarified, each serving unique purposes. We explore the intricacies of merge functions, detailing inner, outer, left, and right joins. We further describe the four primary types of joins and the `how` parameter's role in the process. The importance of the `groupby` function in pandas for segmenting and analyzing data subsets is highlighted, followed by a deep dive into the `aggregate` function's capability to deliver holistic insights through concurrent multiple operations.

### Lesson Resources

- **McKinney Ch 8 & 10** (~55 mins) — Join/Combine/Reshape + Data Aggregation/Group Operations. Local 3rd-ed equivalents at `.source-materials/textbooks/mckinney-3rd-ed/data-wrangling.html` and `data-aggregation.html`.
- **Python Tutorial — Python Full Course for Beginners** (YouTube) — Parameters section at **2:35:21**.

---

## Coursera-only quirks to remember

- The Module 3 reading for Lesson 1 lists "2h 40m" — this is the embedded Keith Galli YouTube video runtime, not actual reading. Skim the framing paragraph; watch the YouTube if any concept didn't stick from the McKinney teaching.
- The two PDF cheat sheets on Lesson 1 are worth downloading manually — they're Pandas reference one-pagers (good for the lab and quiz).
- Two graded Coursera assignments in Module 3 (vs. one in Modules 1 & 2):
  1. **Module 3 Assess Your Learning: DataFrames** (after Lesson 1)
  2. **Module 3 Assess Your Learning: Data Cleaning, Transformation and Aggregation** (after Lesson 3)
  - Both need ≥80% to count toward the Coursera Part 1 certificate.
