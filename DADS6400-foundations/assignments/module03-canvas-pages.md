# Module 3 — Canvas Pages (Hands-On Lab)

**Captured:** 2026-05-23
**Due:** Sun May 24, 11:59 p.m. ET (= Mon May 25, 12:59 PM KST)
**Available:** May 6 – May 27 11:59 PM ET (late submissions accepted with penalty per the syllabus)

---

## 3 — Hands-On Session Lab (100 pts)

**Submission format:** `.ipynb` file (Jupyter notebook)
**File name format:** `[YourName.Module 3 Lab.ipynb]` → e.g., `Houston.Module 3 Lab.ipynb`

**Files to download from Canvas:**
- `Module3.ipynb` (the starter notebook)
- `Module 3 sample_data.csv` (data file — save in same directory as the notebook)

---

### Tasks

**Step 1**
- Download both files from Canvas
- Upload `Module3.ipynb` into Jupyter and open it
- Run the existing code blocks
- Optionally add print statements to inspect results as you go

**Step 2** — Add the following three code blocks to the notebook. Run each, and add print statements to check the results.

#### Code Block #1 — Build a DataFrame from a dict, get summary stats

```python
import pandas as pd
import numpy as np

# Creating a DataFrame from a dictionary
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Sarah'],
    'Age': [25, 30, 22, 35, np.NaN],
    'Occupation': ['Engineer', 'Doctor', 'Teacher', 'Lawyer', 'Doctor'],
    'Salary': [50000, 60000, 70000, np.NaN, 90000]
}

df = pd.DataFrame(data)

# Get summary statistics
df.describe()
```

#### Code Block #2 — Detect missing values, impute with mean

```python
# Checking for rows with missing values
df.isna().sum()

# Imputing missing values with the mean
df['Salary'].fillna(df['Salary'].mean(), inplace=True)
```

#### Code Block #3 — Create another DataFrame, merge with the first

```python
# Creating another DataFrame
df_salary = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Salary': [50000, 45000, 42000, 60000]
})

# Merging the DataFrames
merged_data = pd.merge(df_salary, df, on='Name', how='inner')

merged_data.head()
```

---

### Rubric (100 pts total — identical to Module 2)

| Criterion | Pts | Standard description |
|---|---|---|
| **Code Execution** | 50 | Successfully executed all code in proper sequence |
| **Rationale / Purpose** | 40 | Clearly explained the rationale and purpose behind each modification |
| **Additional Examples** | 10 | Incorporated additional examples from practice materials |

---

### Lessons banked from Module 2 grading (Swetha)

To beat Module 2's 97/100 and get a 100/100 here:

1. **Add 2+ additional examples**, not just one. Last time the PPAP block earned 9/10 because she wanted more.
2. **Comments must explain *why*, not just *what*.** The gold-standard comment from Module 2 was: *"Removes the 'age' key from the dict AND stores its value in a new variable."* Each comment must show your understanding of the operation's purpose, not just describe what the code does.
3. **Specific commentary targets for THIS lab:**
   - Code Block #1: don't just say "creates a DataFrame" — explain *why* a dict is a natural input (keys become column names, values become column data), and what `np.NaN` represents (missing data placeholder).
   - Code Block #2: this one is RIPE for showing understanding — explain *why* `isna().sum()` is the standard first-look at data quality, AND flag the trade-off in imputing with the mean (you're masking missing data with a single value; if values aren't missing at random, this can bias downstream analysis — from the data-analytics primer).
   - Code Block #3: explain *why* you'd choose `how='inner'` here (keeps only rows where the key exists in both frames — drops Sarah because she's not in df_salary), and what would change with `'outer'`, `'left'`, `'right'`.

4. **Additional examples ideas (for the 10-pt criterion):**
   - `.loc[bool_mask, cols]` — filter rows + project columns in one line
   - `.value_counts()` on the Occupation column
   - `.groupby('Occupation')['Salary'].mean()` — average salary by occupation
   - `.unique()` on Occupation, paired with `.isin()` to filter
   - `pd.cut` for binning ages into brackets (covered in Ch 7)

---

### Submission Steps

1. Verify Anaconda + Jupyter setup (see "Course Tools: Anaconda & Jupyter Notebook" page in the Introduction Module)
2. Download `Module3.ipynb` and `Module 3 sample_data.csv` from Canvas
3. Use local Jupyter (recommended for Alex) or Google Colab with Drive mount
4. After completing all code blocks, rename → save → download → submit

### Submission Format
- Filename: `Houston.Module 3 Lab.ipynb`
- All code well-commented (rationale + thought process)
- Include any visualizations
- Detail steps taken, challenges faced, insights drawn
