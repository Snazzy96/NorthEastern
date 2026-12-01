# MS Data Analytics Engineering — Program Roadmap

**Built for Alex's actual constraints**, not the generic catalog. Online Coursera **DADS** track (the fully-online program, *not* the on-campus IE sections). Working full-time + running HomeRelay + **new baby due ~March–April 2027** + a toddler.

_Last updated: 2026-07-16 (Plan Tracker course list resolved the 6205/7615 + 5250 questions). This is a living doc — update as offerings/decisions firm up._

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
- **Remaining: 7 courses** — cores 6600, 6700, 7275, **OR 6205** (cohort rule, see Plan Tracker section) + 3 electives.

---

## Course difficulty map (student-reported)

Hours/week and difficulty from a detailed r/NEU student review of this exact program; "AI-deflatable" / "exam-gated" are our read.

| Course | Req? | Diff | Hrs/wk | Exam-gated? | AI-deflatable? | Notes |
|---|---|---|---|---|---|---|
| 6400 Foundations | Core | 6/10 | ~7 | No | 🟢 | ✅ Done — cruised it |
| **6600** Computation & Viz | Core | **3/10** | **~4** | **No — ZERO exams (syllabus 2026-07-16)** | 🟢🟢 | Labs 60% + EDA 25% + quizzes 10% — our lab formula ×10 |
| **7275** Data Mining/ML | Core | 5/10 | ~10 | No | 🟢 | Project = majority of grade; builds on M5–7 |
| 7500 Applied NLP | Elective | ~5–6/10 | ~15 | No | 🟢 | Lightest elective — TAKE |
| 5250 GenAI in Practice | Elective | ? | ? | No | 🟢🟢 | Prompt eng/RAG/agents = our literal day job — TAKE |
| 7374/7650 Deep Gen Models | Elective | ? | ? | No (lab sequence) | 🟢 | Transformers/GANs/diffusion, structured labs — TAKE |
| **OR 6205** Ops Research | **Core (cohort rule)** | 10/10 | ~35 | **Yes — exams 75%!** (5% wk5 + **45% wk9** + 25% final) | ❌ | **UNAVOIDABLE — the one monster. Fall/Spring only. Group HW. Hillier&Lieberman 11e free via NEU lib. Prep: linear algebra + simplex, summer 2027.** |
| **6700** Data Management | Core | **11/10** | **~35** | **Yes — but exams only 35%** (MT 15% wk8 + final 20% wk14) | 🟡→🟢 (65% is HW/quiz/project) | "Hardest by a mile." SQL. Prep SQL early. Coursera cert gate like 6400. |
| ~~7615~~ Neural Nets | ~~Core~~ Elective | ~8/10* | ~20–25* | Yes (essay midterm+final) | 🟡 | **DROPPED — elective for Alex's cohort, better options exist** |
| ~~7300~~ Stat Learning | — | 9/10 | ~25 | light quizzes | 🟢 (needs math) | **Not even in the Plan Tracker elective list — moot** |
| ~~6750~~ Data Warehousing | Elective | 10/10 | ~40 | No (project/tooling) | 🟢 | **DROPPED — 3 better electives exist. Fall-only, prereq 6700.** |
| ~~7945~~ Master's Project | Elective | 10/10 | ? | No | 🟡 (team/industry) | Confirmed optional — skip (team schedule ≠ KST async life) |

_Source: r/NEU "Looking for tips as an incoming Fall 2025 student (MS DAE)" + NEU catalog + course syllabi._

---

## Two things that change the math for us

1. **AI deflates the project/HW/tooling courses hard.** The courses that broke unaided students on *grind and tooling* (6750 especially — its pain was fighting software, not concepts) are exactly where our setup shines. Their real-world hours drop a lot for us.

2. **Exams are very likely NOT hard-proctored in the online program — now with syllabus evidence (2026-07-16):** the 6600/6700/6205 syllabi list Course Tools = Canvas + Zoom only, and privacy statements cover H5P/Canvas/Panopto — **no proctoring vendor (Respondus/Examity/Honorlock) anywhere.** A remote-proctored exam would require the tool to appear there. Plus: project-based program design, no proctor mention in student reviews, and 6400's final is an assignment.
   - **Residual check:** ask the Fall 2026 cohort WhatsApp what 6700's midterm actually looked like (timed Canvas quiz vs anything else). See `_meta/syllabi-intel-2026-07-16.md` for the full read.

---

## The elective play — REWRITTEN 2026-07-16: drop 7615, take the three AI courses

OR 6205 can't be dropped (core for Alex's cohort — see Plan Tracker section). But the elective side got *much* better than feared:

