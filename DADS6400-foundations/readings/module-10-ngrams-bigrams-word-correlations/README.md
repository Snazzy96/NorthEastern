# Module 10 — N-grams, Bigrams, and Word Correlations (teaching outline)

_Prep session 2026-07-12. Materials captured via Chrome MCP. Due Sun Jul 12 (**grace Jul 15**). Standard week: Lab (100) + Quiz (90, 9 Q). No project._

## What this module actually is

The second stop in the text-analysis arc (9 text basics → **10 n-grams/PMI** → 11 networks). Module 9 treated a document as a bag of independent words; Module 10 fixes the bag's blind spot: **word order and word association**. Two ideas only:
1. **N-grams** — sequences of N consecutive words (unigram/bigram/trigram). Captures which words follow which.
2. **PMI (pointwise mutual information)** — a score for whether two words appear together *more than chance predicts*. Captures which words belong together.

That's the whole module. Lightest content week since Module 6.

## Source map
- **Coursera** (2 lessons + 2 graded assessments due Jul 13, 12:59 PM KST): `lectures/module10-coursera.md`
- **Canvas** (Flow, Lab w/ 2 code blocks, Quiz): `assignments/module10-canvas-pages.md`
- **Starter:** `Module10.ipynb` (Canvas file 41202332) — in the DAE working folder. Tiny: 2 code cells (unigrams+bigrams, trigrams demo on one sentence).

---

## The concepts (the mental model)

### N-grams
- **N-gram = a sequence of N consecutive items (words) in text.** Unigram = 1 word (frequency analysis), bigram = consecutive pair (word relationships), trigram+ = longer context (language modeling).
- **Built in 2 steps:** tokenize → **sliding window** of size N glides over the tokens producing each consecutive N-tuple. From "the cat sat on the mat": bigrams = (the,cat), (cat,sat), (sat,on), (on,the), (the,mat).
- A sentence with T tokens yields **T−N+1** n-grams (the window can't hang off the end). Handy sanity check for the lab prints.
- **Why they matter (the 5 applications the video lists):** text mining, machine translation, speech recognition, sentiment analysis, predictive text input.

### PMI
- **Question PMI answers:** do these two words co-occur because they *belong together*, or just because both are common?
- **Formula:** `PMI(x,y) = log2( P(x,y) / (P(x)·P(y)) )` — joint probability over the product of individual probabilities.
- **Interpretation (the #1 quiz target):**
  - **PMI > 0** → co-occur MORE than chance (association; higher = stronger)
  - **PMI = 0** → exactly as often as independence predicts
  - **PMI < 0** → co-occur LESS than chance (negative association; often ignored/clipped to zero in practice)
- **The rare-word trap (the #2 quiz target):** two very rare words that co-occur once can get a huge PMI purely because their individual probabilities are tiny. Practical fix: frequency thresholds or modified measures.

### PM analogy (for intuition)
BoW (Module 9) is a pivot table of word counts — it tells you "water" appears 12 times but not what came before or after. Bigrams are like a two-column lookup of "this word, then that word" — now "water leak" and "water bill" are different signals instead of two hits on "water". PMI is the lift metric from market-basket analysis: "customers who buy X also buy Y" — except it's "documents that say *unit* also say *tenant*", corrected for how common each word is on its own. High PMI = genuinely associated pair, not just two popular words bumping into each other.

---

## Deliverable game plan

### Lab (100) — `Houston.Module 10 Lab.ipynb`
1. Run starter Module10.ipynb (2 demo cells). **Both use `nltk.download('punkt')` → the punkt_tab break on nltk 3.9.2** (proven empirically in M9) — the fix-with-why gold. Also note the starter shadows the imported name (`bigrams = list(bigrams(tokens))` — reassigns the nltk function to a list; harmless once, breaks if the cell re-runs → a genuine Precautions comment).
2. Add **Code Block #1** (bigram FreqDist on the FIFA World Cup text) — add punkt_tab, prints.
3. Add **Code Block #2** (PMI via ConditionalFreqDist) — **re-indent** (Canvas stripped the `def` and `for` bodies), prints. Consider sorting the PMI output so the top pairs are readable — a defensible add if commented.
4. **3 additional examples** on HomeRelay text data (rotate the dataset — M9 used maintenance tickets; candidates: vendor review snippets, landlord message threads, listing descriptions — all synthetic, labeled as such). Natural fits: (a) top bigrams in ticket text ("water leak", "no heat" — bigrams catch what unigrams miss), (b) PMI to find genuinely-associated word pairs vs just-frequent words, (c) the rare-pair PMI trap demonstrated on purpose with a frequency threshold fixing it.
5. Voice Engine pass + `voice-check.py`. Restart + Run All, 0 errors, rename, submit.

### Quiz (90) — 9 Q, 30 min, available until Jul 15
- Study: n-gram definitions by N, sliding window, T−N+1 count, the 5 applications, PMI formula, PMI sign interpretation, rare-word bias + thresholds. Take himself; verify via AI pre-submit.

---

## Quiz-likely list (for a practice quiz — ~70% M10 + ~30% review)
1. Definition: what is an n-gram / bigram / unigram / trigram.
2. Bigrams = pairs of **consecutive** words (not any co-occurring pair — that's Module 11's KCN).
3. The sliding-window construction; how many bigrams from an N-token sentence.
4. Which NLTK pieces do what: `word_tokenize`, `bigrams`, `FreqDist`, `ConditionalFreqDist`.
5. PMI formula (log of joint over product of marginals).
6. PMI > 0 / = 0 / < 0 interpretation.
7. Negative PMI handling in practice (ignored/clipped to zero).
8. PMI's rare-word bias and the frequency-threshold fix.
9. Applications of n-grams (select-all: translation, speech recognition, predictive text, sentiment, text mining).
10. Review (~30%): M9 stemming vs lemmatization, TF-IDF formula, BoW order-blindness (bigrams are the FIX for BoW's blindness — good linking question).
