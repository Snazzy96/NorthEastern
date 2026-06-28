# Module 8 (Coursera Part 2, Week 1) — Time Series Analysis II

_Captured 2026-06-28 via Chrome MCP. Course: `foundations-for-data-analytics-part-2` (Module 8 = Week 1 of Coursera Part 2)._

**Two graded Coursera assessments due Jun 29, 12:59 PM KST:**
- Module 8 Assess Your Learning: Time Series Feature Extraction (10 min)
- Module 8 Assess Your Learning: Time Series Features (10 min)

Module structure: Lesson 1 (Time Series Feature Extraction: 1-min reading + 10-min video) · Lesson 2 (Permutation Entropy and Complexity Method: 40-min reading + 10-min video + 3-min CECP Example video).

---

## Lesson 1 — Reading: Time Series Feature Extraction (1 min)

In this lesson, we discuss time series analysis for unraveling temporal data. Key dichotomy: **stationary vs non-stationary** time series.

- **Stationary** — consistent mean, variance, and autocorrelation → predictability for robust modeling/forecasting. Two variants:
  - **Strictly stationary** — the full statistical distribution is invariant over time.
  - **Weakly stationary** — only mean, variance, and autocovariance are constant over time (the practical/common definition).
- **Non-stationary** — changing statistical properties: **trends, seasonality, unit roots, heteroskedasticity** (variance that changes over time). Adds complexity.

**Feature extraction** transforms raw time series into structured features, across categories:
- **Statistical** metrics (mean, variance, skew, etc.)
- **Temporal** metrics (autocorrelation, trend, etc.)
- **Frequency** metrics (spectral / Fourier domain)
- **Entropy-based** metrics (e.g. permutation entropy — Lesson 2)

After the video, reflect on what makes time series features *effective*: relevance, robustness, interpretability, predictive power, non-redundancy, scalability.

**Resource:** Chapter 11 from *Python for Data Analysis* (McKinney).

---

## Lesson 1 — Video transcript: Time Series Feature Extraction (10 min)

In time series analysis, understanding the nature of your data is crucial. Time series split into **stationary** and **non-stationary**.

**Stationary** — statistical properties (mean, variance, autocorrelation) are constant over time. It does NOT mean the values are constant — it means *the way they vary* stays consistent. Example: monthly average temperature for a location over years (absent climate change). Why it's stationary:
- **Consistent mean** — avg July temp is similar across years.
- **Constant variance** — year-to-year July fluctuations are similar in magnitude.
- **Stable autocorrelation** — July temp relates to the prior/next July's in a pattern that holds over time.

Stationary series are easier to model/forecast (predictable). Two sub-types:
- **Strictly stationary** — ALL statistical properties unchanged over time regardless of time shifts (like a perfectly controlled lab experiment). Plot: constant mean/variance, no trend or seasonality.
- **Weakly stationary** (a.k.a. second-order stationary) — only mean and variance are constant; autocorrelation depends solely on the time *lag*, not the actual time. Example: daily temps over a decade in a stable climate. Plot: some trend/seasonality but roughly constant mean/variance.

**Non-stationary** — statistical properties change over time → harder to analyze/predict. Key features: **trends** (long-term increase/decrease), **seasonality** (repeating patterns over set periods, e.g. retail sales, energy use), **unit roots** (unpredictable), **heteroskedasticity** (variance changes over time, common in financial data). A non-stationary plot = linear trend + seasonal variation + random noise combined.

**Time series feature extraction** = transforming raw series into structured features for analysis/modeling. Four families:
1. **Statistical features** — mean, variance, skewness, kurtosis, min, max, median, quartiles → central tendency, dispersion, shape, outliers. Application: **anomaly detection** (sudden spikes in mean/std flag faults). Can compute over the whole series or specific segments (granularity).
2. **Temporal features** — timestamps, intervals, duration, frequencies, periodicities, trends, seasonality (autocorrelation, lag features). Capture time-based dependency and cycles. Computed via autocorrelation, Fourier transform, wavelet transform, or decomposition.
3. **Frequency-domain features** — individual frequency components via Fourier / wavelet / Hilbert transform. Capture spectral characteristics, harmonics, noise; filter out redundant info; surface signals not apparent in the time domain. Application: machinery analysis (resonance/vibration frequencies → fault diagnosis).
4. **Entropy-based features** — quantify the *degree of disorder*. Unlike magnitude-based methods, entropy focuses on the **arrangement/order of values**, measuring unpredictability. Great for detecting shifts in patterns / anomaly detection. (→ Lesson 2: permutation entropy.)
5. (also mentioned) **Model-based feature extraction** — derive features from models like **ARIMA** or **GARCH** for deeper structure.

**What makes a time series feature effective** (reflect on these — likely quiz fodder):
- **Relevance** — directly related to the target variable.
- **Robustness** — consistent/reliable, not overly sensitive to outliers or noise.
- **Interpretability** — understandable, gives insight into the underlying process.
- **Predictive power** — strongly indicative of future trends/behavior.
- **Non-redundancy** — unique, not highly correlated with other features (reduces complexity, prevents overfitting).
- **Scalability** — computationally efficient, manageable size, fit for large/real-time data.

## Lesson 2 — Reading: Permutation Entropy and Complexity Method (40 min)

_The "40 min" is mostly an external review paper (linked below) + this on-page intro:_

