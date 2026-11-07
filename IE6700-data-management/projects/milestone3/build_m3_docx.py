"""Builds Milestone #3 (MySQL implementation + Python app) as an APA 7 student paper.

Canvas spec: Word or PDF, 8-10 pages excluding references, 12 pt Arial, 1 in margins, double spaced, APA.
Same document setup as Milestone 2 (build_m2_docx.py). Code and tables are single spaced at 8.5-10 pt, which APA allows.
Usage: python build_m3_docx.py <out.docx>
"""
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image
import os
import re
import sys

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, "screenshots")
PX_PER_IN = 280          # same scale for every Workbench result, so the text is the same size in each one

TITLE = "HomeRelay: MySQL Implementation and Analytics Application"
TITLE_PAGE = [
    "Alexander Houston",
    "Department of Mechanical and Industrial Engineering, Northeastern University",
    "DADS 6700: Data Management for Analytics",
    "Dr. Chinthaka Dinesh",
    "November 22, 2026",
]
L6 = "Lemahieu et al., 2018, Chapter 6"
L7 = "Lemahieu et al., 2018, Chapter 7"
L9 = "Lemahieu et al., 2018, Chapter 9"

QUERIES = open(os.path.join(HERE, "homerelay_queries.sql"), encoding="utf-8").read()
QBLOCKS = [b.strip() for b in re.split(r"(?m)^(?=-- Q\d)", QUERIES) if b.startswith("-- Q")]


def qcode(i):
    """Query i (1-based) without its comment lines, for the code listing."""
    return [l for l in QBLOCKS[i - 1].splitlines() if not l.startswith("--")]


# ---------------------------------------------------------------- text
INTRO = [
    "Milestone 2 turned HomeRelay's requirements into 14 normalized relations and a list of rules the models couldn't "
    "enforce. In this milestone I built those relations in MySQL 8.4 on my own machine, loaded sample data, tested the "
    "database with seven queries in MySQL Workbench, and connected a Python notebook that plots the results. The full "
    "scripts are submitted with this paper: homerelay_ddl.sql, homerelay_data.sql with the generate_data.py script that "
    "wrote it, homerelay_queries.sql, and Houston_Milestone3_HomeRelay_App.ipynb.",
]

STEP1 = [
    "The DDL script creates the homerelay database, then the tables in dependency order, parents first, so every foreign "
    "key has a target when it's declared (" + L7 + "). Each Milestone 2 relation became one CREATE TABLE with the same keys "
    "and NULL rules. The logical model didn't settle a few physical choices. Money is DECIMAL(10,2) instead of FLOAT, since "
    "a repair bill has to add up to the cent, and times are DATETIME so TIMESTAMPDIFF can measure response times. Foreign "
    "keys stay on the default RESTRICT instead of ON DELETE CASCADE, because deleting a vendor shouldn't erase the invoices "
    "and dispatch history the analytics depend on.",
    "Table 1 follows through on the unsupported requirements from Milestone 2. Rules 7 and 8 became 20 CHECK constraints "
    "(Oracle, n.d.-a). Rules 3 to 6 compare two paths through the model, so they became five BEFORE triggers that reject a "
    "bad row with SIGNAL (Oracle, n.d.-b), one of the active extensions in Lemahieu et al. (2018, Chapter 9). Figure 1 shows the script running in Workbench, with all 25 "
    "statements succeeding and the 14 tables in the schema tree. MySQL on Windows lists table names in lowercase, but "
    "queries work either way.",
]

T1 = [
    ("1, 2", "Minimum of one on the many side, total specialization", "Load script: a user goes in with their role row, and a landlord with a first property and unit, in one transaction"),
    ("3", "Reporting tenant lives in the ticket's unit", "trg_ticket_before_insert, trg_ticket_before_update"),
    ("4", "Tickets only go to vendors on the landlord's list", "trg_attempt_before_insert (tested in Figure 2)"),
    ("5", "Assigned vendor accepted, one acceptance per ticket", "trg_ticket_before_update, trg_attempt_before_insert, trg_attempt_before_update"),
    ("6", "Invoice comes from the assigned vendor", "trg_invoice_before_insert"),
    ("7", "Amounts above zero, rating 1 to 5, EstLow up to EstHigh, times in order", "CHECK constraints"),
    ("8", "Status, urgency, response, and trade come from fixed lists", "CHECK ... IN (list) constraints"),
    ("9", "Line items add up to the quote amount", "Checked after the load, 0 of 57 quotes are off"),
    ("10, 11", "Attempt numbering, emergency and spending-limit rules", "Still application logic. The key (TicketID, AttemptNo) blocks duplicate numbers, and Query 5 reports invoices over a limit"),
]

