"""Figures for Practice Set 2 (relational model, mapping, normalization).

Run from this folder with C:\\Users\\alexa\\anaconda3\\python.exe draw_ps2.py

Notation (course convention, verified against the Ch 3 slides):
- LOOK-ACROSS cardinalities: the min..max next to entity type X = how many X go with ONE instance on the other side.
- Weak entity: double box, identifying relationship = double diamond, partial key = SOLID underline,
  owner key copied onto the weak entity = DASHED underline.
- Specialization: d/o in the circle, t/p next to the superclass line, subset arcs on the subclass lines.
- Categorization: u in the circle, subset arc on the line to the category, single line = partial.
"""
import math
import matplotlib
matplotlib.use("Agg")
from matplotlib.patches import Rectangle
from diagram_lib import Canvas, CARD


def ent(c, name, x, y, label=None, weak=False):
    """entity() that sizes the box from the longest line, so two-line labels stay compact."""
    label = label or name
    lines = label.split("\n")
    w = max(2.3, 0.15 * max(len(s) for s in lines) + 0.7)
    h = 0.8 if len(lines) == 1 else 0.5 + 0.3 * len(lines)
    c.ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec="black", lw=1.6, zorder=3))
    if weak:
        c.ax.add_patch(Rectangle((x - w / 2 + 0.08, y - h / 2 + 0.08), w - 0.16, h - 0.16, fill=False, ec="black", lw=1.1, zorder=4))
    c.ax.text(x, y, label, ha="center", va="center", fontsize=c.fs, weight="bold", zorder=5, linespacing=1.1)
    c.shapes[name] = ("rect", x, y, w, h)


def key_attr(c, label, x, y, owner):
    """Key attribute (solid underline). Also used for a weak entity's partial key."""
    c.attr(label, x, y, owner, key=True)


def borrowed_attr(c, label, x, y, owner):
    """Owner key copied onto a weak entity: DASHED underline (diagram_lib's partial=True draws a dashed line)."""
    c.attr(label, x, y, owner)
    half = 0.052 * len(label.strip())
    c.ax.plot([x - half, x + half], [y - 0.15, y - 0.15], color="black", lw=1.0, dashes=(3, 2.5), zorder=5)


def unary(c, ent_name, rel, role_a, card_a, role_b, card_b, side_a=-1, side_b=1):
    """Recursive relationship: two lines from the same entity to the diamond, with role names."""
    _, ex, ey, ew, eh = c.shapes[ent_name]
    _, rx, ry, rw, rh = c.shapes[rel]
    for role, card, side in ((role_a, card_a, side_a), (role_b, card_b, side_b)):
        p = (ex + side * ew * 0.3, ey - eh / 2)
        q = (rx + side * rw * 0.3, ry + rh / 2 * 0.4)
        c.ax.plot([p[0], q[0]], [p[1], q[1]], color="black", lw=1.2, zorder=1)
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        c.ax.text(mx + side * 0.85, my, role, ha="center", va="center", fontsize=c.fs - 2.5, style="italic", zorder=6,
                  bbox=dict(fc="white", ec="none", pad=0.3))
        c.ax.text(p[0] + side * 0.5, p[1] - 0.3, card, ha="center", va="center", fontsize=c.fs - 1, color=CARD,
                  weight="bold", zorder=6, bbox=dict(fc="white", ec="none", pad=0.3))


def tag(c, x, y, text):
    c.ax.text(x, y, text, ha="left", va="center", fontsize=c.fs + 1, weight="bold", zorder=6)


# ======================================================================
# Figure 1: Harbourside Community Theatre (mapping question B1)
# ======================================================================
c = Canvas(17, 11.2)
ent(c, "MEMBER", 4.2, 6.6)
ent(c, "PRODUCTION", 14.0, 6.6)
c.rel("CAST IN", 9.1, 8.5)
c.rel("DIRECTS", 9.1, 4.8)
c.link("MEMBER", "CAST IN", "1..N", None, side=1)
c.link("PRODUCTION", "CAST IN", "0..N", None, side=-1)
c.link("MEMBER", "DIRECTS", "1..1", None, side=1, d=1.1)
c.link("PRODUCTION", "DIRECTS", "0..1", None, side=1)
c.attr("role name", 9.1, 10.0, "CAST IN")

