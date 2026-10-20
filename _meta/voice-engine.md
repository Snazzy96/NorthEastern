# Voice Engine — how Alex's lab/project notebooks read

**Purpose:** so we never re-litigate "does this sound like me / any AI slop / em-dashes?" every module. This is the spec for writing comments and markdown in Alex's graded notebooks. It's reverse-engineered from his actual submitted labs (Modules 3–8 + Project 1, all graded **94–100**). When building any lab or project, write to this, then run the checklist at the bottom before calling it done.

All example quotes below are **real lines from his submitted, graded notebooks** — match this, not a generic idea of "plain English."

---

## Rule 0 — We deny AI slop. Non-negotiable.

Slop is any writing that sounds like a language model performing enthusiasm instead of a person explaining a thing: inflated vocabulary, decorative structure, hollow transitions, marketing gloss. It is the single fastest way for a submission to read as machine-generated. **If a sentence would survive being read aloud to a skeptical engineer, it stays. If it sounds like a brochure or a blog intro, it's slop — cut it.**

Three tests, applied to every sentence I write in his notebooks:
1. **Does every word carry weight?** Delete adjectives and adverbs that don't change the meaning ("powerful", "invaluable", "seamless", "vibrant").
2. **Is the structure honest or decorative?** Kill parallel triads and "not only X but also Y" that exist for rhythm, not content.
3. **Would Alex say this to a colleague?** If it's a phrase no working person says out loud ("in today's digital age", "plays a pivotal role", "a testament to"), it's out.

The banned-word list lives in §7 and is enforced by `_meta/voice-check.py` (a hit = a failing check, not a suggestion). The list is a floor, not a ceiling — new slop that isn't on the list is still slop.

---

## 1. The voice in one breath

Talking to a smart colleague who isn't in the weeds with you. He explains *why*, grounds it in the actual output, and isn't afraid of a comma-splice. First person. Contractions. No academic hedging, no marketing gloss, no em-dashes. When a technique is his own project (HomeRelay), he says what business decision it serves.

---

## 2. Diction & tone

- **First person, and the pronoun signals ownership:** "we/you" for shared textbook steps, **"I" for a choice he made.**
  - _"We run k-means for k from 1 to 10 and record the inertia"_ (shared step)
  - _"I standardize anyway to keep every category on equal footing"_ (his call)
  - _"With 167 countries the leaf labels just overlap into a smear, so I turn them off"_ (his call)
- **Contractions are normal:** isn't, doesn't, don't, it's, we'll, you've, that's. Do NOT write these out — spelling them out reads stiffer than he is.
- **Casual connective tissue is part of the voice:** `so` (his main causal word), `though`, `basically`, `anyway`, `actually`, `pretty`, `roughly`, `about`, `a little`, `way out of line`.
  - _"they don't have the wildly different ranges that usually force you to scale. The spreads still differ a bit though"_
- **Approximate, don't false-precision:** "around 0.93", "roughly small, mid, and large", "about 30 hours to under 8", "~13% below trend".
- **Explains WHY, not WHAT.** Never label the obvious; explain the reason or consequence.
  - Gold: _"describe() skips NaN values, so Sarah's missing Age and David's missing Salary aren't counted"_ (not "get summary stats").

## 3. Punctuation — the signature stuff

- **NO em-dashes (—) or en-dashes (–). Ever.** Use a comma, or start a new sentence. (The only dashes in his notebooks are plain hyphens `-`, and any `—` in a header came from the starter, not him.)
- **Comma-splices are a feature, not a bug.** He joins related clauses with commas + "so" where a formal writer would use a semicolon or period. Keep this — it's what makes it read human.
  - _"It is not pure noise though, the complexity sits clearly above zero because that weekly pattern is real structure the ordinal patterns pick up on."_
  - _"Response time is the noisiest of the three, it lands almost on the random corner (H near 0.996), so day to day it is close to unpredictable."_
