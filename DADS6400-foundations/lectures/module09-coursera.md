# Module 9 (Coursera Part 2, Week 2) — Text Analysis

_Captured 2026-07-05 via Chrome MCP. Course: `foundations-for-data-analytics-part-2` (Coursera Module 2 = Canvas Module 9). Coursera Part 2 maps: Module 1 = Canvas 8 (Time Series II), **Module 2 = Canvas 9 (Text Analysis)**, then 10 N-grams, 11 Networks, 12–14 Probability._

**Coursera load: ~23 min video + ~36 min reading. THREE graded "Assess Your Learning" assessments — all due Jul 6, 12:59 PM KST:**
- Module 9 Assess Your Learning: **Text Processing Basics** (20 min) — after Lesson 2
- Module 9 Assess Your Learning: **BoW and TF-IDF** (20 min) — after Lesson 4
- Module 9 Assess Your Learning: **Text Analysis Techniques** (15 min) — after Lesson 5

**5 lessons, each = a short reading + a video.** Readings for Lessons 2/4/5 also point at textbook chapters (Applied Text Analysis with Python, Ch 3 / 4 / 12 — access via syllabus).

---

## Lesson 1 — Reading: Text Processing (3 min)

Text analysis transforms unstructured text into structured data for insight. Commonly used methods:
- **Sentiment analysis** — emotional tone behind text (customer feedback, public opinion).
- **Topic modeling** — underlying themes in large text volumes (research, content strategy).
- **Keyword extraction** — most impactful words/phrases.
- **Text classification** — categorize text into predefined groups.
- **Trend analysis** — how text-based trends evolve over time (sentiment/market shifts).

**NLP (Natural Language Processing)** drives sentiment analysis, translation, chatbots, and summarization. **Preprocessing** (the essential first step): data cleaning, tokenization, removing stop words, stemming/lemmatization, normalization → ensures text quality for accurate analysis.

## Lesson 1 — Video transcript: Text Processing (4 min)

Text analysis = transforming unstructured text into structured data to extract insight. The common methods:
- **Sentiment analysis** — gauge emotional tone (customer feedback, public opinion).
- **Topic modeling** — uncover underlying themes in large text volumes (academic research, content strategy).
- **Keyword extraction** — identify/focus on the most impactful words or phrases.
- **Text classification** — categorize text into predefined groups (efficient data organization).
- **Trend analysis** — reveal how text-based trends evolve over time (public sentiment, market shifts).

**NLP** is at the heart of how machines understand, interpret, and generate human language. It powers sentiment analysis, language translation, chatbots/virtual assistants, and text summarization (distilling large text into concise summaries).

**Preprocessing pipeline** (the vital stage-setter — likely quiz fodder, in order):
1. **Data cleaning** — remove irrelevant characters, symbols, formatting; remove special characters that distort meaning; eliminate unnecessary whitespace/tabs; correct typos/misspellings.
2. **Tokenization** — break text into individual words or phrases.
3. **Removing stop words** — common words that don't add significant value.
4. **Stemming and lemmatization** — reduce words to base/root form for consistency.
5. **Normalization** — convert to a standard format (e.g. lowercasing) to avoid discrepancies from textual variations.

Effective preprocessing = the key to accurate, efficient text analysis; it "primes" the data for deeper analytical techniques.

---

## Lesson 2 — Reading: Text Processing Basics: Tokenization and Stemming (26 min)

