"""Builds Milestone #2 (conceptual + logical model) as an APA 7 student paper.

Canvas spec: Word or PDF, 6-9 pages excluding references, 12 pt Arial, 1 in margins, double spaced, APA.
Figures sit on their own landscape pages, tables use 10 pt single spacing (APA allows it inside tables).

Usage: python build_m2_docx.py <out.docx>
"""
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import sys

OUT = sys.argv[1]

TITLE = "HomeRelay: Conceptual and Relational Model for Rental Repair Tracking"
TITLE_PAGE = [
    "Alexander Houston",
    "Department of Mechanical and Industrial Engineering, Northeastern University",
    "DADS 6700: Data Management for Analytics",
    "Dr. Chinthaka Dinesh",
    "October 25, 2026",
]

L3 = "Lemahieu et al., 2018, Chapter 3"
L6 = "Lemahieu et al., 2018, Chapter 6"

INTRO = [
    "Milestone 1 set out what HomeRelay has to track, from the moment a tenant scans the QR code in their unit to the moment the landlord pays the vendor. Here I turn those requirements into an enhanced entity relationship (EER) model and a UML class diagram (" + L3 + "), map and normalize them into a relational model (" + L6 + "), and list the rules neither model can enforce.",
]

EER = [
    "Figure 1 shows the EER model. Cardinalities are written look-across, the way the course slides draw them, so the min..max next to an entity type says how many of that entity type one instance on the other side has.",
    "Landlords, tenants, and vendors share a user number, name, phone, and email, so those sit on a superclass, APP_USER. The specialization is total, since every user plays at least one role, and overlapping, since one person can play more than one. A landlord who rents an apartment somewhere else is also a tenant, and a handyman who owns a duplex is also a landlord. Each subclass keeps its own attributes, like the landlord's spending limit and approval setting.",
    "UNIT is a weak entity type, since unit numbers like 2B repeat across buildings, so UnitNumber is a partial key under PROPERTY. The QR code is unique too, but it isn't the key, since a damaged code gets reprinted and the unit shouldn't change identity. On TICKET, Photos is multi-valued, EstimatedCost is a composite of a low and high number, and FinalCost is derived from the ticket's invoices, so it isn't stored twice. DISPATCH_ATTEMPT is the second weak entity type. Milestone 1 said an attempt number only means something within its ticket, so AttemptNo is a partial key under TICKET, and every offer gets its own row instead of being overwritten. The vendor analytics from Milestone 1 depend on that history. Quotes carry their line items as a multi-valued composite attribute.",
    "Read look-across, the relationships are:",
]

RELS = [
    "OWNS: each property has exactly one landlord, and each landlord owns one or more properties.",
    "HAS: each unit belongs to exactly one property, and each property has one or more units.",
    "LIVES_IN: each tenant lives in exactly one unit, and a unit has zero or more tenants.",
    "WORKS_WITH: a landlord has zero or more vendors, and a vendor works for one or more landlords. CallOrder sits on the relationship, since a vendor can be first on one landlord's list and third on another's.",
    "PREFERRED_AT: a property has zero or more preferred vendors, and a vendor is preferred at zero or more properties, with a Priority for each pair.",
    "FOR and REPORTS: each ticket is for exactly one unit and has zero or one reporting tenant, since landlords open tickets too. Units and tenants each have zero or more tickets.",
    "ASSIGNED_TO: each ticket has zero or one assigned vendor, and a vendor has zero or more assigned tickets.",
    "TRIES and OFFERED_TO: a ticket has zero or more dispatch attempts, and each attempt has exactly one ticket and one vendor.",
    "QUOTED_ON, QUOTED_BY, BILLED_ON, and BILLED_BY: each quote and invoice has exactly one ticket and one vendor, and a ticket or vendor has zero or more of each.",
]

UML = [
    "Figure 2 is the same model as a UML class diagram. Attributes get data types and multiplicities, so a nullable attribute shows as [0..1]. Association multiplicities sit at the far end of the line, the same spot the look-across EER numbers use, so the two diagrams line up. The weak entity types become compositions with a qualifier (unitNumber, attemptNo), because a unit can't outlive its property and an attempt can't outlive its ticket. The qualified ends read 0..1, since a property plus one unit number points to at most one unit. The two many-to-many relationships with attributes become association classes, and the specialization becomes a generalization marked {total; overlap}. UML has no key attributes, so uniqueness (like the QR code) and the rules the EER diagram can't draw are written as Object Constraint Language (OCL) invariants in the note (" + L3 + ").",
]

