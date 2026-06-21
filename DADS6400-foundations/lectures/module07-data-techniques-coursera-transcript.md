# Module 7 — Lesson 4: Time Series Data Techniques (Coursera transcript)

**Source:** https://www.coursera.org/learn/foundations-for-data-analytics-part-1/lecture/1j9Hv/time-series-data-techniques
**Duration:** ~6 min (longest lesson)
**Captured:** 2026-06-21 (Module 7 prep)

---

## Time series decomposition
Breaking the data into **three primary components**:
1. **Trend** — long-term progression / overall direction
2. **Seasonality** — regular periodic fluctuations (e.g. seasonal sales patterns)
3. **Residual** — random variation / noise NOT explained by trend and seasonality

Achieved via an **additive** OR **multiplicative** model, depending on the nature of the series. Invaluable in economics, meteorology, and finance for understanding and predicting patterns.

## Moving averages (smoothing)
A moving average smooths out fluctuations, making underlying trends/patterns easier to spot. It **averages data points over a specified window, then slides the window** across the dataset.

- **Simple Moving Average (SMA)** — plain average of data points within the window. Math: sum of data points over the window ÷ window size.
- **Exponential Moving Average (EMA)** — gives **more weight to recent data points**; uses a **smoothing factor** to balance the current point against the previous EMA.

Used in finance (stock trends), economics (cyclical patterns), business (sales forecasting) — filters out noise to reveal direction and strength of trends.

### Order (window size), denoted lowercase `m`
The number of time periods used in the average. E.g. a **3rd-order** moving average = current value + the two preceding periods. **Higher order → more smoothing** (averages over more points). Choice depends on desired smoothing and data frequency.

### Moving average of a moving average (double smoothing)
Apply a moving average to an already-smoothed series → further reduces noise, clearer trends. Useful for reliable trading signals and long-term economic trends.
- **Trade-off:** introduces a **delay** in recognizing rapid changes / turning points.
- **Centered moving average:** when a 2nd-order MA is applied after an **even-order** MA. Called "centered" because it produces **symmetric** results, balancing data around the center of the window.
- **Rule of thumb for symmetry:** follow an **even**-order MA with another even-order MA; follow an **odd**-order MA with another odd-order MA.

## Decomposition methods ← QUIZ TARGET
| Method | When to use |
|---|---|
| **Additive** | Components simply **add up**; effective for **stable** seasonal patterns |
| **Multiplicative** | Components **multiply** together; ideal when **seasonal variation intensifies** as the series grows |
| **STL** (Seasonal-Trend decomposition using Loess) | Advanced, versatile, robust; for **complex** series with **variable** seasonal patterns |

(The video ends by pointing to worked steps/examples for additive and multiplicative decomposition — these map to the Hands-On Lab's Code Block #2, which does multiplicative decomposition on the `flights` dataset.)

---

**Reading prompt (Coursera):** How do the choices between additive, multiplicative, and advanced (STL) decomposition methods impact the accuracy of time series analysis across diverse datasets?
