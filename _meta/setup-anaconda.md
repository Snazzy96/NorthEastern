# Anaconda + Jupyter Setup — Windows

You'll install both before doing Module 1. This is the official course toolchain (the syllabus calls it out explicitly).

## What's what

- **Anaconda** — a bundled Python distribution that includes all the data-science packages (pandas, numpy, scikit-learn, matplotlib, etc.) preinstalled, plus a manager called `conda` that handles environments. Saves you from `pip` hell.
- **Jupyter Notebook** — the in-browser editor where you write Python in cells, run them one at a time, and see output inline. Comes bundled with Anaconda.
- **Jupyter Lab** — the newer, fancier version of Jupyter Notebook. Functionally similar; either is fine. Course content uses "Jupyter Notebook" but Lab works the same.

## Step-by-step (Windows)

### 1. Download Anaconda

- Go to https://www.anaconda.com/download
- They'll ask for an email — it's optional, you can skip via "skip registration" link
- Download **Windows 64-bit Graphical Installer** (the only one for Windows)
- File size ~700 MB

### 2. Run the installer

Click through with these settings:
- **Welcome:** Next
- **License:** I Agree
- **Installation Type:** "Just Me" (recommended — avoids permission issues)
- **Destination:** keep default path (`C:\Users\alexa\anaconda3` or similar). Don't pick a path with spaces or non-ASCII characters.
- **Advanced Options:**
  - ☐ "Add Anaconda3 to my PATH environment variable" — **leave UNCHECKED** (Anaconda recommends against; you'll use the Anaconda Prompt instead, which avoids conflicts with other Python installs)
  - ☑ "Register Anaconda3 as my default Python 3.x" — **leave CHECKED**
- Click Install. Takes 5–10 minutes.

### 3. Verify it installed

After install:
- Open Start menu, type "Anaconda Navigator", launch it. First launch is slow (30–60s) because it's initializing.
- Anaconda Navigator opens. You'll see tile icons for Jupyter Notebook, JupyterLab, Spyder, etc.
- Find **Jupyter Notebook** tile, click "Launch".
- A browser tab opens with a file explorer. This is Jupyter running locally.

### 4. Test it works

In the Jupyter file explorer (browser):
- Click "New" (top right) → "Python 3 (ipykernel)"
- A blank notebook opens
- In the first cell, type:
  ```python
  print("hello, DADS6400")
  import pandas as pd
  pd.__version__
  ```
- Press Shift+Enter to run the cell
- You should see `hello, DADS6400` and a version string (something like `'2.2.2'`)
- If both work — you're set.

### 5. Recommended: create a course-specific environment

Optional but cleaner. In Anaconda Prompt (separate Start menu shortcut):
```
conda create -n dads6400 python=3.11 pandas numpy matplotlib seaborn scikit-learn jupyter
conda activate dads6400
jupyter notebook
```
This gives you a sandbox for class work that won't conflict with anything else. If course materials require specific versions, install them with `conda install [package]` while activated.

If that feels like too much, just use the default `base` environment — it has everything you need to start.

## Common gotchas

- **"Anaconda Prompt" vs "regular Command Prompt"** — always use Anaconda Prompt for conda/python work. The regular one won't have the right PATH unless you ticked the "add to PATH" box (which you didn't).
- **"Slow first launch"** — Navigator is sluggish on cold starts. Be patient; subsequent launches are faster.
- **"Jupyter doesn't open in my browser"** — copy the URL it prints in the terminal (looks like `http://localhost:8888/?token=...`) and paste it into your browser manually.
- **"Antivirus flagged conda or jupyter"** — common false positive. Whitelist the Anaconda3 folder if you trust your install.
- **Notebooks won't save / "permission denied"** — make sure you don't have OneDrive trying to sync the active notebook. If you do, work outside OneDrive (e.g., directly in `C:\Users\alexa\code\NorthEastern\DADS6400-foundations\assignments\`).

## Where to put your work

For DADS6400 Hands-On Labs:
```
C:\Users\alexa\code\NorthEastern\DADS6400-foundations\assignments\labXX\labXX.ipynb
```

When you launch Jupyter Notebook from Anaconda Navigator, navigate to that folder via the file explorer in your browser. Your notebooks live there, and Claude can read them directly.

## When stuck

- Anaconda docs: https://docs.anaconda.com/anaconda/install/windows/
- Or just paste the error into Claude — most Anaconda issues are well-known and have one-line fixes.
