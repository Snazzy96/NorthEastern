"""Builds the Milestone #5 slide deck (Part I of the recorded presentation, about 5 minutes).

Usage: python build_m5_pptx.py <out.pptx>
Reuses the Milestone 2 EER and UML images. Speaker notes come from the matching script section.
"""
import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

HERE = os.path.dirname(os.path.abspath(__file__))
M2 = os.path.join(HERE, "..", "milestone2")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "Houston_Milestone5_HomeRelay.pptx")

NAVY = RGBColor(0x1F, 0x3A, 0x5F)
TEAL = RGBColor(0x2A, 0x7F, 0x8F)
INK = RGBColor(0x22, 0x22, 0x22)
GRAY = RGBColor(0x6B, 0x72, 0x80)
LIGHT = RGBColor(0xEE, 0xF3, 0xF7)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Calibri"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height
BLANK = prs.slide_layouts[6]
slide_no = [0]


def text_box(slide, x, y, w, h, paras, size=22, color=INK, bold=False, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP, space_after=8, bullet=False):
    """paras: list of str, or list of list-of-(text, fmt) runs. fmt letters: b bold, i italic, u underline, t teal."""
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    for i, p_data in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        runs = [(p_data, "")] if isinstance(p_data, str) else p_data
        if bullet:
            set_bullet(p)
        for txt, fmt in runs:
            r = p.add_run()
            r.text = txt
            f = r.font
            f.name = FONT
            f.size = Pt(size)
            f.bold = bold or "b" in fmt
            f.italic = "i" in fmt
            f.underline = "u" in fmt
            f.color.rgb = TEAL if "t" in fmt else color
    return tb


def set_bullet(p, indent=Inches(0.32)):
    """Real bullet with a hanging indent, so wrapped lines line up under the text."""
    from pptx.oxml.ns import qn
    pPr = p._p.get_or_add_pPr()
    pPr.set("marL", str(int(indent)))
    pPr.set("indent", str(-int(indent)))
    for tag in ("a:buClr", "a:buFont", "a:buChar"):
        el = pPr.find(qn(tag))
        if el is not None:
            pPr.remove(el)
    clr = pPr.makeelement(qn("a:buClr"), {})
    srgb = clr.makeelement(qn("a:srgbClr"), {"val": "2A7F8F"})
    clr.append(srgb)
    pPr.append(clr)
    pPr.append(pPr.makeelement(qn("a:buFont"), {"typeface": "Arial"}))
    pPr.append(pPr.makeelement(qn("a:buChar"), {"char": "•"}))


def rect(slide, x, y, w, h, fill, line=None, shape=MSO_SHAPE.RECTANGLE):
    s = slide.shapes.add_shape(shape, x, y, w, h)
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
    s.shadow.inherit = False
    return s


def new_slide(title, notes=""):
    s = prs.slides.add_slide(BLANK)
    slide_no[0] += 1
    if title:
        text_box(s, Inches(0.6), Inches(0.35), Inches(12.1), Inches(0.9), [title], size=34, color=NAVY, bold=True,
                 anchor=MSO_ANCHOR.MIDDLE)
        rect(s, Inches(0.6), Inches(1.25), Inches(1.4), Inches(0.07), TEAL)
        text_box(s, Inches(0.6), Inches(7.0), Inches(9), Inches(0.35), ["HomeRelay  |  DADS 6700 Milestone 5"],
                 size=12, color=GRAY)
        text_box(s, Inches(11.7), Inches(7.0), Inches(1.0), Inches(0.35), [str(slide_no[0])], size=12, color=GRAY,
                 align=PP_ALIGN.RIGHT)
    if notes:
        s.notes_slide.notes_text_frame.text = notes
    return s


