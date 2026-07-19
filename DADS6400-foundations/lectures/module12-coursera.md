# Module 12 (Coursera Part 2, Module 5) — Probability: Random Variables

_Captured 2026-07-19 via Chrome MCP. Course: `foundations-for-data-analytics-part-2`, Coursera Module 5 = Canvas Module 12. Two lessons. Source textbook throughout: **Walpole, "Probability and Statistics for Engineers and Scientists," 9th ed.** (PDF linked in each reading, this is where the Assignment 1 problems come from)._

**2 graded "Assess Your Learning" assessments — both due Jul 27, 12:59 PM KST (Alex takes these himself).** Skipped in capture per request.

**⚠️ These readings ARE the answer key to Assignment 1.** The "Examples" readings below contain worked problems that are the same type as (and in one case identical to) the hand-written M12 A1 problems. See `assignments/module12-14-solutions/M12-A1-...md`.

---

## Lesson 1 — Random Variables

### Reading: "Random Variables" (intro)
A **random variable (X)** assigns a numerical value to each outcome of a chance experiment (e.g. number of defective components in a batch). Discrete or continuous. The full list of possible outcomes is the **sample space**. Reading links the Walpole 9e PDF.

### Video transcript: "Statistics in Data Analysis: Random Variables" (13 min) — key points
- **Sample space** = detailed description of every possible outcome. Example: testing 3 electronic components, each N (non-defective) or D (defective).
- A **random variable X** is a *function* that assigns a real number to each element of the sample space. Capital **X** = the variable; lowercase **x** = a specific value it takes.
- Example: X = number of defective components among 3 → X can be 0, 1, 2, 3. Another: draw 2 balls, Y = number of red.
- Random variables can be **categorical** (represented with dummy variables), not only numeric.
- **Discrete vs continuous:**
  - **Discrete sample space** = outcomes are countable (finite like a coin toss, or countably infinite like all whole numbers). Discrete RV = countable set of outcomes → **count data** (number of defectives, highway fatalities per year). No in-betweens (3 or 4, not 3.5).
  - **Continuous sample space** = outcomes uncountable, range over a continuum (length, height, weight, temperature, time). Continuous RV = takes any value on a continuous scale.
- **Probability mass function (PMF)** for a discrete RV: the function f(x) = P(X = x) links each value to its probability. Example: toss a coin 3 times, X = # heads; P(X = 2) = 3/8 (3 of 8 equally-likely outcomes have exactly 2 heads).
- **The 3 PMF conditions:** (1) f(x) ≥ 0 for all x; (2) Σ f(x) = 1 (total probability = 100%); (3) f(x) = P(X = x).

### Reading: "Examples: Random Variables" (3 worked examples)
**PMF definition** restated: the set of ordered pairs (x, f(x)) is a probability/mass function of discrete X if f(x) ≥ 0, Σ f(x) = 1, and P(X = x) = f(x).

- **Ex 1 (hypergeometric):** 20 laptops, 3 defective; buy 2. X = # defective bought (0,1,2). f(x) = C(3,x)·C(17,2−x) / C(20,2). → f(0) = 68/95, f(1) = 51/190, f(2) = 3/190.
- **Ex 2 (counting/binomial):** agency sells 50% airbag cars; among next 4, X = # with airbags. All 2⁴ = 16 outcomes equally likely → **f(x) = (1/16)·C(4, x)**, x = 0..4.
- **Ex 3 (with replacement):** box of 4 black + 2 green, draw 3 with replacement, X = # green. Each green draw p = 1/3. → P(X): 0 → 8/27, 1 → 4/9, 2 → 2/9, 3 → 1/27.

---

## Lesson 2 — Probability Distribution Functions

### Reading: "Probability Distribution Functions" (1-min intro) — not substantive (concept blurb + Walpole PDF).

### Video: "Statistics in Data Analysis: Probability Distribution Functions" (7 min) — covers PMF → CDF and the continuous PDF idea; content fully mirrored by the Examples reading below (transcript panel was flaky, skipped verbatim).

### Reading: "Examples: Probability Distribution Functions" (4 worked examples) — HIGH VALUE
**CDF definition:** F(x) = P(X ≤ x) = Σ_{t ≤ x} f(t), for −∞ < x < ∞ (cumulative sum of the PMF).

- **Ex 1 (build a discrete CDF):** airbag-car PMF f = 1/16, 1/4, 3/8, 1/4, 1/16 for x = 0..4. → F = 1/16, 5/16, 11/16, 15/16, 1. *(Same "cumulative sum" move as Assignment 1 Problem 3.)*
- **Ex 2 (step CDF) = ASSIGNMENT 1 PROBLEM 2 VERBATIM.** Bond maturity T, step CDF (0, 1/4, 1/2, 3/4, 1 at t = 1,3,5,7). (a) P(T=5) = F(5) − F(5⁻) = 3/4 − 1/2 = **1/4**; (b) P(T>3) = 1 − F(3) = **1/2**; (c) P(1.4<T<6) = F(6) − F(1.4) = 3/4 − 1/4 = **1/2**. → Confirms our A1-P2 solution exactly.
- **Ex 3 (continuous density check + interval):** f(x) = x²/3 on −1 < x < 2. (a) ∫ f = x³/9 |₋₁² = 8/9 + 1/9 = 1 ✓ (valid density). (b) P(0 < X ≤ 1) = ∫₀¹ x²/3 = 1/9. *(Same "verify normalization, then integrate" move as A1-P4.)*
- **Ex 4 = SAME DENSITY AS ASSIGNMENT 3 PROBLEM 3.** Mail-order response X, f(x) = 2(x+2)/5 on 0<x<1. (a) ∫₀¹ = (x+2)²/5 |₀¹ = 1 ✓. (b) P(1/4 < X < 1/2) = (x+2)²/5 |_{1/4}^{1/2} = **19/80**. *(M14 A3-P3 uses this density and asks for E[X] = 8/15 instead.)*

---

### How this maps to Assignment 1 (hand-written, due Jul 26)
- **A1-P1** (battery density, integrate tail) ← the continuous-PDF integration move (Ex 3 above).
- **A1-P2** (bond step CDF) ← **literally Ex 2 above.**
- **A1-P3** (build CDF from a PMF table) ← the cumulative-sum move (Ex 1 above).
- **A1-P4** (profit density, find k then integrate) ← normalization + integration (Ex 3/Ex 4 pattern).
