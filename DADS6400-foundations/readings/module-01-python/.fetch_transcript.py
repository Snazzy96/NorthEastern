"""Pull a chapter of the Mosh Python video transcript and write a markdown file.
Run with no args = pulls the Strings section (29:31-48:33).
Run with --section=if_statements to pull the If Statements chapter (58:17-66:32)."""
from youtube_transcript_api import YouTubeTranscriptApi
from pathlib import Path
import sys

VIDEO_ID = "_uQrJ0TkZlc"
VIDEO_URL = f"https://www.youtube.com/watch?v={VIDEO_ID}"

SECTIONS = {
    "strings": {
        "start": 29*60 + 31,
        "end": 48*60 + 33,
        "out": "youtube-strings-transcript.md",
        "title": "Mosh Python — Strings Section (Assigned Coursera Reading)",
        "lesson": "Coursera Module 1, Lesson 1 (Python Fundamentals)",
        "chapters": [
            (29*60 + 31, "Strings"),
            (37*60 + 36, "Formatted Strings"),
            (40*60 + 50, "String Methods"),
        ],
    },
    "if_statements": {
        "start": 58*60 + 17,
        "end": 66*60 + 32,
        "out": "youtube-if-statements-transcript.md",
        "title": "Mosh Python — If Statements (Assigned Coursera Reading)",
        "lesson": "Coursera Module 1, Lesson 2 (Control Structures Pt 1)",
        "chapters": [
            (58*60 + 17, "If Statements"),
        ],
    },
    "loops": {
        "start": 101*60 + 48,
        "end": 115*60 + 50,
        "out": "youtube-loops-transcript.md",
        "title": "Mosh Python — Loops & Nested Loops (Assigned Coursera Reading)",
        "lesson": "Coursera Module 1, Lesson 3 (Control Structures Pt 2)",
        "chapters": [
            (101*60 + 48, "For Loops"),
            (107*60 + 46, "Nested Loops"),
        ],
    },
}

section_key = "strings"
for arg in sys.argv[1:]:
    if arg.startswith("--section="):
        section_key = arg.split("=", 1)[1]
        if section_key not in SECTIONS:
            sys.exit(f"Unknown section: {section_key}. Valid: {list(SECTIONS)}")

cfg = SECTIONS[section_key]
OUT = Path(__file__).parent / cfg["out"]

def fmt(t):
    m, s = divmod(int(t), 60)
    return f"{m:02d}:{s:02d}"

snippets = YouTubeTranscriptApi().fetch(VIDEO_ID, languages=["en"]).snippets
chapter_starts = sorted(cfg["chapters"])
current_chapter_idx = -1

lines = [
    f"# {cfg['title']}",
    "",
    f"> **Source video:** [{VIDEO_URL}]({VIDEO_URL})",
    f"> **Assigned span:** {fmt(cfg['start'])}–{fmt(cfg['end'])} (~{round((cfg['end']-cfg['start'])/60)} min)",
    f"> **Why we have this:** {cfg['lesson']} tells students to watch this section. Captured for tutoring/quizzing reference.",
    "",
    "---",
    "",
]

for snip in snippets:
    if not (cfg["start"] <= snip.start < cfg["end"]):
        continue
    for i, (cstart, cname) in enumerate(chapter_starts):
        if i > current_chapter_idx and snip.start >= cstart:
            current_chapter_idx = i
            lines.append("")
            lines.append(f"## {cname} — starts {fmt(cstart)}")
            lines.append("")
    lines.append(f"[{fmt(snip.start)}] {snip.text}")

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {OUT} ({OUT.stat().st_size} bytes, {len(lines)} lines)")
