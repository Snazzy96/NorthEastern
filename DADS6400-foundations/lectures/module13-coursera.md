# Module 13 (Coursera Part 2, Module 6) — Probability Distributions: Joint, Marginal, Conditional

_Captured 2026-07-19 via Chrome MCP. Coursera Module 6 = Canvas Module 13. Source: Walpole 9e. One graded assessment due Aug 3, 12:59 PM KST (Alex's to take)._

**⚠️ The "Examples" reading below is the template for Assignment 2** (`assignments/module12-14-solutions/M13-A2-...md`). The drive-in/walk-in facility example is essentially A2 Problem 2.

---

### Reading: "Joint, Marginal and Conditional Distributions" (1-min intro) — concept blurb + Walpole PDF, not substantive.

### Video transcript: "Joint, Marginal and Conditional Distributions" (5 min) — key points
- **Multidimensional sample space** = consider two (or more) variables at once. Example: a chemical experiment measuring precipitate P and gas volume V → each outcome is a pair (P, V).
- **Joint probability distribution f(x, y)** (discrete): assigns a probability to each pair (x, y). Answers "what is P(X = x AND Y = y)?"
- **Valid joint density (continuous) — 3 conditions:** (1) f(x, y) ≥ 0 for all (x, y); (2) ∫∫ f(x, y) dx dy = 1 over the whole plane; (3) P[(X,Y) ∈ A] = ∬_A f(x, y) dx dy for any region A.
- **Marginal distributions** = collapse one variable:
  - Discrete: g(x) = Σ_y f(x, y), h(y) = Σ_x f(x, y).
  - Continuous: g(x) = ∫ f(x, y) dy, h(y) = ∫ f(x, y) dx.
  - A marginal is the distribution of one variable "disregarding the influence of the other."

### Reading: "Examples: Joint, Marginal and Conditional Distributions" (5 worked examples) — HIGH VALUE

**Definitions captured:** joint density (3 conditions above); marginals (sum/integrate out the other variable); **conditional** f(y|x) = f(x,y)/g(x) when g(x) > 0 (and f(x|y) = f(x,y)/h(y)).

- **Ex 1 (continuous joint, verify + region):** f(x,y) = (2/5)(2x+3y) on the unit square. (a) ∫∫ = 1 ✓. (b) P(0<X<½, ¼<Y<½) = 13/160. *(Structurally = A2 Problem 2, which uses (2/3)(x+2y) instead.)*
- **Ex 2 (discrete marginals):** pens — 3 blue, 2 red, 3 green; pick 2; X = # blue, Y = # red. Marginal g(x) = column totals: g(0)=5/14, g(1)=15/28, g(2)=3/28. h(y) = row totals: 15/28, 3/7, 1/28. *(Same "row/column totals = marginals" move as A2 P1 and A3 P1.)*
- **Ex 3 (continuous marginals):** same (2/5)(2x+3y) density → g(x) = (4x+3)/5 on [0,1]; h(y) = 2(1+3y)/5 on [0,1]. *(Same integrate-out-the-other move as A2 P2.)*
- **Ex 4 (conditional, discrete):** from the pen table, f(x|1) = f(x,1)/h(1) with h(1)=3/7 → f(0|1)=½, f(1|1)=½, f(2|1)=0; so P(X=0|Y=1)=½.
- **Ex 5 (conditional, continuous):** f(x,y)=10xy² on 0<x<y<1. g(x)=(10/3)x(1−x³); h(y)=5y⁴; f(y|x)=3y²/(1−x³). Then P(Y>½ | X=0.25)=8/9.

---

### How this maps to Assignment 2 (hand-written, due Aug 2)
- **A2-P1** (discrete joint (x+y)/30, add cells for each event) ← the "sum the cells in the region" move (Ex 1/Ex 2).
- **A2-P2** (continuous joint (2/3)(x+2y), marginals + P(X<½)) ← **Ex 1 + Ex 3 verbatim in structure.**
- **A2-P3** (tire pressure k(x²+y²), find k + region probabilities) ← normalize joint density + integrate over sub-rectangle (Ex 1 pattern).
- **A2-P4** (unbalanced coin, joint + marginals of W and Z) ← build a joint table, then row/column totals = marginals (Ex 2 pattern).
