"""Builds Milestone #4 (NoSQL implementation in MongoDB) as an APA 7 student paper.

Canvas spec: Word or PDF, 3-5 pages excluding references, 12 pt Arial, 1 in margins, double spaced, APA.
Same document setup as Milestones 2 and 3 (build_m3_docx.py). Figure notes are single spaced at 10 pt.
Usage: python build_m4_docx.py <out.docx>
"""
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image
import os
import re
import sys

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, "screenshots")
PX_PER_IN = 340          # one scale for every Compass capture, capped at the 6.5 in text width

TITLE = "HomeRelay: NoSQL Implementation in MongoDB"
TITLE_PAGE = [
    "Alexander Houston",
    "Department of Mechanical and Industrial Engineering, Northeastern University",
    "DADS 6700: Data Management for Analytics",
    "Dr. Chinthaka Dinesh",
    "December 13, 2026",
]
L11 = "Lemahieu et al., 2018, Chapter 11"

# ---------------------------------------------------------------- text
INTRO = [
    "Milestone 3 built HomeRelay's 14 relations in MySQL. Here I moved six of those tables into MongoDB, a document "
    "store that keeps each record as a JSON-style document instead of a row (" + L11 + "). The CSV files, "
    "export_csv.py, and queries.js are submitted with this paper.",
]

ENV = [
    "I installed MongoDB Community Server 9.0.8, Compass 1.53.3, and mongosh from their MSI installers through the "
    "Windows package manager (MongoDB, n.d.-b). The server runs as a Windows service on port 27017, bound to 127.0.0.1 "
    "so only my laptop can reach it, with authentication off like MySQL in Milestone 3, since the data is generated. "
    "In Compass I saved a connection named HomeRelay Local to mongodb://localhost:27017/ (Figure 1).",
]

DB = [
    "The database is named homerelay, like the MySQL schema, with one collection per Milestone 2 entity (Figure 2). "
    "Nothing had to be declared ahead of time, since a document store takes its structure from the documents, and "
    "MongoDB gives each one an _id key (" + L11 + "). The Milestone 3 keys like TicketID stay as normal fields, so "
    "the collections link the way the tables did.",
    "Lemahieu et al. (2018, Chapter 11) lay out the tradeoff. Embedding related data makes it easy to query but copies "
    "it, so an update has to hit every copy, and separate collections avoid that but get joined back at query time. A "
    "vendor's name should live in one place, so vendors, tickets, and invoices kept their own collections. I embedded "
    "only the address, since street, city, state, and ZIP always travel together. Dispatch attempts could move inside "
    "their ticket later, but separate is simpler for Query 3.",
]

IMPORT = [
    "The data is the generated Milestone 3 sample, not real customers. export_csv.py runs six SELECT statements "
    "against MySQL and writes one CSV per table, with dates as ISO 8601 text and NULLs as empty cells. Headers like "
    "address.street become the embedded address on import.",
    "I imported each file with Add Data, Import JSON or CSV file (MongoDB, n.d.-a). For tickets.csv (Figure 3), "
    "Compass typed the IDs as Int32, the estimates as Double, and the timestamps as Date. I switched UnitNumber to "
    "String to match MySQL, and ZIP too so 02148 keeps its zero. With Ignore empty strings checked, a NULL becomes a "
    "missing field, so property 3 has no PropertyName (Figure 4). Every collection matched its MySQL row count.",
]

QUERIES = [
    "Queries 1 and 2 ran on the Documents tab and Queries 3 and 4 on the Aggregations tab. Each result matched "
    "mongosh and MySQL.",
]

QFIGS = [
    ("fig_q1.png", "Query 1: Tickets That Still Need Attention (Filter, Projection, and Sort)",
     "$in keeps the unfinished statuses, the projection hides _id, and the oldest ticket comes first. Seven tickets "
     "are open, and the sparking light fixture (ticket 58, High) has waited since October 15."),
    ("fig_q2.png", "Query 2: Repair Bills of $500 or More Since June 1 (Numeric and Date Conditions)",
     "A numeric threshold and a date threshold in one filter. Seven invoices qualify, and three, including the "
     "$1,512.78 bill, are still Pending, so a landlord would check those before paying."),
    ("fig_q3.png", "Query 3: Vendor Acceptance Scorecard ($group, $match, $lookup, $unwind, and $project)",
     "$cond counts acceptances like SUM(CASE ...) in SQL. $lookup (MongoDB, n.d.-c) joins in the vendor's name inside "
     "the database instead of the application (" + L11 + "). Tony Amato took none of his six offers, the plumber "
     "Milestone 3 flagged."),
    ("fig_q4.png", "Query 4: Repair Bills by Size Band ($switch and $group)",
     "$switch labels each invoice with a band (MongoDB, n.d.-d). The 4 bills of $1,000 or more are 8% of invoices "
     "but about 22% of the $22,870.31 spent, which is where an approval rule on big bills pays off."),
]

