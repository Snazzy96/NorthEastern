# Module 3 — Lesson 1: Introduction to DataFrames (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/lxv9R/introduction-to-dataframes
**Duration:** 9 min 1 sec
**Captured:** 2026-05-23

---

Diving into the realm of structured data, we come across the **DataFrame**, a two-dimensional table-like structure. Think of it as a canvas where each cell can hold a myriad of data types, but what sets a DataFrame apart is the emphasis on labeling — each row and column can be distinctly named, making data access a breeze. And when it comes to data manipulation, DataFrames shine, offering a vast array of operations, from simple sorting and filtering to more advanced aggregation techniques.

Venturing into the world of data, you will often encounter tables, spreadsheets, or structures known as DataFrames. The terms **rows** and **columns** are commonly used to describe the orientation of this data. However, depending on the context or specific application, these can have alternate names:

- **Rows** may be termed *records*, *entries*, *observations*, or — when diving deep into databases — *tuples*.
- **Columns** have their own set of aliases: *fields*, *attributes*, *variables*, and in the realm of machine learning, *features*.

So as you navigate through data analysis, transformation, or database management, keep an ear out for these alternate terms — they all point to the fundamental structure of organized data.

---

Introducing **pandas** — Python's powerhouse library tailor-made for data manipulation and analysis. At the heart of pandas are its primary data structures:

- The **DataFrame** for tabular data
- The **Series** for one-dimensional data

These provide an intuitive interface for handling structured data. Pandas is more than just a storage tool — its real strength lies in its versatility. From reading varied data sources to cleaning and preprocessing tasks, pandas streamlines the journey from raw data to refined insights. On the analytical front, it boasts a rich arsenal of methods, simplifying everything from basic statistical computations to complex data wrangling. And when it's time to take your data exploration further, pandas fits right into the broader Python ecosystem, facilitating seamless integration with visualization tools, machine learning libraries, and more.

---

In Python, creating a DataFrame is both versatile and intuitive. You can:

- Formulate it from lists of data
- Construct using dictionaries (with keys as columns)
- Read directly from files like CSV or Excel
- Query databases to generate DataFrames

No matter the source, Python provides a flexible path to shape your data.

**From a dictionary:** one of the simplest methods. A dictionary is like a collection of key-value pairs — each key represents a column name, and the associated value is a list of data for that column. Use `pd.DataFrame(my_dict)`. The DataFrame will have rows corresponding to the data entries.

**From a list of lists:** use `pd.DataFrame(list_of_lists)`. Each inner list becomes a row; elements within the inner list become columns. Specify the column names as a separate `columns=` list.

**From external sources:** when it comes to populating DataFrames in Python, importing data from external sources is a common and efficient approach. Two of the most prevalent data sources are **CSV** and **Excel** files. Using pandas:

- `pd.read_csv(filename)` for CSV
- `pd.read_excel(filename)` for Excel

---

Within pandas, there is an essential distinction to grasp: the difference between **Index Labels** and **Index Positions**.

- **Index Labels** act as unique tags or identifiers for each row. They are not restricted to just numbers — think names, dates, or alphanumeric IDs. These labels are what you'll use for meaningful data reference, especially when rows have specific identifiers.
- **Index Positions** (also known as integer locations) — every row has one regardless of its label. These always start from `0` and increment for each subsequent row, offering a clear sequential order.

---

To zero in on specific data segments, two primary techniques come to the rescue: **`.loc`** and **`.iloc`**.

- **`.loc`** is about **label-based selection**.
  - `.loc['Alice']` → access Alice's row data
  - `.loc[:, 'income']` → all entries' income column
  - `.loc['Alice', 'income':'expenditure']` → range of columns for Alice
- **`.iloc`** is about **position-based selection**.
  - `.iloc[0]` → the first row (Alice's data)
  - `.iloc[:, 1]` → the income column at position 1
  - `.iloc[0, 1:3]` → Alice's income and expenditure positional range

Whether your reference points are explicit labels or the inherent sequence, with pandas, accessing your data precisely is just a command away.

---

**Data types** are like labels that describe what kind of information is stored in a column. Use the `.dtypes` attribute to find out the data type of each column. Common types:

- `int64` — whole numbers
- `float64` — numbers with decimal points
- `object` — text or mixed data
- `bool` — true/false values
- `datetime` — date and time data
- `category` — handy for a small set of unique values (saves memory, improves performance)

---

**Basic data exploration** through summary statistics is like an initial map of your data, providing a quick understanding of trends, central values, and anomalies.

- **Mean** — the average value; tells us where the data tends to center.
- **Median** — the middle value when data is sorted; also a measure of central tendency.

These statistics help us quickly grasp the distribution, central values, and outliers in our data — the starting point for any data analysis.
