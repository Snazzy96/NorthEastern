# Module 14 (Coursera Part 2, Module 7) — Mathematical Expectation and Variable Relationship

_Captured 2026-07-19 via Chrome MCP. Coursera Module 7 = Canvas Module 14. Source: Walpole 9e. One graded assessment (Covariance & Correlation) due Aug 10, 12:59 PM KST (Alex's to take). This is the LAST content module of Part 2._

**⚠️ Coursera Part 2 CERTIFICATE = pass requirement.** The "Congratulations!" reading confirms: the cert is generated only if you score **≥ 80% on ALL "Assess Your Learning" quizzes** across Part 2 (M12 has 2, M13 has 1, M14 has 1). Alex must finish those Coursera quizzes to unlock the cert.

**⚠️ The "Example" reading is the template for Assignment 3** (`assignments/module12-14-solutions/M14-A3-...md`).

---

## Lesson 1 — Mathematical Expectation

### Reading: "Mathematical Expectation" (1-min intro) — concept blurb + Walpole PDF, not substantive.

### Video transcript: "Mathematical Expectation" (5 min) — key points
- **Expected value = long-run average = mean of a random variable.** Motivating example: toss 2 coins 16 times, X = # heads per toss, observed 0 heads ×4, 1 head ×7, 2 heads ×5 → average ≈ 1.06 heads/toss. Note the average (1.06) need not be a possible outcome.
- To get the mean you only need the **distinct outcomes and their relative frequencies (probabilities)**, not the raw counts. As trials grow (16 → 1,000 → 10,000) the mean stays put as long as the relative frequencies hold.
- **Notation:** the mean of X is μ = **E(X)**, the "mathematical expectation" or "expected value."
- **Discrete:** E(X) = Σ x·f(x) (multiply each outcome by its probability, sum). **Continuous:** E(X) = ∫ x·f(x) dx (integrate).
- Example mentioned: sample of 3 from 4 good + 3 defective components → on average 1.7 good components.

### Video transcript: "Mathematical Expectation Pt 2" (3 min) — key points
- **Expectation of a function g(X).** Think of g as a machine: X goes in, g(X) comes out (e.g. g(X) = X², or 3X − 1).
- **Discrete:** E[g(X)] = Σ g(x)·f(x). **Continuous:** E[g(X)] = ∫ g(x)·f(x) dx.
- Example: car wash, X = cars per hour (4 to 9), attendant earns g(X) = 2X − 1 dollars → expected earnings = E[g(X)] = Σ (2x−1)·f(x).
- **Extends to joint distributions:** E[g(X,Y)] = ΣΣ g(x,y)·f(x,y) (discrete) or ∫∫ g(x,y)·f(x,y) dx dy (continuous). *(This is exactly A3 Problem 2's E[XY²].)*

### Reading: "Example: Mathematical Expectation" (worked variance example)
Two companies' distributions of X = # cars used for business, both with **mean μ = 2.0**, but different spreads:
- Company A: x = 1,2,3 with f = 0.3, 0.4, 0.3 → σ²_A = Σ(x−2)²f(x) = (1)(0.3) + 0 + (1)(0.3) = **0.6**.
- Company B: x = 0..4 with f = 0.2, 0.1, 0.3, 0.3, 0.1 → σ²_B = (4)(0.2)+(1)(0.1)+0+(1)(0.3)+(4)(0.1) = **1.6**.
- Same mean, but B has the larger variance (more spread). **Variance formula: σ² = Σ(x − μ)²·f(x).**

## Lesson 2 — Covariance and Correlation

### Reading: "Covariance and Correlation" (1-min intro) — concept blurb, not substantive.

### Video transcript: "Covariance and Correlation" (4 min) — actually a VARIANCE / spread lesson
- Two distributions can share the same mean (both μ = 2) yet differ hugely in **spread (variability / dispersion)** = how far values sit from the mean.
- **Variance σ²** = average of the squared deviations from the mean.
  - Discrete: σ² = Σ (x − μ)²·f(x). Continuous: σ² = ∫ (x − μ)²·f(x) dx.
- **Standard deviation σ = √σ²** — same units as the data, so it's the practical measure of "average wiggle room" around the mean.
- **x − μ** = the deviation of an observation from its mean. Squaring then averaging means σ² is small when values cluster near μ, large when they're spread out.
- Variance/std-dev comparisons only make sense **in the same units** (compare two orange-juice brands' fill volumes, not fill-volume vs test-score).

### Readings: "Course Conclusion" (1 min) + "Congratulations!" (2 min) — wrap-up. Congratulations = the cert gate (see top note): cert issues only if all Assess Your Learning quizzes ≥ 80%.

---

### How this maps to Assignment 3 (hand-written, due Aug 9)
- **A3-P1** (tire-quality joint table, find μX, μY) ← marginals then μ = Σ value·probability (Expectation video).
- **A3-P2** (E[XY²], μX, μY from a joint table) ← **E[g(X,Y)] = ΣΣ g(x,y)f(x,y)** (Pt 2 video).
- **A3-P3** (mail-order density, expected proportion) ← continuous E[X] = ∫ x·f(x) dx (Expectation video). *(Same density appeared in M12's Examples reading.)*
- **A3-P4** (Y = 3X − 2, exponential X, mean + variance) ← E[X], Var(X) = E[X²] − μ², then the linear-transform rules E[aX+b] = aE[X]+b and Var(aX+b) = a²Var(X) (Variance video).
