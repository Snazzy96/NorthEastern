# Quiz Prep Workflow

**Status: v0 — refine after Module 1 quiz.** Once we see the actual question style, format, and difficulty in Quiz 1 (May 10), we'll tune this.

## What we know about quizzes (from syllabus)

- 11 weekly quizzes in Canvas (Modules 1–11)
- Format: **multiple choice + true/false**
- Worth 20% of the final grade combined (~1.8% per quiz)
- Knowledge-check style — testing your grasp of concepts as applied to scenarios
- Open-book? Untimed? Multiple attempts? **Unknown — find out in Module 1.** Update this doc.

## How to prep (recommended workflow)

### 1. Watch / read the module content
- Coursera videos
- Canvas readings
- Run through any Coursera "Assess Your Learning" inline quizzes (free, retakeable, must score 80% to pass course)

### 2. Drop transcripts into `lectures/` 
- Filename: `module-XX-[topic]-transcript.md`
- Don't worry about cleanup; raw is fine

### 3. Ask Claude to summarize
> *"summarize module 3 from the transcripts in `lectures/`"*

You get an abridged distillation. Read it. Skim it. Mark anything that surprises you as something to review.

### 4. Generate practice quiz
> *"generate a practice quiz for module 3, multiple choice + T/F format, 10 questions, similar style to what Northeastern quizzes look like"*

Claude makes practice questions from the lecture material. Take it without looking at notes. Then review missed questions.

**Caveat:** until we see Quiz 1, the format Claude uses is a best guess. Real quiz might phrase things differently.

### 5. Identify weak spots
> *"I missed questions 3, 5, and 7. Explain those concepts again — tutor mode."*

Walk through what you missed.

### 6. Take the real quiz
- On your own, no Claude help (quizzes are graded knowledge checks — they're testing YOU)
- After submitting, screenshot the score page → save to `submitted/`

### 7. Post-quiz refinement (DO THIS AFTER QUIZ 1)
After your first real quiz:
- Note: How long did the quiz take? (informs how to time-box prep)
- Note: What format did the questions use? (informs Claude's practice quiz style)
- Note: How tricky vs. straightforward were the questions? (informs depth of prep needed)
- Note: Were there topics from outside the module videos? (informs whether to read the textbook chapters too)
- Update this file with what you learned.

## Time budget per quiz

Rough first estimate (refine after experience):
- Watch videos + read: 3–5 hours
- Practice quiz + review: 30–45 min
- Take real quiz: 15–30 min
- **Total: ~5 hours per module quiz**

## When you're tapped

Late Sunday night, quiz due in 2 hours, you didn't watch the videos:
- **Pinch mode plan**: ask Claude for the absolute minimum-viable summary of the module's key concepts. ~10 minutes of reading. Then take the quiz. You won't ace it but you won't bomb it either.
- **Don't cheat.** The quizzes are 20% combined — even a bad week's quiz is only ~1.8% of your grade. Take the hit, learn the material later, don't blow up your academic integrity over a 2% question.

## Coursera "Assess Your Learning" quizzes

Different from Canvas Module Quizzes. These are inline in Coursera videos:
- Multiple choice
- Unlimited retakes
- Must score 80% across all of them to earn the Coursera certificate
- Coursera certificate is a HARD pass requirement — failure = automatic F

So treat these as "free practice with infinite retries." Use them aggressively. If you fail one, take it again. If you keep failing, ask Claude to help you understand the concept, then retry.

## Adjustable — what we'll likely change

- Practice quiz format (after we see Quiz 1's actual style)
- Time-per-quiz estimates (after a few weeks of real data)
- Topics that span multiple modules (some quizzes may pull from previous content; we'll learn this as we go)