This lesson explores **Permutation Entropy**, introduced by **Bandt and Pompe (2002)** — a cornerstone of time series analysis. It examines the **order patterns** of a time series, giving insight into its complexity and predictability. Strengths: **robust against noise, computationally efficient, distinguishes chaotic vs regular patterns.** Applied across fields from financial-market analysis to biomedical signal processing.

The **Complexity-Entropy Causality Plane (CECP)** is a powerful 2D space combining **normalized permutation entropy (H)** and **Jensen-Shannon complexity (C)**. It lets you compare and understand the complexity/predictability of different time series — nuanced insight into their dynamics.

**Lesson resource (the actual 40-min read):** *"Permutation Entropy and Its Main Biomedical and Econophysics Applications: A Review"* (external review paper, linked on the Coursera page). Not captured verbatim here — it's a long academic review; flag for Alex if he wants depth.

## Lesson 2 — Video transcript: Permutation Entropy and Complexity Method (10 min)

**Permutation entropy (PE)** — created by **Bandt and Pompe (2002)**; a fundamental measure of time-series complexity. It analyzes the **sequence/arrangement of values** (their relative order), then quantifies that arrangement as entropy → tells you how complex or predictable the data is. Advantages: **robust against noise**, computationally efficient, easy to implement (good for large data / real-time), and good at **differentiating chaotic vs regular patterns**. Used in financial markets, biomedical signal processing, etc.

**Complexity-Entropy Causality Plane (CECP)** — a 2D space:
- **x-axis = normalized permutation entropy (H)** — quantifies unpredictability/randomness.
- **y-axis = Jensen-Shannon complexity (C)** — captures structural richness / patterned complexity.
- You generate two feature vectors from the raw signal → minimal preprocessing. **Insensitive to noise, stationarity, and trend** → robust for sensor-signal classification.

**Manufacturing example:** vibration data from a bearing — inner-race fault (distinct impact spikes) vs outer-race fault (different signature). Plotting each on the CECP plane → healthy vs faulty bearings occupy **different regions** of the plane → visual fault diagnosis.

**Where canonical signals land on the CECP plane** (key intuition — likely quiz):
- **Constant signal** → low complexity, high predictability (no variability). Normalized PE near **0** = high predictability.
- **Sine curve** (periodic/regular) → moderate complexity, high predictability.
- **Logistic map** (chaotic) → **high complexity, lower predictability** (intricate dynamics).
- **Random/stochastic signal** → **high entropy (PE near 1), low complexity** (unpredictable).
- Rule of thumb: **normalized PE ≈ 0 → highly predictable; ≈ 1 → highly unpredictable.**

**How PE is computed — two parameters:**
- **Embedding dimension D** = how many data points you sample (pattern length).
- **Embedding delay τ (tau)** = the spacing/step used to select those points.
- Example (series 1..10): D=2, τ=1 → pairs (1,2),(2,3)...(9,10). D=2, τ=2 → (1,3),(2,4)...(8,10). D=3, τ=2 → triplets (1,3,5),(2,4,6)...

**Ordinal patterns (worked example):** series X, D=3, τ=1.
- First window values 4,2,5 → positions assigned 0,1,2 (0→4, 1→2, 2→5). Sort ascending → 2,4,5 → ordinal pattern **π = 1,0,2** (the rank order).
- Next window 2,5,2 → positions 0,1,2. Sort ascending → 2,2,5 → ordinal pattern **π = 0,2,1**.
- Collect all π patterns over the series → convert to **relative frequencies**.

**Formulas:**
- Max # of ordinal patterns = **D! (D factorial)**.
- **Permutation entropy** = Shannon entropy of the pattern-frequency distribution.
- **Normalized PE = PE / log(D!)** → scales to [0, 1].
- **Statistical complexity C** = (normalizing constant that bounds C to [0,1]) × (permutation entropy) × (**Jensen-Shannon divergence**). The JS divergence measures the distance between **P** (the ordinal-pattern distribution) and **Pe** (the uniform distribution).
  - _(This is exactly what the starter notebook's hand-rolled `complexity()` and `p_entropy()` functions implement, and what `ordpy.complexity_entropy(series, dx=D)` computes in Lab Code Block #1.)_

## Lesson 2 — Video transcript: CECP Example (3 min)

Applies CECP to a manufacturing problem using the **Case Western Reserve University (CWRU) bearing dataset** — a standard public dataset for vibration analysis / fault detection in bearings (motor + torque transducer + dynamometer test rig). Faults (inner-race, outer-race, ball defects) are introduced via electrical-discharge machining at different severities/diameters; vibration captured by accelerometers. Two conditions: **baseline (no fault)** vs **faulty**.

Result: across operating conditions (speed, fault diameter), **CECP cleanly separates baseline from faulty** signals → confirms applicability to manufacturing/predictive-maintenance problems.

**Parameter selection (quiz-likely):**
- CECP distinguishes stochastic processes by their long-range correlation, especially for **embedding dimension D = 3 to 6**.
- Key condition: the sample size / series length **N must be significantly larger than D!** (so the analysis can differentiate processes reliably).
- **Bandt & Pompe recommendation: embedding dimension D in the range 3–7, embedding delay τ = 1.** Optimal for capturing the dynamics of different stochastic processes.

---

_End of Module 8 Coursera capture. See `assignments/module08-canvas-pages.md` for the Lab + Module Flow, and `readings/module-08-time-series-analysis-part-2/` for the teaching outline._