MAPPING = [
    "I mapped the EER model with the step-by-step approach in Lemahieu et al. (2018, Chapter 6). Entity types became relations, composite attributes were flattened into their parts, and the derived FinalCost wasn't stored. UNIT and DISPATCH_ATTEMPT got their owner's key plus their partial key as a composite primary key. Each 1:N relationship became a foreign key on the N side, NOT NULL whenever the other side reads 1..1, which is how \"each ticket is for exactly one unit\" survives. The two M:N relationships became LANDLORD_VENDOR and PREFERRED_VENDOR, keyed on both foreign keys. Photos and line items became their own relations, since a cell can only hold one atomic value, and line items get a LineNo so two identical lines on one quote can both exist.",
    "For the specialization I used one relation per class, each subclass keyed on UserID as a foreign key to APP_USER. A single table with a type column can't hold a user with two roles, and most relationships hang off the subclasses anyway. I named it APP_USER because USER is an SQL keyword. Table 1 lists the 14 relations. The NULLs are deliberate, TenantID is empty when a landlord opened the ticket and AssignedVendorID is empty until someone accepts.",
]

NORMAL = [
    "Normalization checks for redundancy that causes insertion, deletion, and update anomalies (" + L6 + "). The clearest way to show it is the landlord's spreadsheet from Milestone 1, one row per ticket with the unit, address, tenant, vendor phone, photo links, and quote lines. That sheet isn't in first normal form (1NF), because the photo and quote line cells hold lists. Following the chapter's 1NF step, each list moves into its own relation with TicketID as a foreign key, photos as (TicketID, PhotoURL) and quote lines as (TicketID, VendorID, LineNo, VendorPhone, ItemDescription, LineAmount). The quote line relation isn't in second normal form (2NF), because VendorPhone depends on VendorID alone, only part of the key, so vendor facts move out. The ticket relation still isn't in third normal form (3NF), because TicketID determines the assigned VendorID and VendorID determines the vendor's phone, a transitive dependency. That's the update anomaly from Milestone 1. Splitting out each determinant with its dependents, and giving each quote its own key, gives Table 1.",
    "I also checked each relation in Table 1 against its functional dependencies, and the only determinants are candidate keys, so they're in Boyce-Codd normal form (BCNF). Two cases look like violations but aren't. In UNIT, QRCode determines the property and unit number, but QRCode is itself a candidate key. In LANDLORD_VENDOR, {LandlordID, CallOrder} determines VendorID, but that pair is a second candidate key, since one landlord can't have two vendors in the same spot. TICKET.Trade isn't a transitive dependency through the vendor either, it's the job's category, and a handyman can take a plumbing job.",
]

CONSTR = [
    "Some requirements survive the mapping as keys and NOT NULL, and some don't. The classic loss is a minimum of one on the many side, since a foreign key only enforces the one side (" + L6 + "). Table 2 lists every rule the models can't hold, why, and my plan for Milestone 3. Domain rules can become CHECK constraints in MySQL even though EER has no way to draw them (Oracle, n.d.). The rest compare two paths through the model or depend on time, so they need triggers or application code.",
    "Milestone 3 builds these 14 tables in MySQL with the CHECK and UNIQUE constraints from Table 2 and triggers for rules 3 through 6.",
]

# Table 1: (relation, [(attr, pk, fk, null, ak)], fk_text)
def A(name, pk=False, fk=False, null=False, ak=False):
    return (name, pk, fk, null, ak)

