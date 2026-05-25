# Module 4 — Exploratory Data Analysis (Reading Folder)

> **Due Sun May 31, 11:59 p.m. ET = Mon Jun 1, 12:59 PM KST**
> **Captured 2026-05-25 from Canvas Module 4 Module Flow page.**

## Module Flow (prescribed order from Canvas)

1. **Review McKinney Ch 9** — *Python for Data Analysis*, 2nd Edition (Plotting and Visualization)
   - Note: Canvas says "Review" Ch 9, NOT "Read." Lighter chapter load than Module 3.
2. **Coursera Lesson 1** — Data Exploration Techniques *(reading + 4 min video)*
3. **Coursera Lesson 2** — Visualization Methods for Pattern Recognition *(reading + 9 min video)*
4. **Canvas 4 — Hands-On Session Lab** *(100 pts)*
5. **Canvas 4 — Quiz: Exploratory Data Analysis** *(100 pts)*

## What Module 4 covers conceptually

### Two halves to the module

The module splits into two complementary topics:

1. **EDA Statistical Foundations (Coursera Lesson 1):**
   - Central tendencies — mean, median, mode
   - Dispersion — range, variance, standard deviation
   - Shape — skewness, kurtosis
   - Position — percentiles, quartiles
   - **Outlier detection** — IQR (1.5× rule) and Z-score

2. **Visualization for Pattern Recognition (Coursera Lesson 2 + McKinney Ch 9):**
   - **Plot types to know:**
     - Histogram (distribution of one variable)
     - Density plot (smooth distribution curve)
     - Box plot (5-number summary + outliers)
     - Scatter plot (relationship between two variables)
     - Heatmap (correlation matrix visualization)
     - Line, bar plots (other common types)
   - **Pearson correlation coefficient** (r): -1 to +1, linear relationships only
   - **Correlation matrix** via `df.corr()` and visualized via seaborn heatmap

### From McKinney Ch 9 — Plotting and Visualization

- **matplotlib basics** — Figure, Axes, subplots, the explicit API
- **pandas plotting** — `df.plot.line()`, `df.plot.bar()`, `df.plot.hist()`, `df.plot.scatter()`
- **seaborn** — nicer defaults for statistical plots; `sns.boxplot`, `sns.histplot`, `sns.scatterplot`, `sns.heatmap`
- Customization — titles, axis labels, legends, colors, markers
- Saving plots to file

### What's new vs Module 3

Module 3 was about loading, cleaning, joining, aggregating data. Module 4 is about **understanding what's in your data** (the stats half) and **showing what's in your data** (the visualization half). It's the bridge between "I have a clean DataFrame" and "I have insight."

Connects back to the data-analytics primer's **descriptive analytics** flavor — answering "what does this data look like?" before you ever do anything predictive or prescriptive.

## Files in this folder

- `teaching-outline.md` — full topic list for what to cover before declaring Module 4 done
- Lesson summaries, transcripts, cheat sheets, working examples (populated as we go)