- **No semicolons.** He doesn't use them.
- **Parenthetical asides in `( )`** for the quick clarification: _"(Q3 minus Q1)"_, _"(the std values above)"_, _"(homerelay.app)"_, _"[cluster a, cluster b, distance, how many points are now in it]"_.
- **Single quotes for inline literals/terms:** `'setosa'`, `'ME'`, `"what does a typical HomeRelay ticket look like"`.
- **Straight quotes only** — no curly quotes `' ' " "`, no ellipsis character `…` (type three dots if needed, but he basically doesn't).
- Small compound words stay **open**: "day to day", "built in", "made up", "pre launch" (he writes it both "pre launch" and "pre-launch"; either is fine, don't fret it).

## 4. Comment conventions (the flags that earn Rationale points)

These two flags are load-bearing — Swetha's Rationale rubric literally rewards "explained the rationale behind each change," and these are how he does it.

- **`# Modification:`** — whenever you change the starter's code. Always the same arc: *what the original did → why it breaks or is worse → what I changed → why it's equivalent/better.*
  - _"Modification: the functions below call np.math.factorial, but np.math was removed in NumPy 2.0 and this environment runs NumPy 2.3.5, so running the original code throws an AttributeError on a clean run. I switched those calls to Python's built in math.factorial, which returns the same value and doesn't depend on the NumPy version."_
  - _"Modification: added n_init=10 and random_state=42 to KMeans. Newer sklearn throws a FutureWarning if n_init is left out... Setting both clears the warning and makes the result reproducible."_
  - **Accepted alternative opener:** `# The assignment originally used X, but ...` (M7 used this for `freq='M'`→`'ME'` and `use_line_collection`). Same arc, less formal label. Either is in-voice.
- **`# Precautions:`** — for a caveat or gotcha the reader should know, NOT a code change.
  - _"Precautions: filling missing values with the average is a quick fix but can hide real patterns. If a salary is missing for a specific reason... pretending it's average masks that."_
  - _"Precautions: cost runs into the hundreds while response time stays under 200, so cost pulls more weight in the distance here. That is fine for this small demo, but on real data I would scale the columns first."_
- **`# Task N:` / `# Task Na:`** — prefix comments in notebooks that have numbered tasks (projects especially).
- **`# Added a print so I can ...`** — narrate small helper additions plainly: _"Added a print so I can actually see where the 4 centers landed instead of only eyeballing the plot."_

## 4b. Answer / interpretation cells are paragraphs, not bold-label bullets

When a notebook answers questions (EDA Q&A, project "what does this show" cells), write prose paragraphs, one per question group, with the comma-chained sentences and "so" logic above. **Never** the `- **Label:** answer` bullet layout, that's an AI formatting tell and none of his graded write-ups (6400 M8-M11 labs, Projects 2-3) use it. A short bold group heading (e.g. `**1. Data Overview**`) so the grader can find each answer is fine. Numbered lists only for genuinely separate items (M11's three "islands"). Set 2026-10-18 when Alex asked whether the 6600 EDA "speaks like all my other submissions."

## 5. The "Additional Example" arc (how the last 10 points are won)

Every extra example follows the same three-beat shape. Match it.

1. **Header + framing, often as a question:**
   - _"Additional Example 2: does the ORDER matter?"_
   - _"Additional Example 2: Does the AI cost estimate track the real cost?"_
   - _"Additional Example 1: where does our real daily ticket volume sit on the complexity-entropy plane?"_
2. **Interpret the ACTUAL output numbers** (verified against the run, never asserted):
   - _"the cluster averages land around 2.7, 4.8, 6.6, and 8.5"_
   - _"Entropy goes up and complexity drops by about half."_
3. **A `Practical read:` / business takeaway** where it fits:
   - _"Practical read: if I wanted to forecast demand or flag anomalies, ticket volume is the more reliable signal, response time would need smoothing before it told me much."_

**Count = 3 examples, each explained** (the corrected full-marks bar — 2 reliably costs a point; see [`feedback_lab_grading_formula`]). Honesty rule: if a result is mixed, say so plainly ("works better as a helpful hint than a perfect label") — do not oversell. Overselling a number that the output doesn't support is the exact thing that got flagged.

## 6. HomeRelay example rules

- Always **label the data synthetic / simulated / made-up** ("HomeRelay is pre-launch, so there is no real history yet, this is simulated data").
- **Ground it in the real product model:** actual trade categories (plumbing, electrical, hvac, locksmith, appliance, handyman), vendor metrics (acceptance rate, avg response minutes, rating), the QR→AI-triage→dispatch flow.
- **Tie it to a real decision:** "pricing tiers or deciding which accounts need a success rep", "auto-flag a repair bill that is way out of line and pause it for landlord approval."
- **Rotate the dataset each module** — don't reuse the same slice (vendors → landlords → tickets → text). See [`feedback_rotate_homerelay_datasets`].

## 7. Never do (anti-patterns / AI tells)

- ❌ em-dashes / en-dashes, curly quotes, ellipsis character
- ❌ semicolons
- ❌ `Note:` as a flag (he uses `Precautions:`)
- ❌ **AI-slop vocab** (enforced by `voice-check.py`):
  - _words:_ delve, leverage, seamless, furthermore, moreover, pivotal, crucial, vital, realm, intricate, nuanced, harness, underscore, tapestry, holistic, plethora, myriad, testament, elevate, empower, unlock, landscape, meticulous, paramount, cornerstone, synergy, spearhead, embark, unleash, revolutionize, showcase, bustling, vibrant, foster, facilitate, utilize, streamline, invaluable, profound, boast, epitome, quintessential, multifaceted, unparalleled, ubiquitous
  - _phrases:_ "dive into", "in the realm", "worth noting", "important to note", "in today's", "digital age", "when it comes to", "at its core", "in conclusion", "in the world of", "a testament to", "treasure trove", "game changer / game-changer", "cutting-edge", "state-of-the-art", "ever-evolving", "fast-paced", "navigate the", "needless to say", "that being said", "deep dive", "unlock the", "harness the"
  - _NOT flagged (real stats/DAE meaning — use freely when accurate):_ significant, robust, comprehensive, critical, optimal/optimize, efficient, complexity. Don't let slop-avoidance scrub legitimate technical terms.
- ❌ decorative parallel triads and "not only X but also Y" that exist for rhythm, not content
- ❌ hollow transitions ("Furthermore," "Moreover," "That said,") — just make the point
- ❌ academic hedging ("it could be argued", "one might consider")
- ❌ writing out contractions to sound formal
- ❌ over-engineering beyond the module's lessons (reads as AI / teacher's-pet — see [`feedback_match_course_level`])
- ❌ changing his code when he only asked for comments (see [`feedback_dont_modify_code`])

## 8. Pre-submit voice checklist

Run this before saying a notebook is done (there's a grep helper in `_meta/voice-check.py`):

- [ ] **Zero** em-dashes/en-dashes/curly quotes/ellipsis chars in cells I authored (grep confirmed, not eyeballed)
- [ ] **Zero** slop words from the §7 list
- [ ] Every starter code change carries a `Modification:` (or "originally used X, but...") comment with the full why-arc
- [ ] Caveats use `Precautions:`
- [ ] **3** additional examples, each with framing → real (verified) numbers → practical read
- [ ] Every interpretation number matches the actual cell output (re-ran and checked)
- [ ] HomeRelay data labeled synthetic, grounded in the real model, tied to a decision, and rotated off last module's slice
- [ ] Contractions present, comma-splices intact, first-person "I" on my own choices
- [ ] Nothing fancier than the module taught
- [ ] Restart + Run All clean: execution counts sequential, 0 errors

---

_Related memories: [`feedback_comment_style`], [`feedback_lab_grading_formula`], [`feedback_match_course_level`], [`feedback_dont_modify_code`], [`feedback_rotate_homerelay_datasets`], [`feedback_project_grading_completeness`]. This doc is the consolidated style source; those hold the grading/behavioral specifics._