T1 = [
    ("APP_USER", [A("UserID", pk=True), A("Name"), A("Phone"), A("Email", ak=True)], "None"),
    ("LANDLORD", [A("UserID", pk=True, fk=True), A("SubscriptionStatus"), A("SpendingLimit", null=True), A("ApprovalRequired")], "UserID to APP_USER"),
    ("TENANT", [A("UserID", pk=True, fk=True), A("PropertyID", fk=True), A("UnitNumber", fk=True), A("IsActive")], "UserID to APP_USER; (PropertyID, UnitNumber) to UNIT"),
    ("VENDOR", [A("UserID", pk=True, fk=True), A("Trade"), A("AfterHours")], "UserID to APP_USER"),
    ("PROPERTY", [A("PropertyID", pk=True), A("LandlordID", fk=True), A("PropertyName", null=True), A("Street"), A("City"), A("State"), A("Zip")], "LandlordID to LANDLORD"),
    ("UNIT", [A("PropertyID", pk=True, fk=True), A("UnitNumber", pk=True), A("QRCode", ak=True), A("Occupied")], "PropertyID to PROPERTY"),
    ("LANDLORD_VENDOR", [A("LandlordID", pk=True, fk=True), A("VendorID", pk=True, fk=True), A("CallOrder")], "LandlordID to LANDLORD; VendorID to VENDOR"),
    ("PREFERRED_VENDOR", [A("PropertyID", pk=True, fk=True), A("VendorID", pk=True, fk=True), A("Priority")], "PropertyID to PROPERTY; VendorID to VENDOR"),
    ("TICKET", [A("TicketID", pk=True), A("PropertyID", fk=True), A("UnitNumber", fk=True), A("TenantID", fk=True, null=True), A("AssignedVendorID", fk=True, null=True),
                A("Description"), A("Trade"), A("Urgency"), A("Status"), A("EstLow", null=True), A("EstHigh", null=True), A("ReportedAt"),
                A("ResolvedAt", null=True), A("Rating", null=True)], "(PropertyID, UnitNumber) to UNIT; TenantID to TENANT; AssignedVendorID to VENDOR"),
    ("TICKET_PHOTO", [A("TicketID", pk=True, fk=True), A("PhotoURL", pk=True)], "TicketID to TICKET"),
    ("DISPATCH_ATTEMPT", [A("TicketID", pk=True, fk=True), A("AttemptNo", pk=True), A("VendorID", fk=True), A("OfferedAt"), A("Response", null=True),
                          A("RespondedAt", null=True), A("ShowedUp", null=True)], "TicketID to TICKET; VendorID to VENDOR"),
    ("QUOTE", [A("QuoteID", pk=True), A("TicketID", fk=True), A("VendorID", fk=True), A("QuoteAmount"), A("QuoteStatus"), A("ExpiresOn", null=True)], "TicketID to TICKET; VendorID to VENDOR"),
    ("QUOTE_LINE_ITEM", [A("QuoteID", pk=True, fk=True), A("LineNo", pk=True), A("ItemDescription"), A("LineAmount")], "QuoteID to QUOTE"),
    ("INVOICE", [A("InvoiceID", pk=True), A("TicketID", fk=True), A("VendorID", fk=True), A("InvoiceAmount"), A("InvoiceDate"), A("InvoiceStatus")], "TicketID to TICKET; VendorID to VENDOR"),
]
T1_NOTE = ("Primary key columns are underlined and foreign keys are in italics. (N) marks a column that allows NULL, every other column is NOT NULL. "
           "AK marks an alternative key (UNIQUE). LANDLORD_VENDOR also has UNIQUE (LandlordID, CallOrder). TenantID and AssignedVendorID hold a UserID. "
           "The derived FinalCost is computed from INVOICE when it's queried, not stored.")

