# Review Week Study Guide — Modules 1-6 (week of 2026-06-08)

> Alex committed to ~1 hr/day reviewing EVERYTHING (Modules 1-6) the week of Jun 8, on top of finishing Module 6 (due Jun 14). This is the day-by-day plan + the master list of what to hit. Built 2026-06-07.

## The arc (rebalanced 2026-06-07 per Alex — give the heavy conceptual modules 3/4/5 more time, batch light-but-graded Module 6 to the weekend where its deadline lands anyway)

| Day | Focus | Weight | Source |
|---|---|---|---|
| **Mon** | Modules 1-2 (Python + data structures, mostly trap review) | light | Topics to Revisit + cumulative MC quiz |
| **Tue** | Module 3 (pandas wrangling — big: merge/groupby/pivot/loc-iloc) | heavy | Topics to Revisit + MC quiz |
| **Wed** | Module 4 (EDA — large: stats + viz + correlation/IQR) | heavy | Topics to Revisit + MC quiz |
| **Thu** | Module 5 depth pt 1 (skipped reading: distance metrics, SMC/Jaccard, attribute types) | heavy | `lectures/module05-*` |
| **Fri** | Module 5 depth pt 2 (validation metrics) + SKIM Module 6 concepts | medium | `lectures/module05-*` + `module06-*` |
| **Sat** | Module 6 lab | graded | `Module6.ipynb` |
| **Sun** | Module 6 quiz + buffer / Project 1 head start | graded | — |

**Why this shape:** Modules 4 & 5 are the largest (5 especially — Alex never did the textbook reading), so they get dedicated heavy days. Module 6 is light content (4 short videos, no textbook) but has a graded lab+quiz due Sun Jun 14 — so it sits on the weekend, matching its deadline. **Critical:** the Module 6 concept SKIM happens Friday, NOT Saturday — don't go into the Saturday lab build learning k-means/DBSCAN cold. Friday ends with the algorithms understood; Sat/Sun is pure execution with Sunday as buffer (protects against a repeat of the dog-emergency schedule hit).

## Master review checklist (the "everything" list)

### Module 1 — Python basics (the trap list)
- [ ] `range(N)` is 0..N-1 (exclusive) — KEY past miss
- [ ] Slice exclusivity `s[0:3]` = indices 0,1,2
- [ ] `=` (assign) vs `==` (compare)
- [ ] String immutability (`.upper()` returns new)
- [ ] Floor division `//` vs `/`
- [ ] Escape chars `\n \t \\ \' \"`

### Module 2 — Data structures
- [ ] list vs tuple vs set vs dict + which method adds (`.append`/`.add`/`d[k]=v`)
- [ ] `.copy()` vs aliasing (`b=a` shares ref); deep vs shallow
- [ ] dict keys must be hashable (immutable)
- [ ] single-item tuple needs trailing comma `(x,)`
- [ ] comprehensions; NumPy array basics + boolean indexing

### Module 3 — pandas wrangling
- [ ] `.loc` (inclusive) vs `.iloc` (exclusive)
- [ ] wrapped-vs-bare dimension rule (Series vs DataFrame) — wobbled 3+ times
- [ ] `df['col']` (Series) vs `df[['col']]` (DataFrame)
- [ ] merge (inner/outer/left/right), concat, groupby+agg, pivot/melt, crosstab
- [ ] fillna modern form (no inplace), dropna, drop_duplicates

### Module 4 — EDA
- [ ] mean/median/mode (when each); std vs variance
- [ ] IQR outlier rule (Q1-1.5·IQR, Q3+1.5·IQR)
- [ ] which plot for which question (hist/box/scatter/heatmap)
- [ ] Pearson r (-1 to +1, linear only); `df.corr(numeric_only=True)`

### Module 5 — clustering concepts (incl. skipped reading depth)
- [ ] 3 families: partitioning / hierarchical / density
- [ ] attribute types: nominal / ordinal / binary
- [ ] SMC vs Jaccard (Jaccard ignores 0-0)
- [ ] Euclidean / Manhattan / Minkowski (p=1 Manhattan, p=2 Euclidean)
- [ ] internal (cohesion/separation; SSE, Dunn, silhouette) vs external (precision/recall, Jaccard, Rand, FMI) validation
- [ ] **feature scaling** — distance is scale-sensitive, standardize first (the gotcha)

### Module 6 — clustering algorithms
- [ ] k-means loop + minimize within-cluster variance + local min + pick K
- [ ] elbow method (WSS vs K)
- [ ] hierarchical: agglomerative/divisive, dendrogram, linkage criteria
- [ ] DBSCAN: core/border/noise, epsilon + MinPts
- [ ] choosing the right algorithm per data situation

## How I'll run each session (per Alex's prefs)
- Multiple-choice concept checks with plausible distractors (not write-from-scratch)
- Re-show the relevant code/DataFrame in every question (don't make him scroll)
- Cumulative: ~70% the day's focus + ~30% older carryover
- PQ analogies where they land (he knows PQ concepts, needs Python syntax; NOT a PQ guru)
- Buddy/tutor mode default; pinch on request; no overload when he's tapped
- Keep depth at course level, no teacher's-pet overreach

## Payoff
This feeds **Project 1: Clustering for Global Insight (due Jun 21, 100 pts)** + the Coursera Part 1 certificate. Solid M5+M6 = a much easier project.