key_attr(c, "member number", 1.3, 8.4, "MEMBER")
c.attr("phone numbers", 4.2, 8.9, "MEMBER", multi=True)
c.attr("email", 0.4, 7.1, "MEMBER")
c.attr("member name", 0.9, 5.4, "MEMBER")
c.attr("first name", -0.6, 4.3, "member name")
c.attr("last name", 1.5, 4.0, "member name")

c.rel("MENTORS", 4.6, 2.8)
unary(c, "MEMBER", "MENTORS", "mentor", "0..1", "mentee", "0..N")

key_attr(c, "production code", 16.4, 8.0, "PRODUCTION")
c.attr("title", 16.8, 6.6, "PRODUCTION")

c.rel("SCHEDULES", 14.0, 4.4, ident=True)
ent(c, "PERFORMANCE", 14.0, 2.1, weak=True)
c.link("PRODUCTION", "SCHEDULES", "1..1", None, side=1)
c.link("PERFORMANCE", "SCHEDULES", "1..N", None, side=1)
key_attr(c, "performance number", 16.6, 3.3, "PERFORMANCE")
c.attr("date", 17.2, 2.0, "PERFORMANCE")
borrowed_attr(c, "production code", 16.0, 0.7, "PERFORMANCE")

c.rel("HELD AT", 10.3, 2.1)
ent(c, "VENUE", 6.6, 0.6)
c.link("PERFORMANCE", "HELD AT", "0..N", None, side=1)
c.link("VENUE", "HELD AT", "1..1", None, side=1)
key_attr(c, "venue ID", 4.6, -0.5, "VENUE")
c.attr("venue name", 6.6, -1.1, "VENUE")
c.attr("capacity", 8.6, -0.5, "VENUE")
c.save("ps2_fig1_theatre.png")

# ======================================================================
# Figure 3: sponsors (categorization) and casting agreements (aggregation)
# ======================================================================
c = Canvas(17, 10.6)
ent(c, "BUSINESS", 1.0, 8.4)
ent(c, "PATRON", 5.4, 8.4)
key_attr(c, "business number", -0.2, 9.8, "BUSINESS")
c.attr("business name", 2.3, 9.9, "BUSINESS")
key_attr(c, "patron ID", 4.6, 9.9, "PATRON")
c.attr("patron name", 6.7, 9.8, "PATRON")
ent(c, "SPONSOR", 3.2, 4.6)
c.cat("SPONSOR", ["BUSINESS", "PATRON"], 3.2, 6.6, total=False)
c.attr("recognition name", 1.0, 3.3, "SPONSOR")

ent(c, "PRODUCTION", 10.4, 8.3)
c.rel("CAST IN", 13.3, 8.3)
ent(c, "MEMBER", 16.3, 8.3)
c.link("PRODUCTION", "CAST IN", "0..N", None, side=1)
c.link("MEMBER", "CAST IN", "1..N", None, side=-1)
c.aggregate("CASTING", ["PRODUCTION", "CAST IN", "MEMBER"], pad=0.45)

c.rel("FUNDS", 6.9, 6.0)
c.link("SPONSOR", "FUNDS", "0..N", None, side=1)
c.link("PRODUCTION", "FUNDS", "1..N", None, side=1, d=0.9)
c.attr("amount", 6.9, 4.6, "FUNDS")

c.rel("COVERED BY", 13.3, 4.9, w=2.6)
c.link("CASTING", "COVERED BY", "1..N", None, side=1)
ent(c, "AGREEMENT", 13.3, 2.4)
c.link("AGREEMENT", "COVERED BY", "1..1", None, side=1)
key_attr(c, "agreement number", 10.8, 1.2, "AGREEMENT")
c.attr("signed date", 13.3, 0.8, "AGREEMENT")
c.attr("fee", 15.6, 1.2, "AGREEMENT")
c.save("ps2_fig3_sponsors_agreements.png")