CLOSE = [
    "MongoDB now holds the same 264 records as the six MySQL tables and gives the same answers, with optional fields "
    "easier and joins harder. The database stays up on my machine for the Milestone 5 demo.",
]

REFS = [
    ("Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). ", "Principles of database management: The practical guide to storing, managing and analyzing big and small data", ". Cambridge University Press. https://doi.org/10.1017/9781316888773"),
    ("MongoDB. (n.d.-a). Import and export data. In ", "MongoDB Compass documentation", ". Retrieved November 27, 2026, from https://www.mongodb.com/docs/compass/import-export/"),
    ("MongoDB. (n.d.-b). Install MongoDB Community on Windows. In ", "MongoDB database manual", ". Retrieved November 27, 2026, from https://www.mongodb.com/docs/manual/tutorial/install-mongodb-on-windows/"),
    ("MongoDB. (n.d.-c). $lookup (aggregation stage). In ", "MongoDB database manual", ". Retrieved November 27, 2026, from https://www.mongodb.com/docs/manual/reference/operator/aggregation/lookup/"),
    ("MongoDB. (n.d.-d). $switch (aggregation expression operator). In ", "MongoDB database manual", ". Retrieved November 27, 2026, from https://www.mongodb.com/docs/manual/reference/operator/aggregation/switch/"),
]

FIGS_SETUP = {
    "connect": ("fig_connect.png", "MongoDB Compass Connection to the Local Server",
                "Left, the connection string. Right, Compass after Save & Connect, with HomeRelay Local connected."),
    "database": ("fig_database.png", "The homerelay Database and Its Six Collections",
                 "Compass database view, storage columns cut out."),
    "import": ("fig_import.png", "Compass Import Dialog for tickets.csv",
               "The field list scrolls sideways, so the second row is the same list scrolled right. UnitNumber was changed from Int32 to String."),
    "documents": ("fig_documents.png", "Documents After the Import",
                  "Left, the first of 60 tickets. Right, two properties with the embedded address."),
}

# ---------------------------------------------------------------- document setup (same as Milestones 2 and 3)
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


def para(text="", bold=False, italic=False, align=None, indent=True, new_page=False, keep_next=False, single=False):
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
    return p


def h1(text):
    para(text, bold=True, align=CENTER, indent=False, keep_next=True)


def body(paras):
    for t in paras:
        para(t)


def caption(num, title):
    p = para(f"Figure {num}", bold=True, indent=False, keep_next=True, single=True)
    p.paragraph_format.space_before = Pt(10)
    p2 = para(title, italic=True, indent=False, keep_next=True, single=True)
    p2.paragraph_format.space_after = Pt(4)


MAX_W = {"fig_database.png": 3.3}


def picture(name):
    w = Image.open(os.path.join(SHOTS, name)).width
    p = para(indent=False, single=True, align=CENTER, keep_next=True)
    p.add_run().add_picture(os.path.join(SHOTS, name), width=Inches(min(MAX_W.get(name, 6.5), w / PX_PER_IN)))


def note(text):
    p = para(indent=False, single=True)
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(10)
    r = p.add_run("Note. "); r.italic = True; r.font.size = Pt(10)
    r2 = p.add_run(text); r2.font.size = Pt(10)


fig_no = [0]


def figure(name, title, text):
    fig_no[0] += 1
    caption(fig_no[0], title)
    picture(name)
    note(text)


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

h1("Environment Setup")
body(ENV)
figure(*FIGS_SETUP["connect"])

h1("Database Setup")
body(DB[:1])
figure(*FIGS_SETUP["database"])
body(DB[1:])

h1("Data Import")
body(IMPORT)
figure(*FIGS_SETUP["import"])
figure(*FIGS_SETUP["documents"])

h1("Queries")
body(QUERIES)
for name, title, text in QFIGS:
    figure(name, title, text)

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

# ---------------------------------------------------------------- metadata cleanup (same as earlier milestones)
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

prose = INTRO + ENV + DB + IMPORT + QUERIES + CLOSE
notes = [q[2] for q in QFIGS] + [f[2] for f in FIGS_SETUP.values()]
print("saved", OUT, "| body words:", sum(len(x.split()) for x in prose), "| note words:", sum(len(x.split()) for x in notes))