def picture_fit(slide, path, x, y, max_w, max_h):
    from PIL import Image
    w_px, h_px = Image.open(path).size
    scale = min(max_w / w_px, max_h / h_px)
    w, h = int(w_px * scale), int(h_px * scale)
    pic = slide.shapes.add_picture(path, x + (max_w - w) // 2, y + (max_h - h) // 2, w, h)
    pic.line.color.rgb = RGBColor(0xD0, 0xD5, 0xDB)
    return pic


# Speaker notes: pulled from the script so the deck and the script never drift apart
NOTES = {}
script_path = os.path.join(HERE, "m5_speaker_script.md")
if os.path.exists(script_path):
    import re
    txt = open(script_path, encoding="utf-8").read()
    for m in re.finditer(r"(?ms)^#### Slide (\d+)[^\n]*\n(.*?)(?=^#### |^### |^## |\Z)", txt):
        body = "\n".join(l for l in m.group(2).strip().splitlines() if not l.startswith("*["))
        NOTES[int(m.group(1))] = body.strip()

# ---------------------------------------------------------------- 1. title
s = new_slide("", NOTES.get(1, ""))
slide_no[0] = 1
rect(s, 0, 0, SW, SH, NAVY)
rect(s, Inches(0.9), Inches(3.55), Inches(1.8), Inches(0.08), TEAL)
text_box(s, Inches(0.9), Inches(1.7), Inches(11.5), Inches(1.8),
         ["HomeRelay", "A Database for Rental Repairs, From Tenant Report to Paid Invoice"],
         size=26, color=WHITE)
s.shapes[-1].text_frame.paragraphs[0].runs[0].font.size = Pt(60)
s.shapes[-1].text_frame.paragraphs[0].runs[0].font.bold = True
text_box(s, Inches(0.9), Inches(4.0), Inches(11.5), Inches(2.0),
         ["Alexander Houston", "DADS 6700 Data Management for Analytics, Milestone 5", "December 2026"],
         size=22, color=RGBColor(0xC9, 0xD6, 0xE3), space_after=6)

# ---------------------------------------------------------------- 2. problem
s = new_slide("The problem: small landlords run repairs from their phone", NOTES.get(2, ""))
text_box(s, Inches(0.6), Inches(1.6), Inches(12.1), Inches(1.2), [
    [("About 46% of U.S. rental units are in 1 to 4 unit buildings, ", ""), ("and most of those owners handle repairs themselves.", "b")],
    [("Today it's texts, phone contacts, and a spreadsheet.", "")],
], size=22)
cards = [
    ("Landlord", "What's open, who's on it, and what will it cost?"),
    ("Tenant", "Did anyone see my report? When is help coming?"),
    ("Vendor", "A clear job offer, and an easy way to accept, quote, and invoice"),
]
for i, (who, need) in enumerate(cards):
    x = Inches(0.6 + i * 4.1)
    rect(s, x, Inches(3.35), Inches(3.8), Inches(2.7), LIGHT)
    rect(s, x, Inches(3.35), Inches(3.8), Inches(0.09), TEAL)
    text_box(s, x + Inches(0.25), Inches(3.6), Inches(3.3), Inches(0.6), [who], size=26, color=NAVY, bold=True)
    text_box(s, x + Inches(0.25), Inches(4.3), Inches(3.3), Inches(1.7), [need], size=22)
text_box(s, Inches(0.6), Inches(6.3), Inches(12.1), Inches(0.5),
         ["Source: HUD and U.S. Census Bureau, 2021 Rental Housing Finance Survey (2022)"], size=12, color=GRAY)

# ---------------------------------------------------------------- 3. requirements
s = new_slide("Requirements: the repair workflow", NOTES.get(3, ""))
steps = ["Tenant scans QR code", "Ticket: trade and urgency", "Offered to vendors in call order", "Quote", "Invoice"]
x0, w = Inches(0.6), Inches(2.5)
step = Emu(int(w * 0.96))
for i, st in enumerate(steps):
    x = x0 + i * step
    chev = rect(s, x, Inches(1.6), w, Inches(1.5), NAVY if i % 2 == 0 else TEAL,
                shape=MSO_SHAPE.CHEVRON if i else MSO_SHAPE.PENTAGON)
    chev.adjustments[0] = 0.3  # shallower point, so there's room for the label
    left_pad = Inches(0.12) if i == 0 else Inches(0.45)
    text_box(s, x + left_pad, Inches(1.6), w - left_pad - Inches(0.42), Inches(1.5), [st], size=19, color=WHITE,
             bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
text_box(s, Inches(0.6), Inches(3.55), Inches(12.1), Inches(3.3), [
    [("Every offer, response, quote, and invoice is its own record, ", "b"), ("nothing gets overwritten", "")],
    [("A ticket only goes to vendors on ", ""), ("that landlord's", "b"), (" list, in that landlord's calling order", "")],
    [("One accepted offer per ticket, and only the assigned vendor can invoice it", "")],
    [("Amounts above zero, ratings 1 to 5, statuses from fixed lists", "")],
], size=22, bullet=True, space_after=14)

# ---------------------------------------------------------------- 4. EER
s = new_slide("Conceptual model: EER", NOTES.get(4, ""))
picture_fit(s, os.path.join(M2, "m2_eer.png"), Inches(0.4), Inches(1.45), Inches(8.5), Inches(5.5))
text_box(s, Inches(9.1), Inches(1.6), Inches(3.9), Inches(5.3), [
    [("APP_USER", "b"), (" superclass, total and overlapping, so one person can be a landlord and a vendor", "")],
    [("Weak entity types: ", ""), ("UNIT", "b"), (" and ", ""), ("DISPATCH_ATTEMPT", "b")],
    [("WORKS_WITH", "b"), (" is M:N, with CallOrder on the pair", "")],
    [("Cardinalities read look-across", "")],
], size=20, bullet=True, space_after=16)

# ---------------------------------------------------------------- 5. UML
s = new_slide("Conceptual model: UML class diagram", NOTES.get(5, ""))
picture_fit(s, os.path.join(M2, "m2_uml.png"), Inches(0.4), Inches(1.45), Inches(8.5), Inches(5.5))
text_box(s, Inches(9.1), Inches(1.6), Inches(3.9), Inches(5.3), [
    [("Same model, multiplicities at the far end of each line", "")],
    [("Weak entities become ", ""), ("compositions", "b"), (" with a qualifier", "")],
    [("WorksWith", "b"), (" and ", ""), ("PreferredAt", "b"), (" are association classes", "")],
    [("OCL notes", "b"), (" hold the rules the diagram can't draw", "")],
], size=20, bullet=True, space_after=16)

# ---------------------------------------------------------------- 6. mapping
s = new_slide("Relational model: how the EER became 14 relations", NOTES.get(6, ""))
text_box(s, Inches(0.6), Inches(1.6), Inches(12.1), Inches(5.3), [
    [("Superclass and subclasses: ", "b"), ("one table each, keyed on UserID, so one person can hold two roles", "")],
    [("Weak entities: ", "b"), ("owner's key plus partial key, like (PropertyID, UnitNumber)", "")],
    [("1:N relationships: ", "b"), ("foreign key on the many side, NOT NULL when the other side is required", "")],
    [("M:N relationships: ", "b"), ("LANDLORD_VENDOR and PREFERRED_VENDOR, keyed on both IDs", "")],
    [("Multi-valued attributes: ", "b"), ("photos and quote line items get their own tables", "")],
    [("Derived FinalCost: ", "b"), ("not stored, it's added up from the invoices when you query it", "")],
], size=22, bullet=True, space_after=16)


# ---------------------------------------------------------------- 7-8. relation tables
def rel_table(slide, rows):
    """rows: (relation, [(col, pk, fk)], points_to)"""
    n = len(rows) + 1
    shp = slide.shapes.add_table(n, 3, Inches(0.6), Inches(1.5), Inches(12.1), Inches(0.5 * n))
    tbl = shp.table
    tbl.first_row = True
    for c, wd in enumerate((Inches(2.9), Inches(6.2), Inches(3.0))):
        tbl.columns[c].width = wd

    def fill_cell(cell, runs, bold=False, color=INK, bg=WHITE):
        cell.fill.solid()
        cell.fill.fore_color.rgb = bg
        cell.margin_top = cell.margin_bottom = Inches(0.04)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf = cell.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        for txt, fmt in runs:
            r = p.add_run()
            r.text = txt
            r.font.name, r.font.size = FONT, Pt(19)
            r.font.bold = bold or "b" in fmt
            r.font.italic = "i" in fmt
            r.font.underline = "u" in fmt
            r.font.color.rgb = color

    for c, h in enumerate(("Relation", "Columns", "Foreign keys point to")):
        fill_cell(tbl.cell(0, c), [(h, "")], bold=True, color=WHITE, bg=NAVY)
    for i, (rel, cols, to) in enumerate(rows, start=1):
        bg = LIGHT if i % 2 == 0 else WHITE
        fill_cell(tbl.cell(i, 0), [(rel, "b")], bg=bg)
        runs = []
        for j, (col, pk, fk) in enumerate(cols):
            runs.append((col, ("u" if pk else "") + ("i" if fk else "")))
            if j < len(cols) - 1:
                runs.append((", ", ""))
        fill_cell(tbl.cell(i, 1), runs, bg=bg)
        fill_cell(tbl.cell(i, 2), [(to, "")], bg=bg)
    text_box(slide, Inches(0.6), Inches(6.58), Inches(12.1), Inches(0.4),
             [[("Underlined", "u"), (" = primary key     ", ""), ("Italic", "i"), (" = foreign key", "")]], size=18, color=GRAY)


def C(name, pk=False, fk=False):
    return (name, pk, fk)


s = new_slide("Relational model: people, places, and vendor lists", NOTES.get(7, ""))
rel_table(s, [
    ("APP_USER", [C("UserID", pk=True), C("Name"), C("Phone"), C("Email (unique)")], ""),
    ("LANDLORD", [C("UserID", True, True), C("SubscriptionStatus"), C("SpendingLimit"), C("ApprovalRequired")], "APP_USER"),
    ("TENANT", [C("UserID", True, True), C("PropertyID", fk=True), C("UnitNumber", fk=True), C("IsActive")], "APP_USER, UNIT"),
    ("VENDOR", [C("UserID", True, True), C("Trade"), C("AfterHours")], "APP_USER"),
    ("PROPERTY", [C("PropertyID", pk=True), C("LandlordID", fk=True), C("PropertyName"), C("Street, City, State, Zip")], "LANDLORD"),
    ("UNIT", [C("PropertyID", True, True), C("UnitNumber", pk=True), C("QRCode (unique)"), C("Occupied")], "PROPERTY"),
    ("LANDLORD_VENDOR", [C("LandlordID", True, True), C("VendorID", True, True), C("CallOrder")], "LANDLORD, VENDOR"),
    ("PREFERRED_VENDOR", [C("PropertyID", True, True), C("VendorID", True, True), C("Priority")], "PROPERTY, VENDOR"),
])

s = new_slide("Relational model: the repair workflow", NOTES.get(8, ""))
rel_table(s, [
    ("TICKET", [C("TicketID", pk=True), C("PropertyID", fk=True), C("UnitNumber", fk=True), C("TenantID", fk=True),
                C("AssignedVendorID", fk=True), C("Description, Trade, Urgency, Status, EstLow, EstHigh, ReportedAt, ResolvedAt, Rating")],
     "UNIT, TENANT, VENDOR"),
    ("TICKET_PHOTO", [C("TicketID", True, True), C("PhotoURL", pk=True)], "TICKET"),
    ("DISPATCH_ATTEMPT", [C("TicketID", True, True), C("AttemptNo", pk=True), C("VendorID", fk=True),
                          C("OfferedAt, Response, RespondedAt, ShowedUp")], "TICKET, VENDOR"),
    ("QUOTE", [C("QuoteID", pk=True), C("TicketID", fk=True), C("VendorID", fk=True), C("QuoteAmount, QuoteStatus, ExpiresOn")],
     "TICKET, VENDOR"),
    ("QUOTE_LINE_ITEM", [C("QuoteID", True, True), C("LineNo", pk=True), C("ItemDescription, LineAmount")], "QUOTE"),
    ("INVOICE", [C("InvoiceID", pk=True), C("TicketID", fk=True), C("VendorID", fk=True),
                 C("InvoiceAmount, InvoiceDate, InvoiceStatus")], "TICKET, VENDOR"),
])

# ---------------------------------------------------------------- 9. normalization + constraints
s = new_slide("Normalization and the rules MySQL enforces", NOTES.get(9, ""))
for i, (head, items) in enumerate([
    ("Normalization", [
        "Started from the landlord's spreadsheet, one row per ticket",
        "1NF: photo and quote line lists move to their own tables",
        "2NF and 3NF: vendor phone depends on the vendor, not the ticket, so vendor facts move out",
        "All 14 relations end up in BCNF",
    ]),
    ("Enforced in MySQL 8.4", [
        "20 CHECK constraints: amounts above zero, ratings 1 to 5, fixed status lists",
        "5 triggers for rules that cross tables, like \"only offer to vendors on this landlord's list\"",
        "Foreign keys stay on RESTRICT, so history isn't deleted",
        "The app logs in as a read-only user",
    ]),
]):
    x = Inches(0.6 + i * 6.2)
    rect(s, x, Inches(1.6), Inches(5.9), Inches(5.15), LIGHT)
    text_box(s, x + Inches(0.25), Inches(1.75), Inches(5.4), Inches(0.6), [head], size=26, color=NAVY, bold=True)
    text_box(s, x + Inches(0.25), Inches(2.45), Inches(5.4), Inches(4.2), items, size=20, bullet=True, space_after=12)

# ---------------------------------------------------------------- 10. demos
s = new_slide("Next: the live demos", NOTES.get(10, ""))
demos = [
    ("1", "MySQL Workbench", "9 queries, from a simple filter up to subqueries in SELECT and FROM"),
    ("2", "MongoDB Compass", "HomeRelay data as documents, with simple, multi-condition, and aggregate queries"),
    ("3", "Python app", "Jupyter notebook on the same MySQL database, 4 queries and 4 charts"),
]
for i, (n, tool, what) in enumerate(demos):
    x = Inches(0.6 + i * 4.1)
    rect(s, x, Inches(1.7), Inches(3.8), Inches(4.2), LIGHT)
    circ = rect(s, x + Inches(0.25), Inches(1.95), Inches(0.8), Inches(0.8), TEAL, shape=MSO_SHAPE.OVAL)
    p = circ.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = n
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = FONT, Pt(26), True, WHITE
    text_box(s, x + Inches(0.25), Inches(3.0), Inches(3.3), Inches(0.6), [tool], size=26, color=NAVY, bold=True)
    text_box(s, x + Inches(0.25), Inches(3.7), Inches(3.3), Inches(2.1), [what], size=21)
text_box(s, Inches(0.6), Inches(6.2), Inches(12.1), Inches(0.6),
         ["Sample data is synthetic: 20 landlords, 22 properties, 37 units, 60 tickets (Jan to Oct 2026)"], size=20, color=GRAY)

# ---------------------------------------------------------------- 11. closing
s = new_slide("", NOTES.get(11, ""))
rect(s, 0, 0, SW, SH, NAVY)
rect(s, Inches(0.9), Inches(3.05), Inches(1.8), Inches(0.08), TEAL)
text_box(s, Inches(0.9), Inches(1.8), Inches(11.5), Inches(1.2), ["Thanks for watching"], size=54, color=WHITE, bold=True)
text_box(s, Inches(0.9), Inches(3.5), Inches(11.5), Inches(2.5), [
    "14 relations, 20 CHECK constraints, 5 triggers",
    "9 SQL queries, a MongoDB version, and a Python app with 4 charts",
    "Alexander Houston, DADS 6700",
], size=24, color=RGBColor(0xC9, 0xD6, 0xE3), space_after=10)

prs.core_properties.author = prs.core_properties.last_modified_by = "Alexander Houston"
prs.core_properties.title = "HomeRelay, Milestone 5"
prs.save(OUT)
print("saved", OUT, "slides:", len(prs.slides), "notes found for:", sorted(NOTES))