# ======================================================================
# Figure 2: six fragments from Riverside Family Clinic (question B2)
# ======================================================================
c = Canvas(18, 12.6)
rows = [
    (1, 11.6, "PATIENT", "REGISTERED\nWITH", "PHYSICIAN", "0..N", "1..1"),
    (2, 9.3, "PHYSICIAN", "HEADS", "DEPARTMENT", "1..1", "0..1"),
    (3, 7.0, "PATIENT", "ALLERGIC TO", "MEDICATION", "0..N", "0..N"),
    (4, 4.7, "NURSE", "CERTIFIED\nFOR", "PROCEDURE", "1..N", "1..N"),
]
for n, y, a, r, b, ca, cb in rows:
    an, rn, bn = "%s_%d" % (a, n), "R_%d" % n, "%s_%d" % (b, n)
    tag(c, -1.6, y, "(%d)" % n)
    ent(c, an, 1.9, y, label=a)
    c.rel(rn, 6.0, y, label=r, w=2.6)
    ent(c, bn, 10.1, y, label=b)
    c.link(an, rn, ca, None, side=1)
    c.link(bn, rn, cb, None, side=-1)

tag(c, -1.6, 2.4, "(5)")
ent(c, "PHYSICIAN_5", 3.0, 2.4, label="PHYSICIAN")
c.rel("COVERS FOR", 3.0, 0.0, w=2.6)
unary(c, "PHYSICIAN_5", "COVERS FOR", "covering", "0..N", "covered", "0..N")

tag(c, 12.6, 11.6, "(6)")
ent(c, "PHYSICIAN_6", 15.6, 10.4, label="PHYSICIAN")
c.rel("BOOKED IN", 15.6, 7.2)
ent(c, "PATIENT_6", 13.6, 4.2, label="PATIENT")
ent(c, "TIME SLOT", 17.6, 4.2)
c.link("PHYSICIAN_6", "BOOKED IN", "0..1", None, side=1)
c.link("PATIENT_6", "BOOKED IN", "0..N", None, side=1)
c.link("TIME SLOT", "BOOKED IN", "0..N", None, side=-1)
c.save("ps2_fig2_clinic_fragments.png")

# ======================================================================
# Figure 4: clinic staff specialization (question B4)
# ======================================================================
c = Canvas(16, 9.6)
ent(c, "STAFF", 5.0, 6.6)
key_attr(c, "staff number", 2.3, 8.0, "STAFF")
c.attr("staff name", 5.0, 8.3, "STAFF")
c.attr("hire date", 7.6, 8.0, "STAFF")
c.rel("WORKS", 10.0, 6.6)
ent(c, "SHIFT", 14.3, 6.6)
c.link("STAFF", "WORKS", "1..N", None, side=1)
c.link("SHIFT", "WORKS", "0..N", None, side=-1)
key_attr(c, "shift ID", 13.3, 8.1, "SHIFT")
c.attr("shift date", 15.5, 8.1, "SHIFT")
c.attr("start time", 16.0, 5.3, "SHIFT")
ent(c, "PHYSICIAN", 2.0, 2.4)
ent(c, "NURSE", 8.0, 2.4)
c.spec("STAFF", ["PHYSICIAN", "NURSE"], 5.0, 4.5, disjoint=True, total=False)
c.attr("licence number", -0.2, 0.9, "PHYSICIAN")
c.attr("specialty", 1.8, 0.5, "PHYSICIAN")
c.attr("billing number", 3.9, 0.9, "PHYSICIAN")
c.attr("registration number", 7.0, 0.6, "NURSE")
c.attr("unit", 9.6, 0.9, "NURSE")
c.save("ps2_fig4_clinic_staff.png")