STEP2 = [
    "Typing about 20 believable rows into each of 14 tables by hand invites foreign key mistakes, so a seeded Python script, "
    "generate_data.py, writes the INSERT statements, and the same file comes out every run. The data follows the Milestone 1 "
    "workflow for small Massachusetts landlords: 20 landlords, 22 properties (mostly duplexes and triple-deckers), 37 units, "
    "22 tenants, and 60 tickets from January to October 2026, each offered to the landlord's vendors in call order until one "
    "accepts. Phone numbers use 555-01xx and emails use example.com, so nothing points at a real person.",
    "The load order also had to get past the triggers. Tickets go in unassigned, then their dispatch attempts, and only then "
    "does an UPDATE set the assigned vendor, since the rule 5 trigger refuses an assignment before anyone accepts. The data "
    "script ran in Workbench as 71 statements with no errors. Figure 2 shows that the smallest table has 20 rows, and that "
    "the rule 4 trigger refuses an offer to a vendor who isn't on the landlord's list.",
]

STEP3 = [
    "The seven queries build from one table up to five-table joins, a correlated subquery, and a common table expression "
    "(" + L7 + ").",
]

QTEXT = [
    ("Tickets That Still Need Attention", 1,
     "One table. FIELD() sorts urgency by meaning instead of alphabetically, so the open High ticket, a sparking light fixture, comes first."),
    ("Tickets and Emergencies by Trade", 2,
     "GROUP BY with COUNT, and SUM over a true/false test to count emergencies. All five emergencies are plumbing."),
    ("Unresolved Tickets With Address and Reporter", 3,
     "Three tables. The LEFT JOIN keeps tickets 56 and 58, which landlords opened themselves, where an inner join would drop them."),
    ("Vendor Scorecard", 4,
     "Three tables, CASE, and HAVING. One plumber took none of six offers. Handymen accept almost everything because they sit at the end of most call lists."),
    ("Spending Against Each Landlord's Limit", 5,
     "Five tables. Julia Fernandes has a $300 limit and three invoices above it, the spending rule Milestone 2 left to the application."),
    ("Listed Vendors Who Were Never Offered a Job", 6,
     "NOT EXISTS with a correlated subquery, limited to three landlords to keep it short. These vendors hold a spot on a list but never get a job."),
    ("Estimate Accuracy by Trade", 7,
     "FinalCost is derived (Milestone 2), so a common table expression totals each ticket's invoices first. Electrical lands in range half the time, HVAC 79%."),
]

STEP4 = [
    "The notebook connects through mysql-connector-python (Oracle, n.d.-c) as homerelay_app, a user the DDL script creates "
    "with SELECT permission only, since a reporting app never needs to change data. A run_query function loads each result "
    "into a pandas DataFrame (McKinney, 2022), and matplotlib draws the plots (Hunter, 2007). Figures 10 to 13 come from its "
    "four queries.",
]

PLOTS = [
    ("plot1.png", "Repair Tickets Reported per Month (Line Chart)", 4.0,
     "Tickets spike in March, and HVAC is 5 of those 12, mostly end-of-winter heating calls, which is the case for servicing heat in the fall."),
    ("plot2.png", "Average Final Repair Cost by Trade (Bar Chart)", 3.8,
     "Bars are labeled with their ticket count. HVAC and plumbing average over $500, about twice a handyman job."),
    ("plot3.png", "Share of Job Offers Each Vendor Accepted (Horizontal Bar Chart)", 3.9,
     "Vendors under 50% are in red, and a landlord should move those three down their call order."),
    ("plot4.png", "First Estimate Versus Final Cost per Ticket (Scatter Plot)", 4.3,
     "Of the 48 tickets with an estimate, 27% came in above the top of their range, and the biggest misses are HVAC jobs."),
]

CLOSE = [
    "The database now enforces the keys, value rules, and path rules Milestone 2 could only write down, and the queries "
    "and plots answer the landlord's questions from Milestone 1. The data is generated, so the plots show what the "
    "database can report, not real HomeRelay results. Milestone 4 moves the dispatch history into a NoSQL database.",
]

