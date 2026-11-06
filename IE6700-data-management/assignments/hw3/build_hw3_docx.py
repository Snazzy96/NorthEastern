"""Builds Homework #3 (Ch 7 SQL + Silberschatz university/bank/employee queries) as a Word doc from hw3-text.md.
Usage: python build_hw3_docx.py <out.docx>

Markup in hw3-text.md (same as HW2, plus SQL blocks and inline code):
  # / ##        problem heading / sub-part heading
  >             restated question (italic)
  ```sql ID     SQL block until the closing ``` (Consolas 10pt, gray box, no proofing squiggles)
  R:            relation line (indented)
  NOTE:         plain paragraph under the title block
  REF:          reference entry (hanging indent)
  - / 1.        bullet / numbered item
  inline: `code`, **bold**, __underline__ (PK), *italic* (FK), __*both*__ (PK that is also FK)
"""
import sys, re, os, zipfile, shutil
from datetime import datetime, timezone
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "Houston_HW3.docx")
FONT, SIZE = "Arial", 12
MONO, MONO_SIZE = "Consolas", 10

doc = Document()
for name in ("Normal", "List Bullet", "List Number"):
    st = doc.styles[name]
    st.font.name = FONT
    st.font.size = Pt(SIZE)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    st.paragraph_format.line_spacing = 1.0
for s in doc.sections:
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Inches(1)

TOKEN = re.compile(r"(`[^`]+`|\*\*.+?\*\*|__\*.+?\*__|__.+?__|\*.+?\*)")


def no_proof(r):
    rpr = r._r.get_or_add_rPr()
    rpr.append(OxmlElement("w:noProof"))


def mono_run(p, text, size=MONO_SIZE):
    r = p.add_run(text)
    no_proof(r)  # first, so python-docx slots rFonts/sz etc. around it in schema order
    r.font.name = MONO
    r.font.size = Pt(size)
    r._r.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), MONO)
    return r


def add_runs(p, text, italic=False, bold=False, size=None):
    for chunk in TOKEN.split(text):
        if not chunk:
            continue
        if chunk.startswith("`") and chunk.endswith("`"):
            r = mono_run(p, chunk[1:-1], size=(size or SIZE) - 1)
            r.italic, r.bold = italic, bold
            continue
        chunk = chunk.replace("->", "→")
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


def code_block(code_lines):
    """One paragraph per block, lines joined with line breaks, so Word keeps it in one gray box."""
    p = doc.add_paragraph()
    ppr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")  # added before spacing/ind so the pPr children stay in schema order
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), "F2F2F2")
    ppr.append(shd)
    pf = p.paragraph_format
    pf.left_indent = Inches(0.35)
    pf.space_before, pf.space_after = Pt(2), Pt(8)
    pf.keep_together = True
    pf.line_spacing = 1.0
    for k, line in enumerate(code_lines):
        r = mono_run(p, line)
        if k < len(code_lines) - 1:
            r.add_break()
    return p


# Title block (same as HW1/HW2, plus the date)
C = WD_ALIGN_PARAGRAPH.CENTER
para("Homework #3", bold=True, size=16, align=C, after=2)
para("DADS 6700: Data Management for Analytics", align=C, after=2)
para("Alexander Houston", align=C, after=2)
today = datetime.now()
para(f"{today:%B} {today.day}, {today.year}", align=C, after=14)

raw = open(os.path.join(HERE, "hw3-text.md"), encoding="utf-8").read().splitlines()
# group lines: SQL blocks stay whole, blank lines elsewhere are dropped
items = []
k = 0
while k < len(raw):
    line = raw[k]
    if line.startswith("```sql"):
        block = []
        k += 1
        while not raw[k].startswith("```"):
            block.append(raw[k].rstrip())
            k += 1
        items.append(("CODE", block))
    elif line.strip():
        items.append(("LINE", line))
    k += 1

prev = ""
for idx, (kind, line) in enumerate(items):
    nxt_kind, nxt = items[idx + 1] if idx + 1 < len(items) else ("", "")
    nxt = nxt if isinstance(nxt, str) else ""
    if kind == "CODE":
        code_block(line)
        prev = "CODE"
        continue
    if line.startswith("# "):
        para(line[2:], bold=True, size=14, before=12, after=6, keep_next=True)
    elif line.startswith("## "):
        para(line[3:], bold=True, size=12, before=10, after=4, keep_next=True)
    elif line.startswith("> "):
        para(line[2:], italic=True, after=6, keep_next=True)
    elif line.startswith("R: "):
        para(line[3:], left=0.35, after=2, keep_next=nxt.startswith("R: "),
             before=0 if prev.startswith("R: ") else 6)
    elif line.startswith("NOTE: "):
        para(line[6:], after=6)
    elif line.startswith("REF: "):
        para(line[5:], left=0.5, first=-0.5, after=6)
    elif line.startswith("- "):
        para(line[2:], style="List Bullet", after=3)
    elif re.match(r"\d+\. ", line):
        para(line, left=0.25, first=-0.25, after=4)
    else:
        if prev.startswith("R: "):
            doc.paragraphs[-1].paragraph_format.space_after = Pt(8)
        # a plain paragraph right before a SQL block (4.1c assumption) stays with it
        para(line, keep_next=(nxt_kind == "CODE"))
    prev = line

# Metadata scrub (same as HW2): author, no template leftovers
cp = doc.core_properties
cp.author = cp.last_modified_by = "Alexander Houston"
cp.title = "Homework 3"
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
