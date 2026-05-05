# Data Analytics Glossary

Living document. Pre-stocked with terms Alex will hit in DADS6400 and across the program. The tutor (Claude) appends new entries when Alex encounters terms not in here. Cross-course references appear over time as concepts repeat.

## Format

```
## Term name
**One-line definition.** Longer explanation in plain English.
- Math notation (if any) and what it means
- When to use / not use
- Common confusion: [point of confusion]
- First seen: [course / module]
- Re-encountered in: [course / module]
```

---

## Statistics & probability foundations

### Mean
**The arithmetic average.** Sum of values divided by count.
- μ for population, x̄ for sample
- Sensitive to outliers — one extreme value pulls the mean toward it
- Makes sense for symmetric distributions; misleading for skewed ones (income, house prices)
- First seen: assumed knowledge

### Median
**The 50th percentile.** Half the values are below, half above.
- Robust to outliers
- Use this when the distribution is skewed
- First seen: assumed knowledge

### Variance
**Average squared distance from the mean.** Measures spread.
- σ² for population, s² for sample
- Squared units (so weird to interpret directly — use std dev to communicate)
- First seen: DADS6400 — assumed background

### Standard deviation
**Square root of variance.** Measures spread in original units.
- σ for population, s for sample
- ~68% of values within ±1σ of mean (if normally distributed)
- ~95% within ±2σ; ~99.7% within ±3σ
- First seen: DADS6400 — assumed background

### Distribution
**The shape of how values are spread out.** Histogram of frequencies.
- Normal (bell curve), uniform, skewed, bimodal, etc.
- Many statistical methods assume normal — check before using
- First seen: DADS6400 Module 4 (EDA)

### Skewness
**Asymmetry of a distribution.**
- Right-skewed (positive skew): long tail to the right (income data is classic)
- Left-skewed (negative skew): long tail to the left
- 0 skew = symmetric
- First seen: DADS6400 Module 4 (EDA)

### Kurtosis
**Tailedness of a distribution.**
- High kurtosis = heavy tails, more outliers than normal
- Low kurtosis = light tails, fewer extremes
- Normal distribution has kurtosis ~3 (or "excess kurtosis" 0)
- First seen: DADS6400 Module 4 (EDA)

### IQR (Interquartile Range)
**Range between 25th and 75th percentiles.** IQR = Q3 - Q1.
- Robust measure of spread (ignores extremes)
- Used in boxplots and outlier detection (typically: outlier = beyond Q1 - 1.5×IQR or Q3 + 1.5×IQR)
- First seen: DADS6400 Module 4 (EDA)

### Probability mass function (PMF)
**For discrete variables: probability that X equals exactly some value.**
- Sum of all PMF values = 1
- E.g., probability of rolling exactly 4 on a die = 1/6
- First seen: DADS6400 Module 12 (Probability)

