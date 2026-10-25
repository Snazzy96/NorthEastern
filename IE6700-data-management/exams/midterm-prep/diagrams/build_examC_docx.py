"""Build 13-mock-exam-C.docx from 13-mock-exam-C.md (A4, 12-pt Arial, figures at page width).

Run with system python (python-docx):  python build_examC_docx.py
Handles only what the exam markdown uses: #/## headings, paragraphs, - bullets, 1. lists,
pipe tables, ![](images), **bold**, *italic*, <u>underline</u>, and --- as a page break.
"""
import os
import re
from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Inches, Cm

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "13-mock-exam-C.md")
OUT = os.path.join(ROOT, "13-mock-exam-C.docx")
FONT = "Arial"

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, side, Cm(1.9))
TEXT_W = Cm(21.0 - 3.8)

for name in ("Normal", "Heading 1", "Heading 2", "Heading 3", "List Bullet", "List Number"):
    st = doc.styles[name]
    st.font.name = FONT
    rf = st.element.rPr.rFonts
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rf.get(qn(a)) is not None:
            del rf.attrib[qn(a)]
    rf.set(qn("w:eastAsia"), FONT)
    st.font.color.rgb = None
doc.styles["Normal"].font.size = Pt(12)
doc.styles["Heading 1"].font.size = Pt(16)
doc.styles["Heading 2"].font.size = Pt(14)
doc.styles["Normal"].paragraph_format.space_after = Pt(6)

# footer page number
fp = sec.footer.paragraphs[0]
fp.text = "DADS 6700 Mock Exam C, page "
r = fp.add_run()
for tag, text in (("begin", None), (None, "PAGE"), ("end", None)):
    if tag:
        el = OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"), tag); r._r.append(el)
    else:
        el = OxmlElement("w:instrText"); el.set(qn("xml:space"), "preserve"); el.text = text; r._r.append(el)
for run in fp.runs:
    run.font.name = FONT; run.font.size = Pt(9)

TOKEN = re.compile(r"(\*\*[^*]+\*\*|<u>.*?</u>|\*[^*]+\*|`[^`]+`)")


def add_inline(par, text, size=None):
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith("**"):
            run = par.add_run(part[2:-2]); run.bold = True
        elif part.startswith("<u>"):
            run = par.add_run(part[3:-4]); run.underline = True
        elif part.startswith("`"):
            run = par.add_run(part[1:-1]); run.font.name = "Consolas"
        elif part.startswith("*"):
            run = par.add_run(part[1:-1]); run.italic = True
        else:
            run = par.add_run(part)
        if size:
            run.font.size = Pt(size)


def add_table(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    cells = [r for r in cells if not all(re.fullmatch(r":?-{3,}:?", c) for c in r)]
    ncol = len(cells[0])
    size = 12 if ncol <= 4 else (10 if ncol <= 6 else 8)
    t = doc.add_table(rows=len(cells), cols=ncol)
    t.style = "Table Grid"
    for i, row in enumerate(cells):
        for j, val in enumerate(row[:ncol]):
            p = t.cell(i, j).paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            add_inline(p, val, size)
            if i == 0:
                for run in p.runs:
                    run.bold = True
    # leave writing room in empty answer cells
    for i in range(1, len(cells)):
        for j in range(ncol):
            if not cells[i][j] if j < len(cells[i]) else True:
                t.cell(i, j).paragraphs[0].paragraph_format.space_after = Pt(18)
    doc.add_paragraph()


lines = open(SRC, encoding="utf-8").read().splitlines()
i = 0
pending_break = False


def brk(par):
    global pending_break
    if pending_break:
        par.paragraph_format.page_break_before = True
        pending_break = False
    return par


def set_orient(section, landscape):
    w, h = Cm(21.0), Cm(29.7)
    section.orientation = WD_ORIENT.LANDSCAPE if landscape else WD_ORIENT.PORTRAIT
    section.page_width, section.page_height = (h, w) if landscape else (w, h)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(section, side, Cm(1.9))

while i < len(lines):
    ln = lines[i]
    if ln.startswith("|"):
        block = []
        while i < len(lines) and lines[i].startswith("|"):
            block.append(lines[i]); i += 1
        add_table(block)
        continue
    if ln.strip() == "---":
        pending_break = True
    elif ln.startswith("# "):
        brk(doc.add_heading(ln[2:], level=1))
    elif ln.startswith("## "):
        brk(doc.add_heading(ln[3:], level=2))
    elif ln.startswith("!["):
        path = re.search(r"\(([^)]+)\)", ln).group(1)
        if "fig3" in path:  # the big model gets its own landscape page
            set_orient(doc.add_section(WD_SECTION.NEW_PAGE), True)
            doc.add_picture(os.path.join(ROOT, path), height=Cm(21.0 - 3.8 - 1.0))
            set_orient(doc.add_section(WD_SECTION.NEW_PAGE), False)
        else:
            doc.add_picture(os.path.join(ROOT, path), width=TEXT_W)
    elif ln.startswith("- "):
        add_inline(brk(doc.add_paragraph(style="List Bullet")), ln[2:])
    elif re.match(r"^\d+\. ", ln):
        p = brk(doc.add_paragraph())
        p.paragraph_format.left_indent = Cm(0.8)
        add_inline(p, ln)
    elif ln.strip():
        add_inline(brk(doc.add_paragraph()), ln)
    i += 1

doc.save(OUT)
print("saved", OUT)
