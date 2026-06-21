# Module 7 — Teaching Outline: Intro to Time Series Analysis

Intuition first, math second. Plain-English framing for the quiz + a map of how the Project 1 clustering pieces connect.

---

## Part A — Time Series (the quiz material)

### 1. What makes data a "time series"
A time series is just **measurements taken at regular time stamps** — daily temps, monthly sales, hourly server load. The ONE thing that makes it special: **time-dependency.** Today's value is correlated with yesterday's. That's why you can't just shuffle the rows like a normal dataset — order carries information.

> **PM analogy:** your app's daily signups aren't independent dice rolls. A spike last Tuesday makes this Tuesday more predictable. That correlation-through-time is the whole game.

**Two ways to analyze it:**
- **Visual** — eyeball plots for trend/patterns/outliers (intuitive, quick)
- **Quantitative** — math models to *forecast* (rigorous)

### 2. The three components (memorize these — quiz core)
Any time series = **Trend + Seasonality + Randomness.**

| Component | Plain English | Example |
|---|---|---|
| **Trend** | The long-run direction (up/down/curve) | Subscriber base growing over 3 years |
| **Seasonality** | Repeats on a FIXED clock (daily/weekly/monthly/yearly) | Retail sales spike every December |
| **Randomness (noise/residual)** | The leftover wiggle with no pattern | Daily fluctuation you can't explain |

> ⚠️ **Trap to know: Cyclical ≠ Seasonal.** Cyclical patterns are predictable-ish but happen on **no fixed schedule** — like economic boom/bust cycles (the unemployment-rate example in the lecture). Seasonal = fixed frequency. Cyclical = irregular frequency. The quiz may test this distinction.

### 3. Visual tools (Lesson 3 — quiz-dense)
- **Seasonal plot** — overlays each year's months so you compare Decembers across years.
- **Lag plot** — scatter of value at `t` (x) vs value at `t+1` (y). If points form a line/shape → there's autocorrelation. If it's a random blob → no pattern.
- **ACF (Autocorrelation Function)** — a bar chart showing how correlated the series is with itself at lag 1, 2, 3, … This is the one to *really* know:

| Series has… | ACF looks like… |
|---|---|
| **Trend** | Starts high-positive at lag 1, **slowly decays** |
| **Seasonality** | **Spikes at the seasonal interval** (e.g. bar 12 for yearly monthly data) |
| **Randomness** | Bars **hover around zero**, no real spikes |

- **Additive vs multiplicative seasonality:**
  - *Additive* — the seasonal swing is the **same size** every year regardless of the trend. (series = trend + season + noise)
  - *Multiplicative* — the seasonal swing **grows as the series grows** (swings get bigger as the baseline climbs). (series = trend × season × noise)
  - Rule of thumb: if the seasonal bumps fan out wider over time → multiplicative.

### 4. Techniques (Lesson 4 — quiz-dense)
- **Decomposition** = splitting a series into trend + seasonal + residual so you can study each.
  - **Additive** → stable seasonal swings
  - **Multiplicative** → intensifying seasonal swings (this is what the Lab CB#2 demonstrates on the `flights` dataset — passenger counts swing wider as air travel grows)
  - **STL** → the fancy one (Seasonal-Trend using Loess); handles complex/variable seasonality
- **Moving averages** = smoothing to see the trend through the noise:
  - **SMA (Simple)** — plain average over a window; all points weighted equally
  - **EMA (Exponential)** — weights **recent points more** (reacts faster to change)
  - **Order `m`** — window size; bigger `m` = smoother but laggier
  - **Centered / double MA** — smoothing the smoothed series; even-order followed by even-order to stay symmetric; trade-off is **lag** in spotting turning points

> **Power Query / BI analogy:** a moving average here is the same idea as a rolling average measure in Power BI — window slides across the date axis. EMA ≈ a weighted version that leans on the latest periods.

---

## Part B — Project 1: Clustering for Global Insight (the 20% lift)

**This is NOT time series.** It's the clustering capstone — everything from Modules 5–6 applied to one real dataset (Economist Democracy Index, 5 score columns, 4 known regime types).

### The arc of the project (and which Module 5/6 concept each task tests)
| Task | What you do | Concept being tested |
|---|---|---|
| **1. Selection + scaling** | Keep the 5 category columns; decide on scaling | *Why distance-based methods need uniform scale* (Module 5 proximity measures — a column with a bigger range dominates Euclidean distance) |
| **2. K-Means + elbow** | Elbow method → pick K → fit; does K=4 match the 4 regimes? | K-Means + **elbow method** (Module 6, Lesson 1) |
| **3. Hierarchical** | Dendrogram with one linkage, then a different linkage | Hierarchical + **linkage criteria** (Module 6, Lesson 2) |
| **4. Density plots** | One density plot per cluster of the index values | EDA viz (Module 4) on top of the clustering solution |

### The two "gotcha" reflection questions (rationale points live here)
1. **"Do we need to scale THIS dataset?"** — The 5 categories are all already on the same 0–10 EIU scale. So unlike most datasets, scaling may be *optional* here. The points are for *reasoning about it*, not blindly applying `StandardScaler`. Say *why*.
2. **"Did we really need the elbow method?"** — We already KNOW there are 4 regimes. The elbow is a tool for when K is unknown; here it's a sanity check against ground truth. Note whether the elbow's suggested K lands on 4 (it may not — real data is messy, and that's a finding worth stating).

### Carry-forward from Module 5/6 lab feedback
- Explain the **why** behind scaling and linkage choices (don't just call the function).
- Pick linkage deliberately: **Ward** tends to give compact, even clusters (good default); **single** linkage chains; **complete** is sensitive to outliers. Saying *why* you chose each = the depth the rubric rewards.
- All cells run in sequence, outputs visible, Restart+Run All before download (the recurring execution-count gotcha).

---

## Suggested order of attack (given everything's due at once)
1. Watch the 4 Coursera videos (≈14 min total) + skim the 4 readings → do the 3 Assess Your Learning quizzes (unlocks Part 1 cert progress).
2. **Lab** (~1 hr): run `Module7.ipynb`, add the 2 code blocks, fix the `use_line_collection` + `freq='M'` deprecations with why-comments, 2 extra examples, Restart+Run All, submit.
3. **Quiz 7**: take it, verify via AI before submit.
4. **Project 1** (the real time sink): work `Project1.ipynb` task by task. This is 20% — don't rush it.
5. Finish Coursera "Congratulations" reading → claim **Part 1 certificate.**
