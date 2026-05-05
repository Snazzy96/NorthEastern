# Required Textbooks

## DADS6400 — Foundations for Data Analytics

### 1. Python for Data Analysis (2nd Edition)
- **Authors:** Wes McKinney
- **Subtitle:** Data Wrangling with Pandas, NumPy, and IPython
- **Access:** O'Reilly Learning Platform
  - Go to https://learning.oreilly.com/
  - Choose "Institution not listed" (not "Northeastern" — that's the workaround)
  - Enter your Northeastern email address
  - Full ebook access
- **Used for:** Modules 1–6 primarily (Python, data structures, wrangling, EDA)

### 2. Data Mining: Concepts and Techniques
- **Series:** Morgan Kaufmann Series in Data Management Systems
- **Access:** Northeastern Snell Library search → ebook version
- **Used for:** Modules 5–7 (clustering), 9–11 (text analysis)

## When you're studying

- Drop a PDF of the chapter you're reading into `DADS6400-foundations/readings/` so Claude can reference it.
- For O'Reilly content, you can usually download chapters as PDF or EPUB. Save the PDF.
- Filename convention: `mckinney-ch04-pandas.pdf`, `data-mining-ch10-clustering.pdf`. Makes it easy to reference in conversation.

## Tip for using textbooks with Claude

When asking about a specific concept and you have the chapter loaded:

> *"Read mckinney-ch05.pdf pages 130–145 and walk me through the section on hierarchical indexing — tutor mode."*

Claude will read those specific pages (not the whole book — saves context) and walk you through. Use the `pages` parameter mentally — be specific about ranges.
