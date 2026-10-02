"""Builds Homework #1 as a Word doc from p3-text.md (+ p1/p2 text files once they exist).
Usage: python build_hw1_docx.py <out.docx>"""
import sys, re, os
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
doc = Document()
st = doc.styles["Normal"]; st.font.name = "Arial"; st.font.size = Pt(11)
for s in doc.sections:
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Inches(1)

def para(text, bold=False, size=None, align=None, space_after=6):
    p = doc.add_paragraph()
    # **bold** spans inside the line
    for i, chunk in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        r = p.add_run(chunk); r.bold = bold or (i % 2 == 1)
        if size: r.font.size = Pt(size)
    if align: p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    return p

para("Homework #1", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("DADS 6700: Data Management for Analytics", align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("Alexander Houston", align=WD_ALIGN_PARAGRAPH.CENTER, space_after=14)

def render_md(path):
    for line in open(path, encoding="utf-8").read().splitlines():
        if not line.strip():
            continue
        m = re.match(r"\[Figure: (.+?)\]", line.strip())
        if m:
            doc.add_picture(os.path.join(HERE, m.group(1)), width=Inches(6.5))
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            continue
        if line.startswith("# "):
            para(line[2:], bold=True, size=14, space_after=6)
        elif line.startswith("## "):
            para(line[3:], bold=True, size=12, space_after=4)
        elif line.startswith("### "):
            para(line[4:], bold=True, size=11, space_after=3)
        elif line.startswith("- "):
            p = para(line[2:], space_after=3); p.style = doc.styles["List Bullet"]
            for r in p.runs: r.font.name = "Arial"; r.font.size = Pt(11)
        elif re.match(r"\d+\. ", line):
            p = para(line, space_after=3); p.paragraph_format.left_indent = Inches(0.25)
        else:
            para(line)

for f in ["p1-text.md", "p2-text.md", "p3-text.md"]:
    path = os.path.join(HERE, f)
    if os.path.exists(path):
        render_md(path)
    else:
        n = f[1]
        para(f"Problem {n}. Chapter 3, 3.{ {'1':'1','2':'3'}[n] }E", bold=True, size=14)
        para("[PENDING: needs the exercise text from the Lemahieu textbook]")
doc.save(OUT)
print("saved", OUT)
