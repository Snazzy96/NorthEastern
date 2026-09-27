"""Builds the Milestone #1 proposal as an APA 7 student paper.

Canvas spec: Word or PDF, 2-3 pages excluding references, 12 pt Arial, 1 in margins,
double spaced, APA style. APA 7 student format adds: title page (bold title 3-4 lines
down, then name, affiliation, course, instructor, due date), page number top right on
every page, bold centered title repeated on page 2, Level 1 headings centered bold,
Level 2 flush left bold, references on a new page with 0.5 in hanging indents.

Usage: python build_proposal_docx.py <out.docx>
"""
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import sys

OUT = sys.argv[1]

TITLE = "HomeRelay: Tracking Rental Repairs From Tenant Report to Paid Invoice"
TITLE_PAGE = [
    "Alexander Houston",
    "Department of Mechanical and Industrial Engineering, Northeastern University",
    "DADS 6700: Data Management for Analytics",
    "Dr. Chinthaka Dinesh",
    "September 27, 2026",
]

BODY = [
    ("h", "Background Information"),
    ("p", "About 46% of the 49.5 million U.S. rental units are in properties with one to four units, and 70% of those properties are owned by individual investors (U.S. Department of Housing and Urban Development & U.S. Census Bureau, 2022). Only about 22% are professionally managed, so most owners handle repairs themselves, through a phone full of tenant texts and a short list of vendors who may not answer."),
    ("p", "I'm building HomeRelay, a maintenance app for landlords with 1 to 10 units. A tenant scans a QR code in their unit and reports a problem, no app or login needed. HomeRelay sorts it by trade and urgency, contacts the landlord's vendors one at a time until someone accepts, and collects the quote and invoice. For this project I'm designing the database for that workflow from scratch, not copying the live system. The scope is that workflow plus its analytics. Rent, leases, and the AI triage logic are left out."),
    ("h", "Business Problems"),
    ("p", "Each of the three users has a different problem. For the landlord it's visibility and control, meaning which issues are open, which vendor is on each job, what it costs, and a chance to approve spending before it happens instead of finding out from an invoice. Today that information sits in texts, phone contacts, and a spreadsheet, which is the file-based approach Lemahieu et al. (2018, Chapter 1) describe, the same vendor's number is saved in three places, gets changed in one, and goes stale in the others."),
    ("p", "For the tenant it's being heard. A tenant with a leak at 11 p.m. doesn't know if anyone saw the message or when help is coming, so they need a confirmation and an ETA. For the vendor it's noise. They get texts from many landlords and skip unclear ones, so they need a clear offer and an easy way to accept, pass, quote, and invoice."),
    ("p", "On the analytics side, the landlord wants to know which vendors accept fastest and actually show up, how repair costs differ by trade and property, and how close the first estimate lands to the final bill. That only works if every offer, response, quote, and invoice is stored as its own record instead of being overwritten."),
    ("h", "Requirements"),
    ("p", "Following Lemahieu et al. (2018, Chapter 3), these requirements don't assume a specific database management system, so they can become an enhanced entity relationship (EER) model in Milestone 2. Landlords, tenants, and vendors each have a number, name, phone, and email. Landlords also have a subscription status, a spending limit, and whether jobs need their approval first. Tenants are marked active or inactive, since past tenants stay on file, and vendors have a trade and an after-hours flag. Each property has a number, name, and address (street, city, state, zip), and each unit has a number, a unique QR code, and occupancy status."),
    ("p", "Each ticket stores a number, description, photos, trade, urgency (emergency, high, medium, low), status, estimated cost range, final cost, dates reported and resolved, and the tenant's 1 to 5 rating. Each time a vendor is offered a ticket, a dispatch attempt records the attempt number, time offered, response (accept, pass, or no reply), response time, and whether the vendor showed up. Quotes store an amount, line items, status, and expiration date, and invoices store an amount, date, and status (pending, approved, paid, disputed). Money amounts have to be greater than zero."),
    ("h2", "Other Requirements"),
    ("li", "A landlord owns one to many properties, a property has exactly one landlord."),
    ("li", "A property has one to many units, a unit belongs to exactly one property."),
    ("li", "A unit has zero to many tenants (roommates), a tenant has exactly one unit."),
    ("li", "A landlord has zero to many vendors and a vendor works for one to many landlords, with the landlord's own calling order stored for each pair."),
    ("li", "A property has zero to many preferred vendors and a vendor can be preferred at zero to many properties, with a priority stored for each pair."),
    ("li", "A unit has zero to many tickets, a ticket is for exactly one unit. A tenant reports zero to many tickets, a ticket has zero or one reporting tenant, since landlords can open tickets too."),
    ("li", "A ticket has zero to many dispatch attempts, each attempt links one ticket to one vendor, and the attempt number only means something within its ticket."),
    ("li", "A ticket has zero or one assigned vendor, a vendor gets zero to many tickets."),
    ("li", "A ticket gets zero to many quotes (for a second opinion) and zero to many invoices, each quote and invoice has exactly one ticket and one vendor."),
    ("li", "Rules the EER diagram can't show will be documented separately (Lemahieu et al., 2018, Chapter 3). An emergency still goes out for a landlord who approves every job first if they don't answer within a short window, but gas, fire, and carbon monoxide reports never go to a vendor (the tenant is told to call 911). A cost above the landlord's spending limit needs approval, and a vendor who passes or doesn't reply in time is replaced by the next one on the list."),
]

