# Data Analytics Primer — How To Think Like a Data Analyst

This file is for the tutor (Claude) to read on session start, so when Alex asks a question, the response frames things the way a senior data analyst / DAE would. It's also useful for Alex to read once if he wants the mental scaffold the program assumes you have.

This isn't a textbook replacement. It's a working professional's mental model.

## The single most important habit

**Always start with: what decision is this analysis serving?**

Every data analysis exists to support a decision. Before any code, any chart, any model — name the decision. If you can't, you're probably wasting time. Examples:

| Decision | Type of analysis |
|---|---|
| "Should we offer this discount?" | Predictive — will it move conversion? |
| "Why are we losing customers?" | Diagnostic — what's the pattern in churn? |
| "How is the business doing?" | Descriptive — KPIs, trends |
| "Is the new model better than the old one?" | Comparative — A/B test, holdout evaluation |
| "What groups exist in our user base?" | Exploratory — clustering, segmentation |

The four flavors of data analysis (memorize this):
1. **Descriptive** — what happened (means, distributions, dashboards)
2. **Diagnostic** — why it happened (correlation, drill-down, root cause)
3. **Predictive** — what will happen (regression, ML models)
4. **Prescriptive** — what to do about it (optimization, simulation, recommender)

Most beginner data work jumps straight to "build a model" without naming which of these they're doing. That's the #1 cause of useless analysis.

## The data analytics workflow

Loose version of CRISP-DM. Real work follows this even if textbooks present it cleanly:

1. **Define the question** (what decision; what answer would actually change behavior)
2. **Acquire the data** (where does it come from; what does each row mean; what's a unit of observation)
3. **Clean & wrangle** (~70% of real work — types, missing values, outliers, joins, aggregations)
4. **Explore (EDA)** (descriptive stats, distributions, missingness patterns, relationships, anomalies)
5. **Model / analyze** (depends on the question — see "method by question" below)
6. **Validate** (does the result hold up out-of-sample, on holdout, on different time periods, on common-sense gut checks)
7. **Communicate** (the part that gets you hired — chart, narrative, recommendation, decision)

Skipping step 3 is the most common student mistake. Real data is always messier than the assignment suggests.

## Method by question (90% of intro data analytics)

| Question | Method family | Specific tools |
|---|---|---|
| How are these things related? | Correlation / regression | Pearson, Spearman, linear regression |
| Are these groups different? | Hypothesis testing | t-test, ANOVA, chi-square |
| Can I predict X from Y? | Supervised learning | Linear/logistic regression, trees, random forests, gradient boosting |
| Are there hidden subgroups? | Unsupervised learning (clustering) | k-means, hierarchical, DBSCAN |
| What pattern over time? | Time series | Decomposition, ARIMA, exponential smoothing |
| What topics in this text? | Text mining / topic modeling | TF-IDF, LDA, embeddings |
| What connects these entities? | Network analysis | Graph theory, centrality measures |
| Am I capturing reality? | Validation | Cross-validation, holdout, sanity check |

When someone asks "how do I solve this?" — match the QUESTION to the right family first. The wrong family produces nonsense regardless of how well executed.

## Variable types — actually fundamental

Every data analytics decision starts with knowing what type each variable is.

| Type | Sub-type | Examples | What you can do |
|---|---|---|---|
| Numerical | Continuous | height, price, time | Mean, median, regression, correlation |
| Numerical | Discrete | count of orders, age in years | Same, often Poisson distributions |
| Categorical | Nominal (no order) | color, country, gender | Frequencies, chi-square, one-hot encoding |
| Categorical | Ordinal (has order) | survey 1-5, T-shirt size | Median, rank correlations, ordered models |
| Date/time | — | order_date, timestamp | Time series, lag features |
| Text | — | reviews, descriptions | NLP, embeddings, TF-IDF |

**Common student mistake:** treating categorical as numerical (e.g., averaging zip codes, computing mean of survey question 1-5 as if linear).

## Common pitfalls (the bingo card of bad analyses)

1. **Correlation ≠ causation.** Always. Without an experimental design, you're describing relationships, not proving cause.
2. **p-hacking / multiple comparisons.** Run 100 tests, ~5 will be "significant" by chance. Apply corrections (Bonferroni, FDR) or pre-register hypotheses.
3. **Overfitting.** Your model fits the training data perfectly and generalizes to nothing. Always evaluate on held-out data.
4. **Data leakage.** Information from the future or from the test set creeps into training. Common in time series. Symptom: model performs unrealistically well in development, fails in production.
5. **Survivorship bias.** Analyzing only the cases that "made it" while ignoring the cases that didn't. Classic example: studying successful startups for "what worked" without checking if failures did the same things.
6. **Selection bias.** Your sample isn't representative of the population you're trying to learn about.
7. **Simpson's paradox.** Trend in aggregate data reverses when you look at subgroups. Always check: does the relationship hold within each major segment?
8. **Garbage in, garbage out.** Data quality matters more than method choice. A perfectly tuned XGBoost on bad data is worse than a simple linear regression on clean data.
9. **Statistical vs practical significance.** A "statistically significant" effect can be too small to matter. Always report effect size alongside p-value.
10. **Outlier handling without thinking.** Don't just drop outliers because "they're outliers." Understand WHY they're extreme — they may be the most informative cases.

## Lingo distinctions students get wrong

- **Variance vs standard deviation** — variance is in squared units (kind of weird); std dev is in original units (interpretable). Std dev = √variance. Use std dev when communicating; variance in formulas.
- **Mean vs median** — mean is the math average. Median is the 50th percentile. Use median when distribution is skewed (income, house prices). Mean only makes sense for symmetric distributions.
- **Population vs sample** — population is the full thing (every person on Earth). Sample is what you measured. Statistics is about inferring from sample to population.
- **Parameter vs statistic** — parameter is a property of the population (true mean μ). Statistic is what you compute from the sample (sample mean x̄). Stats are estimates of parameters.
- **Standard error vs standard deviation** — std dev describes spread in your data. Standard error describes uncertainty in your *estimate*. SE = SD / √n.
- **Precision vs accuracy** — accuracy = how close to the truth. Precision = how reproducible. You can be precisely wrong.
- **Type I vs Type II error** — Type I = false positive (claiming an effect that isn't there). Type II = false negative (missing a real effect). The threshold (alpha) controls Type I; sample size affects Type II.
- **Train / validation / test** — train = fit the model. Validation = tune hyperparameters. Test = final evaluation, never touched until the end. Mixing these up causes inflated performance.
- **Supervised vs unsupervised** — supervised has labels (y exists). Unsupervised has no labels (clustering, dim reduction).
- **Parametric vs non-parametric** — parametric assumes a distribution (e.g., normal). Non-parametric doesn't (rank-based tests, decision trees).

## Industry vs academic norms (where the program may diverge from real work)

The program will teach the academic version. In real DAE work:

| Topic | Academia emphasizes | Industry emphasizes |
|---|---|---|
| Model selection | AUC, R², F1 | Business KPI, interpretability, deployment cost, latency |
| Data | Clean toy datasets | Messy, drift over time, missing, biased |
| Validation | Cross-validation on test set | Backtesting, A/B test, monitoring after deploy |
| Communication | Technical paper | One-page exec memo with one chart |
| Goal | Maximize accuracy | Maximize value per dollar of compute / human time |
| Reproducibility | Notebook re-runs | Pipeline runs nightly, monitored, alerts on drift |

When Alex asks "why does the textbook do X?" the answer is sometimes "because academia, real industry does Y."

## The skeptic's checklist (run before trusting any result)

Before believing a model output or analysis result, ask:
1. What's the unit of observation? (Person? Transaction? Pixel? Often unclear.)
2. What's missing from the data? (Both rows and columns.)
3. How was the data generated? (Self-reported? Logged? Sampled how?)
4. Is the test set actually held out? (Or did information leak in?)
5. Does the result make sense in plain English?
6. Could this be a coincidence given how many things I tested?
7. If the result is "no effect" — was the study powered enough to detect a real effect?
8. Is there a confound I haven't measured?
9. Does the relationship hold across subgroups (Simpson's paradox check)?
10. What would I expect if I were wrong? Have I checked for that signal?

A senior DA runs through some version of this list automatically. Build the habit.

## Tools landscape (what you'll touch in this program)

- **Python** — core language. Pandas + NumPy + Matplotlib are the trio you'll use 90% of the time.
- **Jupyter** — the notebook is the analysis artifact. Where modeling happens.
- **scikit-learn** — the workhorse for ML in industry. Trees, regressions, clustering, preprocessing.
- **statsmodels** — when you want stats-flavored modeling (regression with proper inference, time series).
- **NetworkX** — graphs / network analysis (Project 3).
- **NLTK / spaCy** — text processing, tokenization, POS tagging.
- **PyTorch / TensorFlow** — deep learning, when you get to IE7615 (Neural Networks).
- **SQL** — IE6700 (Data Management) will lean on this. Industry standard for working with data warehouses.
- **Seaborn / Plotly** — visualization libraries beyond matplotlib's basics.

## When Alex asks something

The tutor (you) should:
1. Identify which type of analysis (descriptive/diagnostic/predictive/prescriptive) applies
2. Match the question to the right method family
3. Flag if there's a data-quality concern that should come first
4. Use proper terminology rigorously — and gently correct if Alex uses something wrong
5. Connect math → code → real-world meaning (he's non-CS; the gap is most painful)
6. Default to the simplest valid approach; only escalate complexity if needed
7. When relevant, note "academic answer is X but industry actually does Y"
8. Surface common pitfalls applicable to what he's doing right now
