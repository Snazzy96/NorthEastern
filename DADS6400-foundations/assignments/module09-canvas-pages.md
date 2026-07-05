# Module 9 — Text Analysis — Canvas Capture

_Captured 2026-07-05 via Chrome MCP. Course: DADS6400.54296 (Canvas course 251259). Module 9 = "Text Analysis." **This is a TRIPLE week: Lab (100) + Quiz (100) + Project 2 (100, 20% of grade).** All due Sun Jul 5 11:59pm, available/grace to **Jul 8**._

> ⚠️ **Path note:** last week's Module 8 capture files accidentally landed at the **repo root** (`/assignments`, `/lectures`, `/readings`). Module 9 files are correctly under `DADS6400-foundations/`. The M8 files should be moved to match (flagged for Alex).

## Module 9 — Canvas item list (from Modules tree)
- Page: **9 — Overview**
- Page: **9 — Module Flow**
- Assignment: **9 — Hands-On Session Lab** (assignment 3177483) — due Jul 5, 100 pts — NOT SUBMITTED
- Quiz: **9 — Quiz: Introduction to Text Analysis** (quiz 779231) — due Jul 5, 100 pts, 10 Q, 30 min — NOT SUBMITTED
- Assignment: **9 — Project 2: Time Series Feature Extraction for Human Activity Classification** (assignment 3177484) — due Jul 5, 100 pts — NOT SUBMITTED
- Page: **9 — Summary**

---

## 9 — Module Flow (prescribed order)

**9 — Text Processing** (page title says "Text Processing"; module is "Text Analysis")

> Navigate between Coursera and Canvas. Coursera = foundational learning; Canvas = readings, projects, hands-on. Access Coursera via the "Coursera Part 2" left-nav link.

**Flow:**
1. **Lesson 1: Text Processing** — Coursera
2. **Lesson 2: Text Processing Basics: Tokenization and Stemming** — Coursera
3. **Read Chapter 3** from *Applied Text Analysis with Python*
4. **Lesson 3: Bags-of-Words (BoW)** — Coursera
5. **Lesson 4: Term Frequency-Inverse Document Frequency (TF-IDF) and Word Embeddings** — Coursera
6. **Read Chapter 4** from *Applied Text Analysis with Python*
7. **Lesson 5: Text Analysis Techniques** — Coursera
8. **Read Chapter 12** from *Applied Text Analysis with Python*
9. **Hands-On Lab** — Canvas
10. **9 — Quiz: Introduction to Text Analysis** — Canvas
11. **Project 2: Time Series Feature Extraction for Human Activity Classification** — Canvas

**Textbook this module = *Applied Text Analysis with Python* (Bengfort, Bilbro, Ojeda), Ch 3, 4, 12.** (Prior modules used McKinney; this is a new book — access via syllabus.)

---

## 9 — Overview

**Module Overview:** comprehensive preprocessing and analysis of textual data. Practical skills: text preprocessing (tokenization, stemming, stopword removal); representing text (bag-of-words, TF-IDF, word embeddings); text analysis techniques (sentiment analysis, topic modeling, named entity recognition). Goal: extract meaningful insights/patterns from text.

**⚠️ Canvas bug — the Learning Objectives on the Overview are copy-pasted from Module 8 (time series):**
> "Identify feature extraction in the context of time series data analysis / Utilize various types of features, including time domain, frequency domain, and statistical features..."
These are NOT text-analysis objectives — leftover from M8. The **Associated Skills** listed are correct: **Tokenization, Word Embedding.**

- **Coursera Content:** ~1–2 hrs (Lessons + Assess Your Learning)
- **Canvas Content:** ~5–7 hrs (Textbook Reading + Hands-on Lab + Quiz + Project 2)

---

## 9 — Hands-On Session Lab (assignment 3177483)

- **Due** Sun Jul 5 11:59pm | **100 pts** | file upload (.ipynb) | **Available** May 25 – **Jul 8 11:59pm** (grace)
- **Submission filename:** `[YourName.Module 9 Lab.ipynb]` → **`Houston.Module 9 Lab.ipynb`**
- Rubric = standard Hands-on Session Labs Rubric: **Code Execution (50) / Rationale-Purpose (40) / Additional Examples (10)** → apply the full-marks formula: fix-with-why + **3 examples each explained** + why-not-what comments.

