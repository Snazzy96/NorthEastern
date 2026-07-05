#!/usr/bin/env python
"""Voice-engine audit for Alex's graded notebooks.

Scans a .ipynb for the AI/voice tells listed in _meta/voice-engine.md:
typographic (em/en dashes, curly quotes, ellipsis char) and slop vocabulary.
Reports which cells the notebook AUTHOR wrote vs starter boilerplate where it
can tell, so starter-provided punctuation doesn't create false alarms.

Usage:
    python _meta/voice-check.py "path/to/Houston.Module N Lab.ipynb"

Exit code 0 = clean in authored cells, 1 = tells found in authored cells.
Run it from Anaconda so nbformat is available. Console output is UTF-8.
"""
import sys, io, re, os
try:
    import nbformat
except ImportError:
    sys.exit("nbformat not found - run this with the Anaconda python.")

# Force UTF-8 so printing the tell characters doesn't crash on cp949/Windows.
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

# Markers that identify cells the student authored (Modification/Precautions flags,
# added code blocks, and the additional-examples section). Tune as conventions evolve.
AUTHORED_MARKERS = [
    "Modification:", "Precautions:", "Additional Example", "Additional Examples",
    "Code Block #1 -", "Code Block #2 -", "Code Block #3 -",
    "originally used", "What these examples show", "Task 1:", "Task 2:", "Task 3:",
]

TELLS = {
    "em-dash (—)": "—",
    "en-dash (–)": "–",
    "curly apostrophe (’)": "’",
    "curly open-quote (“)": "“",
    "curly close-quote (”)": "”",
    "ellipsis char (…)": "…",
}

# Curated slop list. Deliberately EXCLUDES words with real statistical/DAE meaning
# (significant, robust, comprehensive, critical, optimal, efficient, complexity) so
# legitimate technical writing never trips the check. Keep in sync with voice-engine.md §7.
SLOP = [
    # words
    "delve", "leverage", "seamless", "furthermore", "moreover", "pivotal", "crucial",
    "vital", "realm", "intricate", "nuanced", "harness", "underscore", "tapestry",
    "holistic", "plethora", "myriad", "testament", "elevate", "empower", "unlock",
    "landscape", "meticulous", "paramount", "cornerstone", "synergy", "spearhead",
    "embark", "unleash", "revolutionize", "showcase", "bustling", "vibrant", "foster",
    "facilitate", "utilize", "streamline", "invaluable", "profound", "boast", "epitome",
    "quintessential", "multifaceted", "unparalleled", "ubiquitous",
    # phrases
    "dive into", "in the realm", "worth noting", "important to note", "in today's",
    "digital age", "when it comes to", "at its core", "in conclusion", "in the world of",
    "a testament to", "treasure trove", "game changer", "game-changer", "cutting-edge",
    "state-of-the-art", "ever-evolving", "fast-paced", "navigate the", "needless to say",
    "that being said", "deep dive", "unlock the", "harness the",
]


def is_authored(src: str) -> bool:
    return any(m in src for m in AUTHORED_MARKERS)


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: python _meta/voice-check.py <notebook.ipynb>")
    path = sys.argv[1]
    if not os.path.exists(path):
        sys.exit("file not found: " + path)
    nb = nbformat.read(path, as_version=4)

    problems = 0
    print("Voice check:", os.path.basename(path))
    print("-" * 60)

    # Typographic tells (report authored vs starter separately)
    for name, ch in TELLS.items():
        auth = sum(c.source.count(ch) for c in nb.cells if is_authored(c.source))
        start = sum(c.source.count(ch) for c in nb.cells if not is_authored(c.source))
        flag = "  <-- FIX" if auth else ""
        print(f"  {name:26} authored={auth}  starter={start}{flag}")
        problems += auth

    # Slop vocab in authored cells
    slop_hits = []
    for i, c in enumerate(nb.cells):
        if not is_authored(c.source):
            continue
        low = c.source.lower()
        for w in SLOP:
            if re.search(r"\b" + re.escape(w) + r"\b", low):
                slop_hits.append((i, w))
    print("-" * 60)
    if slop_hits:
        print("SLOP in authored cells:")
        for i, w in slop_hits:
            print(f"  cell {i}: {w}")
        problems += len(slop_hits)
    else:
        print("SLOP in authored cells: none")

    print("-" * 60)
    print("RESULT:", "CLEAN" if problems == 0 else f"{problems} tell(s) to fix")
    sys.exit(0 if problems == 0 else 1)


if __name__ == "__main__":
    main()
