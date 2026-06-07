# Module 5 — Canvas Pages (Hands-On Lab)

**Captured:** 2026-06-07 (live, via Chrome MCP)
**Module due:** Sun Jun 7, 11:59 p.m. ET (= Mon Jun 8, 12:59 PM KST)
**Lab assignment available until:** Jun 10, 11:59 PM ET (late window per syllabus penalties)

---

## 5 — Hands-On Session Lab (100 pts)

**Submission format:** `.ipynb` file upload
**File name format:** `[YourName.Module 5 Lab.ipynb]` → `Houston.Module 5 Lab.ipynb`

**Files to download from Canvas:**
- `Module5.ipynb` (the starter notebook)

---

### Tasks

**Step 1**
- Download `Module5.ipynb` from Canvas
- Upload into Jupyter, open it, run all the existing code blocks
- Follow along, experiment, run all provided cells

**Step 2** — Add the three code blocks below with print statements + rationale comments. Run each after writing it. (Full code captured 2026-06-07 after expanding the Canvas dropdowns.)

### Code Block #1 — Similarity Matrix
> Construct a similarity matrix for a set of data points. Calculate pairwise similarities on a sample dataset. Display the matrix visually.

```python
import numpy as np
import seaborn as sns
from sklearn.metrics import pairwise_distances
# Sample data points
data = np.array([[1, 2], [5, 4], [3, 6], [4, 7]])
# Calculate pairwise distances
distances = pairwise_distances(data, metric='euclidean')
# Convert distances to similarity
similarity = 1 / (1 + distances)
# Plot the similarity matrix
```

⚠️ **Block #1 is INCOMPLETE as given** — it ends on the comment `# Plot the similarity matrix` with no plot line. The student must finish it. Need to add a heatmap, e.g. `sns.heatmap(similarity, annot=True)` + a title + `plt.show()`. Also: it imports `seaborn` but NOT `matplotlib.pyplot`, so plotting with a title/show needs `import matplotlib.pyplot as plt`. **This is the built-in modification/rationale opportunity for this lab** (analogous to the numeric_only fix in M4) — complete the block AND explain why (distance→similarity via 1/(1+d): closer points = smaller distance = similarity nearer 1).

### Code Block #2 — Jaccard Coefficient
> Measures similarity between two sets = intersection / union. Define two sample sets and compute it.

```python
from sklearn.metrics import jaccard_score
# Sample binary data
set1 = [1, 1, 0, 0, 1]
set2 = [0, 1, 1, 1, 1]
# Calculate Jaccard Coefficient
jaccard = jaccard_score(set1, set2)
print(f"Jaccard Coefficient: {jaccard}")
```
Runs clean on binary data. (Manual check: positions where BOTH = 1 → index 1 and 4 = 2 shared; union of present = indices 0,1,2,3,4 = 5; Jaccard = 2/5 = 0.4.) Ties straight to Lesson 3.

### Code Block #3 — Contingency Matrix
> Shows the relationship between two sets of cluster labels. Compute and display it.

```python
from sklearn.metrics import confusion_matrix
import seaborn as sns
# Sample cluster labels (for demonstration purposes)
true_labels = [0, 0, 1, 1, 2, 2]
predicted_labels = [0, 1, 1, 2, 2, 0]
# Calculate the Contingency Matrix
matrix = confusion_matrix(true_labels, predicted_labels)
# Plot the matrix
sns.heatmap(matrix, annot=True, fmt='g')
```
Note: titled "Contingency Matrix" but uses `confusion_matrix`. The clustering-proper tool is `sklearn.metrics.cluster.contingency_matrix` (confusion_matrix assumes the labels mean the same thing in both sets, which isn't true for clustering — cluster "0" in predicted needn't equal class "0" in truth). **Good additional-example angle:** show `contingency_matrix` alongside and explain the difference. Also imports `seaborn` but not `plt` (same gap as Block #1).

---

### What the three blocks map to (from the Coursera lessons)

This lab is testing the **Lesson 3 + Lesson 4** material specifically, NOT the visualization/k-means intro:

- **Similarity Matrix** → proximity measures (Lesson 3). A matrix of pairwise similarity/distance between objects.
- **Jaccard Coefficient** → binary-attribute similarity (Lesson 3): shared present attributes ÷ total unique present attributes. Also reappears in Lesson 4 external validation.
- **Contingency Matrix** → external validation (Lesson 4): the binary contingency table (TP / FP / TN / FN) comparing clusters to ground truth. `sklearn.metrics.cluster.contingency_matrix` or `pd.crosstab` are the likely tools.

---

### Rubric (100 pts — identical to Modules 2/3/4)

| Criterion | Pts | Standard |
|---|---|---|
| **Code Execution** | 50 | Successfully executed all code in proper sequence |
| **Rationale / Purpose** | 40 | Clearly explained the rationale and purpose behind each change |
| **Additional Examples** | 10 | Incorporated additional examples from practice materials |

---

### Winning playbook (confirmed 100/100 on Modules 3 + 4 — see feedback_lab_grading_formula memory)

1. **Run starter clean, in proper sequence** — Restart Kernel + Run All before download so execution counts are strictly increasing.
2. **Find ≥1 deprecation/modernization** to fix with a why-comment (the move Swetha explicitly praises). Watch for `sklearn` API changes, or `contingency_matrix` import paths.
3. **2+ additional examples**, each running clean with a one-sentence explanation.
4. **Frame at least one example as a real HomeRelay use case** with clearly-labeled synthetic data — this drew the strongest praise on Module 4 ("made the analysis feel practical and relevant"). For clustering: e.g. cluster synthetic maintenance tickets by (cost, response_time) to find natural service-tier groupings, or a Jaccard similarity between vendors based on which trades they cover.
5. **Comments in Alex's plain voice** — commas not em-dashes, "Precautions:" over "Note:", concise (not verbose — calibrated 2026-05-31).
