"""Build 14-cheat-sheet.docx from 14-cheat-sheet.md.
A4, narrow margins, 3 newspaper columns, Arial 6.5 pt body. Markup: **bold**, __underline__, *italic*, \\* literal.
Markdown tables (| a | b |) render full column width; <!-- widths: 1,2 --> before a table fixes column ratios.
<!-- small --> ... <!-- /small --> renders the enclosed block at BODY - 0.7 pt.
Usage: python build_cheat_sheet.py [body_pt] [src.md] [out.docx]
Run with the system python (python-docx) from this folder."""
import re
import sys
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

BODY = float(sys.argv[1]) if len(sys.argv) > 1 else 6.5
SRC = sys.argv[2] if len(sys.argv) > 2 else "14-cheat-sheet.md"
OUT = sys.argv[3] if len(sys.argv) > 3 else "14-cheat-sheet.docx"
SMALL = BODY - 0.7  # size inside <!-- small --> ... <!-- /small --> blocks
TAB = BODY - 0.3
MARGIN = 0.85
GAP = 0.25
COLW = (21.0 - 2 * MARGIN - 2 * GAP) / 3
NAVY = RGBColor(0x1F, 0x3B, 0x8A)


def set_cols(section):
    sp = section._sectPr
    for old in sp.findall(qn("w:cols")):
        sp.remove(old)
    cols = OxmlElement("w:cols")
    cols.set(qn("w:num"), "3"); cols.set(qn("w:space"), str(int(GAP / 2.54 * 1440))); cols.set(qn("w:sep"), "1")
    sp.append(cols)


def fmt(p, size, exact=None):
    pf = p.paragraph_format
    pf.space_before = Pt(0); pf.space_after = Pt(0)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.line_spacing = Pt(exact or size * 1.13)
    pf.widow_control = False


def shade(el, fill):
    tcPr = el.get_or_add_tcPr() if hasattr(el, "get_or_add_tcPr") else el
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def para_shade(p, fill):
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), fill)
    pPr.append(shd)


def runs(p, text, size, bold=False, color=None):
    """Inline markup parser with toggles."""
    b, u, i = bold, False, False
    buf = []

    def flush():
        if buf:
            r = p.add_run("".join(buf)); r.font.size = Pt(size); r.font.name = "Arial"
            r.bold = b; r.italic = i; r.underline = u
            if color is not None:
                r.font.color.rgb = color
            buf.clear()
    k = 0
    while k < len(text):
        if text.startswith("\\*", k):
            buf.append("*"); k += 2; continue
        if text.startswith("**", k):
            flush(); b = not b if not bold else b; k += 2; continue
        if text.startswith("__", k):
            flush(); u = not u; k += 2; continue
        if text[k] == "*":
            flush(); i = not i; k += 1; continue
        buf.append(text[k]); k += 1
    flush()


def add_table(doc, rows, fixed=None, size=None):
    size = size or TAB
    ncol = len(rows[0])
    t = doc.add_table(rows=len(rows), cols=ncol)
    t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.LEFT; t.autofit = False
    tblPr = t._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for side, v in (("top", 0), ("bottom", 0), ("left", 35), ("right", 35)):
        e = OxmlElement("w:" + side); e.set(qn("w:w"), str(v)); e.set(qn("w:type"), "dxa"); mar.append(e)
    tblPr.append(mar)
    # widths proportional to the longest text in each column (dampened)
    lens = [max(len(re.sub(r"[*_\\]", "", r[c])) for r in rows) for c in range(ncol)]
    weights = [max(6, L) ** 0.75 for L in lens]
    tot = sum(weights)
    widths = [COLW * w / tot for w in weights]
    if fixed:
        widths = [COLW * w / sum(fixed) for w in fixed]
    for ri, r in enumerate(rows):
        for ci, txt in enumerate(r):
            cell = t.cell(ri, ci); cell.width = Cm(widths[ci])
            p = cell.paragraphs[0]; fmt(p, size)
            runs(p, txt.strip(), size, bold=(ri == 0))
            if ri == 0:
                shade(cell._tc, "D9E1F2")
            # keep the whole table together: every row but the last sticks to the next one
            if ri < len(rows) - 1:
                p.paragraph_format.keep_with_next = True
        trPr = t.rows[ri]._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit"); trPr.append(cs)
    # grid widths
    grid = t._tbl.tblGrid
    for gc, w in zip(grid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(int(w / 2.54 * 1440)))
    return t