### Step 1 — run the starter
- Download **Module9.ipynb** (Canvas file 41202323), upload to Jupyter, run all provided cells. (Starter contents documented in the README teaching outline + below.)

### Step 2 — add TWO code blocks (both provided by Canvas, verbatim below)

**Code Block #1 — Preprocess Text** (tokenize + Porter-stem + stopword removal)

```python
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
# Sample text data
documents = [
"The Hobbit is my favorite series to binge watch",
"I have watched the Hobbit about a 100 times!",
"The Hobbit: The Desolation Of Smaug has to be one of the best movies ever made"
]
# Initialize the Porter Stemmer
stemmer = PorterStemmer()
# Tokenization, stemming, and stopword removal
preprocessed_documents = []
for document in documents:
    words = word_tokenize(document)
    stemmed_words = [stemmer.stem(word) for word in words]
    filtered_words = [word for word in stemmed_words if word.lower() not in stopwords.words("english")]
    preprocessed_documents.append(" ".join(filtered_words))
for i, document in enumerate(preprocessed_documents): print(f"Document {i + 1}: {document}")
```
_(Canvas strips indentation on render — the `for document in documents:` loop body must be re-indented as above. The final `for i, document...` one-liner is fine.)_

**Code Block #2 — Data Frame** (BoW + TF-IDF into pandas DataFrames — depends on CB1's `preprocessed_documents`)

```python
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
# Bag-of-Words (BoW) representation
count_vectorizer = CountVectorizer()
bow_matrix = count_vectorizer.fit_transform(preprocessed_documents)
# TF-IDF representation
tfidf_vectorizer = TfidfVectorizer()
tfidf_matrix = tfidf_vectorizer.fit_transform(preprocessed_documents)
# Vocabulary for BoW and TF-IDF
bow_vocab = count_vectorizer.get_feature_names_out()
tfidf_vocab = tfidf_vectorizer.get_feature_names_out()
df_bow = pd.DataFrame(bow_matrix.toarray(), columns=count_vectorizer.get_feature_names_out())
df_tfidf = pd.DataFrame(tfidf_matrix.toarray(), columns=tfidf_vectorizer.get_feature_names_out())
# Print the results
print("Bag of Words (BoW) Representation:")
print(df_bow)
print("\nTF-IDF Representation:")
print(df_tfidf)
```

### 🔧 Rationale-points landmines (the "fix-with-why" gold for Module 9)

1. **NLTK resource downloads missing in CB1.** `word_tokenize` and `stopwords.words("english")` need NLTK data. Without `nltk.download('punkt')`/`nltk.download('stopwords')` the block throws `LookupError`. **The starter downloads them in earlier cells, so CB1 may run only because the starter already fetched them** — but if CB1 is run standalone it breaks. Add the downloads (or a comment noting the dependency). This is the Module-9 equivalent of the M8 fix.
2. **🚨 `nltk.download('punkt')` is NOT enough on NLTK ≥ 3.9.** Newer NLTK renamed the tokenizer data to **`punkt_tab`**; `word_tokenize` then throws `LookupError: Resource punkt_tab not found`. Fix → `nltk.download('punkt_tab')` (in addition to / instead of `punkt`). **CONFIRM Alex's NLTK version first** (`nltk.__version__`) — this is the single most likely thing to break a clean Restart+Run All. Comment the WHY.
3. **CB2 uses `pd.DataFrame` but doesn't import pandas.** Works only because the starter imported `pandas as pd` in an earlier cell. If run in isolation → `NameError`. Note the dependency (or add `import pandas as pd`).
4. **CB2 depends on CB1** (`preprocessed_documents`) — must run CB1 first. Sticky-state trap: re-running out of order breaks it. (Restart + Run All before submit.)

### Concept (what the two blocks teach)
- **CB1** = the preprocessing pipeline end-to-end: tokenize → stem (Porter) → drop English stopwords → rejoin. Turns 3 raw sentences into cleaned token strings.
- **CB2** = text representation: feed the cleaned docs to `CountVectorizer` (BoW counts) and `TfidfVectorizer` (TF-IDF weights), display both as DataFrames (rows = documents, columns = vocabulary). Directly mirrors Coursera Lessons 3 & 4.

### What to Submit
- Set up Anaconda/Jupyter; download Module9.ipynb; work locally (Option 1) or Google Colab (Option 2).
- Rename to `Houston.Module 9 Lab.ipynb`, well-commented, include all visualizations, narrate steps/challenges/insights.

