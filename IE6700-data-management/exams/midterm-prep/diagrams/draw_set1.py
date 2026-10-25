"""Worked-key diagrams for Midterm Practice Set 1 (Coastline / Valley Vines / Minor Hockey).

Cardinality convention = the course's (Lemahieu slides 19 and 21, and every figure in the practice set):
the min..max written next to an entity type says how many instances of THAT entity type go with ONE
instance on the other side (look-across). Example from slide 21: ROOM 0..N BELONGS TO 1..1 HOTEL means
"a hotel has 0..N rooms, a room belongs to exactly one hotel".
"""
import math
import matplotlib
matplotlib.use("Agg")
from matplotlib.patches import Rectangle, Circle, Arc
from diagram_lib import Canvas, CARD

NOTE = ("Reading rule: the number next to an entity type = how many of that entity type go with ONE instance "
        "on the other side.")


def unary(c, ent, rel, role_a, card_a, role_b, card_b, side_a=-1, side_b=1):
    """Recursive relationship: two separate lines from the same entity to the diamond with role names."""
    kind, ex, ey, ew, eh = c.shapes[ent]
    kind, rx, ry, rw, rh = c.shapes[rel]
    for role, card, side in ((role_a, card_a, side_a), (role_b, card_b, side_b)):
        p = (ex + side * ew * 0.3, ey - eh / 2)
        q = (rx + side * rw * 0.3, ry + rh / 2)
        c.ax.plot([p[0], q[0]], [p[1], q[1]], color="black", lw=1.2, zorder=1)
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        c.ax.text(mx + side * 0.9, my, role, ha="center", va="center", fontsize=c.fs - 2.5, style="italic", zorder=6,
                  bbox=dict(fc="white", ec="none", pad=0.3))
        c.ax.text(p[0] + side * 0.55, p[1] - 0.25, card, ha="center", va="center", fontsize=c.fs - 1, color=CARD,
                  weight="bold", zorder=6, bbox=dict(fc="white", ec="none", pad=0.3))