T2 = [
    ("1", "At least one property per landlord, one unit per property, and one landlord per vendor", "A minimum of one on the many side. Foreign keys only enforce the one side", "Create a landlord with a first property and unit in one transaction, add vendors only from a landlord's list"),
    ("2", "Every user is a landlord, tenant, or vendor (total specialization)", "Nothing forces an APP_USER row to have a subclass row", "Create the user and the role row in one transaction"),
    ("3", "A reporting tenant must live in the ticket's unit", "Compares two paths, TICKET to UNIT and TENANT to UNIT", "Trigger on TICKET insert (OCL tenantLivesThere)"),
    ("4", "A ticket is only offered to vendors on that landlord's list", "Path from DISPATCH_ATTEMPT to LANDLORD_VENDOR runs through UNIT and PROPERTY", "Trigger on DISPATCH_ATTEMPT insert (OCL onLandlordList)"),
    ("5", "The assigned vendor must have accepted an attempt, and only one attempt per ticket can be accepted", "Crosses TICKET and DISPATCH_ATTEMPT rows", "Trigger on update of AssignedVendorID and Response (OCL assignedAccepted)"),
    ("6", "An invoice must come from the ticket's assigned vendor", "INVOICE relates to TICKET and VENDOR separately", "Trigger on INVOICE insert (OCL billedByAssigned)"),
    ("7", "Amounts above zero, rating 1 to 5, EstLow up to EstHigh, times in order", "Rules on values, not structure, EER has no place for them", "CHECK constraints"),
    ("8", "Urgency, status, response, and invoice status come from fixed lists", "Domain rule", "CHECK ... IN (list) constraints"),
    ("9", "Quote line items add up to the quote amount", "A sum across rows", "Checked when the quote is saved, and reported in a query"),
    ("10", "Attempts numbered 1, 2, 3 per ticket, and a vendor who passes or times out is replaced by the next one", "Sequence and timing across rows", "Dispatch logic assigns the next number and the next vendor"),
    ("11", "Emergencies skip approval if the landlord doesn't answer in time, gas, fire, and carbon monoxide never go to a vendor, costs over the limit need approval", "Business process and time rules from Milestone 1", "Dispatch logic in the application"),
]

REFS = [
    ("Codd, E. F. (1970). A relational model of data for large shared data banks. ", "Communications of the ACM, 13", "(6), 377-387. https://doi.org/10.1145/362384.362685"),
    ("Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). ", "Principles of database management: The practical guide to storing, managing and analyzing big and small data", ". Cambridge University Press. https://doi.org/10.1017/9781316888773"),
    ("Object Management Group. (2014). ", "Object constraint language", " (Version 2.4). https://www.omg.org/spec/OCL/2.4/"),
    ("Object Management Group. (2017). ", "OMG unified modeling language", " (Version 2.5.1). https://www.omg.org/spec/UML/2.5.1/"),
    ("Oracle. (n.d.). CHECK constraints. In ", "MySQL 8.0 reference manual", ". Retrieved October 25, 2026, from https://dev.mysql.com/doc/refman/8.0/en/create-table-check-constraints.html"),
]

# ---------------------------------------------------------------- document setup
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
    section.header.is_linked_to_previous = True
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


def cell_text(cell, runs, size=10, bold=False):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.paragraph_format.first_line_indent = Inches(0)
    for txt, fmt in runs:
        r = p.add_run(txt)
        r.font.size = Pt(size)
        r.bold = bold or ("b" in fmt)
        r.italic = "i" in fmt
        r.underline = "u" in fmt


def set_borders(table):
    """APA style: horizontal rules only (top, under header, bottom)."""
    tbl = table._tbl
    tblPr = tbl.tblPr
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


def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader"); el.set(qn("w:val"), "true"); trPr.append(el)


def no_split(row):
    return
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:cantSplit"); el.set(qn("w:val"), "true"); trPr.append(el)


def table_caption(num, title, new_page=False):
    para(f"Table {num}", bold=True, indent=False, keep_next=True, new_page=new_page)
    para(title, italic=True, indent=False, keep_next=True)


def note(text):
    p = para(indent=False, single=True)
    p.paragraph_format.space_before = Pt(4)
    r = p.add_run("Note. "); r.italic = True; r.font.size = Pt(10)
    r2 = p.add_run(text); r2.font.size = Pt(10)
    return p


def figure(num, title, img, note_text):
    para(f"Figure {num}", bold=True, indent=False, keep_next=True, single=True).paragraph_format.space_before = Pt(12)
    p = para(title, italic=True, indent=False, keep_next=True, single=True)
    p.paragraph_format.space_after = Pt(4)
    pic = para(indent=False, single=True, align=CENTER, keep_next=True)
    pic.add_run().add_picture(img, width=Inches(6.0))
    n = note(note_text)
    n.paragraph_format.keep_together = True
    n.paragraph_format.space_after = Pt(12)


