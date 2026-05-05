# Hands-On Lab Workflow

The Hands-On Labs are 11 graded Jupyter notebooks (Modules 1–11, 10% of grade combined). They're how you actually practice the Python concepts — and they're submitted as `.ipynb` files in Canvas.

## Folder structure per lab

```
DADS6400-foundations/assignments/
├── lab01/
│   ├── lab01.ipynb              ← your working notebook (commit often)
│   ├── lab01-prompt.pdf         ← assignment prompt (download from Canvas)
│   ├── data/                    ← any datasets the lab gives you
│   ├── notes.md                 ← your scratch notes (optional)
│   └── submitted/
│       └── lab01_20260510_2330.ipynb   ← copy after Canvas submission
├── lab02/
└── ...
```

The `submitted/` folder is your insurance — see [`submission-backup.md`](./submission-backup.md).

## Working flow (start to finish)

**1. Download the prompt and any data**
- From Canvas: assignment page → download attachments
- Drop them into `assignments/labXX/` and `assignments/labXX/data/`

**2. Open Jupyter from Anaconda Navigator**
- Navigate to `C:\Users\alexa\code\NorthEastern\DADS6400-foundations\assignments\labXX\`
- Open or create `labXX.ipynb`

**3. Work the lab**
- Default: **buddy mode** for code (Claude explains, you write)
- For graded code, ask Claude things like:
  - *"I need to load this CSV and show the first 5 rows. Walk me through the pandas approach."*
  - *"My groupby isn't returning what I expected — here's the code, what's wrong?"*
  - *"Explain what `.iloc` vs `.loc` does in this context."*
- For when you're stuck and time is tight: **pinch mode** + cite the AI use

**4. Ask Claude to read the notebook directly**

Claude Code can open `.ipynb` files. Useful prompts:
- *"Open `assignments/lab03/lab03.ipynb` and tell me if my approach to question 2 is sound — tutor mode."*
- *"Read `lab05.ipynb`, the third code cell isn't doing what I thought. Explain what it actually does."*
- *"Quiz me on the concepts I used in `lab07.ipynb` before I take Quiz 7."*

**5. Save, save, save**
- In Jupyter: Ctrl+S often
- In git: `git add` and `git commit -m "lab 3 wip"` after every working session
- Push at the end of each session

**6. Before submitting**
- Restart kernel + Run All (Jupyter: Kernel menu → Restart & Run All) to make sure it all runs cleanly from scratch. Notebooks that work for you locally sometimes fail at the grader's end if you've been running cells out of order.
- Double-check the output is in the cells (don't submit a notebook with no output — graders read the rendered output, not just the code)
- Ask Claude: *"check my work on `lab03.ipynb` — does it match what the prompt asks for?"*

**7. Submit on Canvas**
- Upload the .ipynb to the assignment
- **Immediately after submitting**: copy the file to `submitted/labXX_YYYYMMDD_HHMM.ipynb`
- Commit + push the submitted copy

**8. Cite if AI was used**
- Run `cite this session` at the end if you got AI help on the lab
- Save the citation to `submitted/labXX_citation.md`
- If the prompt asked for citation, copy/paste it into the notebook's last cell as a markdown cell

## Common Jupyter gotchas

- **Cells run out of order** — top of notebook says `[3]`, next cell says `[1]` — means you ran them in jumbled order. Always test with "Restart & Run All" before submitting.
- **Variable from a deleted cell still in memory** — also fixed by Restart & Run All.
- **`%matplotlib inline`** — put this at the top so plots render in the notebook (not in a separate window).
- **Output too long** — use `pd.set_option('display.max_rows', 20)` to prevent walls of output.
- **`SettingWithCopyWarning`** — common pandas warning. Usually fine but worth understanding. Ask Claude to explain when you see it.

## When the lab gives you a dataset

Drop it in `assignments/labXX/data/`. Reference it in the notebook with a relative path:
```python
import pandas as pd
df = pd.read_csv("data/customers.csv")
```
This way, if anyone (including future-you, or a TA) clones the folder, the notebook still works.

## When you don't understand the lab prompt

Don't just guess. Ask:
- *"Read `lab05-prompt.pdf` and explain what question 3 is actually asking for — tutor mode."*
- The prompt language is sometimes academic jargon. Translate it to plain English first, then code.

## Adjustable

This workflow is a starting point. After you've done Lab 1 and seen the actual format and grading style, we'll refine it. Likely changes:
- Specific naming conventions if the prof wants something different
- Additional file types (some labs may include `.csv` outputs you submit alongside the notebook)
- Time-to-complete estimates per lab once you know the cadence
