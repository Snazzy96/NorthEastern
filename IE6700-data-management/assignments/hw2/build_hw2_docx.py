"""Builds Homework #2 (Ch 6: 6.1E, 6.3E, 6.4E) as a Word doc from hw2-text.md.
Usage: python build_hw2_docx.py <out.docx>

Markup in hw2-text.md:
  # / ##        problem heading / section heading
  >             restated question (italic)
  R:            relation line (indented)
  FK:           foreign key line under a relation (indented further)
  NOTE:         plain paragraph under the title block
  REF:          reference entry (hanging indent)
  - / 1.        bullet / numbered item
  inline: **bold**, __underline__ (PK), *italic* (FK), __*both*__ (PK that is also FK)
"""
import sys, re, os, zipfile, shutil
from datetime import datetime, timezone
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "Houston_HW2.docx")
FONT, SIZE = "Arial", 12

doc = Document()
for name in ("Normal", "List Bullet", "List Number"):
    st = doc.styles[name]
    st.font.name = FONT
    st.font.size = Pt(SIZE)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    st.paragraph_format.line_spacing = 1.0
for s in doc.sections:
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Inches(1)

TOKEN = re.compile(r"(\*\*.+?\*\*|__\*.+?\*__|__.+?__|\*.+?\*)")


def add_runs(p, text, italic=False, bold=False, size=None):
    text = text.replace("->", "→")
    for chunk in TOKEN.split(text):
        if not chunk:
            continue
        b, i, u = bold, italic, False
        if chunk.startswith("**") and chunk.endswith("**"):
            chunk, b = chunk[2:-2], True
        elif chunk.startswith("__*") and chunk.endswith("*__"):
            chunk, u, i = chunk[3:-3], True, True
        elif chunk.startswith("__") and chunk.endswith("__"):
            chunk, u = chunk[2:-2], True
        elif chunk.startswith("*") and chunk.endswith("*") and len(chunk) > 2:
            chunk, i = chunk[1:-1], True
        r = p.add_run(chunk)
        r.bold, r.italic, r.underline = b, i, u
        r.font.name = FONT
        r.font.size = Pt(size or SIZE)


def para(text, style=None, italic=False, bold=False, size=None, align=None,
         left=None, first=None, before=0, after=6, keep_next=False):
    p = doc.add_paragraph(style=style)
    add_runs(p, text, italic=italic, bold=bold, size=size)
    pf = p.paragraph_format
    pf.space_before, pf.space_after = Pt(before), Pt(after)
    if align is not None:
        p.alignment = align
    if left is not None:
        pf.left_indent = Inches(left)
    if first is not None:
        pf.first_line_indent = Inches(first)
    if keep_next:
        pf.keep_with_next = True
    return p


# Title block (same as HW1)
C = WD_ALIGN_PARAGRAPH.CENTER
para("Homework #2", bold=True, size=16, align=C, after=2)
para("DADS 6700: Data Management for Analytics", align=C, after=2)
para("Alexander Houston", align=C, after=14)

lines = [l for l in open(os.path.join(HERE, "hw2-text.md"), encoding="utf-8").read().splitlines() if l.strip()]
prev = ""
for k, line in enumerate(lines):
    nxt = lines[k + 1] if k + 1 < len(lines) else ""
    if line.startswith("# "):
        para(line[2:], bold=True, size=14, before=12, after=6, keep_next=True)
    elif line.startswith("## "):
        para(line[3:], bold=True, size=12, before=8, after=4, keep_next=True)
    elif line.startswith("> "):
        para(line[2:], italic=True, after=6)
    elif line.startswith("R: "):
        para(line[3:], left=0.35, after=2, keep_next=nxt.startswith(("R: ", "FK: ")),
             before=0 if prev.startswith(("R: ", "FK: ")) else 6)
    elif line.startswith("FK: "):
        para(line[4:], left=0.7, size=11, after=2, keep_next=nxt.startswith(("R: ", "FK: ")))
    elif line.startswith("NOTE: "):
        para(line[6:], after=6)
    elif line.startswith("REF: "):
        para(line[5:], left=0.5, first=-0.5, after=6)
    elif line.startswith("- "):
        para(line[2:], style="List Bullet", after=3)
    elif re.match(r"\d+\. ", line):
        para(line, left=0.25, first=-0.25, after=4)
    else:
        if prev.startswith(("R: ", "FK: ")):
            doc.paragraphs[-1].paragraph_format.space_after = Pt(8)
        para(line)
    prev = line

# Metadata scrub (same as Milestone 1): author, no template leftovers
cp = doc.core_properties
cp.author = cp.last_modified_by = "Alexander Houston"
cp.title = "Homework 2"
cp.comments = cp.subject = cp.keywords = cp.category = ""
cp.revision = 1
cp.created = cp.modified = datetime.now(timezone.utc).replace(microsecond=0)
for cs in doc.settings.element.iter(qn("w:compatSetting")):
    if cs.get(qn("w:name")) == "compatibilityMode":
        cs.set(qn("w:val"), "15")
doc.save(OUT)

tmp = OUT + ".tmp"
with zipfile.ZipFile(OUT) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        if item.filename in ("docProps/thumbnail.jpeg", "docProps/app.xml"):
            continue
        data = zin.read(item.filename)
        if item.filename == "_rels/.rels":
            data = re.sub(rb'<Relationship [^>]*Target="docProps/(thumbnail\.jpeg|app\.xml)"/>', b"", data)
        if item.filename == "[Content_Types].xml":
            data = re.sub(rb'<Override PartName="/docProps/app\.xml"[^>]*/>', b"", data)
        zout.writestr(item, data)
shutil.move(tmp, OUT)
print("saved", OUT)
