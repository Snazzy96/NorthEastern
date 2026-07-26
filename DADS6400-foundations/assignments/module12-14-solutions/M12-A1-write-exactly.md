# Assignment 1 — write exactly this

Every line below goes on the page in your handwriting. Nothing here is meant to be typed.

Lines are kept short on purpose. Where a label is written in plain words, that's the whole
label — don't expand it.

---

## Problem 1

**Write:**

f(x) = 24,000,000 / (x + 200)⁴, for x > 0

**Antiderivative:**

$$\int \frac{24{,}000{,}000}{(x+200)^4}\,dx = 24{,}000{,}000\cdot\frac{(x+200)^{-3}}{-3} = \frac{-8{,}000{,}000}{(x+200)^3}$$

**Tail formula for any lower bound a:**

$$P(X \ge a) = \left[\frac{-8{,}000{,}000}{(x+200)^3}\right]_a^{\infty} = 0 - \left(\frac{-8{,}000{,}000}{(a+200)^3}\right) = \frac{8{,}000{,}000}{(a+200)^3}$$

**(a) At least 100 hours:**

$$P(X \ge 100) = \frac{8{,}000{,}000}{(300)^3} = \frac{8{,}000{,}000}{27{,}000{,}000} = \tfrac{8}{27} \approx 0.2963$$

**(b) Between 30 and 50 hours, subtract two tails:**

$$P(30 < X < 50) = P(X\ge30) - P(X\ge50)$$

$$= \frac{8{,}000{,}000}{(230)^3} - \frac{8{,}000{,}000}{(250)^3} = \frac{8{,}000{,}000}{12{,}167{,}000} - \frac{8{,}000{,}000}{15{,}625{,}000}$$

$$= 0.65752 - 0.51200 = 0.1455$$

> Watch the two denominators: **12,167,000** and **15,625,000**. Both end in a 5, not a 3.

---

## Problem 2

*(Already done and correct — nothing to change on this page.)*

**(a)** P(T = 5) = jump at 5 = F(5) − F(5⁻) = ¾ − ½ = ¼ = 0.25

**(b)** P(T > 3) = mass above 3 = at t = 5 and 7 = ¼ + ¼ = ½ = 0.5
  (equivalently 1 − F(3) = 1 − ½ = ½)

**(c)** P(1.4 < T < 6) = values strictly between 1.4 and 6 are 3 and 5 → ¼ + ¼ = ½ = 0.5

**(d)** Conditional, P(T ≤ 5 | T ≥ 2) = P(2 ≤ T ≤ 5) / P(T ≥ 2)
  Numerator = mass at {3, 5} = ½. Denominator = mass at {3, 5, 7} = ¾ (everything except t = 1).

$$P(T\le5 \mid T\ge2) = \frac{1/2}{3/4} = \tfrac{2}{3} \approx 0.6667$$

---

## Problem 3

*(Already done and correct — nothing to change on this page.)*

Probabilities sum to 1: .41 + .37 + .16 + .05 + .01 = 1

$$F(x) = \begin{cases} 0 & x<0 \\ 0.41 & 0\le x<1 \\ 0.78 & 1\le x<2 \\ 0.94 & 2\le x<3 \\ 0.99 & 3\le x<4 \\ 1 & x\ge 4 \end{cases}$$

---

## Problem 4

**Write:**

f(y) = k·y⁴(1 − y)³, for 0 < y ≤ 1

**Expand first:**

$$y^4(1-y)^3 = y^4(1 - 3y + 3y^2 - y^3) = y^4 - 3y^5 + 3y^6 - y^7$$

**(a) Find k:**

$$\int_0^1 (y^4 - 3y^5 + 3y^6 - y^7)\,dy = \tfrac15 - \tfrac36 + \tfrac37 - \tfrac18 = \tfrac{1}{280}$$

Set k(1/280) = 1, so k = 280.

**With k = 280, the antiderivative to reuse for (b) and (c):**

$$G(y) = 280\left(\tfrac{y^5}{5} - \tfrac{y^6}{2} + \tfrac{3y^7}{7} - \tfrac{y^8}{8}\right) = 56y^5 - 140y^6 + 120y^7 - 35y^8$$

Probability of any interval [c, d] is G(d) − G(c).

**(b) At most 50% make a profit, P(Y ≤ 0.5) = G(0.5) − G(0) = G(0.5):**

$$56(\tfrac{1}{32}) - 140(\tfrac{1}{64}) + 120(\tfrac{1}{128}) - 35(\tfrac{1}{256})$$

$$= 1.75 - 2.1875 + 0.9375 - 0.13672 = \tfrac{93}{256} \approx 0.3633$$

> The fraction is **93/256**. Check that the 5 reads as a 5.

**(c) At least 80% make a profit, P(Y ≥ 0.8) = G(1) − G(0.8):**

Write these as **three separate lines**. Do not run them together with equals signs.

$$P(Y \ge 0.8) = G(1) - G(0.8)$$

$$G(1) = 56 - 140 + 120 - 35 = 1$$

$$G(0.8) = 56(0.32768) - 140(0.262144) + 120(0.2097152) - 35(0.16777216) = 0.94374$$

Then:

$$P(Y \ge 0.8) = 1 - 0.94374 = \tfrac{4397}{78125} \approx 0.0563$$

---

## Before you export

- Put your name at the top of page 1.
- Delete the blank page at the end.
- Rewrite any minus sign that could be mistaken for an equals sign, and vice versa.
- Rewrite the smudged digit in 0.16777216 on Problem 4(c).
