# Module 11 — Network Analysis and Keyword Co-occurrence Networks — Canvas Capture

_Captured 2026-07-12 via Chrome MCP. Course: DADS6400.54296 (Canvas course 251259). Module 11 = "Network Analysis and Keyword Co-occurrence Networks." Standard week: **Lab (100) + Quiz (100)**. Due Sun Jul 19 11:59pm, **available/grace to Jul 22 11:59pm**._

## Module 11 — Canvas item list (from Modules API)
- Page: **11 — Overview** (`11-overview`)
- Page: **11 — Module Flow** (`11-module-flow`)
- Assignment: **11 — Hands-On Session Lab** (assignment 3177470) — due Jul 19, 100 pts — NOT SUBMITTED
- Quiz: **11 — Quiz: Network Analysis, Keyword Co-Occurrence Networks** (quiz 779240) — due Jul 19, **100 pts, 10 Q, 30 min**, available until Jul 22 — NOT SUBMITTED
- Page: **11 — Summary** (`11-summary-2`)

**Heads-up for Module 12:** Project 3 (Exploring Keyword Co-occurrence Networks in Scientific Publications, assignment 3177472, due Jul 26, 20% of grade) builds DIRECTLY on this module's content. Learn it properly here; it pays off next week.

---

## 11 — Module Flow (prescribed order)

**Flow:**
1. **Lesson 1: Fundamentals of Complex Networks** — Coursera
2. **Lesson 2: Text Analysis Using Keyword Co-Occurrence Networks** — Coursera
3. **Lesson 3: Keyword Co-Occurrence Networks** — Coursera
4. **Hands-On Lab** — Canvas
5. **11 — Quiz: Network Analysis, Keyword Co-Occurrence Network** — Canvas

3 Coursera lessons. Access via "Coursera Part 2" left-nav link.

---

## 11 — Overview

**Module Overview:** network theory foundations (nodes, edges, graphs); network types (social networks, keyword co-occurrence networks); extracting and creating keyword co-occurrence networks from text (preprocessing → keyword identification → relationship construction); analysis via centrality measures, community detection, visualization; interpreting results to find important keywords and thematic clusters.

**Learning Objectives:**
- Define network theory, including concepts such as nodes, edges, and graphs
- Recognize various types of networks (social, keyword co-occurrence) and their relevance in different domains
- Apply extracting and creating keyword co-occurrence networks from text data
- Preprocess text data, identify keywords, and construct networks representing keyword relationships based on co-occurrence patterns
- Analyze keyword co-occurrence networks: centrality measures, community detection, visualization
- Interpret network analysis results
- Extract meaningful insights (important keywords, thematic clusters)

**Associated Skills:** Network Analysis, Network Theory

- **Coursera Content:** ~1–2 hrs | **Canvas Content:** ~5–7 hrs

---

## 11 — Hands-On Session Lab (assignment 3177470)

- **Due** Sun Jul 19 11:59pm | **100 pts** | file upload (.ipynb) | **Available** Jun 29 – **Jul 22 11:59pm** (grace)
- **Submission filename:** `[YourName.Module 11 Lab.ipynb]` → **`Houston.Module 11 Lab.ipynb`**
- Rubric = standard Hands-on Session Labs Rubric: **Code Execution (50) / Rationale-Purpose (40) / Additional Examples (10)**.

### Step 1 — run the starter
- Download **Module11.ipynb**, upload to Jupyter, run all provided cells. (Starter apparently has ≥5 cell blocks — the code-block notes below reference "Run Cell Blocks 1, 2, and 3" / "Run Cell Block 4" / "Run Cell Block 5".)

### Step 2 — add the three code blocks below, run each, add print statements

### Code Block #1 — Co-occurrence Network (verbatim from Canvas)

Notes from Canvas: "Run Cell Blocks 1, 2, and 3." Tokenize the sample text, remove stopwords/non-alphanumerics, create co-occurring word pairs, count pair frequencies with `nltk.FreqDist`.

