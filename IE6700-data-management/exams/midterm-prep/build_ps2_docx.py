"""Builds 12-practice-set2.docx (printable, 12-pt Arial, figures embedded) from 12-practice-set2.md.

Usage (system python, from anywhere): python build_ps2_docx.py

Markdown handled: # / ## headings, one paragraph per line, "- " bullets (two-space indent = level 2),
"1. " numbered lines, pipe tables, ![alt](path) images, **bold**, *italic*, <u>underline</u>,
and two comment markers: <!-- pagebreak --> and <!-- space:N --> (N blank answer lines).
"""
import os
import re
from docx import Document
from docx.enum.table import WD_ROW_HEIGHT_RULE
from docx.enum.text import WD_BREAK
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "12-practice-set2.md")
OUT = os.path.join(HERE, "12-practice-set2.docx")
FONT, SIZE = "Arial", 12

doc = Document()
for name in ("Normal", "List Bullet", "List Bullet 2", "List Number", "Heading 1", "Heading 2", "Table Grid"):
    st = doc.styles[name]
    st.font.name = FONT
    rpr = st.element.get_or_add_rPr()
    rpr.get_or_add_rFonts().set(qn("w:eastAsia"), FONT)
    rpr.get_or_add_rFonts().set(qn("w:ascii"), FONT)
    rpr.get_or_add_rFonts().set(qn("w:hAnsi"), FONT)
doc.styles["Normal"].font.size = Pt(SIZE)
doc.styles["Heading 1"].font.size = Pt(16)
doc.styles["Heading 2"].font.size = Pt(14)
for h in ("Heading 1", "Heading 2"):
    doc.styles[h].font.color.rgb = None
for s in doc.sections:
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Inches(1)

TOKEN = re.compile(r"(\*\*.+?\*\*|<u>.+?</u>|\*[^*\s][^*]*?\*)")


def add_runs(p, text, size=None, bold=False, italic=False):
    for chunk in TOKEN.split(text):
        if not chunk:
            continue
        b, i, u = bold, italic, False
        if chunk.startswith("**") and chunk.endswith("**"):
            chunk, b = chunk[2:-2], True
        elif chunk.startswith("<u>") and chunk.endswith("</u>"):
            chunk, u = chunk[3:-4], True
            if chunk.startswith("*") and chunk.endswith("*"):
                chunk, i = chunk[1:-1], True
        elif chunk.startswith("*") and chunk.endswith("*"):
            chunk, i = chunk[1:-1], True
        r = p.add_run(chunk)
        r.bold, r.italic, r.underline = b, i, u
        r.font.name = FONT
        r.font.size = Pt(size or SIZE)


def para(text, style=None, after=6, **kw):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.space_after = Pt(after)
    add_runs(p, text, **kw)
    return p


def table(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    cells = [r for r in cells if not all(re.fullmatch(r":?-+:?", c) for c in r)]
    t = doc.add_table(rows=len(cells), cols=len(cells[0]))
    t.style = "Table Grid"
    for ri, r in enumerate(cells):
        empty = any(c == "" for c in r)
        for ci, c in enumerate(r):
            cell = t.cell(ri, ci)
            cell.paragraphs[0].text = ""
            add_runs(cell.paragraphs[0], c, size=10, bold=(ri == 0))
        if ri > 0 and empty:  # answer rows get writing room
            t.rows[ri].height = Inches(0.55)
            t.rows[ri].height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
    doc.add_paragraph().paragraph_format.space_after = Pt(4)


lines = open(SRC, encoding="utf-8").read().split("\n")
i = 0
while i < len(lines):
    line = lines[i]
    s = line.strip()
    if not s:
        i += 1
        continue
    if s == "<!-- pagebreak -->":
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    elif s.startswith("<!-- space:"):
        n = int(re.search(r"space:(\d+)", s).group(1))
        for _ in range(n):
            para("", after=10)
    elif s.startswith("|"):
        block = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            block.append(lines[i])
            i += 1
        table(block)
        continue
    elif s.startswith("!["):
        path = re.search(r"\((.+?)\)", s).group(1)
        doc.add_picture(os.path.join(HERE, path), width=Inches(6.5))
    elif s.startswith("## "):
        doc.add_heading(s[3:], level=2)
    elif s.startswith("# "):
        doc.add_heading(s[2:], level=1)
    elif line.startswith("  - "):
        para(s[2:], style="List Bullet 2", after=2)
    elif s.startswith("- "):
        para(s[2:], style="List Bullet", after=2)
    else:
        para(s)
    i += 1

doc.save(OUT)
print("saved", OUT)
