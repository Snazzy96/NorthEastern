# 6600 Module 3 — Introduction to Visualization

Captured 2026-09-25 from Coursera `computation-and-visualization-for-analytics-part-1` Week 3 + the Canvas M3 pages. Light module: Coursera 4–5 hrs, Canvas 1–2 hrs.

**Module Flow (Canvas):** Questions to Consider → L1 Introduction to Visualization → L2 Types of Graphs → Coursera Module 3 Assess Your Learning → Canvas Quiz 3 (10 pts, due Mon Sep 28 12:59 KST).
**Learning objectives:** pick the right graph for the job; know how to visualize data for different scenarios.

**Study-guide PDFs (in this folder):** `M03-intro-to-visualization-slides.pdf` (5 slides), `M03-types-of-graphs-slides.pdf` (3-page infographic, 9 graph types). Folded into the notes below. The external articles/videos in "Additional Resources" are optional.

## Lesson 1 — Why visualize (video)
Visualization = storytelling with data. Three things to keep in mind:
1. **Simplification.** A chart should make complex data *easier*. A cluttered chart fails the same way a text-wall slide does.
2. **Know your audience.** Technical vs non-technical. Visualization bridges the two; you choose how technical to go.
3. **Support decision-making.** In a company the goal of a chart is usually a decision. Charts make trends and outliers easy to spot.

Slides add: visualization "takes more role than showing visuals", it's storytelling that helps you **discover information, interact with the audience, and help decision making**. Simplification uncovers what's hidden in raw data: **patterns and trends, comparisons, anomalies**.

Python can do everything from simple stat plots to interactive and 3D. **Plot categories:** the video lists 5 (statistical plots, images, geographical, 3D & interactive, networks & graphs). **The slide shows 6: adds "Grids and meshes"** (a grid/matrix of dots by row and column). If a quiz asks "which is NOT a category," know both lists.

## Lesson 2 — Types of graphs (reading)
| Chart | Use it for | Watch out |
|---|---|---|
| Bar graph | "compare the values and view the relationships of each category" | |
| Pie chart | comparing **percentages** of a whole | hard to compare many slices |
| Histogram | "analyze the **distribution** of the data", one numeric variable in bins | not the same as a bar chart: bars touch, x-axis is numeric bins |
| Scatter plot | relationship / distribution of two numeric variables | course says: **can't plot beyond 3 dimensions** |
| Box plot ("box-and-whisker") | central tendency + spread, **skew and outliers**, comparing distributions across categories | |
| Violin plot | comparing multiple distributions and their **shape**: skewness, **multimodality** (multiple peaks) | box plot hides multiple peaks, violin shows them |
| Images | picture overlaid on a graph; "not common, sometimes needed as part of explanation" | |
| Networks & graphs | **"graph" here = a data structure**, nodes + edges, storing data points *and* their relationships | trap: not "a chart" |
| Geographical | data by location, world map down to a local map | |

**Likely traps:**
- "Graph" in *networks & graphs* means nodes/edges, not a plot. (Ties to 6700: Neo4j graph databases in Module 13.)
- Box vs violin: both compare distributions; only violin shows the full shape (multimodality).
- Histogram vs bar: histogram = one continuous variable binned; bar = categories.
- Pie = parts of a whole (percentages), not trends over time (that's a line chart).