_On-page intro (~1 min) + **Chapter 3 from Applied Text Analysis with Python (~25 min)** — the textbook chapter is the bulk of the "26 minutes." Not captured verbatim here; access via syllabus (O'Reilly)._

Intro: this lesson explores text preprocessing — the groundwork for meaningful insight. Covers **tokenization** (dissecting text into manageable units) and the **nuance between stemming and lemmatization** (two processes that simplify word variations for consistent, contextually accurate analysis). Reflection prompt: how do tokenization, stemming, and lemmatization collectively enhance efficiency and accuracy of text analysis?

## Lesson 2 — Video transcript: Tokenization and Stemming (2 min)

- **Tokenization** — breaking a body of text into smaller units (tokens), typically words or phrases. Simplifies complex text into manageable pieces so algorithms can process it. A foundational step: turns unstructured text into a structured form.
- **Stemming** — reduce words to their base/root form. Example: *connection, connecting, connected, connections* all reduce to the stem **connect**. Reduces complexity and variability; crude (chops word endings).
- **Lemmatization** — convert words to their **dictionary base form (the lemma)**. Unlike stemming (which crudely chops endings), lemmatization **understands context** and does morphological analysis. Example: *running, ran, runs* → **run**. More precise and contextually appropriate than stemming → higher accuracy.

> **Quiz trap (classic):** stemming = crude suffix-chopping, output may not be a real word (e.g. "studi"); lemmatization = context-aware, output is a valid dictionary word. This distinction is exactly what a quiz question will hinge on.

---

## Lesson 3 — Reading: Bag of Words (BoW) (1 min)

The **bag-of-words (BoW)** model — a foundational text-analysis technique. Represents text by **counting word frequencies**, giving a simplified numerical representation that ML algorithms can interpret. Applications: document classification, sentiment analysis, information retrieval, spam detection.

## Lesson 3 — Video transcript: Bag of Words (BoW) (1 min)

BoW simplifies text into a "bag" of individual words/tokens and **counts the frequency of each word, disregarding grammar and word order**. Example: "Text analysis with bag-of-words" → a set of tokens with counts (text, analysis, is, with, bag, of, words — each occurring once). Transforms text into numerical data ML algorithms can process.

Applications:
- **Document classification** — categorize texts by the frequency of words they contain.
- **Sentiment analysis** — presence/frequency of certain words indicates sentiment.
- **Information retrieval** — indexing words in documents for search-engine algorithms.
- **Spam detection** — recognize commonly-used words in spam content.

> **Key limitation (quiz):** BoW ignores word **order and grammar/context** — "dog bites man" and "man bites dog" are identical bags. This is the standard critique that motivates n-grams (Module 10).

---

## Lesson 4 — Reading: TF-IDF and Word Embeddings (3 min)

_On-page intro + **Chapter 4 from Applied Text Analysis with Python** (access via syllabus)._

Covers **Term Frequency (TF)**, **Inverse Document Frequency (IDF)**, and their combination **TF-IDF**. TF measures word frequency within a document (useful for keyword extraction) but has limitations → IDF evaluates word **rarity across a document corpus** → TF-IDF integrates both to discern **word importance across documents**.

## Lesson 4 — Video transcript: TF-IDF and Word Embeddings (9 min)

⚠️ **Note:** despite the title, the transcript covers **only TF, IDF, and TF-IDF** — it does NOT actually explain word embeddings. If the quiz asks about word embeddings, that content is in the textbook (Ch 4), not this video.

**Term Frequency (TF)** — how frequently a term appears in a document.
- Worked example: *"The cat sat on the mat. The cat is happy"* → "cat" appears **twice** in a **9-word** document → **TF = 2/9 = 0.22**.
- Used in keyword extraction and topic modeling.
- **Limitations of TF:** (1) no contextual understanding — can't tell apart different meanings of the same word; (2) tends to over-weight common words (stop words) → needs preprocessing to filter them; (3) ignores relationships/co-occurrences between words; (4) sensitive to noise (spelling errors, word-form variations) → data cleaning is crucial.

**Inverse Document Frequency (IDF)** — significance of words **across a corpus**. Down-weights the most common words, up-weights the rarest.
- **Formula: IDF = log(total number of documents / number of documents containing the term).**
- **Limitations of IDF:** ignores context/semantic meaning; less effective for short documents; unsuitable for real-time analysis (needs the whole corpus, bad for dynamic/growing document sets); may under-discriminate when a common term is still significant in a context; vulnerable to extremely rare terms.

**TF-IDF** = TF × IDF — identifies important words within a document, accounting for commonness/rarity across the corpus.
- Worked example: for "the quick brown fox", TF(fox) = 0.25, IDF(fox) = 1.3 → **TF-IDF = 0.25 × 1.3 = 0.325**.
- Strengths: (1) measures a word's relevance within a document (great for keyword extraction / central themes); (2) mitigates the common-word problem by assigning them lower scores; (3) versatile — document classification, clustering, information retrieval, at small or web scale.
- Applications: search engine optimization, document clustering, information retrieval.

> **The three formulas to have on the cheat sheet (Project 2 also demands formulas be written in the notebook — though for PE/complexity, not TF-IDF):**
> - TF = (count of term in doc) / (total terms in doc)
> - IDF = log(N / n_t)  where N = total docs, n_t = docs containing the term
> - TF-IDF = TF × IDF

---

## Lesson 5 — Reading: Text Analysis Techniques (3 min)

_On-page intro + **Chapter 12 from Applied Text Analysis with Python** (access via syllabus)._

Sentiment analysis categorizes sentiments as positive/negative/neutral — a pulse on public perception across business and media. Also introduces **topic modeling** and **Named Entity Recognition (NER)**.

## Lesson 5 — Video transcript: Text Analysis Techniques (4 min)

**Sentiment analysis** — computational identification and categorization of opinions in text: determine the writer's attitude (positive/negative/neutral) or the overall emotional tone. Applications: customer feedback, social-media monitoring, brand reputation, market research.
- **Nuance example:** *"I absolutely love the new features of this product, but the customer service was disappointing"* → sentiment tools identify **positive** toward the features AND **negative** toward customer service. Goes beyond a single positive/negative label → identifies strengths and areas for improvement.

**Topic modeling** — algorithms that identify topics prevalent across a collection of documents:
- **LDA (Latent Dirichlet Allocation)** — a **generative probabilistic model**; assumes each document is a mixture of a limited set of topics, and each topic is a mixture of words. Reveals hidden patterns/structures in large text collections.
- **NMF (Non-negative Matrix Factorization)** — a **linear-algebraic model**; decomposes a large text corpus into topics based on word frequency (like factoring a large matrix into smaller matrices).
- Applications: content recommendation, trend analysis, document classification.

**Named Entity Recognition (NER)** — identify and classify **named entities** in text into predefined categories: person names, organizations, locations, plus time expressions, quantities, monetary values. Passes through large unstructured data to extract categorizable info. Applications: chatbots (understand user queries), media/news content aggregation and classification, knowledge extraction (structured info from unstructured data).

> **Quiz likely:** LDA = probabilistic/generative vs NMF = linear-algebra/matrix-factoring; NER category types; sentiment can be multi-target (aspect-based), not just one label per document.

---

_End of Module 9 Coursera capture. See `assignments/module09-canvas-pages.md` for the Lab (2 code blocks + landmines), Project 2, and Module Flow; `readings/module-09-introduction-to-text-analysis/` for the teaching outline._