### Probability density function (PDF)
**For continuous variables: relative likelihood at a value.**
- The area under the curve over a range = probability of being in that range
- A specific point has probability 0 (since it's a continuous variable)
- First seen: DADS6400 Module 12 (Probability)

### Joint distribution
**Probability of two (or more) variables together.** P(X, Y).
- Tells you about correlation, dependence
- First seen: DADS6400 Module 13

### Marginal distribution
**Distribution of one variable while ignoring others.** P(X) by summing/integrating over Y.
- First seen: DADS6400 Module 13

### Expected value
**The long-run average outcome.** E[X] = Σ x·P(x) for discrete; ∫ x·f(x) dx for continuous.
- For a fair die: E[X] = 3.5
- Linear: E[aX + b] = aE[X] + b
- First seen: DADS6400 Module 14

---

## Data structures (Python)

### List
**Ordered, mutable sequence.**
- Created with `[1, 2, 3]`
- Indexable (`my_list[0]`)
- Slow for large math operations (use NumPy arrays instead)

### Dictionary (dict)
**Key-value store.**
- Created with `{"a": 1, "b": 2}`
- O(1) lookups
- Keys must be hashable (strings, numbers, tuples — not lists)

### NumPy array
**Fixed-type, fast numerical array.**
- Vector / matrix operations
- Way faster than Python lists for math
- All elements same type (`dtype`)

### pandas Series
**1D labeled array.** Like a column from a spreadsheet.
- Has an index (labels) and values
- Can hold any dtype

### pandas DataFrame
**2D labeled table.** Like a spreadsheet or SQL table.
- Rows × columns, with labels on both
- Each column is a Series
- The workhorse data structure for analytics

### Index (pandas)
**The labels for rows.**
- Default is integer 0, 1, 2, ... but can be anything (dates, strings)
- `df.set_index('col_name')` to use a column as the index

### dtype
**The data type of a column.**
- Common ones: `int64`, `float64`, `object` (usually strings), `category`, `datetime64`, `bool`
- `df.dtypes` to check
- Wrong dtypes are a leading cause of weird bugs (e.g., a number column treated as string)

---

## Data wrangling

### Merge / Join
**Combine DataFrames based on shared columns or indices.**
- `inner` (only matching rows), `left` (all rows from left + matches), `right`, `outer` (all rows from both)
- SQL equivalent: JOIN
- First seen: DADS6400 Module 3

### GroupBy
**Split data into groups, apply a function, combine results.**
- `df.groupby('col').mean()` — average of each numerical column per group
- Pattern: split → apply → combine
- First seen: DADS6400 Module 3

### Pivot / Melt
**Reshape data between "wide" and "long" formats.**
- Pivot: long → wide (each unique value becomes a column)
- Melt: wide → long (multiple columns become rows)
- First seen: DADS6400 Module 3

### Missing values
**`NaN` or `None` in pandas.**
- `df.isna()` to find them
- `df.dropna()` to drop, `df.fillna(value)` to fill
- Different reasons for missingness require different strategies (random vs. systematic)

---

## Clustering (DADS6400 Modules 5-6)

### Cluster
**A group of similar points.**
- "Similar" depends on the distance metric you choose

### Distance metric
**How you measure "similarity" between points.**
- Euclidean (straight line) — most common
- Manhattan (city-block, L1) — sometimes better with high-dimensional data
- Cosine — for direction, not magnitude (text vectors)

### Centroid
**Center of a cluster.** In k-means, it's the mean of all points in the cluster.

### k-means
**Partitional clustering algorithm: assign points to k clusters by minimizing distance to centroid.**
- You pick k (number of clusters) — biggest decision
- Iterative: assign → update centroids → repeat until stable
- Sensitive to initialization (use `k-means++` initialization)
- Doesn't handle non-spherical clusters or different sizes well

### Hierarchical clustering
**Build a tree of clusters by either splitting or merging.**
- Agglomerative: start with each point as its own cluster, merge closest pairs
- Divisive: start with everything together, split iteratively
- Output: a dendrogram (tree)

### Dendrogram
**Tree visualization of hierarchical clustering.**
- Y-axis: distance at which clusters merged
- X-axis: data points
- Cut at a height to get a specific number of clusters

### Linkage
**How distance between two clusters is measured (in hierarchical clustering).**
- Single linkage: nearest pair of points across clusters
- Complete linkage: farthest pair
- Average linkage: average of all pairs
- Ward: minimize within-cluster variance (default in many libraries)

### DBSCAN
**Density-based clustering.** Groups points that are densely packed; identifies outliers as noise.
- Doesn't require k upfront
- Handles arbitrary cluster shapes
- Two parameters: eps (max distance) and min_samples (min cluster size)

### Silhouette score
**Measure of how well a point fits its cluster vs. neighboring clusters.**
- Range: -1 to 1
- Closer to 1 = good fit; closer to 0 = on the boundary; negative = wrong cluster
- Used to evaluate clustering quality and pick k

---

## Time series (DADS6400 Modules 7-8)

### Trend
**Long-term movement (up, down, flat).**
- Smoothing or detrending isolates other components

### Seasonality
**Regular cyclical pattern at a known period (daily, weekly, yearly).**
- E.g., retail sales spike every December

### Stationarity
**Statistical properties (mean, variance) don't change over time.**
- Many time-series methods assume this
- Test with ADF (Augmented Dickey-Fuller)
- Make non-stationary series stationary by differencing

### Autocorrelation
**Correlation between a time series and a lagged version of itself.**
- Detects whether past values predict future ones

### ACF / PACF
**Autocorrelation function / Partial autocorrelation function.**
- Plots that show autocorrelation at different lags
- Used to choose AR/MA model orders

### AR (Autoregressive)
**Model where current value depends on past values.**
- AR(p): uses p past values

### MA (Moving Average)
**Model where current value depends on past errors.**
- MA(q): uses q past errors

### ARIMA (AutoRegressive Integrated Moving Average)
**Combination of AR + differencing + MA.**
- ARIMA(p, d, q): p AR terms, d differences, q MA terms
- The standard time-series workhorse

---

## Text analysis (DADS6400 Modules 9-11)

### Tokenization
**Split text into units (tokens) — usually words.**

### Stop words
**Common words filtered out (the, is, a, an).** Carry little meaning.

### Stemming
**Reduce words to their root form by chopping endings.**
- "running" → "run", "studies" → "studi" (rough — Porter stemmer is common)

### Lemmatization
**Reduce words to dictionary form using grammar.**
- "studies" → "study", "ran" → "run"
- Slower but more correct than stemming

### N-grams
**Sequences of n adjacent words.**
- Unigram: "data"
- Bigram: "data analysis"
- Trigram: "data analysis tools"
- Capture local context that single words miss

### TF-IDF (Term Frequency – Inverse Document Frequency)
**Weighting that highlights terms that are frequent in a document but rare across the corpus.**
- TF: how often does the term appear in this document
- IDF: how rare is the term across all documents
- High TF-IDF = distinctive to this document
- Standard for text features in classical ML

### Co-occurrence network
**Graph where nodes are terms and edges connect terms that appear together (in the same document/sentence).**
- Used in Project 3 (keyword co-occurrence in scientific publications)

---

## Network analysis (DADS6400 Module 11)

### Node
**A point/entity in a network.** E.g., a person, a keyword, a city.

### Edge
**A connection between nodes.** Can be directed or undirected, weighted or unweighted.

### Degree
**Number of edges connected to a node.**
- Directed graphs: in-degree (incoming) + out-degree (outgoing)

### Centrality
**How "important" a node is in the network.**
- Degree centrality: number of connections
- Betweenness centrality: how often a node is on shortest paths between others
- Closeness centrality: average distance to all other nodes
- Eigenvector centrality: connections to other important nodes (PageRank is a variant)

---

## Add new terms here as encountered

(Tutor appends to this list when Alex hits a new term in lecture / reading.)