# ======================================================================
# Figure 5: redrawn from Lemahieu et al. (2018), Exercise 6.5E (driving school)
# Cardinalities exactly as printed in the book (book writes (1..n), drawn here as 1..N).
# The book's figure spells the center "EEXAMINATION CENTER" (typo) and leaves the
# applicant-instructor relationship unnamed.
# ======================================================================
c = Canvas(18, 11.4)
ent(c, "EXAMINER", 1.4, 8.4)
c.rel("ASSIGN1", 5.5, 8.4, label="Is_assigned_to", w=2.7)
ent(c, "EXAM OPP", 9.7, 8.4, label="EXAM\nOPPORTUNITY")
c.rel("TRIES", 13.4, 8.4, label="Tries")
ent(c, "APPLICANT", 17.0, 8.4, label="DRIVING LICENSE\nEXAM APPLICANT")
c.link("EXAMINER", "ASSIGN1", "1..1", None, side=1)
c.link("EXAM OPP", "ASSIGN1", "0..N", None, side=-1)
c.link("EXAM OPP", "TRIES", "0..N", None, side=1)
c.link("APPLICANT", "TRIES", "1..1", None, side=-1)
key_attr(c, "Employee-ID", 1.4, 9.9, "EXAMINER")
key_attr(c, "ID", 8.9, 9.9, "EXAM OPP")
c.attr("Date", 10.7, 9.9, "EXAM OPP")
c.attr("Duration", 13.4, 7.0, "TRIES")
c.attr("Name", 16.0, 10.0, "APPLICANT")
key_attr(c, "SSN", 18.1, 10.0, "APPLICANT")

c.rel("EMPLOYED", 1.4, 6.3, label="Employed_by", w=2.5)
ent(c, "CENTER", 1.4, 4.2, label="EXAMINATION\nCENTER")
c.link("EXAMINER", "EMPLOYED", "1..N", None, side=-1)
c.link("CENTER", "EMPLOYED", "1..1", None, side=-1)
key_attr(c, "Location", -0.4, 2.9, "CENTER")
c.rel("HAS", 5.5, 4.2, label="Has")
ent(c, "ROUTE", 9.7, 4.2, label="EXAM DRIVING\nROUTE")
c.link("CENTER", "HAS", "1..1", None, side=1)
c.link("ROUTE", "HAS", "1..N", None, side=-1)
c.rel("ASSIGN2", 9.7, 6.3, label="Is_assigned_to", w=2.7)
c.link("EXAM OPP", "ASSIGN2", "0..N", None, side=-1)
c.link("ROUTE", "ASSIGN2", "1..1", None, side=-1)
key_attr(c, "Route-ID", 8.6, 2.8, "ROUTE")
c.attr("Possible in Winter", 11.2, 2.8, "ROUTE")

c.rel("TRAINS", 17.0, 6.3, label=" ")
ent(c, "INSTRUCTORS", 17.0, 4.2, label="DRIVING\nINSTRUCTORS")
c.link("APPLICANT", "TRAINS", "0..N", None, side=-1)
c.link("INSTRUCTORS", "TRAINS", "1..2", None, side=-1)
c.attr("Name ", 14.3, 4.9, "INSTRUCTORS")
key_attr(c, "SSN ", 14.3, 3.6, "INSTRUCTORS")

ent(c, "TRAINED", 13.0, 0.4, label="TRAINED OFFICIAL\nDRIVING INSTRUCTOR")
ent(c, "FAMILY", 17.6, 0.4, label="FAMILY MEMBERS")
c.spec("INSTRUCTORS", ["TRAINED", "FAMILY"], 16.6, 2.4, disjoint=False, total=False)

ent(c, "COMPANY", 6.2, 0.4, label="DRIVING SCHOOL\nCOMPANY")
c.rel("EMPLOYS", 9.5, 0.4, label="Employs")
c.link("COMPANY", "EMPLOYS", "1..1", None, side=1)
c.link("TRAINED", "EMPLOYS", "1..N", None, side=-1)
c.attr("Name  ", 5.3, -1.1, "COMPANY")
key_attr(c, "VAT Number", 7.4, -1.1, "COMPANY")
ent(c, "CAR", 0.0, 0.4)
c.rel("OWNS", 3.0, 0.4, label="Owns")
c.link("CAR", "OWNS", "1..N", None, side=1)
c.link("COMPANY", "OWNS", "1..1", None, side=-1)
key_attr(c, "ID ", -1.0, -1.0, "CAR")
c.attr("Brand", 0.6, -1.5, "CAR")
c.attr("Year of Purchase", 1.0, 1.9, "CAR")
c.save("ps2_fig5_driving_school.png")
print("done")
