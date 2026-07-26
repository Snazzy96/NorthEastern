# Module 14: Assignment 3: Expected Values & Variance (Worked Solutions)

**Due Aug 9 · 100 pts · HAND-WRITTEN + scanned.** Transcribe onto paper, understanding as you
copy. All final numbers verified with sympy.

**Core idea:** an expected value is a **probability-weighted average**. Discrete:
E[g] = Σ g·(probability). Continuous: E[g] = ∫ g·f(x) dx. Variance is
Var = E[X²] − (E[X])², and a linear transform obeys E[aX+b] = aE[X]+b, Var(aX+b) = a²·Var(X).

---

## Problem 1 (20 pts): Tire-quality ratings, find μX and μY

| f(x,y) | y=1 | y=2 | y=3 | **row sum = P(X=x)** |
|---|---|---|---|---|
| **x=1** | 0.10 | 0.05 | 0.02 | **0.17** |
| **x=2** | 0.10 | 0.35 | 0.05 | **0.50** |
| **x=3** | 0.03 | 0.10 | 0.20 | **0.33** |
| **col sum = P(Y=y)** | **0.23** | **0.50** | **0.27** | 1.00 ✓ |

**Method:** get each marginal first (row sums for X, column sums for Y), then
μ = Σ value · marginal probability.

$$\mu_X = 1(0.17) + 2(0.50) + 3(0.33) = 0.17 + 1.00 + 0.99 = \boxed{2.16}$$

$$\mu_Y = 1(0.23) + 2(0.50) + 3(0.27) = 0.23 + 1.00 + 0.81 = \boxed{2.04}$$

---

## Problem 2 (20 pts): E[g(X,Y)] and the means

| f(x,y) | y=2 | y=4 | **P(X=x)** |
|---|---|---|---|
| **x=1** | 0.10 | 0.15 | 0.25 |
| **x=3** | 0.20 | 0.30 | 0.50 |
| **x=5** | 0.10 | 0.15 | 0.25 |
| **P(Y=y)** | 0.40 | 0.60 | 1.00 ✓ |

**(a) E[g(X,Y)] where g = XY²**, multiply x·y²·f for every cell and add:

| cell | x·y²·f |
|---|---|
| (1,2) | 1·4·0.10 = 0.40 |
| (1,4) | 1·16·0.15 = 2.40 |
| (3,2) | 3·4·0.20 = 2.40 |
| (3,4) | 3·16·0.30 = 14.40 |
| (5,2) | 5·4·0.10 = 2.00 |
| (5,4) | 5·16·0.15 = 12.00 |

$$E[XY^2] = 0.40+2.40+2.40+14.40+2.00+12.00 = \boxed{33.60}$$

**(b) means** from the marginals:

$$\mu_X = 1(0.25)+3(0.50)+5(0.25) = 0.25+1.50+1.25 = \boxed{3.00}$$
$$\mu_Y = 2(0.40)+4(0.60) = 0.80+2.40 = \boxed{3.20}$$

---

## Problem 3 (20 pts): Expected proportion responding

Density: **f(x) = 2(x + 2)/5** for 0 < x < 1. "The proportion who can be expected to respond"
= **E[X]** (a continuous expected value).

**Method:** E[X] = ∫ x·f(x) dx over the range. (Quick sanity check first that f is valid:
∫₀¹ 2(x+2)/5 dx = (2/5)(½ + 2) = 1 ✓.)

$$E[X] = \int_0^1 x\cdot\frac{2(x+2)}{5}\,dx = \frac25\int_0^1 (x^2+2x)\,dx = \frac25\Big[\frac{x^3}{3}+x^2\Big]_0^1 = \frac25\Big(\frac13+1\Big) = \frac25\cdot\frac43 = \boxed{\tfrac{8}{15} \approx 0.5333}$$

---

## Problem 4 (40 pts): Mean and variance of Y = 3X − 2

Y is the **length of time, in minutes**, for an airplane to get takeoff clearance, where
Y = 3X − 2 and X has **f(x) = (1/4)e^(−x/4)** for x > 0.

**Method:** find E[X] and Var(X) from the density first, then apply the linear-transform rules.
You do **not** integrate the transformed variable directly.

**Step 1: E[X], by parts.** Let u = x and dv = (1/4)e^(−x/4) dx, so du = dx and v = −e^(−x/4).

$$E[X] = \int_0^\infty x\cdot\tfrac14 e^{-x/4}\,dx = \Big[-x\,e^{-x/4}\Big]_0^\infty + \int_0^\infty e^{-x/4}\,dx$$

The boundary term is 0 at both ends: at x = 0 the x factor kills it, and as x → ∞ the exponential
decays faster than x grows. So what's left is

$$= \Big[-4e^{-x/4}\Big]_0^\infty = 0 - (-4) = \boxed{4}$$

**Step 2: E[X²], by parts again.** Now u = x² and dv = (1/4)e^(−x/4) dx, so du = 2x dx and
v = −e^(−x/4).

$$E[X^2] = \int_0^\infty x^2\cdot\tfrac14 e^{-x/4}\,dx = \Big[-x^2 e^{-x/4}\Big]_0^\infty + \int_0^\infty 2x\,e^{-x/4}\,dx$$

The boundary term is 0 for the same reason. The integral that's left is the Step 1 integral
without the 1/4 out front, so it's 4 times as big:

$$\int_0^\infty x\,e^{-x/4}\,dx = 4\int_0^\infty x\cdot\tfrac14 e^{-x/4}\,dx = 4(4) = 16$$

$$E[X^2] = 2(16) = \boxed{32}$$

**Step 3: Var(X).**

$$\operatorname{Var}(X) = E[X^2] - (E[X])^2 = 32 - 4^2 = \boxed{16}$$

**Step 4: transform to Y.** Apply E[aX + b] = aE[X] + b and Var(aX + b) = a²·Var(X):

$$E[Y] = 3\,E[X] - 2 = 3(4) - 2 = \boxed{10 \text{ minutes}}$$
$$\operatorname{Var}(Y) = 3^2\operatorname{Var}(X) = 9(16) = \boxed{144 \text{ minutes}^2}$$

(The "−2" shifts the mean but does **not** affect variance, spread is unchanged by a shift.
Only the ×3 scales the spread, and it scales the *variance* by 3² = 9.)

---

### Answer key
- **P1:** μX = 2.16, μY = 2.04
- **P2:** (a) E[XY²] = 33.60  (b) μX = 3.00, μY = 3.20
- **P3:** E[X] = 8/15 ≈ 0.5333
- **P4:** E[Y] = 10 minutes, Var(Y) = 144 minutes²