def aggregation_box(c, x0, y0, x1, y1, label):
    c.ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec="black", lw=1.3, ls="-", zorder=0))
    c.ax.text(x1 - 0.15, y0 + 0.15, label, ha="right", va="bottom", fontsize=c.fs, weight="bold", zorder=5)
    c.shapes[label] = ("rect", (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0)


def category(c, supers, sub, x, y, total=False):
    """Categorization (union type): circle with u; superclasses to the circle; circle to the subclass with the
    subset arc on the subclass side (Elmasri/Lemahieu notation)."""
    r = 0.27
    c.ax.add_patch(Circle((x, y), r, fc="white", ec="black", lw=1.3, zorder=3))
    c.ax.text(x, y, "u", ha="center", va="center", fontsize=c.fs, zorder=4)
    c.shapes["_cat_" + sub] = ("ellipse", x, y, 2 * r, 2 * r)
    for s in supers:
        a = c._edge(s, (x, y)); b = c._edge("_cat_" + sub, c.center(s))
        c.ax.plot([a[0], b[0]], [a[1], b[1]], color="black", lw=1.3, zorder=1)
    a = c._edge("_cat_" + sub, c.center(sub)); b = c._edge(sub, (x, y))
    # Lemahieu Fig 3.28: single line plus the letter t or p beside it (no double line)
    c.ax.plot([a[0], b[0]], [a[1], b[1]], color="black", lw=1.3, zorder=1)
    c.ax.text((a[0] + b[0]) / 2 + 0.25, (a[1] + b[1]) / 2, "t" if total else "p", fontsize=c.fs, zorder=4)
    c._subset_mark(b, a, frac=0.4)  # opens toward the union circle (Lemahieu Fig 3.28)


# ---------------- B2 hiring ----------------
c = Canvas(12, 6, "B2  Hiring: who is hired on which production")
c.entity("PERSON", 2.0, 3.0)
c.rel("HIRED ON", 6.0, 3.0)
c.entity("PRODUCTION", 10.0, 3.0)
c.link("PERSON", "HIRED ON", "0..N", None, side=1)
c.link("PRODUCTION", "HIRED ON", "0..N", None, side=-1)
c.attr("person number", 0.6, 4.6, "PERSON", key=True)
c.attr("name", 3.0, 4.6, "PERSON")
c.attr("production number", 9.2, 4.6, "PRODUCTION", key=True)
c.attr("title", 11.6, 4.6, "PRODUCTION")
c.attr("type", 11.8, 3.0, "PRODUCTION")
c.attr("daily rate", 4.6, 1.3, "HIRED ON")
c.attr("screen credit", 7.6, 1.3, "HIRED ON")
c.save("set1_b2_hiring.png", note="0..N next to PERSON: one production hires 0..N people. 0..N next to PRODUCTION: one person is hired on 0..N productions (applicants: 0).\n"
       "daily rate and screen credit depend on the PAIR (person, production), so they sit on the relationship type.")

# ---------------- B3 reporting ----------------
c = Canvas(9, 7.5, "B3  Reporting line among crew members (unary)")
c.entity("CREW MEMBER", 4.5, 4.4)
c.rel("REPORTS TO", 4.5, 1.6)
unary(c, "CREW MEMBER", "REPORTS TO", "supervisor", "0..1", "subordinate", "0..N")
c.attr("person number", 1.4, 5.4, "CREW MEMBER", key=True)
c.attr("department", 7.6, 5.4, "CREW MEMBER")
c.save("set1_b3_reporting.png", note="Roles: supervisor / subordinate. 0..1 on the supervisor role: a crew member reports to at most one person (heads of department: none).\n"
       "0..N on the subordinate role: a crew member can have zero or many people reporting to them. 'Same department' cannot be drawn: business rule.")

# ---------------- B4 shooting days ----------------
c = Canvas(12, 6, "B4  Shooting days as a weak entity type")
c.entity("PRODUCTION", 2.2, 3.0)
c.rel("PLANS", 6.0, 3.0, ident=True)
c.entity("SHOOTING DAY", 10.0, 3.0, weak=True)
c.link("PRODUCTION", "PLANS", "1..1", None, side=1)
c.link("SHOOTING DAY", "PLANS", "1..N", None, double=True, side=-1)
c.attr("production number", 1.2, 4.6, "PRODUCTION", key=True)
c.attr("title", 3.8, 4.6, "PRODUCTION")
c.attr("day number", 9.0, 4.6, "SHOOTING DAY", partial=True)
c.attr("date", 11.4, 4.6, "SHOOTING DAY")
c.save("set1_b4_shooting_days.png", note="Double box = weak entity, double diamond = identifying relationship, SOLID underline = partial key (the borrowed owner key, if shown, gets the dashed underline).\n"
       "Full key of a shooting day = production number + day number ('Day 1' exists in every production). 1..N next to SHOOTING DAY = every production has at least one day (rule B8.1).")

# ---------------- B5(b) location managers: ternary ----------------
c = Canvas(12, 9.5, "B5(b)  Location manager as ONE ternary relationship type")
c.entity("PRODUCTION", 2.2, 6.2)
c.entity("LOCATION", 9.8, 6.2)
c.rel("MANAGES AT", 6.0, 4.4, w=2.8)
c.entity("CREW MEMBER", 6.0, 1.2)
c.link("PRODUCTION", "MANAGES AT", "0..N", None, side=1)
c.link("LOCATION", "MANAGES AT", "0..N", None, side=-1)
c.link("CREW MEMBER", "MANAGES AT", "1..1", None, side=1)
c.attr("production number", 0.8, 7.5, "PRODUCTION", key=True)
c.attr("location number", 11.2, 7.5, "LOCATION", key=True)
c.attr("person number", 2.6, 0.6, "CREW MEMBER", key=True)
c.save("set1_b5_location_managers.png", note="Read each number against the OTHER TWO: 1..1 next to CREW MEMBER = for one (production, location) pair there is exactly one manager.\n"
       "0..N next to LOCATION = one (production, manager) pair can cover many locations. One instance = one row of Table 2, so the question is answerable.")

# ---------------- B5(b) alternative: aggregation ----------------
c = Canvas(12, 9.8, "B5(b) alternative  Aggregate 'production uses location' into SHOOT, then assign the manager")
aggregation_box(c, 0.2, 4.6, 11.8, 7.6, "SHOOT")
c.entity("PRODUCTION", 2.4, 6.1)
c.rel("USES", 6.0, 6.1)
c.entity("LOCATION", 9.6, 6.1)
c.link("PRODUCTION", "USES", "0..N", None, side=1)
c.link("LOCATION", "USES", "0..N", None, side=-1)
c.rel("MANAGED BY", 6.0, 2.9, w=2.8)
c.entity("CREW MEMBER", 6.0, 0.8)
c.ax.plot([6.0, 6.0], [4.6, 3.4], color="black", lw=1.2, zorder=1)
c.ax.text(6.55, 4.1, "0..N", color=CARD, weight="bold", fontsize=c.fs - 1, zorder=6, bbox=dict(fc="white", ec="none", pad=0.3))
c.link("CREW MEMBER", "MANAGED BY", "1..1", None, side=1)
c.save("set1_b5_alt_aggregation.png", note="Same meaning as the ternary, but SHOOT is reusable: Figure 2 already hangs PERMIT off it, and shooting days could too.\n"
       "1..1 next to CREW MEMBER = each shoot has exactly one location manager; 0..N next to SHOOT = a crew member manages 0..N shoots.")

# ---------------- B7 ownership: categorization ----------------
c = Canvas(14, 10.5, "B7  Ownership with a category (union type), not a specialization")
c.entity("LOCATION", 2.2, 7.4)
c.rel("OWNED BY", 6.2, 7.4)
c.entity("OWNER", 10.4, 7.4)
c.link("LOCATION", "OWNED BY", "0..N", None, side=1)
c.link("OWNER", "OWNED BY", "1..1", None, side=-1)
c.attr("location number", 0.9, 8.6, "LOCATION", key=True)
c.attr("name", 3.6, 8.6, "LOCATION")
c.entity("PERSON", 5.0, 2.0)
c.entity("BUSINESS", 10.4, 2.0)
c.entity("MUNICIPALITY", 15.4, 2.0)
c.attr("person number", 3.0, 0.8, "PERSON", key=True)
c.attr("business number", 9.0, 0.8, "BUSINESS", key=True)
c.attr("municipality name", 15.6, 0.8, "MUNICIPALITY", key=True)
category(c, ["PERSON", "BUSINESS", "MUNICIPALITY"], "OWNER", 10.4, 4.7, total=False)
c.ax.set_xlim(-1.8, 18.2)
c.save("set1_b7_ownership.png", note="u in the circle = union: an owner IS a person OR a business OR a municipality, each keeping its own key. Subset arc toward OWNER.\n"
       "Partial category (letter p): not every person/business/municipality owns a location. 1..1 next to OWNER = a location has exactly one owner.")

# ---------------- C1 choice: Figure 2 model, annotated ----------------
c = Canvas(12, 10.5, "C1  Chosen model: permit issued for a SHOOT (production at location)")
aggregation_box(c, 0.2, 5.6, 11.8, 8.6, "SHOOT")
c.entity("PRODUCTION", 2.4, 7.1)
c.rel("SHOOTS AT", 6.0, 7.1, w=2.6)
c.entity("LOCATION", 9.6, 7.1)
c.link("PRODUCTION", "SHOOTS AT", "0..N", None, side=1)
c.link("LOCATION", "SHOOTS AT", "1..N", None, side=-1)
c.rel("ISSUED FOR", 6.0, 3.6, w=2.8)
c.entity("PERMIT", 6.0, 1.2)
c.ax.plot([6.0, 6.0], [5.6, 4.1], color="black", lw=1.2, zorder=1)
c.ax.text(6.55, 4.9, "1..1", color=CARD, weight="bold", fontsize=c.fs - 1, zorder=6, bbox=dict(fc="white", ec="none", pad=0.3))
c.link("PERMIT", "ISSUED FOR", "1..N", None, side=1)
c.attr("permit number", 2.6, 0.5, "PERMIT", key=True)
c.attr("start date", 9.0, 1.9, "PERMIT")
c.attr("end date", 9.2, 0.5, "PERMIT")
c.save("set1_c1_choice.png", note="Why: a permit only makes sense for a production AT a location. Figure 1 lets a permit point at a production and a location that never shoot together.\n"
       "1..N next to PERMIT = a shoot has at least one permit; 1..1 next to SHOOT = a permit belongs to exactly one shoot.")

# ---------------- D1 corrections ----------------
c = Canvas(14, 9.5, "D1(b)(c)  Valley Vines: the two fixes and where age goes")
c.entity("GUIDE", 2.2, 6.4)
c.rel("LEADS", 6.0, 6.4)
c.entity("TOUR DATE", 10.0, 6.4, weak=True)
c.link("GUIDE", "LEADS", "1..1", None, side=1)
c.link("TOUR DATE", "LEADS", "0..N", None, side=-1)
c.attr("guide ID", 1.0, 7.6, "GUIDE", key=True)
c.attr("date", 10.0, 7.7, "TOUR DATE", partial=True)
c.ax.text(6.0, 5.2, "Fix 1: the figure had 1..1 next to TOUR DATE (a guide leads exactly one date).\nScenario: guides lead many dates over a season, so 0..N.",
          ha="center", va="center", fontsize=c.fs - 2, zorder=6, bbox=dict(fc="#fffbe6", ec="black", lw=0.8, pad=4))
c.ax.text(10.0, 4.3, "Fix 2: tasting fee hangs off WINERY in the figure.\nScenario: each TOUR negotiates its own fee with every winery,\nso move tasting fee onto the VISITS diamond.\n(tour code on TOUR DATE with a DASHED underline is the\nborrowed owner key, correct Lemahieu notation, not an error.)",
          ha="center", va="center", fontsize=c.fs - 2, zorder=6, bbox=dict(fc="#fffbe6", ec="black", lw=0.8, pad=4))
c.entity("CUSTOMER", 3.0, 2.6)
c.entity("INDIVIDUAL", 1.0, 0.3)
c.entity("CORPORATE", 5.2, 0.3)
c.spec("CUSTOMER", ["INDIVIDUAL", "CORPORATE"], 3.0, 1.5, disjoint=True, total=True)
c.attr("date of birth", -0.4, -0.9, "INDIVIDUAL")
c.attr("age", 2.4, -0.9, "INDIVIDUAL", derived=True)
c.attr("company name", 7.2, -0.6, "CORPORATE")
c.ax.text(10.0, 1.5, "(c) age = DERIVED attribute (dashed oval) of INDIVIDUAL,\ncomputed from date of birth. Not on CUSTOMER: a company has no age.\nNot stored: it changes every day.",
          ha="center", va="center", fontsize=c.fs - 2, zorder=6, bbox=dict(fc="#fffbe6", ec="black", lw=0.8, pad=4))
c.ax.set_ylim(-2.4, 9.5)
c.save("set1_d1_corrected.png")

# ---------------- D2(d) scoring ----------------
c = Canvas(12, 7, "D2(d)  Which player scored each goal")
c.entity("GAME", 2.2, 5.4)
c.rel("SCORED IN", 2.2, 3.2, ident=True)
c.entity("GOAL", 2.2, 1.0, weak=True)
c.link("GAME", "SCORED IN", "1..1", None, side=-1)
c.link("GOAL", "SCORED IN", "0..N", None, double=True, side=-1)
c.rel("SCORED BY", 6.4, 1.0, w=2.6)
c.entity("PLAYER", 10.4, 1.0)
c.link("GOAL", "SCORED BY", "0..N", None, side=1)
c.link("PLAYER", "SCORED BY", "1..1", None, side=-1)
c.attr("game number", 0.4, 6.4, "GAME", key=True)
c.attr("goal number", 0.4, -0.2, "GOAL", partial=True)
c.attr("time", 3.6, -0.2, "GOAL")
c.attr("person ID", 10.4, 2.4, "PLAYER", key=True)
c.save("set1_d2d_scoring.png", note="1..1 next to PLAYER = every goal is scored by exactly one player. 0..N next to GOAL = a player scores 0..N goals.\n"
       "Stronger version: link GOAL to the PLAYS ON instance (aggregate it as ROSTER SPOT) so the goal is credited to the right team and season too.")
print("done")
