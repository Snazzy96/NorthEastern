# Module 11 — Network Analysis and Keyword Co-occurrence Networks (teaching outline)

_Prep session 2026-07-12. Materials captured via Chrome MCP. Due Sun Jul 19 (**grace Jul 22**). Standard week: Lab (100) + Quiz (100, 10 Q). No project — **but Project 3 (due Jul 26, 20%) is entirely this module's content applied to scientific publications. Treat this as project prep, not just a quiz week.**_

## What this module actually is

The finale of the text arc (9 text basics → 10 n-grams/PMI → **11 networks**). Module 10 scored word *pairs*; Module 11 wires ALL the pairs together into a **graph** and asks structural questions: which words are hubs, which connections are bridges, which clusters are themes.

Two halves:
1. **Network theory** — nodes/edges, directed/undirected, weighted, adjacency matrix, centrality measures, node strength.
2. **Keyword co-occurrence networks (KCNs)** — apply all of it to text: nodes = keywords, edges = co-occurrence, weights = co-occurrence frequency.

## Source map
- **Coursera** (3 lessons + 2 graded assessments due Jul 20, 12:59 PM KST): `lectures/module11-coursera.md`
- **Canvas** (Flow, Lab w/ 3 code blocks, Quiz): `assignments/module11-canvas-pages.md`
- **Starter:** `Module11.ipynb` (Canvas file 41202325) — in the DAE working folder. **Already contains all 3 Canvas code blocks** (like Module 7) — the lab work = run, fix landmines with why-comments, add examples. 388KB = embedded outputs already in the file.

---

## The concepts (the mental model)

### Network vocabulary
- **Node** (math: **vertex**) = entity. **Link** (math: **edge**) = connection. **Network** (math: **graph**) = the whole arrangement. Two vocabularies, same ideas — classic quiz distinction.
- **Adjacency matrix** — square matrix, rows/cols = vertices, cell = 1 if edge else 0. **Undirected graph → symmetric matrix.**
- **Directed** (one-way: Twitter follows, prey→predator, hyperlinks) vs **undirected** (mutual: friendships, wifi devices, power grids).
- **Weighted** — edges carry a number (traffic volume, interaction frequency, money transferred).

### Centrality — "which node matters" (prime select-all quiz fodder)
| Measure | What it counts | Intuition |
|---|---|---|
| **Degree** | # of connections | most friends |
| **Betweenness** | times on shortest paths between others | the bridge |
| **Closeness** | closeness to ALL nodes via shortest paths | can reach everyone fast |
| **Eigenvector** | connections weighted by *their* centrality | my friends have friends |

- **Edge betweenness centrality** = same bridge idea for connections: an edge on many shortest paths is a bottleneck; removing it disrupts the network (major highway, key data link).

### Node strength (the formula section — feeds Project 3)
- **Strength = SUM of edge weights at a node** (degree counts edges; strength adds their weights).
- **Barrat et al.:** average strength grows with degree as a power law, `s(k) ∝ k^β`.
  - **SCN (Scientist Collaboration Network):** β ≈ 1 — strength tracks degree; more collaborators ≈ proportionally more collaboration.
  - **WAN (World Airline Network):** β ≈ 1.5 — big airports handle *disproportionately* more traffic than their route count suggests.
- **Average edge weight:** `⟨w_ij⟩ ∝ (k_i·k_j)^θ` — WAN: hub-to-hub routes are heavier; SCN: nearly flat.
- **Weighted avg nearest-neighbor degree:** heavier edges to high-degree neighbors ⇒ weighted version > unweighted; heavier edges to low-degree neighbors ⇒ less.

### KCNs — the payoff
- Nodes = keywords, edges = "appeared together" (in a paper/ticket/document), weight = how often.
- **Interpreting the metrics on a KCN** (the lesson-3 "verify the analysis" material, near-verbatim quiz bait):
  - high strength / low degree → **tight thematic pair** (few partners, constant partners)
  - low strength / high degree → **generic word** (everywhere, committed nowhere)
  - high avg weight even at high degree → **core theme** of the corpus
  - high weighted nearest-neighbor degree → connects diverse, broadly-connected topics; low → niche term