REFS = [
    ("Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. ", "Computing in Science & Engineering, 9", "(3), 90-95. https://doi.org/10.1109/MCSE.2007.55"),
    ("Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). ", "Principles of database management: The practical guide to storing, managing and analyzing big and small data", ". Cambridge University Press. https://doi.org/10.1017/9781316888773"),
    ("McKinney, W. (2022). ", "Python for data analysis: Data wrangling with pandas, NumPy, and Jupyter", " (3rd ed.). O'Reilly Media."),
    ("Oracle. (n.d.-a). CHECK constraints. In ", "MySQL 8.4 reference manual", ". Retrieved November 7, 2026, from https://dev.mysql.com/doc/refman/8.4/en/create-table-check-constraints.html"),
    ("Oracle. (n.d.-b). SIGNAL statement. In ", "MySQL 8.4 reference manual", ". Retrieved November 7, 2026, from https://dev.mysql.com/doc/refman/8.4/en/signal.html"),
    ("Oracle. (n.d.-c). ", "MySQL Connector/Python developer guide", ". Retrieved November 7, 2026, from https://dev.mysql.com/doc/connector-python/en/"),
]

# ---------------------------------------------------------------- document setup (same as Milestone 2)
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


def page_number(section):
    hp = section.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hp.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    run = hp.add_run()
    for tag, text in (("begin", None), (None, "PAGE"), ("separate", None), (None, None), ("end", None)):
        if tag:
            el = OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"), tag)
        elif text:
            el = OxmlElement("w:instrText"); el.set(qn("xml:space"), "preserve"); el.text = text
        else:
            el = OxmlElement("w:t"); el.text = "1"
        run._r.append(el)


page_number(sec)
CENTER = WD_ALIGN_PARAGRAPH.CENTER


def para(text="", bold=False, italic=False, align=None, indent=True, new_page=False, keep_next=False, single=False, size=None):
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.first_line_indent = Inches(0.5)
    if align is not None:
        p.alignment = align
    if new_page:
        p.paragraph_format.page_break_before = True
    if keep_next:
        p.paragraph_format.keep_with_next = True
    if single:
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    if text:
        r = p.add_run(text); r.bold = bold; r.italic = italic
        if size:
            r.font.size = Pt(size)
    return p


def h1(text):
    para(text, bold=True, align=CENTER, indent=False, keep_next=True)


def h2(text):
    para(text, bold=True, indent=False, keep_next=True)


def body(paras):
    for t in paras:
        para(t)


def shade(p, fill="F2F2F2"):
    ppr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), fill)
    ppr.append(shd)


def code(lines, size=7.5):
    """One shaded paragraph, lines joined with breaks, Consolas, no spell-check squiggles."""
    p = para(indent=False, single=True, keep_next=True)
    shade(p)
    p.paragraph_format.left_indent = Inches(0.1)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_together = True
    for k, line in enumerate(lines):
        r = p.add_run(line)
        r._r.get_or_add_rPr().append(OxmlElement("w:noProof"))
        r.font.name = "Consolas"; r.font.size = Pt(size)
        r._r.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Consolas")
        if k < len(lines) - 1:
            r.add_break()
    return p


def caption(kind, num, title, new_page=False):
    p = para(f"{kind} {num}", bold=True, indent=False, keep_next=True, single=True, new_page=new_page)
    p.paragraph_format.space_before = Pt(10)
    p2 = para(title, italic=True, indent=False, keep_next=True, single=True)
    p2.paragraph_format.space_after = Pt(4)


def picture(path, width_in, keep_next=False):
    p = para(indent=False, single=True, align=CENTER, keep_next=keep_next)
    p.add_run().add_picture(path, width=Inches(width_in))
    return p


def note(text):
    p = para(indent=False, single=True)
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(10)
    r = p.add_run("Note. "); r.italic = True; r.font.size = Pt(10)
    r2 = p.add_run(text); r2.font.size = Pt(10)
    return p


def shot_width(name, cap=6.5):
    w = Image.open(os.path.join(SHOTS, name)).width
    return min(cap, w / PX_PER_IN)