**Target electives (all project/lab-driven, no exams, squarely in our AI wheelhouse):** **7500 NLP + 5250 GenAI + 7374/7650 Deep Gen Models.**
- This drops 7615 (~8/10, essay exams), 6750 (~40 hr/wk grind), 7300 (not even in the pool), and 7945 (team capstone) all at once.
- These three also stack directly onto DADS6400's Modules 9–11 (text analysis / n-grams / NLP foundations) and Alex's actual career thesis (AI orchestration is the skill).
- Net trade vs the old plan: swap 7615-as-core for 6205-as-core (worse — 6205 is harder and not AI-deflatable), but the elective slate goes from "7500 + 6750-grind + maybe-7300" to three light AI courses (much better). Overall: fewer total pain-hours, one concentrated monster instead of several medium ones.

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

~~**⚠️ MAKE-OR-BREAK QUESTION for Alyssa: does DADS 5250 count toward the 12 elective hours?**~~ ✅ **RESOLVED 2026-07-16 — YES, per the Plan Tracker course list** (see below). This whole audit section is now known to be the Fall-2026+ cohort's rules — kept for the record.

## ⚠️ ALYSSA'S REPLY 2026-07-15 — three plan-changing facts, one dodge

1. **8-credit cap for Fall 2026 — the 3-course fall is DEAD.** 12 credits only possible in a *future* term after completing 8 credits at **3.5+ GPA**, approved by the Academic Director.
2. **She says the degree audit is "not updated/accurate" for Online MSDAE and to use the program's Academic Plan Tracker instead — and doubles down: "OR 6205 is indeed a core course, IE 7615 is an elective."** ✅ **RESOLVED 2026-07-16 — she was right, it's cohort-based** (6205 core for Summer-2026-or-prior starters; audit/catalog show Fall-2026+ rules). See the Plan Tracker section below.
3. **Syllabi ARE available pre-registration:** https://northeastern.sharepoint.com/sites/NUOnlineSyllabi (NU credentials). → Pull 6700/6600/7275 workload + exam/proctoring detail — **and now OR 6205's** (the one course where proctoring reality matters most).
4. Masters Project (7945) confirmed optional. ~~She skipped the DADS 5250 elective question~~ ✅ **RESOLVED 2026-07-16 — 5250 is in the Plan Tracker elective list.**

## ✅ PLAN TRACKER COURSE LIST (obtained 2026-07-16) — resolves the 6205/7615 dispute AND the 5250 question

Alex pulled the program's course list (the Academic Plan Tracker Alyssa pointed to). The requirements are **cohort-based**, which is why the audit and Alyssa contradicted each other — both were "right" for different cohorts:

- **OR 6205:** "Additional Degree Core Class if started **Summer 2026 or prior** (must take), Elective for Fall 2026 or after." → **Alex started Summer 2026 → 6205 IS CORE for him.** Alyssa was right; the uAchieve audit + public catalog show the Fall-2026+ rules.
- **IE 7615:** "Additional Degree Core Class if started Fall 2026 or after, **Elective for Summer 2026 or before**." → elective for Alex → **droppable.**
- **Electives — "select three in total" from:** IE 6750, IE 7500/DADS 7500 (NLP), IE 7374/DADS 7650 (Deep Gen Models), IE 7945 (Master's Project), **DADS 5250 (GenAI)**, + 7615. → **5250 COUNTS.** The audit's closed list of four (incl. 7300) is stale for this cohort.
- **Offering constraints that shape the sequence:** OR 6205 = **Fall/Spring only** (no summer). 6750 = Fall only (prereq 6700). 7500 = Summer 2026 / **Spring 2027** / TBD. 7374/7650 = Summer 2026 / Spring 2027 / **Summer 2027**. 5250 = Fall 2026 / **Summer 2027** / TBD. 7945 = ad hoc.
- 7945 Master's Project confirmed optional (Alyssa 2026-07-15) and not needed — coursework option is real.

**Residual check (low risk, one email):** confirm with Alyssa/Academic Director in writing that this list is the binding requirement set for a Summer 2026 starter — i.e., 6205 core / 7615 elective / 5250-7650-7500-eligible. Also worth ONE question: **can a student opt into the Fall 2026 catalog requirements?** (If yes: 7615 becomes core *instead of* 6205 — 7615 is the milder monster [~20–25 hr essay exams vs 6205's ~35 hr math exams, and partially AI-deflatable]. Probably not allowed, but it's a free question with real upside.)

## Sequence — REVISED 2026-07-16: 2+2+2+1, finish Dec 2027, 6205 solo'd in the finale

Fall registration NOW (unchanged): **6700 (CRN 19249) + 6600 (CRN 19247)** — core under every version of reality, 8-credit cap honored.

| Term | Life | Courses | Why |
|---|---|---|---|
| **Fall 2026 🟢** | safe | **6700 + 6600** | SQL monster in the calm window + easiest course. Prep SQL this summer. Classes start Sep 9. |
| **Spring 2027 🔴** | birth (~Mar–Apr) | **7275 + 7500 NLP** | Both project-based, **no exams** → everything reschedulable around delivery. 7275 builds on fresh M5–7 clustering; 7500 builds on M9–11 text analysis. |
| **Summer 2027 🔴** | newborn 1–4mo | **5250 GenAI + 7650 Deep Gen Models** | Both offered Su27, both lab/project (no exams), both our literal wheelhouse — the lightest possible full-time newborn term. |
| **Fall 2027 🟡** | baby 6–9mo | **OR 6205 — SOLO finale** | The one true monster gets a whole term to itself, max lead time to prep, baby on a schedule by then. Fall/Spring-only offering fits. Done **Dec 2027**. |

**Why this beats every previous shape:** zero exam courses in the birth + newborn terms (old plan had 7615's essay exams in newborn summer); one monster per term everywhere; the finale solo slot goes to the hardest, least-AI-deflatable course instead of 6750's busywork; finish date unchanged (Dec 2027).

**Fallbacks:** if 7500 doesn't run Spring 2027 → swap in 7650 (Sp27 confirmed) and push 7500/5250 to a later TBD term or take 7615 as the 3rd elective. If a spring-2027 birth term with 2 courses proves too much → drop to 7275 solo, push 7500 into Summer 2027 alongside 5250 (3 courses needs the 3.5-GPA overload approval) or slide the finish to Spring 2028.

### Superseded 2026-07-12 plan (3-course fall, Aug 2027 finish) — killed by the 8-credit cap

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

### Still must verify (updated 2026-07-16)
- ✅ ~~Core/elective structure~~ — **CONFIRMED 2026-07-16 via Plan Tracker course list, cohort-based** (6205 core / 7615 elective for Summer-2026 starters). Supersedes the stale audit. Get one written confirmation from Alyssa/Academic Director.
- ✅ ~~Fall 2026 offerings~~ — **CONFIRMED via registration email**: 6600 (19247), 6700 (19249), 7275 (21901), 7615 (21910), 6750 (16782), OR 6205 (17117), 5250 (21899) all offered. Registration OPEN, classes start Sep 9.
- ✅ ~~DADS 5250 counts as elective?~~ — **YES, per Plan Tracker list 2026-07-16.**
- ✅ ~~Coursework option / 7945 optional~~ — **CONFIRMED by Alyssa 2026-07-15.**
- ~~12-credit overload approval for Fall~~ — **DEAD (8cr cap, Alyssa 2026-07-15).** Reimbursement mechanics now moot for 2026; still worth knowing the calendar-year cap for 2027 planning.
- ✅ **REGISTERED: 6700 (19249) + 6600 (19247) — DONE 2026-07-20.** Both show status "Registered" in Banner (term 202710 = Fall 2026), 8 credits total. Fall 2026 enrollment complete.
- ☐ **Written confirmation** that the Plan Tracker list binds Summer-2026 starters (6205 core / 7615 elective / 5250-7500-7650 eligible) + the free question: **can he opt into Fall-2026 catalog requirements instead?** (would swap 6205→7615 as core).
- ✅ ~~Pull syllabi from SharePoint~~ — **READ 2026-07-16** (6700/6600/6205; no syllabus exists yet for 7275/7500/5250/7650). Full findings: `_meta/syllabi-intel-2026-07-16.md`. Headlines: 6600 ZERO exams (labs 60%); 6700 exams only 35%; 6205 exams 75% (45% midterm wk9!). PDFs not yet downloaded to archive.
- ◐ **Proctoring** — syllabi list NO proctoring vendor (Canvas+Zoom only) = strong no-proctor evidence. Residual: ask Fall 2026 cohort what 6700's midterm looked like.
- ✅ **REGISTERED SPRING 2027 (term 202730) — DONE 2026-12-01:** DADS 7275 (CRN 37923, sec 01 online) + DADS 7500 NLP (CRN 40887, sec 01 online), both "Registered", 8 hrs. Classes start Wed Jan 13, 2027. Online CRNs come ONLY from the Online COE / Alyssa registration email (public class search hides online sections and shows in-person Boston ones). Sp27 online list also had OR 6205 37930, IE 7615 40775; no online 7650 in Sp27.
- ☐ **6400 final grade ≥ C** posts before Fall registration closes (7275 prereq — a formality at his grades).
