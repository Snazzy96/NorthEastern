from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK
import sys

OUT = sys.argv[1]

TITLE = "HomeRelay: Tracking Rental Maintenance From Tenant Report to Paid Invoice"
HEADER_LINES = [
    "Alexander Houston",
    "DADS 6700 Data Management for Analytics, Milestone #1: Project Proposal",
]

BODY = [
    ("h", "Background Information"),
    ("p", "Nearly half of the 49.5 million rental units in the U.S. are in properties with one to four units, and 70% of those small properties are owned by individual investors (U.S. Department of Housing and Urban Development [HUD] & U.S. Census Bureau, 2022). Only about 22% of them are professionally managed, so most owners handle repairs themselves, usually through a phone full of tenant texts and a short list of vendors who may or may not answer."),
    ("p", "I'm building HomeRelay, a maintenance app for landlords with 1 to 10 units, and it's my use case for this project. A tenant scans a QR code in their unit and reports a problem, no app or login needed. HomeRelay sorts it by trade and urgency, contacts the landlord's vendors one at a time until someone accepts, and collects the quote and invoice. For this project I'm designing the database for that core workflow from scratch, not copying the live system."),
    ("h", "Business Problems"),
    ("p", "Each of the three users has a different problem. The landlord needs visibility and control, meaning which issues are open, which vendor is on each job, what it costs, and a chance to approve spending before it happens instead of finding out from an invoice. The tenant needs to be heard, a tenant with a leak at 11 p.m. doesn't know if anyone saw the message or when a vendor is coming. The vendor gets job texts from a lot of landlords and ignores the unclear ones, so they need a clear offer and an easy way to accept, pass, quote, and invoice."),
    ("p", "On the analytics side, the landlord wants to know which vendors accept fastest and actually show up, how repair costs differ by trade and property, and how close the first estimate lands to the final bill. That only works if every offer, response, quote, and invoice is stored as its own record instead of being overwritten."),
    ("h", "Requirements"),
    ("p", "Following Lemahieu et al. (2018), these requirements don't assume any particular DBMS, so they can become an EER model in the next milestone. HomeRelay stores a number, name, phone, and email for each landlord, tenant, and vendor, plus the landlord's subscription status, whether a tenant is still active (past tenants are kept for history), and each vendor's trade and whether they take after-hours jobs. Each property has a number, name, and address (street, city, state, zip), and each unit has a number, a unique QR code, and whether it's occupied."),
    ("p", "Each ticket stores a number, description, photos, trade, urgency (emergency, high, medium, low), status, estimated cost range, final cost, dates reported and resolved, and the tenant's 1 to 5 rating. Each time a vendor is offered a ticket, a dispatch attempt records the attempt number, time offered, response (accept, pass, or no reply), response time, and whether the vendor showed up. Quotes store an amount, line items, status, and expiration date, and invoices store an amount, date, and status (pending, approved, paid, disputed). Money amounts have to be greater than zero."),
    ("h2", "Other requirements:"),
    ("li", "A landlord owns one to many properties, a property belongs to exactly one landlord."),
    ("li", "A property has one to many units, a unit belongs to exactly one property."),
    ("li", "A unit has zero to many tenants (roommates share a unit), a tenant lives in exactly one unit."),
    ("li", "A landlord keeps zero to many vendors, a vendor is on exactly one landlord's list."),
    ("li", "A property has zero to many preferred vendors and a vendor can be preferred at zero to many properties, with a priority stored for each pair."),
    ("li", "A unit has zero to many tickets, a ticket is for exactly one unit. A tenant reports zero to many tickets, a ticket has zero or one reporting tenant, since landlords can open tickets too."),
    ("li", "A ticket has zero to many dispatch attempts, each attempt links one ticket to one vendor, and the attempt number only means something within its ticket."),
    ("li", "A ticket has zero or one assigned vendor, a vendor can be assigned zero to many tickets."),
    ("li", "A ticket gets zero to many quotes (so the landlord can compare a second opinion) and zero to many invoices, and each quote and invoice belongs to exactly one ticket and one vendor."),
    ("li", "Rules the diagram can't show will be documented: safety emergencies are dispatched right away even if the landlord normally approves each job, a cost above the landlord's limit for that trade needs approval first, and a vendor who passes or doesn't reply in time is replaced by the next one on the list."),
]

REFS = [
    ("Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). ", "Principles of database management: The practical guide to storing, managing and analyzing big and small data", ". Cambridge University Press."),
    ("U.S. Department of Housing and Urban Development & U.S. Census Bureau. (2022, November 29). ", "HUD and Census Bureau release findings of 2021 Rental Housing Finance Survey", " [Press release]. https://archives.hud.gov/news/2022/pr22-242.cfm"),
]

doc = Document()
for s in doc.sections:
    s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Inches(1)

st = doc.styles["Normal"]
st.font.name = "Arial"
st.font.size = Pt(12)
st.element.rPr.rFonts.set("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia", "Arial")
pf = st.paragraph_format
pf.line_spacing_rule = WD_LINE_SPACING.DOUBLE
pf.space_before = Pt(0)
pf.space_after = Pt(0)


def para(text="", bold=False, italic=False, align=None, indent=True):
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.first_line_indent = Inches(0.5)
    if align is not None:
        p.alignment = align
    if text:
        r = p.add_run(text)
        r.bold = bold
        r.italic = italic
    return p


para(TITLE, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
for line in HEADER_LINES:
    para(line, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)

n = 0
for kind, text in BODY:
    if kind == "h":
        para(text, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    elif kind == "h2":
        para(text, bold=True, indent=False)
    elif kind == "p":
        para(text)
    elif kind == "li":
        n += 1
        p = para(f"{n}) {text}", indent=False)
        p.paragraph_format.left_indent = Inches(0.5)
        p.paragraph_format.first_line_indent = Inches(-0.25)

# References on their own page (excluded from the page count)
doc.paragraphs[-1].add_run().add_break(WD_BREAK.PAGE)
para("References", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
for pre, ital, post in REFS:
    p = para(indent=False)
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    p.add_run(pre)
    p.add_run(ital).italic = True
    p.add_run(post)

doc.save(OUT)
body_words = sum(len(t.split()) for k, t in BODY)
print("saved", OUT, "body words:", body_words)