# APA 7 reference list: alphabetical, (pre, italic title, post)
REFS = [
    ("Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). ", "Principles of database management: The practical guide to storing, managing and analyzing big and small data", ". Cambridge University Press. https://doi.org/10.1017/9781316888773"),
    ("U.S. Department of Housing and Urban Development & U.S. Census Bureau. (2022, November 29). ", "HUD and Census Bureau release findings of 2021 Rental Housing Finance Survey", " [Press release]. https://archives.hud.gov/news/2022/pr22-242.cfm"),
]

doc = Document()
sec = doc.sections[0]
sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Inches(1)

st = doc.styles["Normal"]
st.font.name = "Arial"
st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
pf = st.paragraph_format
pf.line_spacing_rule = WD_LINE_SPACING.DOUBLE
pf.space_before = Pt(0)
pf.space_after = Pt(0)
pf.widow_control = True

# Page number, top right, every page (APA 7 student papers have no running head)
hp = sec.header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
hp.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
run = hp.add_run()
for tag, text in (("begin", None), (None, "PAGE"), ("separate", None), (None, None), ("end", None)):
    if tag:
        el = OxmlElement("w:fldChar")
        el.set(qn("w:fldCharType"), tag)
    elif text:
        el = OxmlElement("w:instrText")
        el.set(qn("xml:space"), "preserve")
        el.text = text
    else:
        el = OxmlElement("w:t")
        el.text = "1"
    run._r.append(el)


def para(text="", bold=False, align=None, indent=True, new_page=False, keep_next=False):
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.first_line_indent = Inches(0.5)
    if align is not None:
        p.alignment = align
    if new_page:
        p.paragraph_format.page_break_before = True
    if keep_next:
        p.paragraph_format.keep_with_next = True
    if text:
        p.add_run(text).bold = bold
    return p


CENTER = WD_ALIGN_PARAGRAPH.CENTER

# Title page: title three double-spaced lines down, one blank line, then the byline block
for _ in range(3):
    para(indent=False)
para(TITLE, bold=True, align=CENTER, indent=False)
para(indent=False)
for line in TITLE_PAGE:
    para(line, align=CENTER, indent=False)

# Body starts on page 2 with the title repeated
para(TITLE, bold=True, align=CENTER, indent=False, new_page=True)
n = 0
for kind, text in BODY:
    if kind == "h":
        para(text, bold=True, align=CENTER, indent=False, keep_next=True)
    elif kind == "h2":
        para(text, bold=True, indent=False, keep_next=True)
    elif kind == "p":
        para(text)
    elif kind == "li":
        n += 1
        p = para(f"{n}. {text}", indent=False)
        p.paragraph_format.left_indent = Inches(0.5)
        p.paragraph_format.first_line_indent = Inches(-0.25)

# References on their own page (excluded from the page count)
para("References", bold=True, align=CENTER, indent=False, new_page=True)
for pre, ital, post in REFS:
    p = para(indent=False)
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    p.add_run(pre)
    p.add_run(ital).italic = True
    p.add_run(post)

# File properties: Alex as author, real build time, no template leftovers
from datetime import datetime, timezone
cp = doc.core_properties
cp.author = cp.last_modified_by = "Alexander Houston"
cp.comments = ""
cp.title = TITLE
cp.revision = 1
cp.created = cp.modified = datetime.now(timezone.utc).replace(microsecond=0)

# Modern layout mode (the template ships as Word 2010 compatibility mode)
for cs in doc.settings.element.iter(qn("w:compatSetting")):
    if cs.get(qn("w:name")) == "compatibilityMode":
        cs.set(qn("w:val"), "15")

doc.save(OUT)

# Drop the template's stock thumbnail and stale app stats (Word rewrites app.xml on save)
import zipfile, shutil, re, os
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

body_words = sum(len(t.split()) for k, t in BODY)
print("saved", OUT, "body words:", body_words)