def portrait_section():
    s = doc.add_section(WD_SECTION.NEW_PAGE)
    s.orientation = WD_ORIENT.PORTRAIT
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    for m in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(s, m, Inches(1))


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
h1("Conceptual Model")
h2("EER Model")
body(EER)
for i, t in enumerate(RELS, 1):
    p = para(f"{i}. {t}", indent=False)
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.25)
figure(1, "HomeRelay EER Model", "m2_eer.png",
                 "Cardinalities read look-across, so the min..max next to an entity type is how many of it one instance on the other side has. "
                 "Double rectangles and diamonds are weak entity types and identifying relationships. A solid underline is a key or partial key, a dashed "
                 "underline is the owner's key borrowed by a weak entity type. A double ellipse is multi-valued and a dashed ellipse is derived. "
                 "The o in the circle and the t on the APP_USER line mark an overlapping, total specialization.")
h2("UML Class Diagram")
body(UML)

h1("Logical (Relational) Model")
h2("Mapping Steps")
body(MAPPING)
figure(2, "HomeRelay UML Class Diagram", "m2_uml.png",
                 "Multiplicities sit at the far end of each association and match Figure 1, except the qualified ends, which read 0..1 because one owner plus one qualifier value gives at most one part. Filled diamonds are compositions, "
                 "and the boxes beside them are qualifiers. WorksWith and PreferredAt are association classes. The note lists OCL invariants for rules the diagram can't draw.")


table_caption(1, "HomeRelay Relational Model")
t = doc.add_table(rows=1, cols=3)
t.alignment = WD_TABLE_ALIGNMENT.CENTER
widths = (Inches(1.55), Inches(3.05), Inches(1.9))
for c, txt in zip(t.rows[0].cells, ("Relation", "Attributes", "Foreign keys")):
    cell_text(c, [(txt, "")], bold=True)
repeat_header(t.rows[0])
for rel, attrs, fks in T1:
    row = t.add_row(); no_split(row)
    cell_text(row.cells[0], [(rel, "")])
    runs = []
    for j, (name, pk, fk, null, ak) in enumerate(attrs):
        fmt = ("u" if pk else "") + ("i" if fk else "")
        runs.append((name, fmt))
        suffix = (" (N)" if null else "") + (" (AK)" if ak else "")
        runs.append((suffix + (", " if j < len(attrs) - 1 else ""), ""))
    cell_text(row.cells[1], runs)
    cell_text(row.cells[2], [(fks.replace("; ", chr(10)), "")])
for row in t.rows:
    for c, w in zip(row.cells, widths):
        c.width = w
set_borders(t)
note(T1_NOTE)
para(single=True, indent=False)

h2("Normalization")
body(NORMAL)

h1("Constraints and Unsupported Requirements")
body(CONSTR)

table_caption(2, "Requirements the Models Can't Enforce, and the Plan for Milestone 3")
t2 = doc.add_table(rows=1, cols=4)
t2.alignment = WD_TABLE_ALIGNMENT.CENTER
widths2 = (Inches(0.35), Inches(2.35), Inches(1.9), Inches(1.9))
for c, txt in zip(t2.rows[0].cells, ("#", "Requirement", "Why it isn't enforced", "Plan")):
    cell_text(c, [(txt, "")], bold=True)
repeat_header(t2.rows[0])
for r in T2:
    row = t2.add_row(); no_split(row)
    for c, txt in zip(row.cells, r):
        cell_text(c, [(txt, "")])
for row in t2.rows:
    for c, w in zip(row.cells, widths2):
        c.width = w
set_borders(t2)
para(single=True, indent=False)

# ---------------------------------------------------------------- references
para("References", bold=True, align=CENTER, indent=False, new_page=True)
for pre, ital, post in REFS:
    p = para(indent=False)
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    p.add_run(pre)
    p.add_run(ital).italic = True
    p.add_run(post)

# ---------------------------------------------------------------- metadata cleanup (same as Milestone 1)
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

import zipfile, shutil, re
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

words = sum(len(x.split()) for x in INTRO + EER + RELS + UML + MAPPING + NORMAL + CONSTR)
print("saved", OUT, "body words:", words)
