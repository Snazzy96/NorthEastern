# Module 8 — Time Series Analysis, Part 2 — Canvas Capture

_Captured 2026-06-28 via Chrome MCP. Course: DADS6400.54296.202650 (Canvas course 251259)._

## Module 8 — Canvas item list (from Modules tree)
- Page: **8 — Overview**
- Page: **8 — Module Flow**
- Assignment: **8 — Hands-On Session Lab** — due Jun 28, 100 pts — NOT YET SUBMITTED
- Quiz: **8 — Quiz: Time Series Analysis II** — due Jun 28, 70 pts — NOT YET SUBMITTED
- Page: **8 — Summary**

(Whole-course note: due dates run Jun 28 → Aug 16; Project 2 lives in Module 9 (Jul 5), Project 3 in Module 12 (Jul 26). Module names confirmed: 8 Time Series Pt2, 9 Text Analysis, 10 N-grams/Bigrams/Word Correlations, 11 Network Analysis & Keyword Co-occurrence, 12 Probability–Random Variables, 13 Probability Distributions Joint/Marginal/Conditional, 14 Mathematical Expectation & Variable Relationship.)

---

## 8 — Module Flow (prescribed order)

**8 — Time Series Analysis Part II**

> Within each module, you will navigate between Coursera and Canvas. Coursera = foundational learning; Canvas = readings, projects, hands-on activities. Access Coursera via the "Coursera Part 2" link in the left nav.

**Flow:**
1. **Review** Chapter 11 from *Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython* 2nd ed., Wes McKinney. (Textbook access via syllabus.) — NOTE: McKinney Ch 11 = "Time Series."
2. **Lesson 1: Time Series Feature Extraction** — Coursera
3. **Lesson 2: Permutation Entropy and Complexity Method** — Coursera
4. **Hands-On Lab** — Canvas
5. **8 — Quiz: Time Series Analysis II** — Canvas

---

## 8 — Hands-On Session Lab (assignment 3177482)

- **Due** Sun Jun 28 11:59pm | **100 pts** | file upload (.ipynb) | **Available** May 25 – **Jul 1 11:59pm** (grace window)
- **Submission filename:** `[YourName.Module 8 Lab.ipynb]` → **`Houston.Module 8 Lab.ipynb`**
- Rubric = standard Hands-on Session Labs Rubric: Code Execution (50) / Rationale-Purpose (40) / Additional Examples (10). → apply the full-marks formula: fix-with-why + **3 examples** + why-not-what comments.

### Step 1 — run the starter
- Download **Module8.ipynb**, upload to Jupyter, run all provided code blocks.

### Step 2 — add ONE code block (only one this module, vs Module 7's two)

**Code Block #1 — Permutation Entropy** ("Applying permutation entropy")

```python
pip install ordpy
import numpy as np
import ordpy
from matplotlib import pylab as plt
# Function to generate time series with different levels of noise
def generate_time_series(noise_level):
    time = np.arange(1000)
    # No noise
    no_noise_series = np.sin(0.1 * time)
    # Little noise
    some_noise_series = np.sin(0.1 * time) + 0.1 * np.random.randn(1000)
    # Lot of noise
    very_noisy_series = np.sin(0.1 * time) + 1.0 * np.random.randn(1000)
    # Add more noise to very_noisy_series if needed
    if noise_level == 'lot':
        very_noisy_series += 3.0 * np.random.randn(1000)
    return [no_noise_series, some_noise_series, very_noisy_series]
# Generate time series with different noise levels
time_series = generate_time_series(noise_level='lot')
# Calculate Complexity-Entropy Pairs
HC = [ordpy.complexity_entropy(series, dx=4) for series in time_series]
# Plot Time Series
f, axarr = plt.subplots(1, 3, figsize=(15, 5))
for series, label, ax in zip(time_series, ['No Noise', 'Some Noise', 'Very Noisy'], axarr):
    ax.plot(series, label=label)
    ax.set_title(f'Time Series: {label}')
    ax.set_xlabel('Time')
    ax.set_ylabel('Value')
    ax.legend()
plt.tight_layout()
plt.show()
# Plot Complexity-Entropy Plane
f, ax = plt.subplots(figsize=(8.19, 6.3))
for HC_, label_ in zip(HC, ['No Noise', 'Some Noise', 'Very Noisy']):
    ax.scatter(*HC_, label=label_, s=100)
ax.set_xlabel('Permutation entropy, $H$')
ax.set_ylabel('Statistical complexity, $C$')
ax.legend()
plt.show()
```
_(Canvas strips indentation in its render — the two `for` loop bodies must be re-indented when typed into the notebook. Above is the corrected indentation.)_