def build():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0); sec.page_height = Cm(29.7)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Cm(MARGIN))
    sec.header_distance = Cm(0.3); sec.footer_distance = Cm(0.3)
    set_cols(sec)
    st = doc.styles["Normal"]; st.font.name = "Arial"; st.font.size = Pt(BODY)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    first = True
    lines = open(SRC, encoding="utf-8").read().splitlines()
    started = False
    table = []
    pending = []
    cur = [BODY]

    def flush_table():
        if table:
            # the line introducing the table stays with it
            if doc.paragraphs:
                doc.paragraphs[-1].paragraph_format.keep_with_next = True
            add_table(doc, [[c for c in row] for row in table], pending.pop() if pending else None, cur[0] - 0.3)
            table.clear()
            sp = doc.add_paragraph(); fmt(sp, 1, 1.5)

    for line in lines:
        s = line.rstrip()
        if s.startswith("|"):
            if re.match(r"^\|[-| :]+\|$", s):
                continue
            table.append([c for c in s.strip("|").split("|")])
            continue
        flush_table()
        if s == "<!-- small -->":
            cur[0] = SMALL; continue
        if s == "<!-- /small -->":
            cur[0] = BODY; continue
        mw = re.match(r"^<!-- widths: ([\d.,]+) -->$", s)
        if mw:
            pending.append([float(x) for x in mw.group(1).split(',')]); continue
        if s.startswith("# "):
            p = doc.add_paragraph(); first = False
            fmt(p, 8, 9.5); para_shade(p, "1F3B8A")
            runs(p, "DADS6700 MIDTERM  |  A. Houston  |  M1-7", 7.5, bold=True, color=RGBColor(255, 255, 255))
            continue
        if s.startswith("## "):
            started = True
            p = doc.add_paragraph(); fmt(p, 7.5, 9); para_shade(p, "1F3B8A")
            p.paragraph_format.keep_with_next = True
            runs(p, s[3:], 7.5, bold=True, color=RGBColor(255, 255, 255))
            continue
        if not started or not s:
            continue
        if s.startswith("### "):
            p = doc.add_paragraph(); fmt(p, 7, 8.2); p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(1)
            pPr = p._p.get_or_add_pPr(); bdr = OxmlElement("w:pBdr"); bot = OxmlElement("w:bottom")
            for k, v in (("w:val", "single"), ("w:sz", "4"), ("w:space", "0"), ("w:color", "1F3B8A")):
                bot.set(qn(k), v)
            bdr.append(bot); pPr.append(bdr)
            runs(p, s[4:], 7, bold=True, color=NAVY)
            continue
        m = re.match(r"^!\[\]\((.+?)\)\{w=([\d.]+)\}$", s)
        if m:
            p = doc.add_paragraph(); fmt(p, BODY); p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run().add_picture(m.group(1), width=Cm(float(m.group(2))))
            continue
        if s.startswith("  - "):
            p = doc.add_paragraph(); fmt(p, cur[0])
            p.paragraph_format.left_indent = Cm(0.42); p.paragraph_format.first_line_indent = Cm(-0.16)
            runs(p, "◦ " + s[4:], cur[0])
            continue
        if s.startswith("- "):
            p = doc.add_paragraph(); fmt(p, cur[0])
            p.paragraph_format.left_indent = Cm(0.18); p.paragraph_format.first_line_indent = Cm(-0.18)
            runs(p, "• " + s[2:], cur[0])
            continue
        p = doc.add_paragraph(); fmt(p, cur[0])
        if s.startswith("**"):
            # bold lead-in lines (STEP headers, "NOTES:") stay with what follows
            p.paragraph_format.keep_with_next = True
        runs(p, s, cur[0])
    flush_table()
    doc.save(OUT)
    print("saved", OUT, "body", BODY, "colw %.2f cm" % COLW)


build()
