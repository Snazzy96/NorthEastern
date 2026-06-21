# Module 7 — Lesson 3: Visual Analytics of Time Series (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/NNpCZ/visual-analytics-of-time-series
**Duration:** ~4 min
**Captured:** 2026-06-21 (Module 7 prep)

---

Four visual tools for time series. (This is the most quiz-dense lesson — ACF behavior especially.)

## 1. Seasonal plot
Shows recurring trends within specific time intervals (months, quarters, "seasons"). Gives a **comparative view of data for each month across multiple years** — reveals both consistency AND variability in seasonal trends, deeper than looking at a single year. Used in business (sales forecasting) and climatology (weather prediction).

## 2. Lag plot
A tool for exploring **autocorrelation**. Plots each value against its subsequent value:
- **x-axis:** value at time `t`
- **y-axis:** value at time `t+1`

Helps identify whether data follows a pattern or random distribution. Particularly useful for detecting **seasonality, autocorrelation, and outliers.**

## 3. Autocorrelation Function (ACF)
Measures **how strongly a time series is correlated with its past values.** Visualized as a **bar chart** — each bar = correlation of the series with its lagged values at different time intervals. Helps identify repeating patterns like seasonality or trends.

### ACF behavior by series type ← QUIZ TARGET
| Series type | ACF plot signature |
|---|---|
| **Trend** | Strong **positive autocorrelation at initial lags**, decreasing as lag increases |
| **Seasonality** | **Distinct peaks at intervals** matching the seasonal cycle |
| **Random** (i.i.d.) | Autocorrelation **fluctuates around zero**, no significant peaks → indicates randomness / no time-dependent structure |

## 4. Additive vs multiplicative seasonality ← QUIZ TARGET
- **Additive:** seasonal fluctuations are **consistent and stable** over time, regardless of the trend/level. The seasonal effect is **added** to the trend component.
- **Multiplicative:** seasonal effect **varies in proportion to the level** of the series. The seasonal effect is **multiplied** by the trend component.

---

**Reading prompt (Coursera):** How do variations in seasonality and autocorrelation impact the reliability of time series predictions across diverse fields?
