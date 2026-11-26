"""Builds Homework #5 (Ch 11 NoSQL: MongoDB aggregate/mapReduce + Neo4j Cypher) as a Word doc from hw5-text.md.
Usage: python build_hw5_docx.py <out.docx>

Same look as HW3/HW4. The queries were run by hand in the textbook's online playground
(pdbmbook.com/playground), and the outputs were copied into outputs/*.txt, so nothing runs live here.

Markup in hw5-text.md:
  # / ##          problem heading / sub-part heading
  >               restated question (italic)
  ```code ID      query block until the closing ``` (Consolas 10pt, gray box, no proofing squiggles)
  ```table [cols=N] [@file]
                  "Output:" table, header + rows split on " | ". Rows inline or read from @file
                  (relative to this folder). cols=N lays a long 2-column result out N times side by side.
  NOTE:           plain paragraph under the title block
  REF:            reference entry (hanging indent)
  - / 1.          bullet / numbered item
  inline: `code`, **bold**, *italic*
"""
import sys, re, os, zipfile, shutil, math
from datetime import datetime, timezone
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "Houston_HW5.docx")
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

TOKEN = re.compile(r"(`[^`]+`|\*\*.+?\*\*|\*.+?\*)")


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
        b, i = bold, italic
        if chunk.startswith("**") and chunk.endswith("**"):
            chunk, b = chunk[2:-2], True
        elif chunk.startswith("*") and chunk.endswith("*") and len(chunk) > 2:
            chunk, i = chunk[1:-1], True
        r = p.add_run(chunk)
        r.bold, r.italic = b, i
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


def output_table(spec, lines):
    """spec = text after ```table, lines = inline rows (ignored when @file is given)."""
    groups = 1
    m = re.search(r"cols=(\d+)", spec)
    if m:
        groups = int(m.group(1))
    m = re.search(r"@(\S+)", spec)
    if m:
        lines = open(os.path.join(HERE, m.group(1)), encoding="utf-8").read().splitlines()
    lines = [l for l in lines if l.strip()]
    header = [c.strip() for c in lines[0].split(" | ")]
    rows = [[c.strip() for c in l.split(" | ")] for l in lines[1:]]
    assert all(len(r) == len(header) for r in rows), "row width does not match header"
    nh = len(header)
    numeric = [all(re.fullmatch(r"-?\d+(\.\d+)?", r[c]) for r in rows) for c in range(nh)]

    # lay a long result out in side-by-side groups (column-major, so it still reads top to bottom)
    per = math.ceil(len(rows) / groups)
    grid_header = header * groups
    grid = []
    for i in range(per):
        line = []
        for g in range(groups):
            k = g * per + i
            line += rows[k] if k < len(rows) else [""] * nh
        grid.append(line)

    para("Output:", bold=True, size=11, before=2, after=2, keep_next=True)
    t = doc.add_table(rows=1 + len(grid), cols=len(grid_header))
    t.style = "Table Grid"
    t.autofit = False
    fsize = 9 if len(grid_header) <= 6 else 8
    char_in = 0.6 * fsize / 72  # one Consolas character is ~0.6 em wide
    widths = []
    for c in range(len(grid_header)):
        vals = [grid_header[c]] + [r[c] for r in grid]
        widths.append(max(len(v) for v in vals) * char_in + 0.16)
    scale = min(1.0, 6.5 / sum(widths))
    for c, w in enumerate(widths):
        for cell in t.columns[c].cells:
            cell.width = Inches(w * scale)
    short = len(grid) <= 25  # only glue short tables together, long ones are allowed to break across pages
    for i, vals in enumerate([grid_header] + grid):
        tr = t.rows[i]
        tr._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        if i == 0 and not short:
            hdr = OxmlElement("w:tblHeader")  # repeat the header row on the next page
            tr._tr.get_or_add_trPr().append(hdr)
        for c, v in enumerate(vals):
            cell = tr.cells[c]
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            if short and i < len(grid):
                p.paragraph_format.keep_with_next = True
            if numeric[c % nh] and i > 0:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            r = mono_run(p, v, size=fsize)
            r.bold = (i == 0)
    para("", after=4)
    return t


# Title block (same as HW1 to HW4)
C = WD_ALIGN_PARAGRAPH.CENTER
para("Homework #5", bold=True, size=16, align=C, after=2)
para("DADS 6700: Data Management for Analytics", align=C, after=2)
para("Alexander Houston", align=C, after=2)
today = datetime.now()
para(f"{today:%B} {today.day}, {today.year}", align=C, after=14)

raw = open(os.path.join(HERE, "hw5-text.md"), encoding="utf-8").read().splitlines()
# group lines: code/table blocks stay whole, blank lines elsewhere are dropped
items = []
k = 0
while k < len(raw):
    line = raw[k]
    if line.startswith("```code"):
        block = []
        k += 1
        while not raw[k].startswith("```"):
            block.append(raw[k].rstrip())
            k += 1
        items.append(("CODE", block))
    elif line.startswith("```table"):
        spec = line[len("```table"):]
        block = []
        k += 1
        while not raw[k].startswith("```"):
            block.append(raw[k])
            k += 1
        items.append(("TABLE", (spec, block)))
    elif line.strip():
        items.append(("LINE", line))
    k += 1

for idx, (kind, line) in enumerate(items):
    nxt_kind = items[idx + 1][0] if idx + 1 < len(items) else ""
    if kind == "CODE":
        code_block(line)
        continue
    if kind == "TABLE":
        output_table(*line)
        continue
    if line.startswith("# "):
        para(line[2:], bold=True, size=14, before=12, after=6, keep_next=True)
    elif line.startswith("## "):
        para(line[3:], bold=True, size=12, before=10, after=4, keep_next=True)
    elif line.startswith("> "):
        para(line[2:], italic=True, after=6, keep_next=True)
    elif line.startswith("NOTE: "):
        para(line[6:], after=6)
    elif line.startswith("REF: "):
        para(line[5:], left=0.5, first=-0.5, after=6)
    elif line.startswith("- "):
        para(line[2:], style="List Bullet", after=3)
    elif re.match(r"\d+\. ", line):
        para(line, left=0.25, first=-0.25, after=4)
    else:
        # a plain paragraph right before a query block or an output table stays with it
        p = para(line, keep_next=(nxt_kind in ("CODE", "TABLE")))
        if nxt_kind in ("CODE", "TABLE"):
            p.paragraph_format.keep_together = True

# Metadata scrub (same as HW2 to HW4): author, no template leftovers
cp = doc.core_properties
cp.author = cp.last_modified_by = "Alexander Houston"
cp.title = "Homework 5"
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
