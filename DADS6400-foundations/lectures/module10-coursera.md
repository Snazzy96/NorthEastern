# Module 10 (Coursera Part 2, Module 3) — N-grams, Bigrams and Word Correlations

_Captured 2026-07-12 via Chrome MCP. Course: `foundations-for-data-analytics-part-2` (Coursera Module 3 = Canvas Module 10). Light Coursera week: ~7 min video + ~6 min reading._

**TWO graded "Assess Your Learning" assessments — both due Jul 13, 12:59 PM KST:**
- Module 10 Assess Your Learning: **N-Grams and Bigrams** (10 min) — after Lesson 1
- Module 10 Assess Your Learning: **Word Correlations Using PMI** (10 min) — after Lesson 2

**2 lessons, each = a short reading + a short video.** No textbook chapters named in the lesson readings this module.

---

## Lesson 1 — Reading: N-Grams and Bigrams (3 min)

N-grams are fundamental to text analysis; they offer insight into the **sequential nature of language**:
- **Unigrams** (single words) — word frequency analysis
- **Bigrams** (word pairs) — grasp linguistic relationships
- **Trigrams and beyond** — longer-sequence context

Applications: machine translation, speech recognition, predictive text input, sentiment analysis. Reflection prompt: how might recognizing linguistic patterns reshape our interaction with technology?

## Lesson 1 — Video transcript: N-Grams and Bi-Grams (4 min)

- **N-grams = sequences of N items in text data.** Each type serves a unique purpose: unigrams → basic word frequency; bigrams → common word pairs; trigrams+ → context for language modeling. Used in predictive text input, search engines, NLP.
- **Bigrams** = pairs of *consecutive* words; analysis reveals how words connect and flow — "not just about the words we use, it is about their relationship."
- **How n-grams are built (likely quiz fodder):**
  1. **Tokenization** — segment text into individual words (simple whitespace split, or more sophisticated methods handling punctuation/special characters).
  2. **Sliding window approach** — a window of size n glides over the token sequence capturing overlapping (or non-overlapping) n-grams. E.g., a window of size 3 over a sentence generates consecutive triples.
- **Five application areas the video enumerates** (select-all quiz bait):
  1. **Text mining/analysis** — extract patterns and trends from large unstructured text
  2. **Machine translation** — accuracy + fluency, more natural translations
  3. **Speech recognition** — understanding/transcribing spoken language (voice assistants)
  4. **Sentiment analysis** — emotional tone behind a series of words (customer feedback, social media)
  5. **Predictive text input** — faster/more accurate typing predictions

_(Transcript quirk: the auto-transcription says "votes" twice where the speaker means "words"/"tokens.")_

---

## Lesson 2 — Reading: Word Correlation Using PMI (3 min)

**Pointwise Mutual Information (PMI)** quantifies the likelihood of two words appearing together **against their individual probabilities** — reveals word relationships essential for semantic analysis and keyword extraction. Caveats: **sensitive to rare word combinations** and **needs sizable datasets**. Reflection prompt: how to balance PMI's strengths against its limitations?

## Lesson 2 — Video transcript: Word Correlation Using PMI (3 min)

- PMI = statistical measure quantifying the **association between two variables** (in text: two words). Used for keyword extraction, semantic analysis, better language models.
- **Formula (quiz fodder):** PMI = log( P(x,y) / (P(x)·P(y)) ) — "the logarithm of the joint probability of two events divided by the product of their individual probabilities."
- **Interpreting PMI values (the #1 quiz target):**
  - **Positive PMI** → words co-occur MORE than expected by chance; higher = stronger association.
  - **PMI = 0** → co-occurrence exactly as expected if independent (neither more nor less than chance).
  - **Negative PMI** → co-occur LESS than expected by chance (negative association) — but interpretation is tricky; may reflect insufficient data for rare events. **In practice negative PMI is often ignored or clipped to zero.**
- **Rare-event bias (2nd quiz target):** two very rare events can score a high PMI not from meaningful association but simply because both have low probabilities. Practical fix: use PMI with **frequency thresholds** or modified measures.
