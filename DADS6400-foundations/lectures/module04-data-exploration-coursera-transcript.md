# Module 4 — Lesson 1: Data Exploration Techniques (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/Q9oZo/data-exploration-techniques
**Duration:** 4 min 38 sec
**Captured:** 2026-05-25

---

**Exploratory data analysis**, often referred to as EDA, is the initial step in our data analysis process. Here we inspect, clean, and transform our data to discover patterns, anomalies, and relationships. This step is crucial because it helps us understand the structure of our data, any anomalies present, or any outliers that might influence our results.

**Why is EDA important?** Without understanding our data, we could make incorrect assumptions which might lead to flawed analysis or modeling. By conducting EDA, we can ensure that our subsequent steps — like data processing and modeling — are based on accurate insights.

---

**Statistical summaries** offer a snapshot of our data's main properties by providing a concise description. Think of it as a way to get a quick overview of a large dataset without diving into every individual data point.

**Measures of central tendency** — describe the center of our data distribution:
- **Mean** — the arithmetic average
- **Median** — the middle value when data is sorted
- **Mode** — the most frequently occurring value

**Measures of dispersion** — describe how spread out the data is:
- **Variance** — the average squared deviation from the mean
- **Standard deviation** — the square root of variance; gives the average deviation from the mean in original units
- **Range** — the difference between the highest and lowest values

**Measures of shape** — describe the distribution's form:
- **Skewness** — direction and degree of asymmetry
- **Kurtosis** — the "tailedness" of the distribution (how heavy the tails are vs a normal distribution)

**Measures of position** — where a particular data point stands relative to others:
- **Percentiles** and **quartiles**

The main purpose of statistical summaries is to simplify large datasets, facilitate comparisons, and guide subsequent analysis. **Caveat:** they may not capture all the nuances of a dataset, especially if it is varied and complex, and they can be sensitive to outliers.

---

**Outliers** are data points that significantly differ from the rest. Unaddressed outliers can skew our analysis and lead us astray, drawing conclusions that might not hold true for the general dataset.

**Once detected, what do we do with outliers?** Depending on the context, we might:
- Remove them
- Impute values to replace them
- Analyze them separately

**Caution:** not all outliers are errors. Sometimes they represent rare but valuable information that could be crucial for our analysis.

---

**Outlier detection using IQR (Interquartile Range):**

We define boundaries using IQR. Any data point that lies:
- Below the **lower boundary** = `Q1 − 1.5 × IQR`, OR
- Above the **upper boundary** = `Q3 + 1.5 × IQR`

…is considered a potential outlier.

**Why IQR is robust:** it's not affected by extreme values because it doesn't rely on the mean or standard deviation, making it ideal for skewed distributions.

**Domain knowledge matters:** the IQR method provides a mathematical way to detect outliers, but the significance and handling of these points require domain knowledge.

---

**Z-score** (mentioned in reading, not deeply covered in video) — measures how many standard deviations a value is from the mean. Common rule of thumb: `|z| > 3` is considered an outlier. Less robust than IQR for skewed distributions because it depends on the mean and standard deviation, which are themselves sensitive to outliers.
