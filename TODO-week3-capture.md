# TODO — Week 2/3 material capture (blocked 2026-09-20: Chrome extension disconnected)

Alex asked (2026-09-20) for everything from Week 2 + Week 3 to be collected and logged so later sessions can talk about the material conversationally, the way `lectures/module01/` was done in Week 1. Chrome MCP dropped mid-task, nothing captured yet. **Resume by reconnecting the Claude Chrome extension, then work this list.**

Format to match: condensed study notes (definitions, transcript boil-downs, quiz-relevant traps), NOT raw dumps. See `IE6600-visualization/lectures/module01/coursera-m1-transcripts.md` and `IE6700-data-management/lectures/module01/coursera-m1-readings.md`.

## How to pull it (worked in this session)
- Canvas API from a logged-in Canvas tab: `/api/v1/courses/<id>/modules?include[]=items`, `/pages/<slug>`, `/discussion_topics/<id>`, `/assignments/<id>`. javascript_tool output is capped ~1000 chars, so page-by-page or write into the DOM and use get_page_text.
- Coursera (NEU degree account, user 209008797 — NOT the Veterans Transition Support account):
  - materials: `/api/onDemandCourseMaterials.v2/?q=slug&slug=<slug>&includes=modules,lessons,items&fields=...`
  - reading HTML: `/api/onDemandSupplements.v1/<cid>~<itemId>?includes=asset&fields=openCourseAssets.v1(typeName,definition)`
  - video transcript: `/api/onDemandLectureVideos.v1/<cid>~<itemId>?includes=video&fields=onDemandVideos.v1(subtitlesTxt)` then fetch `subtitlesTxt.en`
  - mark reading done: POST `/api/onDemandSupplementCompletions.v1` {courseId,itemId,userId} with `X-CSRF3-Token`
  - mark video done: POST `/api/opencourse.v1/user/<uid>/course/<slug>/item/<id>/lecture/videoEvents/ended`

## Capture list
### 6600 (course 261733, slug computation-and-visualization-for-analytics-part-1)
- [x] M2 Coursera: Lesson 1 Finding and Preprocessing the Data + Lesson 2 Data Preprocessing (readings + both video transcripts) → `lectures/module02/` (2026-09-27; M2 slide PDF linked, not downloaded)
- [x] M2 Canvas pages: 2 — Overview / Module Flow / Questions to Consider (2026-09-27, in the M2 notes)
- [x] M3 Coursera (Introduction - Visualization): all lessons, readings + transcripts → `lectures/module03/`
- [x] M3 Canvas pages 13855370/71/72 + Quiz 3 details (10 pts, due Mon Sep 28 12:59 KST)

### 6700 (course 261737, slug data-management-for-analytics-part-1)
- [x] M2 Coursera: Architecture of a DBMS + Categorization of DBMSs readings → `lectures/module02/` (2026-09-27)
- [x] M2 Canvas pages: Overview / Module Flow / Summary / A Look Ahead (2026-09-27); Disc 2 prompt + Alex's posted answer + 2 replies (already in `discussions/`)
- [x] M3 Coursera: Data Modeling ER Model / Phases of Database Design / Examples of the ER → `lectures/module03/`
- [x] M3 Canvas pages 13855631/32/35/36
- [x] **Disc 3 "Building an ER Model" prompt** (topic 3231107) — post due **Fri Sep 25 12:59 KST**
- [x] **Milestone #1 Project Proposal full spec + rubric** (item 13855634, due Mon Sep 28 12:59 KST, 100 pts) → `projects/` — the real deliverable, HomeRelay topic
- [ ] Instructor's Week 2 Classroom Connect + office hours PDFs (Canvas announcement Sep 17, Dinesh) — practice questions for quizzes/exams live in these
- [ ] **Week 3 announcement (Sep 26, id 3374064):** `DADS 6700 Data Modeling (Part 1).pdf` 44318529, `Classroom Connect (Week 3).edu.pdf` 44318553, **`case study project guidelines.pdf` 44318560**, Sample Proposal 1–4 (44318629/33/37/46). Needs Alex's OK to download.

**2026-09-25:** all Week 3 (M3) items above done, see progress.md Week 3. Still open: M2 captures for both courses + the Dinesh Week 2 PDFs.

## Then
- [x] Mark Week 3 Canvas "mark as done" pages complete in both courses
- [ ] ASK Alex before marking Week 3 Coursera lessons done (he may want to read them before Quiz 3 + the ER discussion)
- [ ] Update `progress.md` Week 3 section + commit
