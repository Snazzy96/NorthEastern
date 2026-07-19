# Module 13 — Assignment 2: Joint & Marginal Distributions — Worked Solutions

**Due Aug 2 · 100 pts · HAND-WRITTEN + scanned.** Transcribe onto paper, understanding as you
copy. All final numbers verified with sympy.

**The one big idea for this whole set:** a *joint* distribution f(x, y) is a probability spread
over pairs (x, y). To get a probability, you **sum** (discrete) or **integrate** (continuous)
f over the region you care about. A *marginal* density is what you get when you collapse one
variable by summing/integrating it out.

---

## Problem 1 (20 pts) — Discrete joint, f(x, y) = (x + y)/30

x = 0,1,2,3 and y = 0,1,2. Here's the full table (each entry is the numerator over 30):

| (×1/30) | y=0 | y=1 | y=2 |
|---|---|---|---|
| **x=0** | 0 | 1 | 2 |
| **x=1** | 1 | 2 | 3 |
| **x=2** | 2 | 3 | 4 |
| **x=3** | 3 | 4 | 5 |

(Sum of all = 30/30 = 1 ✓.) For each part, just add the cells that satisfy the condition.

**(a)** P(X ≤ 2, Y = 1): rows x = 0,1,2 in the y = 1 column → (1 + 2 + 3)/30 = **6/30 = 1/5 = 0.20**

**(b)** P(X ≥ 2, Y < 1): rows x = 2,3 in the y = 0 column → (2 + 3)/30 = **5/30 = 1/6 ≈ 0.1667**

**(c)** P(X > Y): every cell where x beats y:
  - y=0: x=1,2,3 → 1+2+3 = 6
  - y=1: x=2,3 → 3+4 = 7
  - y=2: x=3 → 5
  → (6 + 7 + 5)/30 = **18/30 = 3/5 = 0.60**

**(d)** P(X + Y = 4): the pairs that add to 4 are (2,2) and (3,1) → (4 + 4)/30 = **8/30 = 4/15 ≈ 0.2667**

---

## Problem 2 (20 pts) — Continuous joint, f(x, y) = (2/3)(x + 2y) on the unit square

**Method:** A marginal density integrates the *other* variable out over its full range.

**(a) marginal of X** — integrate y from 0 to 1:

$$g(x) = \int_0^1 \tfrac23(x+2y)\,dy = \tfrac23\big[xy + y^2\big]_0^1 = \tfrac23(x+1), \quad 0\le x\le 1$$

**(b) marginal of Y** — integrate x from 0 to 1:

$$h(y) = \int_0^1 \tfrac23(x+2y)\,dx = \tfrac23\Big[\tfrac{x^2}{2} + 2xy\Big]_0^1 = \tfrac23\big(\tfrac12 + 2y\big) = \tfrac{1+4y}{3}, \quad 0\le y\le 1$$

**(c) drive-through busy < half the time** — P(X < ½). Use the marginal g(x) from (a):

$$P(X<\tfrac12) = \int_0^{1/2}\tfrac23(x+1)\,dx = \tfrac23\Big[\tfrac{x^2}{2}+x\Big]_0^{1/2} = \tfrac23\big(\tfrac18+\tfrac12\big) = \tfrac23\cdot\tfrac58 = \boxed{\tfrac{5}{12} \approx 0.4167}$$

---

## Problem 3 (20 pts) — Tire pressure, f(x, y) = k(x² + y²) on 30 ≤ x, y ≤ 50

**Method:** (a) k makes the total integral = 1. (b)/(c) integrate f over the sub-rectangle.
Handy pieces (reuse them): ∫₃₀⁵⁰ x² dx = (50³−30³)/3 = 98000/3, and over any 10-wide slice,
∫₃₀⁴⁰ x² dx = (40³−30³)/3 = **37000/3**, ∫₄₀⁵⁰ x² dx = (50³−40³)/3 = **61000/3**.

**(a) find k:**

$$\iint_{[30,50]^2}(x^2+y^2)\,dA = 2\left(\int_{30}^{50}x^2dx\right)\!\left(\int_{30}^{50}dy\right) = 2\cdot\tfrac{98000}{3}\cdot 20 = \tfrac{3{,}920{,}000}{3}$$

Set k · (3,920,000/3) = 1 → **k = 3 / 3,920,000 ≈ 7.65 × 10⁻⁷.**

**(b) P(30 ≤ X ≤ 40, 40 ≤ Y ≤ 50):**

$$\int_{30}^{40}\!\int_{40}^{50}(x^2+y^2)\,dy\,dx = 10\!\int_{30}^{40}\! x^2dx + 10\!\int_{40}^{50}\! y^2dy = 10\cdot\tfrac{37000}{3} + 10\cdot\tfrac{61000}{3} = \tfrac{980{,}000}{3}$$

Times k: (3/3,920,000)(980,000/3) = 980,000/3,920,000 = **1/4 = 0.25.**

**(c) both tires underfilled** (both below the 40 psi target → 30 ≤ X ≤ 40 and 30 ≤ Y ≤ 40):

$$\int_{30}^{40}\!\int_{30}^{40}(x^2+y^2)\,dy\,dx = 20\!\int_{30}^{40}\! x^2dx = 20\cdot\tfrac{37000}{3} = \tfrac{740{,}000}{3}$$

Times k: 740,000/3,920,000 = **37/196 ≈ 0.1888.**
(Sanity: less than ¼, which makes sense — the density is smallest in the low-pressure corner.)

---

## Problem 4 (20+ pts of the 40) — Unbalanced coin, P(H) = 0.4

Toss twice. **Z** = heads on the *first* toss (0 or 1). **W** = *total* heads (0, 1, or 2).
Write out the four equally-detailed outcomes with p = P(H) = 2/5, q = P(T) = 3/5:

| Outcome | Probability | Z | W |
|---|---|---|---|
| T T | q·q = 9/25 = 0.36 | 0 | 0 |
| T H | q·p = 6/25 = 0.24 | 0 | 1 |
| H T | p·q = 6/25 = 0.24 | 1 | 1 |
| H H | p·p = 4/25 = 0.16 | 1 | 2 |

**(a) joint distribution of (W, Z):** (blanks are impossible = 0)

| | Z=0 | Z=1 |
|---|---|---|
| **W=0** | 0.36 | — |
| **W=1** | 0.24 | 0.24 |
| **W=2** | — | 0.16 |

**(b) marginal of W** (sum each W-row): W=0 → 0.36, W=1 → 0.48, W=2 → 0.16

**(c) marginal of Z** (sum each Z-column): Z=0 → 0.60, Z=1 → 0.40
  (Reassuring: Z = "first toss is a head" should just be 0.40 ✓.)

**(d) P(at least 1 head)** = 1 − P(0 heads) = 1 − 0.36 = **0.64**

---

### Answer key
- **P1:** (a) 1/5=0.20  (b) 1/6≈0.1667  (c) 3/5=0.60  (d) 4/15≈0.2667
- **P2:** (a) g(x)=⅔(x+1)  (b) h(y)=(1+4y)/3  (c) 5/12≈0.4167
- **P3:** (a) k=3/3,920,000  (b) 0.25  (c) 37/196≈0.1888
- **P4:** (b) W: 0.36/0.48/0.16  (c) Z: 0.60/0.40  (d) 0.64
