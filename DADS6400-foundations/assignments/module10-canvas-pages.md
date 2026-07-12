# Module 10 — N-grams, Bigrams, and Word Correlations — Canvas Capture

_Captured 2026-07-12 via Chrome MCP. Course: DADS6400.54296 (Canvas course 251259). Module 10 = "N-grams, Bigrams, and Word Correlations." Standard week: **Lab (100) + Quiz (90)**. Due Sun Jul 12 11:59pm, **available/grace to Jul 15 11:59pm**._

## Module 10 — Canvas item list (from Modules API)
- Page: **10 — Overview** (`10-overview`)
- Page: **10 — Module Flow** (`10-module-flow`)
- Assignment: **10 — Hands-On Session Lab** (assignment 3177469) — due Jul 12, 100 pts — NOT SUBMITTED
- Quiz: **10 — Quiz: N-Grams and BiGrams** (quiz 779242) — due Jul 12, **90 pts, 9 Q, 30 min**, available until Jul 15 — NOT SUBMITTED
- Page: **10 — Summary** (`10-summary-2`)

---

## 10 — Module Flow (prescribed order)

> Navigate between Coursera and Canvas. Coursera = foundational learning; Canvas = readings, projects, hands-on. Access Coursera via the "Coursera Part 2" left-nav link.

**Flow:**
1. **Lesson 1: N-grams and Bigrams** — Coursera
2. **Lesson 2: Word Correlations Using PMI** — Coursera
3. **Hands-On Lab** — Canvas
4. **10 — Quiz: N-Grams and BiGrams** — Canvas

Only 2 Coursera lessons this module (light week, no project). No textbook chapters named in the Flow, but the Overview's "Canvas Content" box lists "Textbook Reading" generically.

---

## 10 — Overview

**Module Overview:** identification and creation of N-grams and Bigrams; their role in capturing sequential relationships between words. Techniques such as pointwise mutual information (PMI) to quantify word correlations; interpret correlation scores to find meaningful word associations.

**Learning Objectives:**
- Identify N-grams and Bigrams in the context of text analysis
- Create N-grams and Bigrams from text data and comprehend their role in capturing sequential relationships between words
- Quantify word correlations using techniques such as pointwise mutual information (PMI) and cosine similarity

**Associated Skills:** PMI, Cosine Similarity, Text Mining

- **Coursera Content:** ~1–2 hrs (Lessons + Assess Your Learning)
- **Canvas Content:** ~5–7 hrs (Textbook Reading + Hands-on Lab + Quiz)

---

## 10 — Hands-On Session Lab (assignment 3177469)

- **Due** Sun Jul 12 11:59pm | **100 pts** | file upload (.ipynb) | **Available** May 25 – **Jul 15 11:59pm** (grace)
- **Submission filename:** `[YourName.Module 10 Lab.ipynb]` → **`Houston.Module 10 Lab.ipynb`**
- Rubric = standard Hands-on Session Labs Rubric: **Code Execution (50) / Rationale-Purpose (40) / Additional Examples (10)** → apply the full-marks formula: fix-with-why + **3 examples each explained** + why-not-what comments.

### Step 1 — run the starter
- Download **Module10.ipynb**, upload to Jupyter, run all provided cells.

### Step 2 — add the two code blocks below, run each, add print statements

### Code Block #1 — Bigrams (verbatim from Canvas)

Described behavior: tokenize with `word_tokenize`, generate bigrams with `nltk.bigrams`, build a `FreqDist` of the bigrams, retrieve the highest-frequency bigrams.

```python
import nltk
nltk.download('punkt')
from nltk import bigrams
from nltk.tokenize import word_tokenize
from nltk.probability import FreqDist, ConditionalFreqDist
from math import log2
# Sample text
text = '''With 3.572 billion viewers, half the world’s population watched the 2018 FIFA World Cup of soccer (or football, as many international fans call it),
which is held every four years. That number is on par with the 2016 Summer Olympics, but only a quarter of the world watched the less-popular Winter Olympics in 2018.'''
# Tokenize the text
tokens = word_tokenize(text)
# Generate bi-grams
bi_grams = list(bigrams(tokens))
# Frequency distribution of words and bi-grams
word_freq = FreqDist(tokens)
# Frequency distribution of bi-grams
bi_gram_freq = FreqDist(bi_grams)
# Display the most common bi-grams
print("Bi-grams Frequency:")
print(bi_gram_freq.most_common())
```

### Code Block #2 — PMI (verbatim from Canvas; indentation stripped by Canvas)

Described behavior: `ConditionalFreqDist` groups bigrams by first word; `calculate_pmi` computes pointwise mutual information per bigram from the conditional freq dist and individual word frequencies.

```python
# Conditional frequency distribution for bi-grams
cond_freq_dist = ConditionalFreqDist(bi_grams)
# Calculate PMI
def calculate_pmi(bigram):
word1, word2 = bigram
pmi = log2((cond_freq_dist[word1][word2] * len(tokens)) / (word_freq[word1] * word_freq[word2]))
return pmi
# Display PMI for each bi-gram
print("\nPointwise Mutual Information (PMI):")
for bigram, freq in bi_gram_freq.items():
pmi = calculate_pmi(bigram)
print(f"{bigram}: {pmi}")
```

### 🔧 Landmines (Rationale gold — fix with why-comments)
1. **`nltk.download('punkt')` → needs `punkt_tab` on NLTK ≥ 3.9** (Alex runs nltk 3.9.2 — SAME break we proved empirically in Module 9: `word_tokenize` throws `LookupError` with punkt only). Fix + why-comment.
2. **Code Block #2 indentation stripped by Canvas** — the `def calculate_pmi` body and the `for` loop body arrive flat; re-indent (same as M9 CB1).
3. **Curly apostrophe** in the sample text (`world’s`) — inside a triple-quoted string it's fine in Python 3, no fix needed; don't "fix" what isn't broken.
4. PMI formula note for the lab writeup: `PMI(w1,w2) = log2( P(w1,w2) / (P(w1)P(w2)) )`; the code computes it as `log2( (count(w1→w2) × N) / (count(w1) × count(w2)) )` — same thing rearranged, worth a plain-English comment.

---

## 10 — Quiz: N-Grams and BiGrams (quiz 779242)

- **Due** Jul 12 11:59pm | **90 pts | 9 questions | 30 min** | available until **Jul 15 11:59pm**
- Note: 9 questions at 90 pts (10 pts each) — like Module 8's 70-pt quiz, NOT the usual 100.

---

## 10 — Summary (page `10-summary-2`)

**⚠️ Canvas bug — the Summary page is copy-pasted from Module 9.** It's titled "10 — Introduction to Text Analysis" and recaps M9 content (preprocessing, BoW, TF-IDF, sentiment analysis). Zero Module 10 content. Nothing to study here; use the Coursera lessons.
