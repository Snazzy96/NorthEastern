# Submission Backup Convention

**The rule:** every time you submit something to Canvas, save a local copy in a `submitted/` folder with a timestamp. Then commit + push.

## Why

1. **Canvas occasionally drops uploads.** Rare but it happens. Without a local copy you have no proof.
2. **Academic integrity disputes.** If a TA or peer ever questions your work ("did you actually write this?"), you have timestamped local files + git history showing the progression. This is genuinely valuable in the rare case it comes up.
3. **Future-you wants to look at what you submitted.** Studying for the final, you'll want to see how you handled clustering in Project 1. The `submitted/` folder is your archive.
4. **Replicating an answer.** Some labs build on previous ones. Easier to copy from a known-good submission than to re-derive.

## Convention

```
DADS6400-foundations/assignments/labXX/submitted/labXX_YYYYMMDD_HHMM.ipynb
DADS6400-foundations/projects/projectXX/submitted/projectXX_YYYYMMDD_HHMM.ipynb
DADS6400-foundations/assignments/quizXX/submitted/quizXX_YYYYMMDD_HHMM_screenshot.png
```

The format `YYYYMMDD_HHMM` (e.g., `20260510_2330` = May 10 2026, 11:30 PM) sorts naturally and makes it obvious which submission was the latest if you submitted twice.

## What to back up

- **Hands-On Lab notebooks (`.ipynb`)** — yes, every time
- **Project notebooks + write-ups** — yes, every time
- **Probability assignments (Modules 12–14)** — yes, every time
- **Quizzes** — N/A, you take them in Canvas, no file to save. (But: take a screenshot of the score page after submitting, save as `quizXX_score_YYYYMMDD.png`. Helpful if Canvas later misreports your grade.)
- **Coursera quizzes** — same as Canvas quizzes; screenshot the score page

## Workflow on submission day

1. Final pass on your work
2. Submit on Canvas / Coursera
3. Take a screenshot of the "Submitted" confirmation page
4. Copy the file you submitted to `submitted/[filename]_[timestamp].[ext]`
5. Save the screenshot to `submitted/[name]_score_[timestamp].png` (after grading) or `submitted/[name]_submitted_[timestamp].png` (immediate)
6. `git add . && git commit -m "submitted lab XX"` then `git push`

## Privacy note

The repo is private (only you can see it). But still:
- Don't commit anyone else's PII or graded feedback that contains other students' info
- The `.gitignore` already excludes `**/grades/` and `**/graded-feedback/` — use those folders if a TA returns something with personal info on it

## When you forget

Not the end of the world. Canvas keeps your submissions on its end. But if you're consistent about the local backup, it becomes muscle memory and pays off the one time it matters.

## Adjustable

If a particular assignment requires a different file type or structure (e.g., a project requires both `.ipynb` and a `.pdf` writeup), just keep them all in the same `submitted/` folder with parallel timestamps.
