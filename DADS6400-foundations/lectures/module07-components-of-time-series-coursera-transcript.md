# Module 7 — Lesson 2: Components of Time Series (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/IMokC/components-of-time-series
**Duration:** ~2 min
**Captured:** 2026-06-21 (Module 7 prep)

---

The three fundamental components of a time series:

## 1. Trend
Captures the **long-term direction** in which the data is moving. Could be a steady increase, a decrease, or a more complex **non-linear** progression. Recognizing the trend helps us understand the underlying momentum and is often the **first step** in time series analysis.

## 2. Seasonality
**Predictable, recurring patterns** that occur at regular intervals — daily, weekly, monthly, or annually. Prevalent across domains:
- Retail stores see a spike in sales during holiday seasons
- Energy companies observe fluctuations in electricity demand across seasons

Recognizing seasonal patterns is key for forecasting future trends accurately and making informed strategic decisions.

**Note on cyclical vs seasonal:** The lecture uses the example of **US unemployment rates over decades** — the line's rise and fall reflects **economic cycles**. Peaks align with downturns/recessions (more job losses); troughs denote economic expansion (lower unemployment). (Cyclical patterns are predictable in nature but NOT of fixed frequency, unlike seasonality.)

## 3. Randomness (noise)
A sequence of data points generated randomly — **inherent unpredictability and lack of pattern.** Random time series matter for:
- Understanding the **noise** within datasets
- **Stress-testing** statistical models
- Modeling **market volatility** (finance)
- Analyzing low-predictability phenomena (science/engineering)

Studying randomness gives insight into its impact, helping develop robust models and strategies.

---

**Reading prompt (Coursera):** How does understanding trends, seasonality, and randomness enhance the reliability of time series analysis across different fields?