### Starter Module9.ipynb — contents (downloaded 2026-07-05, file 41202323 → DAE folder + Downloads)
23 cells, a guided tour of the whole text pipeline (each concept = a small runnable demo):
- md intros → **Data Cleaning** (`re` + nltk: `nltk.download('punkt')`, `nltk.download('stopwords')`; regex special-char strip, lowercase, whitespace collapse, stopword removal)
- **Tokenization** (`word_tokenize`)
- **Stemming** (`PorterStemmer` on connection/connecting/connected/connections)
- **Lemmatization** (`WordNetLemmatizer`, `nltk.download('wordnet')`, on running/ran/runs/leaves)
- **BoW** (`CountVectorizer` → DataFrame)
- **Term Frequency** (manual `collections.Counter` TF)
- **IDF** (`TfidfVectorizer(use_idf=True)` → `.idf_`)
- **TF-IDF** (`TfidfVectorizer` → DataFrame)
- **Sentiment Analysis** (`from textblob import TextBlob` → polarity/subjectivity)
- md submit

### 🚨 Starter landmines (verify before asserting — check Alex's env)
- **`nltk.download('punkt')` → `punkt_tab` break on NLTK ≥ 3.9** (see landmine #2 above). Multiple cells call `word_tokenize`, so a clean Restart+Run All is where this bites. Likely THE headline Rationale fix this module.
- **`from textblob import TextBlob`** — TextBlob is **not in base Anaconda**. Cell will `ModuleNotFoundError` unless installed: `!pip install textblob` (and TextBlob's corpora may need `python -m textblob.download_corpora`, though basic polarity works without). CONFIRM whether it's installed on Alex's machine.
- **`nltk.download('wordnet')`** for lemmatization — sometimes also needs `omw-1.4`. Minor; usually fine.
- These are DIFFERENT from M8's `np.math.factorial` bug but the same *move*: find the thing that breaks a clean run, fix it, comment the why.

---

## 9 — Quiz: Introduction to Text Analysis (quiz 779231)

- **Due** Jul 5 11:59pm | **100 pts** | **10 questions** | **30-minute** time limit | available until Jul 8.
- Instructions: take after completing all Canvas + Coursera module activities. Study help only; Alex takes it himself. Verify answers via AI before submit (per established practice).
- **Likely topics** (from lessons): preprocessing pipeline order; tokenization; **stemming vs lemmatization** (crude-chop vs context-aware, the #1 distinction); BoW (counts, ignores order/grammar); TF / IDF / TF-IDF formulas + the worked numbers (TF=0.22, TF-IDF=0.325); IDF = log(N/n_t); sentiment analysis (multi-target); topic modeling (LDA probabilistic vs NMF matrix); NER categories.

---

## 9 — Project 2: Time Series Feature Extraction for Human Activity Classification (assignment 3177484)

- **Due** Sun Jul 5 11:59pm | **100 pts (20% of course grade)** | .ipynb upload | available to Jul 8.
- **Submission:** `[YourName.Assignment Name.ipynb]` (starter says submit as `Project 2.ipynb`; Canvas format line says `[YourName.Assignment Name.ipynb]` — CONFIRM filename, likely `Houston.Project 2.ipynb`).
- Starter: **Project 2.ipynb** (Canvas file 41202324) — a **skeleton**: 5 `# YOUR CODE HERE` cells + 2 `> YOUR ANSWER HERE` markdown cells. No pre-written code. This is a real build.
- **⚠️ This is a TIME-SERIES project (permutation entropy + complexity — the `ordpy`/CECP toolkit from Module 8) that lands in the text-analysis week.** Content-wise it belongs to M8, not text analysis. It reuses everything from the M8 lab.

### The Big Picture (from the assignment)
Human Activity Recognition (HAR): classify activities from wearable sensor data (fitness trackers, fall detection). Uses **permutation entropy** and **statistical complexity** as discriminative, robust, efficient, interpretable features. Features must separate activities well across different individuals.

### Dataset — RealWorld HAR (chest accelerometer)
- **Source:** *Activity Recognition from Single Chest-Mounted Accelerometer* — uni-mannheim RealWorld (HAR) dataset: `https://www.uni-mannheim.de/dws/research/projects/activity-recognition/#dataset_realworld`
- **Provided mirror (easier):** Google Drive folder `https://drive.google.com/drive/folders/1JneWV9NL1v2R8LpiTNKw2oqTgd3o2Sgx`
- **15 subjects**, 4 activities: **walking, running, climbing up stairs, climbing down stairs**. **Chest sensor only.** Each accelerometer file = 3-axis motion (x, y, z).
- **60 data files** (15 subjects × 4 activities). NOTE: large multi-GB download — NOT pulled yet, grab during the build session (Drive mirror is the practical route). Assignment even suggests automating the download with code (web scraping not covered → they gave the direct link).

### Tasks + Rubric (100 pts)
- **Task 1: Load Data (5 pts)** — load accelerometer data for all 15 subjects × 4 activities, chest sensor only (60 files), combine into one DataFrame.
- **Task 2: Comprehensive Feature Extraction (35 pts)** — compute permutation entropy + complexity for **all parameter combinations**:
  - Dimensions **D**: 3, 4, 5, 6
  - Delays **τ**: 1, 2, 3
  - Signal lengths **N**: 1024, 2048, 4096
  - All three axes: x, y, z
  - **Expected output: exactly 6,480 rows** = 15 subjects × 4 activities × 3 axes × 4 dimensions × 3 delays × 3 signal lengths. Present as a table. Columns: Subject | Axis | Signal length | Dimension | Delay | Permutation entropy | Complexity | Activity.
- **Task 3: Focus Your Analysis (10 pts)** — pick **one subject, one axis, one signal length**; filter the data to those. (Just filtering here — the analysis is Tasks 4/5.)
- **Task 4: Walking vs. Running (20 pts)** — scatter plots to find the **optimal dimension + delay** that best separate walking from running. **12 panels** (4 dimensions × 3 delays), each a scatterplot. Identify the optimum D and τ, **reason why**.
- **Task 5: Climbing Up vs. Climbing Down (20 pts)** — same approach as Task 4, for climbing up vs down.
- **Coding Consistency (10 pts)** — PEP 8, proper comments + variable names, explanatory text for each step, **include the formulas for permutation entropy AND complexity in the notebook**, include all outputs.

### 🔑 Rubric levers (apply the Project 1 completeness lessons — see progress.md Topics to Revisit)
- Points 4–5 per task are **completeness/specificity, not correctness**. Read each task verb literally, go one level more granular than feels necessary.
- **Task 2 (35, the big one):** the grader explicitly checks for **all 6,480 rows with correct values**. Getting the row count exactly right (all param combos, both PE and complexity) is most of the grade. Build the loop carefully; verify `len(df) == 6480`.
- **Coding Consistency (10):** they literally require **the PE and complexity formulas written in the notebook** (markdown/LaTeX) — free points if you don't forget. PE = Shannon entropy of ordinal-pattern distribution, normalized by log(D!); complexity C = JS-divergence-based (see module08-coursera.md for both).
- **Tasks 4 & 5 (20 each):** "thorough analysis with clear justification" — don't just pick D/τ, explain *why* that pair separates the classes best (visual separation of the two activity clusters on the H–C plane). Proper formatting: legend, axes labels on all 12 panels.
- Tool: `ordpy.complexity_entropy(series, dx=D, taux=τ)` returns (H, C) — exactly the M8 lab tool. Install `ordpy` (already done on Alex's machine per M8).

---

## 9 — Summary

This module introduced text processing for transforming unstructured text into structured data. Sentiment analysis gauges emotional tones; topic modeling identifies themes; keyword extraction reveals impactful terms; text classification categorizes content. NLP propels sentiment analysis, translation, chatbots, summarization. Preprocessing ensures quality via cleaning, tokenization, stopword removal, stemming/lemmatization, normalization. BoW simplifies text for ML. TF, IDF, and TF-IDF address word frequency and importance across documents. Sentiment analysis enables insight into public perception.

---

## Starter files (downloaded 2026-07-05 → Downloads + DAE working folder)
- **Module9.ipynb** — Canvas file 41202323 (lab starter, 23 cells)
- **Project 2.ipynb** — Canvas file 41202324 (project skeleton, 5 task cells)
- **Dataset (RealWorld HAR)** — NOT downloaded (large). Drive mirror: folder `1JneWV9NL1v2R8LpiTNKw2oqTgd3o2Sgx`. Pull during the Project 2 build.
