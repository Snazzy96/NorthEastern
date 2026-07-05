# Module 9 — Introduction to Text Analysis (teaching outline)

_Prep session 2026-07-05. Materials captured via Chrome MCP. Due Sun Jul 5 (grace Jul 8). **TRIPLE week: Lab + Quiz + Project 2.**_

## What this module actually is

The course **pivots from time series to text** here. Modules 9–11 are the text-analysis arc (text → n-grams → networks). Module 9 = the foundations: how to turn messy human text into numbers a model can use.

**The one confusing thing:** Project 2 is titled "Time Series Feature Extraction" and is entirely **permutation entropy / complexity on accelerometer data** — i.e. it belongs to Module 8's content, not text analysis. It just happens to be *due* this week. So you're juggling two unrelated topics: **learn text analysis** (Lab + Quiz) and **build a time-series feature-extraction project** (Project 2, reusing the M8 `ordpy`/CECP toolkit).

## Source map
- **Coursera** (5 lessons + 3 graded assessments due Jul 6): `lectures/module09-coursera.md`
- **Canvas** (Flow, Lab w/ 2 code blocks, Quiz, Project 2, Summary): `assignments/module09-canvas-pages.md`
- **Textbook:** *Applied Text Analysis with Python* (Bengfort, Bilbro, Ojeda) — Ch 3 (tokenization/stemming), Ch 4 (TF-IDF/embeddings), Ch 12 (analysis techniques). New book vs prior McKinney modules; access via syllabus.
- **Starters:** `Module9.ipynb` (lab, file 41202323) + `Project 2.ipynb` (skeleton, file 41202324) — in the DAE working folder.

---

## The text-analysis pipeline (the mental model)

Raw text is unstructured; models need numbers. The pipeline:

**1. Preprocess (clean the text)**
- **Data cleaning** — strip special characters, lowercase, collapse whitespace, fix typos.
- **Tokenization** — split text into tokens (words/phrases). `nltk.word_tokenize`.
- **Stopword removal** — drop high-frequency low-value words ("the", "is", "on"). `nltk.corpus.stopwords`.
- **Stemming vs Lemmatization** — reduce words to a root:
  - *Stemming* (Porter) — crude suffix-chopping. Fast, output may not be a real word ("studies" → "studi"). `connection/connecting/connected → connect`.
  - *Lemmatization* (WordNet) — context-aware, morphological; output is a real dictionary word (the *lemma*). `running/ran/runs → run`.
  - **← This distinction is the single most quiz-likely fact in the module.**
- **Normalization** — standard form (lowercasing etc.).

**2. Represent (turn tokens into numbers)**
- **Bag-of-Words (BoW)** — count each word's frequency; **ignores order and grammar**. `CountVectorizer`. ("dog bites man" == "man bites dog" as bags → the limitation that motivates n-grams in Module 10.)
- **TF-IDF** — weight words by importance:
  - **TF** = (term count in doc) / (total terms in doc). Example: "cat" twice in 9 words → 0.22.
  - **IDF** = log(N / n_t), N = total docs, n_t = docs containing the term. Down-weights common words, up-weights rare ones.
  - **TF-IDF = TF × IDF.** Example: TF=0.25, IDF=1.3 → 0.325.
  - `TfidfVectorizer`.
- **Word embeddings** — dense vector representations (mentioned in the lesson title but the *video never explains them*; textbook Ch 4 covers them). Know the word exists; don't over-invest unless the quiz probes it.

**3. Analyze (extract insight)**
- **Sentiment analysis** — positive/negative/neutral; can be **multi-target** (a review can praise features and pan support in one sentence). `TextBlob` → polarity (−1…1) + subjectivity (0…1).
- **Topic modeling** — **LDA** (probabilistic/generative: doc = mix of topics, topic = mix of words) vs **NMF** (linear-algebra matrix factorization). Know which is which.
- **NER (Named Entity Recognition)** — tag entities: persons, orgs, locations, dates, quantities, money.

### PM analogy (for intuition)
Text analysis is ETL for language. Preprocessing = the cleaning/normalizing step you'd do in Power Query before any pivot. BoW = a pivot table counting word occurrences per document. TF-IDF = that pivot, but re-weighted so boilerplate words ("the", "please") stop dominating and the words that actually distinguish one document from another rise to the top. Sentiment/topic/NER = the dashboards you build on the cleaned, structured output.

---

## Deliverable game plan

### Lab (100) — `Houston.Module 9 Lab.ipynb`
1. Run starter Module9.ipynb top to bottom. **Watch for the NLTK `punkt_tab` break** on NLTK ≥ 3.9 and the **TextBlob not-installed** error — these are the fix-with-why gold (see canvas capture landmines).
2. Add **Code Block #1** (preprocess: tokenize/stem/stopwords) — re-indent the loop body, note/handle the NLTK downloads. Add prints.
3. Add **Code Block #2** (BoW + TF-IDF DataFrames) — depends on CB1 + pandas.
4. **3 additional examples**, each explained (the corrected full-marks bar). Rotate the HomeRelay dataset — text is a natural fit: run the pipeline on real HomeRelay support-ticket text / vendor reviews / property descriptions (label synthetic if pre-launch). One example could show BoW vs TF-IDF on the same ticket corpus so the re-weighting is visible.
5. Comments explain **why not what**. Restart + Run All. Verify 0 errors before submit.

### Quiz (100) — 10 Q, 30 min
- Study the stemming-vs-lemmatization distinction, the pipeline order, BoW's order-blindness, the TF/IDF/TF-IDF formulas + worked numbers, LDA vs NMF, NER categories. Take it himself; verify via AI pre-submit.

### Project 2 (100, 20%) — the real lift, and it's TIME SERIES
- See `assignments/module09-canvas-pages.md` for full task/rubric breakdown. Headlines:
  - Download RealWorld HAR chest-accelerometer data (60 files, 15 subj × 4 activities) — Drive mirror is the practical route.
  - **Task 2 (35 pts): build the exactly-6,480-row feature table** (all D/τ/N/axis combos, PE + complexity via `ordpy.complexity_entropy`). Verify `len(df)==6480`.
  - Tasks 4/5: 12-panel scatter grids, pick optimal D+τ, **justify why** (visual class separation on the H–C plane).
  - **Write the PE + complexity formulas in the notebook** (Coding Consistency free points — see module08-coursera.md for both).
  - Apply Project 1's completeness lessons: justify each choice separately, go one level more granular, affirm methods even while critiquing.

---

## Quiz-likely list (for a practice quiz — mix ~70% Module 9 + ~30% review per the cumulative-quiz rule)
1. Order of the preprocessing pipeline.
2. Stemming vs lemmatization (crude-chop vs context-aware dictionary form).
3. BoW ignores word order/grammar → its key limitation.
4. TF = count/total; the 0.22 worked example.
5. IDF = log(N / n_t); why it down-weights common words.
6. TF-IDF = TF × IDF; the 0.325 worked example.
7. LDA (probabilistic) vs NMF (matrix factorization).
8. NER entity categories.
9. Sentiment analysis is multi-target / aspect-based, not one label per doc.
10. Review (~30%): from Topics to Revisit — e.g. time-series PE/complexity (feeds Project 2), or pandas DataFrame construction (BoW/TF-IDF output as DataFrames).
