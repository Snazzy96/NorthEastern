# MS Data Analytics Engineering — Program Roadmap

**Built for Alex's actual constraints**, not the generic catalog. Online Coursera **DADS** track (the fully-online program, *not* the on-campus IE sections). Working full-time + running HomeRelay + **new baby due ~March–April 2027** + a toddler.

_Last updated: 2026-06-24. This is a living doc — update as offerings/decisions firm up._

---

## Operating principle: AI on the gas, judgment in your head

This is a **data + tools** degree, and in any real DAE job you'll have AI on tap and be *expected* to use it. So leaning fully into AI isn't a crutch — it's practice for the actual work. **Use AI for all the execution** (queries, code, viz, drafts, the grind).

The one thing the coursework must build is the **judgment layer** — the ability to catch when the AI is *confidently wrong*: unjustified scaling, wrong `k`, a silent bad join that drops half your rows, correlation dressed up as cause, data leakage inflating a fake accuracy. The scarce, hireable skill in 2026 isn't *producing* the analysis (AI does that) — it's *knowing when it's lying*. Founder analogy: you delegate execution constantly, but you can only delegate well because you know enough to smell a bad deliverable.

> Project 1 was the template: AI wrote the clustering fine; the *value* was you reasoning through "do we actually need to scale?" and "the elbow says 3, not 4." That reasoning is the whole game.

---

## The degree at a glance

- **32 credits = 8 courses** (4 cr each). Minimum 3.0 GPA.
- **5 core** + **3 electives**.
- ✅ **Done:** DADS 6400 Foundations (Summer 2026).
- **Remaining: 7 courses** — cores 6600, 6700, 7275, 7615 + 3 electives.

---

## Course difficulty map (student-reported)

Hours/week and difficulty from a detailed r/NEU student review of this exact program; "AI-deflatable" / "exam-gated" are our read.

| Course | Req? | Diff | Hrs/wk | Exam-gated? | AI-deflatable? | Notes |
|---|---|---|---|---|---|---|
| 6400 Foundations | Core | 6/10 | ~7 | No | 🟢 | ✅ Done — cruised it |
| **6600** Computation & Viz | Core | **3/10** | **~4** | No | 🟢🟢 | Easiest course; lab/project driven (R) |
| **7275** Data Mining/ML | Core | 5/10 | ~10 | No | 🟢 | Project = majority of grade; builds on M5–7 |
| 7500 Applied NLP | Elective | ~5–6/10 | ~15 | No | 🟢 | Lightest elective — take instead of 7300 |
| GenAI (5250 / 7374) | Elective? | ? | ? | No | 🟢 | Take if it counts — verify |
| 7300 Stat Learning | Elective | 9/10 | ~25 | light quizzes | 🟢 (needs math) | "Advanced math required" |
| **7615** Neural Nets | Core | ~8/10* | ~20–25* | **Yes** (essay midterm+final) | 🟡 | *estimated — required, unavoidable |
| **6700** Data Management | Core | **11/10** | **~35** | **Yes** (final + timed quizzes) | 🟡 (HW/project yes, exam no) | "Hardest by a mile." SQL. Prep SQL early. |
| ~~OR 6205~~ Ops Research | ~~Elective~~ | 10/10 | ~35 | Yes | ❌ | **DROPPED — see below** |
| ~~6750~~ Data Warehousing | Elective | 10/10 | ~40 | No (project/tooling) | 🟢 (tooling = our wheelhouse) | "Grading is batshit insane" but AI-friendly |

_Source: r/NEU "Looking for tips as an incoming Fall 2025 student (MS DAE)" + NEU catalog + course syllabi._

---

## Two things that change the math for us

1. **AI deflates the project/HW/tooling courses hard.** The courses that broke unaided students on *grind and tooling* (6750 especially — its pain was fighting software, not concepts) are exactly where our setup shines. Their real-world hours drop a lot for us.

2. **Exams are very likely NOT hard-proctored in the online program.** Evidence: the program is project-based by design; the detailed student reviewer described intense exams but *never mentioned a proctor, lockdown browser, or the arrange-a-proctor process*; and your own Foundations experience has no lockdown/webcam (the final is an *assignment*). The 2019 COE "arrange-a-human-proctor" policy is for the old on-campus/streaming sections, not this Coursera degree.
   - **Caveat:** no source *positively* confirms "open-book/unproctored," and 6700's "no time to look things up" implies time pressure. **Confirm per-course** (6700, 7615) via the current Canvas syllabus or cohort before betting on it.
   - **If confirmed:** "exam-gated" basically dissolves and AI deflates *everything* — the only real constraint left is **time**.