def set_borders(table):
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "bottom"):
        el = OxmlElement(f"w:{edge}"); el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "8"); el.set(qn("w:color"), "000000")
        borders.append(el)
    for edge in ("left", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}"); el.set(qn("w:val"), "nil"); borders.append(el)
    tblPr.append(borders)
    for c in table.rows[0].cells:
        tcPr = c._tc.get_or_add_tcPr()
        b = OxmlElement("w:tcBorders"); el = OxmlElement("w:bottom")
        el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "6"); el.set(qn("w:color"), "000000")
        b.append(el); tcPr.append(b)


def cell_text(cell, text, size=10, bold=False):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.paragraph_format.first_line_indent = Inches(0)
    r = p.add_run(text); r.font.size = Pt(size); r.bold = bold


# ---------------------------------------------------------------- title page
for _ in range(3):
    para(indent=False)
para(TITLE, bold=True, align=CENTER, indent=False)
para(indent=False)
for line in TITLE_PAGE:
    para(line, align=CENTER, indent=False)

# ---------------------------------------------------------------- body
para(TITLE, bold=True, align=CENTER, indent=False, new_page=True)
body(INTRO)

h1("Step 1: Creating the Database")
body(STEP1)

caption("Table", 1, "Milestone 2 Unsupported Requirements and How Milestone 3 Handles Them")
t = doc.add_table(rows=1, cols=3)
t.alignment = WD_TABLE_ALIGNMENT.CENTER
widths = (Inches(0.6), Inches(2.6), Inches(3.3))
for c, txt in zip(t.rows[0].cells, ("Rule", "Requirement", "Implementation in MySQL")):
    cell_text(c, txt, bold=True)
for r in T1:
    row = t.add_row()
    for c, txt in zip(row.cells, r):
        cell_text(c, txt)
for row in t.rows:
    for c, w in zip(row.cells, widths):
        c.width = w
set_borders(t)
note("Rule numbers match Table 2 in Milestone 2. The UNIQUE constraints on Email, QRCode, and (LandlordID, CallOrder) are also in the DDL.")

caption("Figure", 1, "DDL Script Run in MySQL Workbench")
picture(os.path.join(SHOTS, "fig_ddl.png"), shot_width("fig_ddl.png"), keep_next=True)
note("Three parts of one Workbench screenshot: the schema tree with the 14 tables (left), the start of the script (top right), and the end of the output, \"25 statements executed successfully\" (bottom right).")

h1("Step 2: Populating the Tables")
body(STEP2)

caption("Figure", 2, "Row Count in Every Table (Left) and a Trigger Test (Right)")
picture(os.path.join(SHOTS, "fig_counts_trigger.png"), shot_width("fig_counts_trigger.png"), keep_next=True)
note("The test offers open ticket 58 to vendor 27, who isn't on landlord 1's list. Error 1644 is the code for a SIGNAL raised in a trigger.")

h1("Step 3: Queries")
body(STEP3)
for k, (title, i, text) in enumerate(QTEXT):
    caption("Figure", 3 + k, f"Query {i}: {title}")
    code(qcode(i))
    picture(os.path.join(SHOTS, f"res_q{i}.png"), shot_width(f"res_q{i}.png"), keep_next=True)
    note(text)

h1("Step 4: Python Application")
body(STEP4)
for k, (img, title, w, text) in enumerate(PLOTS):
    caption("Figure", 10 + k, title)
    picture(os.path.join(SHOTS, img), w, keep_next=True)
    note(text)

h1("Conclusion")
body(CLOSE)

# ---------------------------------------------------------------- references
para("References", bold=True, align=CENTER, indent=False, new_page=True)
for pre, ital, post in REFS:
    p = para(indent=False)
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    p.add_run(pre)
    p.add_run(ital).italic = True
    p.add_run(post)

# ---------------------------------------------------------------- metadata cleanup (same as Milestones 1 and 2)
from datetime import datetime, timezone
cp = doc.core_properties
cp.author = cp.last_modified_by = "Alexander Houston"
cp.comments = ""
cp.title = TITLE
cp.revision = 1
cp.created = cp.modified = datetime.now(timezone.utc).replace(microsecond=0)
for cs in doc.settings.element.iter(qn("w:compatSetting")):
    if cs.get(qn("w:name")) == "compatibilityMode":
        cs.set(qn("w:val"), "15")
doc.save(OUT)

import zipfile, shutil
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

prose = INTRO + STEP1 + STEP2 + STEP3 + STEP4 + CLOSE + [q[2] for q in QTEXT] + [p[3] for p in PLOTS]
print("saved", OUT, "body words:", sum(len(x.split()) for x in prose))
