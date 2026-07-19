# Module 12 — Assignment 1: Continuous Probability — Worked Solutions

**Due Jul 26 · 100 pts · HAND-WRITTEN + scanned.** These are worked solutions for you to
transcribe onto paper in your own hand, understanding each step as you copy it. Every final
number here was verified independently with sympy — the math is correct.

**How to use:** read the *Method* line first (that's the "why"), then copy the steps. The
grader rubric is literally "understanding of concepts + accuracy of calculations," so showing
the setup (the integral / the jump / the cumulative sum) matters as much as the final number.

---

## Problem 1 (20 pts) — Battery lifetime

Density: **f(x) = 24,000,000 / (x + 200)⁴** for x > 0.

**Method:** For a continuous variable, a probability = area under the density = the integral of
f(x) over the interval. Do the antiderivative once, then reuse it for both parts.

Antiderivative (bring the power up, divide by the new power):

$$\int \frac{24{,}000{,}000}{(x+200)^4}\,dx = 24{,}000{,}000\cdot\frac{(x+200)^{-3}}{-3} = \frac{-8{,}000{,}000}{(x+200)^3}$$

That gives a clean general "tail" formula for any lower bound *a*:

$$P(X \ge a) = \left[\frac{-8{,}000{,}000}{(x+200)^3}\right]_a^{\infty} = 0 - \left(\frac{-8{,}000{,}000}{(a+200)^3}\right) = \frac{8{,}000{,}000}{(a+200)^3}$$

**(a) at least 100 hours:**

$$P(X \ge 100) = \frac{8{,}000{,}000}{(300)^3} = \frac{8{,}000{,}000}{27{,}000{,}000} = \boxed{\tfrac{8}{27} \approx 0.2963}$$

**(b) between 30 and 50 hours** — subtract two tails:

$$P(30 < X < 50) = P(X\ge30) - P(X\ge50) = \frac{8{,}000{,}000}{(230)^3} - \frac{8{,}000{,}000}{(250)^3}$$

$$= \frac{8{,}000{,}000}{12{,}167{,}000} - \frac{8{,}000{,}000}{15{,}625{,}000} = 0.65752 - 0.51200 = \boxed{0.1455}$$

---

## Problem 2 (20 pts) — Bond maturity (step CDF)

$$F(t) = \begin{cases} 0 & t<1 \\ \tfrac14 & 1\le t<3 \\ \tfrac12 & 3\le t<5 \\ \tfrac34 & 5\le t<7 \\ 1 & t\ge 7 \end{cases}$$

**Method:** A CDF that jumps in steps means T is **discrete** — it only lands on the values
where the steps happen: **t = 1, 3, 5, 7**, each with probability = the size of that jump = ¼.
Once you see that, every part is just adding up ¼'s. (Rule: P(T = v) = F(v) − F(just below v).)

**(a)** P(T = 5) = jump at 5 = F(5) − F(5⁻) = ¾ − ½ = **¼ = 0.25**

**(b)** P(T > 3) = mass sitting above 3 = at t = 5 and 7 = ¼ + ¼ = **½ = 0.5**
  (equivalently 1 − F(3) = 1 − ½ = ½)

**(c)** P(1.4 < T < 6) = values strictly between 1.4 and 6 are **3 and 5** → ¼ + ¼ = **½ = 0.5**

**(d)** Conditional — P(T ≤ 5 | T ≥ 2) = P(2 ≤ T ≤ 5) / P(T ≥ 2).
  - Numerator = mass at {3, 5} = ½
  - Denominator = mass at {3, 5, 7} = ¾  (everything except t = 1)

$$P(T\le5 \mid T\ge2) = \frac{1/2}{3/4} = \boxed{\tfrac{2}{3} \approx 0.6667}$$

---

## Problem 3 (20 pts) — Fabric imperfections (build a CDF)

| x | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| f(x) | 0.41 | 0.37 | 0.16 | 0.05 | 0.01 |

**Method:** The CDF is the running (cumulative) total of the probabilities: F(x) = P(X ≤ x).
Add left to right; it must end at 1.

0.41 → 0.41 + 0.37 = 0.78 → + 0.16 = 0.94 → + 0.05 = 0.99 → + 0.01 = 1.00 ✓

$$F(x) = \begin{cases} 0 & x<0 \\ 0.41 & 0\le x<1 \\ 0.78 & 1\le x<2 \\ 0.94 & 2\le x<3 \\ 0.99 & 3\le x<4 \\ 1 & x\ge 4 \end{cases}$$

---

## Problem 4 (40 pts) — Profit proportion

Density: **f(y) = k·y⁴(1 − y)³** for 0 < y ≤ 1.

**Method:** (a) A valid density integrates to 1 over its range — so integrate, set equal to 1,
solve for k. For parts (b)/(c) the clean by-hand move is to **expand the polynomial and integrate
term by term** (don't fight the Beta integral). Expand once and reuse:

$$y^4(1-y)^3 = y^4(1 - 3y + 3y^2 - y^3) = y^4 - 3y^5 + 3y^6 - y^7$$

**(a) find k.**

$$\int_0^1 (y^4 - 3y^5 + 3y^6 - y^7)\,dy = \tfrac15 - \tfrac36 + \tfrac37 - \tfrac18 = \tfrac{1}{280}$$

Set k · (1/280) = 1  →  **k = 280.**

Now with k = 280, the antiderivative you'll reuse for (b) and (c) is

$$G(y) = 280\left(\tfrac{y^5}{5} - \tfrac{y^6}{2} + \tfrac{3y^7}{7} - \tfrac{y^8}{8}\right) = 56y^5 - 140y^6 + 120y^7 - 35y^8$$

and the probability of any interval [c, d] is just G(d) − G(c).

**(b) at most 50% make a profit** — P(Y ≤ 0.5) = G(0.5) − G(0) = G(0.5):

$$56(\tfrac{1}{32}) - 140(\tfrac{1}{64}) + 120(\tfrac{1}{128}) - 35(\tfrac{1}{256}) = 1.75 - 2.1875 + 0.9375 - 0.13672 = \boxed{\tfrac{93}{256} \approx 0.3633}$$

**(c) at least 80% make a profit** — P(Y ≥ 0.8) = G(1) − G(0.8).
  - G(1) = 56 − 140 + 120 − 35 = 1  (sanity check: the whole area is 1 ✓)
  - G(0.8) = 56(0.32768) − 140(0.262144) + 120(0.2097152) − 35(0.16777216) = 0.94374

$$P(Y \ge 0.8) = 1 - 0.94374 = \boxed{\tfrac{4397}{78125} \approx 0.0563}$$

---

### Answer key (for a fast self-check after you write it out)
- **P1:** (a) 8/27 ≈ 0.2963  (b) ≈ 0.1455
- **P2:** (a) 0.25  (b) 0.5  (c) 0.5  (d) 2/3 ≈ 0.6667
- **P3:** F = 0.41 / 0.78 / 0.94 / 0.99 / 1.00 (step CDF above)
- **P4:** (a) k = 280  (b) 93/256 ≈ 0.3633  (c) ≈ 0.0563