---

## The elective play: drop OR 6205

You need 3 electives. OR 6205 is the worst of both worlds — exam-gated *and* punishing optimization math — **and it's optional.** Skip it.

**Target electives (all project/HW-driven, none exam-gated):** **7500** (lightest) + **6750** (AI-deflatable tooling) + **(7300 or GenAI)**.
- Verify GenAI (5250/7374) counts; if yes, it likely beats 7300 for pain.

---

## Life-load calendar — the real constraint is *time*

Baby due ~**March–April 2027**.

| Term | Baby / life stage | Capacity |
|---|---|---|
| **Summer 2026** | Finishing 6400 | ✅ done |
| **Fall 2026** (Sep–Dec) | Partner 1st/2nd trimester | 🟢 **Safest window for ~18 months — use it** |
| **Spring 2027** (Jan–Apr) | 3rd trimester → **BIRTH** | 🔴 **Light or pause** |
| **Summer 2027** (May–Aug) | Newborn 1–4 mo | 🔴 **Pause** |
| **Fall 2027** (Sep–Dec) | Baby 6–9 mo + toddler | 🟡 Moderate |
| **Spring 2028** (Jan–Apr) | Baby ~1 yr | 🟡 Moderate |
| **Summer/Fall 2028** | Toddler ×2 | 🟢 Heavier OK |

---

## ✅ AUDIT-CONFIRMED REQUIREMENTS (uAchieve degree audit run 2026-07-12, catalog term Summer 2026)

Alex's binding audit (EN-DAAE-O-MS) settles the requirement structure — this supersedes all earlier reads AND the advisor email of Jul 2026 (whose "core courses including... OR 6205" line was wrong):

- **Core (DAAE-O-C):** 6400 ✅(IP) + 6600, 6700, 7275, **7615**. C-or-better in each. **OR 6205 is NOT core.**
- **Electives (DAAE-O-AR):** "Complete 12 semester hours from: **IE 6750, 7300, 7500, OR 6205**" — a CLOSED list of four. **DADS 5250 GenAI is NOT in the audit's elective list** (course is new; catalog doesn't list it either, but the program office offers it to MSDAE students with a CRN — likely audit lag or petitionable).
- 32 hrs total, 3.0 GPA. Graduation date on file: May-2027 (placeholder).

**⚠️ MAKE-OR-BREAK QUESTION for Alyssa (asked? ☐): does DADS 5250 count toward the 12 elective hours (audit update or substitution petition)?** If NO, the 3rd elective is forced to 7300 or OR 6205 — a second math/exam monster with nowhere good to live.

## Recommended sequence — REVISED 2026-07-12: 3 courses Fall (Alex's call, maxes 2026 reimbursement), finish ~Aug 2027

**Alex's call 2026-07-12:** 3 courses in Fall 2026 → 3+2+2 over 3 terms, done **August 2027** (a semester earlier than the Jun-28 plan). Rationale: max company tuition reimbursement in calendar 2026 + Fall is the safest life window for 18 months. Verify: 12-credit overload approval (full-time = 8cr) + reimbursement plan's calendar-year/billing-date rules.

| Term | Life | Courses | Why |
|---|---|---|---|
| **Fall 2026 🟢** | safe | **6700 (CRN 19249) + 6600 (CRN 19247) + 7275 (CRN 21901)** | All core under every reading — zero requirement risk. SQL monster in the calm window + easiest course + known-quantity project course (builds on fresh M5–7 clustering). Prep SQL this summer. Classes start Sep 9. |
| **Spring 2027 🔴** | birth (~Mar–Apr) | **7500 + 6750** | Both project-based, **no exams** → everything reschedulable around delivery. Cost of the 3-course fall: the 6750 grind moves into the birth term (still no exams). |
| **Summer 2027 🔴** | newborn 1–4mo | **7615 + [GenAI 5250 *if it counts*]** | Exam course in the *predictable* stretch + lightest elective. **If 5250 does NOT count: 7615 + 7300 (≈45+ unaided hrs/wk with a newborn — brutal) OR slide one course to Fall 2027 and finish Dec 2027.** |

Monsters stay one-per-term: 6700 (F26) → 6750 (Sp27) → 7615 (Su27).

