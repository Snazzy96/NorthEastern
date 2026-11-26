# Disc 14 initial post: Critiquing Data Visualizations (DRAFT, not posted)

Prompt: post the best data visualization you created in this course. Underneath it, answer: Would a peer understand the basics in 15 seconds? Why or why not? Is this visualization honest about what isn't being represented? 200-400 words.

Chart source: `C:\Users\alexa\DAE\DADS6600 Computation Visualization\EDA\Houston_EDA_Superstore_Part3_4.ipynb`, section "5. Marketing Strategy > Discount Impact Analysis", code cell index 20 (0-based, the `by_discount['Profit'].plot(kind='bar', ...)` cell, right after the `by_discount` table in cell 19). Module 8 EDA Parts 3-4.
Image to attach: `disc14-chart.png` (this folder).
Numbers re-checked against Superstore.csv on 2026-11-27: 9,994 line items, 2014-01-03 to 2017-12-30, 45% level = 11 line items (all Tables), 0% + 20% = 84.6% of line items, 13.9% of 20% line items have negative profit (worst -$1,049.34), 30-50% average sales $454.74 to $892.71 vs $226.74 (0%) and $209.08 (20%), 45% and 50% levels are only Tables, Bookcases, Machines.
Body word count (excluding references): see bottom.

---

![Average Profit per Line Item by Discount Level](disc14-chart.png)

This is the chart from my Superstore EDA (Part 4) that ended up driving my recommendation to cap discounts at 20%. It shows the average profit per line item at each of the 12 discount levels in the dataset, green where a level makes money on average and red where it loses money.

I think a peer would get the basics in 15 seconds. The title says what's being measured, the zero line splits the winners from the losers, and the color flips exactly once, between 20% and 30%, so the eye lands on that break first. Knaflic (2015) talks about using color sparingly so it points the audience at the story, and here color basically is the story. Two things slow it down a little though. The x-axis shows decimals like 0.2 instead of 20%, so the reader has to translate, and red next to green is the pairing colorblind viewers have the most trouble with, which Knaflic also warns about. If I redid it I'd label the axis in percents and use blue and orange.

On honesty, it's accurate about what it shows but quiet about a few things. The biggest is sample size. Every bar looks equally solid, but the 45% bar is only 11 line items, all of them Tables, while 0% and 20% together hold about 85% of the 9,994 line items. Cairo (2019) points out that a chart can mislead by showing too little data, and a bar built on 11 rows is close to that. Averages also hide spread. The 20% bar is positive, but about 14% of the line items at 20% still lost money, one of them by over $1,000. The x-axis is categorical too, so 0.3 and 0.32 sit as far apart as 0.1 and 0.15. And it only shows profit, even though the 30% to 50% discounts came with higher average sales.

It also can't show cause. The 45% and 50% discounts are all on Tables, Bookcases, and Machines, so some of that red could be product mix, not the discount. The title doesn't say the data covers 2014 to 2017 either. Next time I'd put the line item count on each bar.

References
Cairo, A. (2019). How charts lie: Getting smarter about visual information. W. W. Norton & Company.
Knaflic, C. N. (2015). Storytelling with data: A data visualization guide for business professionals. Wiley.

---

Body word count: 364 (post text only, excluding the image line, references, and this header). voice-check lists (TELLS + SLOP) + semicolon/heading/bold scan: CLEAN.