### 🔧 Rationale-points landmines spotted in Code Block #1 (the "fix-with-why" gold)
1. **`pip install ordpy` as a bare line errors in a notebook cell** — it's a shell command, not Python. Fix → `!pip install ordpy` (or `%pip install ordpy`, the modern magic). This is the Module 8 equivalent of the M7 deprecation fix. Explain why in a comment.
2. **`ordpy` is a 3rd-party library** not in base Anaconda — must actually install it for the block to run (real execution dependency; confirm it installs on Alex's machine).
3. **`from matplotlib import pylab as plt`** is the old pylab import style; modern is `import matplotlib.pyplot as plt`. Optional fix-with-why (pylab still works, so lower priority — flag, don't force).

### Concept (what the block teaches)
- **Permutation entropy (H)** + **statistical complexity (C)** via `ordpy.complexity_entropy(series, dx=4)` → the **complexity-entropy plane** (a.k.a. CECP). `dx` = embedding dimension (ordinal pattern length).
- Three synthetic series (no/some/very noisy sine waves) plotted, then their (H, C) pairs scattered. Intuition: **pure noise → high entropy, low complexity** (near bottom-right); **structured/deterministic signal → lower entropy, can be higher complexity**. The plane separates "random" from "structured" time series — a feature-extraction tool, which ties directly to **Project 2 (Time Series Feature Extraction)**.

### What to Submit
- Set up Anaconda/Jupyter; download Module8.ipynb; work locally (Option 1) or Google Colab (Option 2).
- Rename to `Houston.Module 8 Lab.ipynb`, well-commented, include all visualizations, narrate steps/challenges/insights.

### Starter Module8.ipynb — contents (downloaded 2026-06-28, in DAE folder + Downloads)
12 cells:
- md: Week 8 Hands On Session Lab intro
- **cell-2:** `!pip install --upgrade numpy`
- **cell-3:** a hand-rolled module of permutation-entropy functions: `s_entropy` (Shannon entropy), `ordinal_patterns`, `_hash`, `p_entropy` (normalized permutation entropy), `complexity` (Jensen-Shannon statistical complexity), `weighted_ordinal_patterns`.
- md: Application
- **cell-5:** builds a 365-pt sine `time_series` via `math.sin(math.radians(i))`
- **cell-6:** `sns.lineplot(time_series)`
- **cell-7:** `ordinal_patterns(time_series, 3, 1)` (embdim=3, embdelay=1)
- **cell-8:** `p_entropy(...)` → print
- **cell-9:** `complexity(...)` → print
- md: Submit

### 🚨 CRITICAL LANDMINE in the starter (the Module 8 fix-with-why gold)
- **cell-2 `!pip install --upgrade numpy` upgrades to NumPy 2.x, and cell-3 uses `np.math.factorial(...)` which was REMOVED in NumPy 2.0.** So a clean Restart+Run All will throw `AttributeError: module 'numpy' has no attribute 'math'` at cell-7 (ordinal_patterns → np.math.factorial). The starter literally breaks itself.
- **`np.math.factorial` appears in 3 places** in cell-3: `ordinal_patterns` (`np.zeros(np.math.factorial(m))`), `_hash` (`* np.math.factorial(n-1)`), `weighted_ordinal_patterns` (`np.zeros(np.math.factorial(m))`).
- **Fix:** `import math` and use `math.factorial(...)` in all 3 spots (Python stdlib, unaffected by NumPy version). Comment the WHY. This is the headline Rationale move for Module 8 — exact same pattern as the M3/M4/M7 deprecation fixes that scored 100.
- Secondary: **cell-6 `sns.lineplot(time_series)`** — passing a bare list positionally is deprecated in seaborn ≥0.12; modern form `sns.lineplot(data=time_series)` or `sns.lineplot(y=time_series)`. Optional fix-with-why (lower priority — may only warn, not error; CONFIRM on Alex's seaborn version).
- NOTE: verify Alex's actual NumPy version before asserting the break (likely 2.x given pandas 2.3.3 / matplotlib 3.10.6). If somehow still 1.x, frame the fix as future-proofing.

## 8 — Overview
_(to capture)_

## 8 — Summary
_(to capture)_