- Applications: literature analysis, SEO/digital marketing, customer-feedback mining, trend forecasting.

### PM analogy (for intuition)
A KCN is the relationship map you'd sketch of your product's support tickets: every keyword is a sticky note, and you run a string between two notes each time they show up in the same ticket, doubling the string when it happens again. Degree = how many different notes a note touches ("water" touches everything). Strength = total string attached ("leak" might touch few notes but with thick string to "water"). Betweenness = the note that connects the plumbing cluster to the billing cluster — cut it and the two conversations never meet. Community detection = noticing the sticky notes have self-organized into "plumbing issues," "payment issues," "move-out issues" without anyone labeling them.

---

## Deliverable game plan

### Lab (100) — `Houston.Module 11 Lab.ipynb`
1. Run starter Module11.ipynb — the 3 Canvas blocks are ALREADY in it. Landmines to fix with why-comments:
   - **`nltk.download('punkt')` → punkt_tab** (nltk 3.9.2, third module running — the comment can note the pattern).
   - The **Canvas page's** CB1 has a **curly-quote SyntaxError** (`'stopwords’`) and a bare `pip install` line — the starter file itself has clean straight quotes, so the fix-with-why applies if adding the Canvas blocks verbatim; at minimum flag the `%pip` point.
   - CB2's `for` body indentation (stripped on the Canvas page; intact in the starter).
2. Add print statements per the assignment (top weighted co-occurrences, G.number_of_nodes/edges — natural spots).
3. **3 additional examples** on HomeRelay (rotate the dataset; text/network fits): (a) KCN on synthetic ticket text — which maintenance words cluster, (b) degree vs strength comparison table for the top keywords (ties directly to the Barrat material), (c) a betweenness-centrality find — the bridge word linking two ticket themes — tied to a routing decision.
4. Voice Engine pass + `voice-check.py`. Restart + Run All, 0 errors, rename, submit.

### Quiz (100) — 10 Q, 30 min, available until Jul 22
- Study: node/edge/graph vs vertex/link vocab, adjacency matrix symmetry, directed vs undirected examples, the 4 node-centrality measures + edge betweenness, strength vs degree, SCN vs WAN exponents, KCN metric interpretation, KCN applications.

### Project 3 lookahead (Module 12, due Jul 26)
- "Exploring Keyword Co-occurrence Networks in Scientific Publications" = this module's KCN + centrality toolkit on a paper-keyword dataset. The Barrat strength/degree material and the lesson-3 interpretation checklist are the analysis vocabulary the rubric will reward. Budget the week accordingly (M12 also has Assignment 1 AND the Coursera Part 2 cert gate).

---

## Quiz-likely list (for a practice quiz — ~70% M11 + ~30% review)
1. Node/link/network ↔ vertex/edge/graph mapping.
2. Adjacency matrix: what a 1 means; why undirected ⇒ symmetric.
3. Directed vs undirected: classify examples (Twitter follow, friendship, food web, power grid).
4. Weighted network: what the weight can represent.
5. Match the centrality: degree/betweenness/closeness/eigenvector descriptions.
6. Edge betweenness = bridge/bottleneck; what happens if removed.
7. Strength = sum of weights ≠ degree = count.
8. SCN β≈1 vs WAN β≈1.5 — which network has disproportionate hubs.
9. KCN: what nodes/edges/weights represent.
10. KCN metric interpretation (high strength+low degree = thematic pair, etc.).
11. Review (~30%): M10 PMI sign interpretation (PMI scores the pairs that become KCN edges — good linking question), M9 preprocessing order (KCN construction starts with the same tokenize/stopword pipeline).
