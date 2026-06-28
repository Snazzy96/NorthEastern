# Module 8 — Time Series Analysis, Part 2

_Captured 2026-06-28. Due Sun Jun 28 (grace to Jul 1). Lighter than Module 7: quiz + lab only, NO project this week._

## Where everything is
- **Coursera lessons (transcripts + readings):** `lectures/module08-coursera.md`
- **Canvas Lab + Module Flow + code block + the starter-notebook landmine:** `assignments/module08-canvas-pages.md`
- **Starter notebook:** `Module8.ipynb` (downloaded to DAE working folder + Downloads)

## The prescribed flow (from Canvas)
1. Review **McKinney Ch 11** (Time Series) — textbook
2. Coursera **Lesson 1: Time Series Feature Extraction** (1-min reading + 10-min video)
3. Coursera **Lesson 2: Permutation Entropy and Complexity Method** (40-min reading + 10-min video + 3-min CECP Example)
4. **Hands-On Lab** (100 pts, due Jun 28 / grace Jul 1) → `Houston.Module 8 Lab.ipynb`
5. **Quiz: Time Series Analysis II** (70 pts) — take + verify via AI
- Plus **2 Coursera "Assess Your Learning" assessments due Jun 29, 12:59 PM KST** (tomorrow).

## What this module is actually about
Module 7 was "what is a time series" (trend/seasonality/noise, decomposition, moving averages). Module 8 is **how to turn a time series into features** — and one specific advanced feature: **permutation entropy + statistical complexity (the CECP plane)**.

### McKinney Ch 11 — Time Series (the "review" item)
The pandas time-series mechanics. Key pieces (review, not new graded content):
- `Timestamp`, `DatetimeIndex`, `pd.date_range`, frequencies/offsets (`'D'`, `'M'`→`'ME'`, `'H'`, etc.)
- Indexing/slicing by date, `.shift()` (lead/lag), `.resample()` (downsample/upsample), `.rolling()` windows
- Time zone handling, periods (`Period`/`PeriodIndex`)
- This underpins everything in Modules 7–8 and Project 2.

### Lesson 1 — Time Series Feature Extraction (intuition)
- **Stationary vs non-stationary** (the big dichotomy). Stationary = constant mean/variance/autocorrelation → predictable, easy to model. Strictly stationary (all stats invariant) vs weakly/second-order stationary (only mean+variance constant, autocorrelation depends on lag only). Non-stationary = trends, seasonality, unit roots, heteroskedasticity.
- **Four feature families:** statistical (mean/var/skew/kurtosis), temporal (autocorrelation, lag), frequency (Fourier/wavelet), entropy-based (permutation entropy). Plus model-based (ARIMA/GARCH).
- **What makes a feature good:** relevance, robustness, interpretability, predictive power, non-redundancy, scalability.

### Lesson 2 — Permutation Entropy & the CECP plane (the new hard concept)
- **Permutation entropy (PE)** — Bandt & Pompe (2002). Looks at the *order pattern* of values, not their magnitudes. Robust to noise, fast, separates chaotic vs regular signals.
- Computed via **ordinal patterns** with two params: **embedding dimension D** (pattern length) and **embedding delay τ** (spacing). Max patterns = **D!**. **Normalized PE = PE / log(D!)** ∈ [0,1] (≈0 predictable, ≈1 random).
- **Statistical complexity C** = normalizing constant × PE × **Jensen-Shannon divergence** between the pattern distribution P and the uniform distribution Pe.
- **CECP plane** = (x: normalized PE, y: JS complexity). Canonical signals land in distinct regions: constant (low/low), sine (moderate complexity, predictable), logistic map / chaos (high complexity), random (high PE, low complexity). Robust to noise/trend → great for sensor-fault classification (CWRU bearing dataset example).
- **Param rec:** D = 3–7, τ = 1, and N (series length) ≫ D!.

## Lab game plan (apply the full-marks formula → target 100/100)
- **Run the starter** — but FIX the landmine: cell-2 upgrades NumPy to 2.x, and cell-3's `np.math.factorial(...)` (3 spots) was **removed in NumPy 2.0**. Replace with `import math` / `math.factorial(...)`, why-comment it. ← the headline Rationale move (verify Alex's NumPy version first).
  - Secondary: `sns.lineplot(time_series)` → `sns.lineplot(data=time_series)` (positional deprecation; confirm seaborn version — may only warn).
- **Add Code Block #1 (Permutation Entropy via `ordpy`)** — fix `pip install ordpy` → `!pip install ordpy`, re-indent the two `for` loops (Canvas strips indentation), add print statements.
- **Add 3 examples** (the corrected bar — 2 reliably costs a point). Rotate the HomeRelay dataset (NOT vendors again). Natural fit: compute permutation entropy / CECP on HomeRelay time series — e.g. daily ticket counts (some structure) vs a noisy metric vs a smooth trend — to show where each lands on the complexity-entropy plane. Label synthetic/simulated data per the integrity note.
- Rename `Houston.Module 8 Lab.ipynb`, Restart + Run All (clean execution counts), keep comments in Alex's plain voice.
