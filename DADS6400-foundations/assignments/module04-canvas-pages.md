# Module 4 — Canvas Pages (Hands-On Lab)

**Captured:** 2026-05-25
**Due:** Sun May 31, 11:59 p.m. ET (= Mon Jun 1, 12:59 PM KST)
**Available:** May 6 – Jun 3 11:59 PM ET (late submissions accepted with penalty per the syllabus)

---

## 4 — Hands-On Session Lab (100 pts)

**Submission format:** `.ipynb` file
**File name format:** `[YourName.Module 4 Lab.ipynb]` → `Houston.Module 4 Lab.ipynb`

**Files to download from Canvas:**
- `Module4.ipynb` (the starter notebook)
- **No separate CSV this time** — the lab uses seaborn's built-in `tips` dataset, loaded directly via `sns.load_dataset("tips")`. No file upload to JupyterHub needed.

---

### Tasks

**Step 1**
- Download `Module4.ipynb` from Canvas
- Upload into Jupyter, open it, run the existing code blocks
- The starter notebook will demonstrate plotting concepts

**Step 2** — Add the three code blocks below with print statements + rationale comments.

---

#### Code Block #1 — Scatter Plot

> "Begin by importing the necessary libraries and loading the 'tips' dataset from seaborn library. Create a scatter plot to visualize the relationship between the total_bill and tip columns."

```python
import seaborn as sns
import matplotlib.pyplot as plt

# Load the tips dataset
tips = sns.load_dataset("tips")
tips.head()

sns.scatterplot(x="total_bill", y="tip", data=tips)
plt.title("Scatter Plot of Total Bill vs. Tip")
plt.show()
```

#### Code Block #2 — Bar Plot

> "Create a bar plot to visualize the average tip amount for different days of the week. Visualize the distribution of the total_bill for different days and times (lunch or dinner)."

```python
sns.barplot(x="day", y="tip", data=tips)
plt.title("Average Tip Amount by Day")
plt.show()

sns.boxplot(x="day", y="total_bill", hue="time", data=tips)
plt.title("Distribution of Total Bill by Day and Time")
plt.show()
```

(Note: despite the header saying "Bar Plot," Block #2 actually contains BOTH a bar plot AND a box plot.)

#### Code Block #3 — Histogram (+ pair plot + heatmap)

> "Create a histogram to understand the distribution of total_bill. A pair plot helps visualize relationships between numeric variables. Generate a correlation heat map to understand the relationships between numeric variables."

```python
sns.histplot(tips["total_bill"], bins=20, kde=True)
plt.title("Histogram of Total Bill")
plt.show()

sns.pairplot(tips, hue="sex")
plt.suptitle("Pair Plot of Numeric Variables (Hue by Gender)")
plt.show()

correlation_matrix = tips.corr()
sns.heatmap(correlation_matrix, annot=True)
plt.title("Correlation Heatmap")
plt.show()
```

(Note: Block #3 is the heaviest — three separate visualizations: histogram, pair plot, AND correlation heatmap.)

---

### ⚠️ Likely deprecation/modification opportunity in Block #3

The line `correlation_matrix = tips.corr()` will likely fail or warn on modern pandas (2.x+) because the `tips` dataset includes string columns (`sex`, `smoker`, `day`, `time`) which pandas can't compute correlations on. Modern pandas requires explicit `numeric_only=True`:

```python
correlation_matrix = tips.corr(numeric_only=True)
```

**This is a teachable modification opportunity** — same kind of "noticed the deprecation, fixed it, explained why" rationale move that earned full Rationale points in Module 3. Flag it in the comment.

---

### Rubric (100 pts total — identical to Modules 2 and 3)

| Criterion | Pts | Standard description |
|---|---|---|
| **Code Execution** | 50 | Successfully executed all code in proper sequence |
| **Rationale / Purpose** | 40 | Clearly explained the rationale and purpose behind each modification |
| **Additional Examples** | 10 | Incorporated additional examples from practice materials |

---

### Lessons banked from Module 2 + 3 grading

To match Module 3's likely 98–100 result, repeat the same playbook:

1. **2+ additional examples** beyond the 3 required blocks. For Module 4 this means 2+ MORE visualizations applied to the lab's `tips` data using EDA concepts:
   - **Stats summary** — `tips.describe()` and discuss what stands out
   - **Outlier check** — IQR rule applied to `total_bill` to flag any outliers
   - **Grouped means** — `tips.groupby('day')['tip'].mean()` (carryover from Module 3 groupby)
   - **Pearson correlation** — `tips['total_bill'].corr(tips['tip'])` with interpretation
   - **Custom seaborn plot** — `sns.violinplot()` or `sns.swarmplot()` for variety

2. **Rationale comments explain *why*, not just *what***:
   - Block #1 (scatter): why scatter is the right plot for two-numeric-variable relationships, what positive/negative trends would mean
   - Block #2 (bar + box): why bar shows means, why box adds outlier visibility, what `hue=` does (splits by category color)
   - Block #3 (histogram + pair + heatmap): histogram for distribution shape, pair plot for all-pairs scatter, heatmap for correlation matrix; ALSO call out the `numeric_only=True` modification if needed

3. **Comment style** (from Alex's voice):
   - Commas not em-dashes
   - "Precautions:" over "Note:"
   - Explicit over compact
   - Plain conversational tone
   - Verify named subjects match the data (no inventing facts about specific rows)

4. **Don't modify code beyond what's necessary** — flag suggested changes separately, don't silently improve.

---

### Submission Steps

1. Verify Anaconda + Jupyter setup
2. Download `Module4.ipynb` from Canvas
3. Run all existing cells first to verify the seaborn environment works (it should — JupyterHub includes seaborn by default)
4. Add Blocks #1, #2, #3 with comments
5. Add 2+ additional examples
6. **Restart Kernel + Run All from top** before submitting
7. Rename to `Houston.Module 4 Lab.ipynb`, download from JupyterHub, submit to Canvas

### Submission Format
- Filename: `Houston.Module 4 Lab.ipynb`
- All code well-commented
- Include all visualizations in the final submission
- Detail steps taken, challenges faced, insights drawn from the visualizations