### Superseded sequence (2026-06-28, 2+2+2+1, finish ~Dec 2027 — kept for the fallback branch)

| Term | Life | Courses | Why |
|---|---|---|---|
| **Fall 2026 🟢** | safe | **6700 + 6600** | Clear the worst monster (SQL) while life is calm + the easiest course. Prep SQL this summer. |
| **Spring 2027 🔴** | birth (~Mar–Apr) | **7275 + 7500** | Both project-based, **no exams** → reschedulable if baby comes during finals. |
| **Summer 2027 🔴** | newborn 1–4mo | **7615 + GenAI** | Hard exam course (neural nets) in the *predictable* stretch + lightest elective. Two concurrent 14-wk courses — the brutal term. |
| **Fall 2027 🟡** | baby 6–9mo | **6750** (solo finale) | Grind-monster soloed as the 1-class finale; it's the AI-deflatable one. |

**Unavoidable rough spot:** 7615 (essay midterm+final) *must* land on a baby term once pauses are off — parked in newborn summer (a plannable grind) rather than the birth term (an exam colliding with an unpredictable delivery). That's the named cost of the Dec-2027 finish.

**Old pause-protected plan (superseded, kept for reference):** F26 6700+6600 / Sp27 7275 alone or pause / Su27 pause / F27 7500+GenAI / Sp28 7615+elective / Su-F28 6750 solo → finish ~late 2028.

### Hard rules
1. **Never two "monsters" (6700 / 6750 / 7300) in the same term.** (Sequence above honors this — 6700 solo-paired in F26, 6750 solo in finale.)
2. ~~Baby window: zero exam-heavy courses~~ — **OVERRIDDEN by the no-pauses call.** 7615 now lands in newborn summer; accept the grind.
3. **Keep 6700 and 7615 with real lead time** (in case proctored). 6700 is in the safe window; 7615 is the exposed one — prep hard.
4. **Summer is OPTIONAL but Alex is using it** to finish fast (full-time summer = 2 concurrent 14-wk courses; no half-session option for online DAE — see memory `reference_neu_summer_enrollment_rules`).

---

## Verify before registering
- [ ] **Proctoring reality** for 6700 & 7615 — current Canvas syllabus / ask cohort (there's a Fall 2026 WhatsApp group).
- [ ] **Leave-of-absence policy** — can you pause Spring + Summer 2027 without losing your spot? Time-to-degree limit?
- [ ] **Does GenAI (5250 / 7374) count as an elective?**
- [ ] **Coursework option confirmed** (so you skip the 7945 capstone, 10/10).
- [ ] **Offering calendar** — not every course runs every term; the map bends to what's offered.
- [ ] **6400 final grade posts ≥ C** before Fall registration (unlocks 7275 prereq — a formality at your grades).

## Decisions — RESOLVED 2026-06-28
1. ~~Fall 2026 front-load vs gentle~~ → **front-load 6700 + 6600.** ✅
2. ~~Newborn window pause vs light course~~ → **no pause; full load (7615 + GenAI).** ✅ (Alex's risk, accepted.)
3. ~~Pace: ~late 2028 vs gentler~~ → **2/term then 1 finale, finish ~Dec 2027.** ✅

### Still must verify (updated 2026-07-12)
- ✅ ~~Core/elective structure~~ — **CONFIRMED via degree audit 2026-07-12** (see audit section above).
- ✅ ~~Fall 2026 offerings~~ — **CONFIRMED via registration email**: 6600 (19247), 6700 (19249), 7275 (21901), 7615 (21910), 6750 (16782), OR 6205 (17117), 5250 (21899) all offered. Registration OPEN, classes start Sep 9.
- ☐ **DADS 5250 counts toward the 12 elective hours?** ← THE make-or-break question (audit says no today; likely lag/petition). Email Alyssa.
- ☐ **12-credit overload approval** for Fall (full-time = 8cr).
- ☐ **Reimbursement plan mechanics** — calendar-year cap? billed-date vs grade-posted-date? (the whole rationale for 3-in-fall).
- ☐ **Proctoring reality** for 6700 & 7615 (Canvas syllabus / Fall 2026 cohort WhatsApp).
- ☐ **Coursework option confirmed** (skip the 7945 capstone — note IE 7945 IS offered in fall, so the option exists; confirm it's not required).
- ☐ **6400 final grade ≥ C** posts before Fall registration closes (7275 prereq — a formality at his grades).