```python
pip install nltk networkx matplotlib
import nltk
nltk.download('punkt')
nltk.download('stopwords’)
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import networkx as nx
import matplotlib.pyplot as plt
# Sample text corpus
text_corpus = """
Natural language processing is a subfield of artificial intelligence. It deals with the interaction between computers and humans using natural language.
One of the challenges in natural language processing is building models that can understand context and meaning in text data.
"""
# Tokenize the text
tokens = word_tokenize(text_corpus)
# Remove stop words and punctuation
stop_words = set(stopwords.words('english'))
filtered_tokens = [word.lower() for word in tokens if word.isalnum() and word.lower() not in stop_words]
# Create co-occurrence pairs with weights
co_occurrence_pairs = [(filtered_tokens[i], filtered_tokens[j]) for i in range(len(filtered_tokens)) for j in range(i + 1, len(filtered_tokens))]
weighted_co_occurrences = nltk.FreqDist(co_occurrence_pairs)
```

### Code Block #2 — NetworkX graph (verbatim; indentation stripped by Canvas)

Notes: "Run Cell Block 4." Nodes = words, edges = co-occurrences, edge `weight` attr = co-occurrence frequency.

```python
# Build the weighted co-occurrence network
G = nx.Graph()
for (word1, word2), weight in weighted_co_occurrences.items():
G.add_edge(word1, word2, weight=weight)
```

### Code Block #3 — Network Structure visualization (verbatim; indentation intact)

Notes: "Run Cell Block 5." Spring layout (seed=42), node size ∝ degree, edge thickness normalized by weight, edge labels only for weight > 1.

```python
# Customized weighted graph visualization
plt.figure(figsize=(12, 12))
pos = nx.spring_layout(G, seed=42)  # Set seed for reproducibility
edge_weights = [data['weight'] for _, _, data in G.edges(data=True)]
edge_weights_normalized = [weight / max(edge_weights) * 5 for weight in edge_weights]
nx.draw_networkx_nodes(G, pos, node_size=300, node_color='skyblue', alpha=0.8)
nx.draw_networkx_edges(G, pos, edge_color='gray', width=edge_weights_normalized, alpha=0.6)
nx.draw_networkx_labels(G, pos, font_size=10, font_color='black', font_weight='bold')
# Display edge weights as labels for weights greater than 1
edge_labels = {(word1, word2): f'{weight}' for (word1, word2, weight) in G.edges(data='weight') if weight > 1}
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='red')
plt.title("Weighted Keyword Co-occurrence Network", fontsize=16)
plt.axis('off')  # Turn off axis labels
plt.show()
```

### 🔧 Landmines (Rationale gold — fix with why-comments)
1. **`nltk.download('stopwords’)` has a CURLY closing quote** (`’` not `'`) in the Canvas source — paste-as-is = `SyntaxError: invalid character`. The cleanest fix-with-why of the module.
2. **`nltk.download('punkt')` → `punkt_tab` on NLTK ≥ 3.9** (Alex's nltk 3.9.2, proven in M9/M10).
3. **`pip install nltk networkx matplotlib` as the first line of a Python cell** — works via IPython auto-magic but the modern/correct form is `%pip install` so it installs into the running kernel (same reasoning we used for textblob in M9). Also verify whether `networkx` is already in Alex's Anaconda (likely yes) — if everything's already installed, say so in the comment rather than deleting the line.
4. **Code Block #2's `for` body indentation stripped** — re-indent `G.add_edge(...)`.
5. Note: CB1's pair construction is **all pairs within the whole document** (every token with every later token), not a sliding window — worth a why-comment because "co-occurrence" here = same-document, which inflates long-range pairs. Good discussion point, matches the "window" concept from the lessons.

---

## 11 — Quiz: Network Analysis, Keyword Co-Occurrence Networks (quiz 779240)

- **Due** Jul 19 11:59pm | **100 pts | 10 questions | 30 min** | available until **Jul 22 11:59pm**

---

## 11 — Summary (page `11-summary-2`)

Genuine Module 11 recap (no copy-paste bug this time): network theory defines relationships in interconnected systems; centrality measures (e.g., degree centrality) reveal pivotal nodes/edges; strength vs degree dynamics (scientific collaborations, airline routes); keyword co-occurrence networks reveal concept relationships; weighted connections reflect depth → applications in scientific understanding, marketing, business adaptability.
