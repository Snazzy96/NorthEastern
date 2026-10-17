# DADS6600 Module 6 — Data Visualization with Matplotlib Part 1 (Week 6, due Mon Oct 19 12:59 KST)

Captured 2026-10-17 from Coursera Part 1 Module 6 (3 video transcripts, English track). Deliverables: Lab 6 (Olympics, top 5 sports 2016) + EDA Superstore Parts 1-2 + Coursera Module 6 Assess Your Learning (Alex's, monitored).

## Lesson 1: Visualization with Pandas (video game sales, 16k rows x 11 cols)
- Three steps: collect data, build/customize the DataFrame, plot.
- Bar: `df['Platform'].value_counts(sort=False).plot.bar()`. `sort=False` keeps the order values first appear in the data instead of sorting by count.
- Histogram: `df['Global_Sales'].plot.hist()`, `orientation='horizontal'` flips it.
- Pie: `.plot.pie(figsize=(6, 6))`. Sorting value_counts puts slices in descending order.
- KDE: smooth version of a histogram (release-year density, peak 2005-2015).
- Scatter matrix: pairwise scatter plots, `alpha` = transparency (0 = invisible), `diagonal='kde'` swaps the useless self-vs-self diagonal for density plots.

## Lesson 2a: Introduction to Matplotlib
- Matplotlib is the engine under pandas and seaborn plotting.
- Two styles: MATLAB style (`plt.plot`, `plt.xlabel`, `plt.ylabel`) and object-oriented.
- Multiple `plt.plot` calls draw several lines on one chart; `'ro'` = red circles.
- Anatomy: Figure (whole canvas), Axes (the plot itself), title, legend, major/minor ticks, labels, grid, lines and markers.

## Lesson 2b: Object-Oriented Plotting
- `fig = plt.figure()`, `ax = fig.add_axes([0, 0, 1, 1])` (left, bottom, width, height).
- `fig.add_subplot(1, 2, 1)` = rows, cols, which one. `plt.subplots(...)` returns an array of axes, index with `ax[i]`.
- Size: `figsize=(w, h)` in inches, or `fig.set_figheight/width`, `fig.set_size_inches(10, 5)`.
- `ax.set_title`, `plt.suptitle` (figure title), `ax.legend(loc='upper right', fontsize=12, title_fontsize=14)`, `fontsize` on any text.
- `plt.savefig('name.png')`.

## Not covered in M6 (used anyway in the EDA)
- Heatmap: built with `ax.imshow` + `colorbar` + `ax.text` loop (plain matplotlib, matches the matplotlib gallery's annotated heatmap). Seaborn's `sns.heatmap` comes in Module 10.
