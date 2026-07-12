# Module 11 (Coursera Part 2, Module 4) — Network Analysis and Keyword Co-Occurrence Network

_Captured 2026-07-12 via Chrome MCP. Course: `foundations-for-data-analytics-part-2` (Coursera Module 4 = Canvas Module 11). Coursera load: ~28 min video + ~9 min reading — the heaviest Coursera week of Part 2 so far._

**TWO graded "Assess Your Learning" assessments — both due Jul 20, 12:59 PM KST (20 min each):**
- Module 11 Assess Your Learning: **Fundamentals of Complex Networks** — after Lesson 1
- Module 11 Assess Your Learning: **Keyword Co-Occurrence Networks** — after Lesson 3
- (Lesson 2 has NO assessment.)

**3 lessons, each = a short reading + a video (11 / 12 / 5 min).**

**⚠️ This module feeds Project 3 directly** (Module 12, due Jul 26, 20% of grade: "Exploring Keyword Co-occurrence Networks in Scientific Publications"). The Barrat SCN/WAN material in Lesson 2 is the theory Project 3 will lean on.

---

## Lesson 1 — Reading: Fundamentals of Complex Network (3 min)

Network Theory deciphers interconnected systems — biological ecosystems to the internet. Networks = **nodes** (pivotal entities) + **links** (connecting pathways). Examples: mutual friendships (undirected) vs directed information flow. Reflection: how do networks shape decisions and behaviors?

## Lesson 1 — Video transcript: Fundamentals of Complex Network (11 min)

- **Network** = collection of interconnected points (**nodes**) joined by relationships (**connections/links**). Physical (roads linking cities) or abstract (friendships).
- **Nodes** = basic unit of a network; a point where pathways intersect. Social network → person; computer network → computer/device; transportation network → station/airport.
- **Links** = pathways for interaction/communication/transfer. Social → friendships/professional/family ties; computer → wired/wireless data connections; transport → roads/rail/air routes. Links "define the network structure, functionality and efficiency."
- **Everyday vs math vocabulary (quiz fodder):** real-world networks say **node + link + network**; graph theory says **vertex + edge + graph**. Same concepts, two vocabularies.
- **Adjacency matrix** = square matrix representing a finite graph. Each row/column = a vertex; cell = **1 if an edge exists between the pair, 0 if not**. For an **undirected** graph, A↔B means a 1 at (row A, col B) AND (row B, col A) → the matrix is **symmetric along its diagonal**. Converts network structure into a format analyzable with standard matrix operations.
- **Directed networks** — each link is a one-way street. Examples: social media follows (A follows B ≠ B follows A), food webs (energy flows prey → predator), website links, money flows between institutions.
- **Undirected networks** — links are bidirectional/mutual. Examples: friendships, wireless devices on the same network, power grids, water supply. Used where relationships are inherently reciprocal.
- **Weighted networks** — edges carry a numerical **weight** = strength/capacity/intensity. Examples: road capacity/traffic volume, interaction frequency between people, money transferred in financial networks.

---

## Lesson 2 — Reading: Text Analysis Using Keyword Co-Occurrence Network (3 min)

Centrality measures illuminate pivotal nodes and edges. **Degree centrality** gauges the number of connections a node has. Quality of ties matters too (strength of connections). Illustrated with the **Scientist Collaboration Network (SCN)** and the **World Airline Network (WAN)**.

## Lesson 2 — Video transcript: Text Analysis Using Keyword Co-Occurrence Network (12 min)

**The centrality-measures menu (prime select-all quiz fodder):**
1. **Degree centrality** — simplest; counts a node's connections (friends in a social network).
2. **Betweenness centrality** — how often a node lies on the **shortest path** between other nodes; identifies **bridges**.
3. **Closeness centrality** — how close a node is to ALL other nodes via shortest paths; high closeness = can interact with everyone quickly.
4. **Eigenvector centrality** — counts connections AND the centrality of who you're connected to ("not only do I have many friends, my friends also have many friends").

**Degree centrality detail:** high-degree nodes = hubs, influencers, critical species; disseminate information rapidly; critical to robustness. BUT quality matters: a node with fewer-but-stronger connections can be more central in some contexts than many-weak.

**Edge centrality** — importance of the *connection* rather than the node. **Edge betweenness centrality** = how often an edge appears on shortest paths between node pairs; high = critical bridge/bottleneck whose removal disrupts the network (major highway between two cities; crucial data links).

**Weighted networks + node strength (the formula section — Coding-Consistency / quiz fodder):**
- **Strength of a node = the SUM of the weights of all its edges** (vs degree = count of edges).
- **Barrat et al.**: average node strength grows with degree as a **power law**: `s(k) ∝ k^β` (degree k, exponent β characterizing the network). Nodes with more connections tend to have not only more but also *stronger* connections.
- **SCN (Scientist Collaboration Network):** strength closely follows degree (β ≈ 1; minor deviations only at very high degree) → number and intensity of collaborations are closely aligned.
- **WAN (World Airline Network):** power-law with **exponent ≈ 1.5** → airports with more connections handle **disproportionately more traffic** — major hubs matter more than their route count suggests.
- **Average edge weight vs endpoint degrees:** `⟨w_ij⟩ ∝ (k_i · k_j)^θ` — for WAN, routes between major airports carry higher traffic; for SCN it's **almost flat** (collaboration intensity doesn't grow with number of collaborators).
- **Weighted average nearest-neighbor degree (from "equation 6"):** if larger weights point to higher-degree neighbors → weighted avg nearest-neighbor degree > unweighted version; larger weights to smaller-degree neighbors → less than. (The video poses these as true/false checks — both statements are TRUE as stated.)

---

## Lesson 3 — Reading: Keyword Co-occurrences Networks (3 min)

**KCNs:** nodes = keywords, links = frequent co-occurrence; clusters reveal closely-knit research areas / recurrent themes; edge weights = co-occurrence frequency = depth of relationship. Applications: text analysis, information retrieval, knowledge management, digital marketing, business adaptation.

## Lesson 3 — Video transcript: Keyword Co-occurrences Networks (5 min)

- **KCN definition:** nodes = keywords/key phrases; links = terms frequently appearing together in a context/dataset. Example: connect keywords across scientific papers by co-occurrence → visualize clusters of related research areas.
- **Edge weight = co-occurrence frequency**; stronger connection = closer/more significant relationship.
- **Interpreting weighted-network metrics on a KCN (this is the "verify the analysis" quiz material):**
  - **High avg strength relative to degree** → keyword co-occurs with FEW different words but VERY frequently → strong thematic link.
  - **Low strength + high degree** → general-purpose keyword, commonly used but not intensely focused.
  - **High avg weight even at high degree** → CORE theme/concept the discourse revolves around.
  - **Low avg weight with increasing degree** → generic bridging keyword, central to nothing.
  - **High weighted avg nearest-neighbor degree** → keyword appears alongside broadly-connected keywords → links diverse themes. **Low** → niche keyword, co-occurs with specialized terms.
- **Four application domains (select-all bait):**
  1. **Academic literature analysis** — key themes, concept development over time, emerging trends
  2. **Digital marketing / SEO** — optimize content by keyword co-occurrence relevance
  3. **Customer feedback analysis** — reviews/social media → concerns, preferences, trends
  4. **Trend analysis & forecasting** — news/blogs/social co-occurrence → emerging trends, public interest, predictions

_(Transcript quirks: "test coopera" = "text corpora"; "academic churn" = "academic journal"; "no or individual actors" = "nodes, or individual actors.")_
