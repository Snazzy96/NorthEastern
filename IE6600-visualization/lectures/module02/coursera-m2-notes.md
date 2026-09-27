# 6600 Module 2 — Introduction to Data, Part 2 (finding + preprocessing data)

Captured 2026-09-27 from Coursera `computation-and-visualization-for-analytics-part-1` Week 2 (2 video transcripts + resource pages). Coursera M2 AYL taken 2026-09-19 (80%, missed Q4 + Q7 "All of the above"), Canvas Quiz 2 10/10.
Slide deck `COE_IE6600_M02_Intro_to_Data_2_V1_Slide_.pdf` is linked from the Lesson 1 "Resources" page, not downloaded yet.

## Lesson 1 — Finding the data (video)
Before you analyze anything, pick the right dataset. The video's checklist:

1. **Relevance.** Does it match the question and context?
2. **Time period.** Up to date if you want current insight, or matching the exact window you're studying.
3. **Size, row-wise.** A small set can be fine for some charts, but may be too small to **generalize** from.
4. **Size, column-wise.** Columns link to attributes. One column can be one attribute ("customer name"), or several columns can make one attribute (year + month + day = "time"). More attributes help, until they don't:
   - **Curse of dimensionality** (the transcript mis-types it "course of"): too many attributes causes **(a) difficulty visualizing** (a scatter plot tops out at 3D) and **(b) sparsity**, more empty space between points as dimensions grow, so patterns get harder to find.
5. **Quality.** Less noise and fewer errors means less preprocessing and more accurate analysis.

**Where to get data:**
- Research institutions / public repositories: **UCI repository, Data.gov, World Bank Data**.
- **Web scraping** in Python. Watch for legal and ethical issues (copyright).
- **Create it** when prior data isn't enough: marketing uses surveys, interviews, customer feedback, research runs experiments.

Closing line to remember: **relevance, recency, size, and quality** drive the outcome.

## Lesson 2 — Data preprocessing (video)
**Definition:** "the process of cleaning, transforming, and organizing raw data into a format that is suitable for analysis." Raw data usually isn't ready to use as-is.

Three problems the video covers:
| Problem | Options | PQ analogy |
|---|---|---|
| Missing values | drop the rows, or **impute** with mean, median, mode, or advanced methods (regression, imputation models) | Remove Empty / Replace Values |
| Duplicates | find and remove to keep **data integrity** | Remove Duplicates |
| Outliers | drop them or **transform** them to reduce their impact (the millionaire who drags the mean income up) | filter rows / conditional column |

**IQR outlier rule (quiz-likely, also DADS6400 Module 4):**
- Q1 = 25th percentile, Q3 = 75th percentile, **IQR = Q3 − Q1**
- Outlier if **below Q1 − 1.5 × IQR** or **above Q3 + 1.5 × IQR**

## Additional resources (optional, not captured)
- L1: ORI "Data selection" page, CareerFoundry "10 Great Places to Find Free Datasets", Medium "Data Sources and Data Collection in Python", Nimbleway ML datasets guide, 2 YouTube dataset-source videos.
- L2: Analytics Vidhya "Data Preprocessing in Data Mining", Future Processing step-by-step guide, Real Python "Pythonic Data Cleaning With pandas and NumPy", Towards Data Science "How to Clean Your Data in Python", 2 YouTube pandas cleaning videos.

**Likely traps:** "curse of dimensionality" has TWO effects (visualization + sparsity), so a select-all answer probably wants both. The M2 AYL misses were "All of the above" questions, so lean inclusive when every option restates something the video said.

## Canvas M2 pages (captured 2026-09-27)
- **Overview objectives:** "identify different ways to visualize data" + "identify reasons why data preprocessing and handling are important". Skills: data selection, sourcing, preprocessing, analysis. Coursera 4–5 hrs, Canvas 1–2 hrs.
- **Module Flow:** Questions to Consider (Canvas) → L1 Finding and Preprocessing the Data → L2 Data Preprocessing → Coursera M2 Assess Your Learning → Canvas Quiz: Introduction - Data - Part 2.
- **Questions to Consider:** just a "Check Your Knowledge" prompt, no questions in the page body.
