# Project 1 — Clustering for Global Insight (20% of course grade)

**Due Sun Jun 21, 11:59 p.m. ET = Mon Jun 22, 12:59 PM KST** (grace to Jun 24).
**Working files (in DAE folder `C:\Users\alexa\DAE\DADS6400 Foundations Data Analytics\`):** `Project 1.ipynb`, `democracy_index.csv`.

This is the clustering capstone (Modules 5–6 applied), NOT time series — despite living in the time-series module. Canvas mislabels it "Clustering Algorithms and Cluster Evaluation"; real title is "Clustering for Global Insight."

## The dataset — `democracy_index.csv`
2021 Economist Democracy Index, **167 countries**. Source: minisom examples repo (JustGlowing/minisom). Columns:

| Column | Role |
|---|---|
| (unnamed index) | row number — drop it |
| `rank` | overall rank (has ties like `=6`) — not a feature |
| `country` | label |
| `democracy_index` | **composite** overall score — NOT one of the 5 clustering features; this is what Task 6 density-plots per cluster |
| `electoral_processand_pluralism` | feature 1 (note the typo: no underscore between "process"+"and") |
| `functioning_of_government` | feature 2 |
| `political_participation` | feature 3 |
| `political_culture` | feature 4 |
| `civil_liberties` | feature 5 |
| `category` | **ground-truth regime** (4 classes) — for validation, not a feature |

**Regime counts (ground truth):** Flawed democracy 55 · Authoritarian 53 · Hybrid regime 39 · Full democracy 20.

## Notebook task structure (6 tasks — differs from Canvas's 4 rubric criteria)
The `Project 1.ipynb` starter has 6 `## YOUR CODE HERE` cells. They map onto the 4 rubric criteria:

| Notebook task | Rubric criterion (pts) |
|---|---|
| Task 1: Load the dataset | Variable selection + scaling (10) |
| Task 2: Filter to the 5 category columns | ↑ |
| Task 3: Preprocess — (a) why uniform scale matters for K-Means/Hierarchical, (b) do we need to scale THIS dataset? | ↑ |
| Task 4: K-Means — (a) elbow → fit, (b) verify K vs 4 regimes, (c) did we even need the elbow? | K-Means implementation (40) |
| Task 5: Hierarchical — (a) linkage + dendrogram, (b) different linkage, repeat | Hierarchical implementation (40) |
| Task 6: Density plots of `democracy_index` per cluster group | Density plots (10) |

## The three rationale traps (where the points hide)
1. **Task 3b — "do we need to scale?"** The 5 features are ALL on the same 0–10 EIU scale, so scaling is *not strictly required* the way it is for mixed-unit data. But their ranges/variances still differ, so standardizing is defensible. The points are for **reasoning about it**, not reflexively calling `StandardScaler`. State the call and why.
2. **Task 4c — "did we need the elbow?"** We already KNOW there are 4 regimes (ground truth). The elbow is for when K is unknown; here it's a sanity check against truth. Note whether the elbow actually lands on 4 — real data is messy and it may suggest 2–3. That mismatch is itself a finding worth writing up.
3. **Task 5 — linkage choice.** Say *why* each linkage: Ward → compact, even clusters (good default, minimizes within-cluster variance); single → tends to chain; complete → sensitive to outliers; average → middle ground. Comparing two linkages and explaining the difference in the dendrogram = the depth the 40-pt rubric rewards.

## Carry-forward from lab grading
- All cells run in sequence, outputs visible, **Restart+Run All before download** (recurring execution-count gotcha).
- Comments explain **why not what**, in Alex's plain voice.
- Submit as `Project 1.ipynb` (the starter's own submission note says keep that name; the Canvas page says `[YourName.Assignment Name.ipynb]` — confirm which the dropbox wants, but matching the starter's `Project 1.ipynb` is safest).

## Full prompt + rubric
Captured verbatim in [`../../assignments/module07-canvas-pages.md`](../../assignments/module07-canvas-pages.md).
