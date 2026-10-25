"""Figures for Mock Exam C (Riverbend Food Network) and its key.

Conventions (course = Lemahieu slides, verified 2026-10-11 and 2026-10-21):
- LOOK-ACROSS cardinality: the min..max next to entity type X says how many X one instance on the
  other side relates to. Only min 0/1 and max 1/N.
- Weak entity: partial key SOLID underline, the owner's key copied onto the weak entity DASHED underline.
- Specialization: d/o in the circle, t/p next to the superclass line, subset arc on each subclass line.
- Categorization: u in the circle, subset arc and t/p on the subclass line (book Figure 3.28).
- UML: specialization label like {partial; overlap} (book Figure 3.38), qualified association with the
  qualifier box on the owner end, 1 at the owner, 0..1 at the part end (book Figure 3.37).

Uses diagram_lib.Canvas but at 0.42 inch per unit (the library default of 0.9 prints too small at page
width), so the shape sizing methods are re-done here with widths computed from the font size.
"""
import math
import os
import matplotlib
matplotlib.use("Agg")
from matplotlib.patches import Rectangle, Polygon, Ellipse, Circle, Arc
from diagram_lib import Canvas, CARD

HERE = os.path.dirname(os.path.abspath(__file__))
U = 0.42  # inches per drawing unit
NOTE = ("Look-across: the min..max next to an entity type = how many of THAT entity type one instance "
        "on the other side relates to.")


def cw(fs, bold=False):
    """Approximate character width in drawing units for a font size in points."""
    return fs * (0.62 if bold else 0.56) / 72 / U


def out(name):
    return os.path.join(HERE, name)


class C(Canvas):
    def __init__(self, w, h, title=None, fs=12):
        super().__init__(w, h, title, fs)
        self.fig.set_size_inches((w + 3) * U, (h + 2.2) * U)
        self.fig.subplots_adjust(left=0, right=1, bottom=0, top=1)

    # ---------- EER ----------
    def entity(self, name, x, y, weak=False, label=None):
        label = label or name
        w, h = max(2.2, cw(self.fs, True) * len(label) + 0.9), 0.95
        self.ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec="black", lw=1.6, zorder=3))
        if weak:
            self.ax.add_patch(Rectangle((x - w / 2 + 0.11, y - h / 2 + 0.11), w - 0.22, h - 0.22, fill=False,
                                        ec="black", lw=1.1, zorder=4))
        self.ax.text(x, y, label, ha="center", va="center", fontsize=self.fs, weight="bold", zorder=5)
        self.shapes[name] = ("rect", x, y, w, h)

    def rel(self, name, x, y, ident=False, label=None, w=None):
        label = label or name
        fsr = self.fs - 2
        w = w or max(2.6, cw(fsr, True) * len(label) * 1.7 + 0.8)
        h = 1.25
        pts = [(x - w / 2, y), (x, y + h / 2), (x + w / 2, y), (x, y - h / 2)]
        self.ax.add_patch(Polygon(pts, closed=True, fc="white", ec="black", lw=1.5, zorder=3))
        if ident:
            k = 0.82
            self.ax.add_patch(Polygon([(x - w / 2 * k, y), (x, y + h / 2 * k), (x + w / 2 * k, y), (x, y - h / 2 * k)],
                                      closed=True, fill=False, ec="black", lw=1.1, zorder=4))
        self.ax.text(x, y, label, ha="center", va="center", fontsize=fsr, weight="bold", zorder=5)
        self.shapes[name] = ("diamond", x, y, w, h)

    def attr(self, label, x, y, owner, key=False, borrowed=False, multi=False, derived=False):
        fsa = self.fs - 2
        tw = cw(fsa) * len(label)
        ex, ey = self._edge(owner, (x, y))
        self.ax.plot([x, ex], [y, ey], color="black", lw=0.9, zorder=1)
        w, h = max(1.6, tw + 0.8), 0.72
        self.ax.add_patch(Ellipse((x, y), w, h, fc="white", ec="black", lw=1.1, ls="--" if derived else "-", zorder=3))
        if multi:
            self.ax.add_patch(Ellipse((x, y), w - 0.2, h - 0.16, fill=False, ec="black", lw=0.9, zorder=4))
        self.ax.text(x, y, label, ha="center", va="center", fontsize=fsa, zorder=5)
        self.shapes.setdefault(label, ("ellipse", x, y, w, h))
        if key or borrowed:
            self.ax.plot([x - tw / 2, x + tw / 2], [y - 0.2, y - 0.2], color="black", lw=1.0,
                         ls=(0, (3, 2)) if borrowed else "-", zorder=5)

    def arc(self, sup_pt, sub_pt, frac=0.55):
        """Subset arc as in the book (Figures 3.24, 3.28): bulges toward the subclass, open side toward the superclass."""
        x = sup_pt[0] + (sub_pt[0] - sup_pt[0]) * frac; y = sup_pt[1] + (sub_pt[1] - sup_pt[1]) * frac
        ang = math.degrees(math.atan2(sup_pt[1] - sub_pt[1], sup_pt[0] - sub_pt[0]))
        self.ax.add_patch(Arc((x, y), 0.55, 0.55, angle=ang, theta1=90, theta2=270, lw=1.4, zorder=2))

    def _label_near(self, p, q, text, d, perp, color=CARD, bold=True):
        super()._label_near(p, q, text, d * 1.7, perp * 1.6, color, bold)

    def spec(self, sup, subs, x, y, disjoint=True, total=True):
        r = 0.36
        self.ax.add_patch(Circle((x, y), r, fc="white", ec="black", lw=1.3, zorder=3))
        self.ax.text(x, y, "d" if disjoint else "o", ha="center", va="center", fontsize=self.fs, zorder=4)
        key = "_spec_%s" % sup
        self.shapes[key] = ("ellipse", x, y, 2 * r, 2 * r)
        ps = self._edge(sup, (x, y)); pc = self._edge(key, ps)
        self.ax.plot([ps[0], pc[0]], [ps[1], pc[1]], color="black", lw=1.3, zorder=1)
        self.ax.text((ps[0] + pc[0]) / 2 + 0.3, (ps[1] + pc[1]) / 2, "t" if total else "p", fontsize=self.fs,
                     va="center", zorder=4)
        for s in subs:
            a = self._edge(key, self.center(s)); b = self._edge(s, (x, y))
            self.ax.plot([a[0], b[0]], [a[1], b[1]], color="black", lw=1.3, zorder=1)
            self.arc(a, b)

    def spec_single(self, sup, sub, total=False, dx=0.45):
        a = self._edge(sup, self.center(sub)); b = self._edge(sub, self.center(sup))
        self.ax.plot([a[0], b[0]], [a[1], b[1]], color="black", lw=1.3, zorder=1)
        self.arc(a, b, frac=0.5)
        self.ax.text((a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2, "t" if total else "p", fontsize=self.fs,
                     va="center", zorder=4)

    def cat(self, sub, supers, x, y, total=False):
        r = 0.36
        self.ax.add_patch(Circle((x, y), r, fc="white", ec="black", lw=1.3, zorder=3))
        self.ax.text(x, y, "u", ha="center", va="center", fontsize=self.fs, zorder=4)
        key = "_cat_%s" % sub
        self.shapes[key] = ("ellipse", x, y, 2 * r, 2 * r)
        for s in supers:
            a = self._edge(key, self.center(s)); b = self._edge(s, (x, y))
            self.ax.plot([a[0], b[0]], [a[1], b[1]], color="black", lw=1.3, zorder=1)
        a = self._edge(key, self.center(sub)); b = self._edge(sub, (x, y))
        self.ax.plot([a[0], b[0]], [a[1], b[1]], color="black", lw=1.3, zorder=1)
        self.arc(a, b, frac=0.45)
        self.ax.text((a[0] + b[0]) / 2 + 0.45, (a[1] + b[1]) / 2, "t" if total else "p", fontsize=self.fs,
                     va="center", zorder=4)

    def unary(self, ent, rel, top_role, top_card, bot_role, bot_card):
        """Recursive relationship drawn to the right of the entity: two lines, each with a role and a cardinality."""
        _, ex, ey, ew, eh = self.shapes[ent]
        _, rx, ry, rw, rh = self.shapes[rel]
        for role, card, dy, vtx in ((top_role, top_card, 0.22, (rx, ry + rh / 2)), (bot_role, bot_card, -0.22, (rx, ry - rh / 2))):
            p = (ex + ew / 2, ey + dy)
            self.ax.plot([p[0], vtx[0]], [p[1], vtx[1]], color="black", lw=1.2, zorder=1)
            s = 1 if dy > 0 else -1
            self.ax.text(p[0] + 0.75, p[1] + s * 0.42, card, ha="center", va="center", fontsize=self.fs - 1, color=CARD,
                         weight="bold", zorder=6, bbox=dict(fc="white", ec="none", pad=0.3))
            mx, my = (p[0] + vtx[0]) / 2, (p[1] + vtx[1]) / 2
            self.ax.text(mx + 0.6, my + s * 0.5, role, ha="center", va="center", fontsize=self.fs - 2, style="italic",
                         zorder=6, bbox=dict(fc="white", ec="none", pad=0.3))

    # ---------- UML ----------
    def uml_class(self, name, x, y, attrs=(), methods=(), label=None, abstract=False):
        label = label or name
        fsa = self.fs - 2
        w = max(2.8, cw(fsa) * max([len(a) for a in attrs] + [0]) + 0.6, cw(self.fs, True) * len(label) + 0.8)
        hn, ha, hm = 0.8, max(0.45, 0.48 * len(attrs) + 0.2), max(0.35, 0.48 * len(methods) + 0.1)
        h = hn + ha + hm; top = y + h / 2
        self.ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec="black", lw=1.5, zorder=3))
        for yy in (top - hn, top - hn - ha):
            self.ax.plot([x - w / 2, x + w / 2], [yy, yy], color="black", lw=1.1, zorder=4)
        self.ax.text(x, top - hn / 2, label, ha="center", va="center", fontsize=self.fs, weight="bold", zorder=5)
        for i, a in enumerate(attrs):
            self.ax.text(x - w / 2 + 0.2, top - hn - 0.34 - 0.48 * i, a, ha="left", va="center", fontsize=fsa, zorder=5)
        self.shapes[name] = ("rect", x, y, w, h)

    def assoc(self, a, b, mult_a=None, mult_b=None, name=None, name_off=(0, 0.45), qualifier=None, side=1):
        pa = self._edge(a, self.center(b)); pb = self._edge(b, self.center(a))
        if qualifier:
            owner, qtext = qualifier
            p, q = (pa, pb) if owner == a else (pb, pa)
            qw, qh = cw(self.fs - 2) * len(qtext) + 0.5, 0.6
            dx, dy = q[0] - p[0], q[1] - p[1]
            if abs(dx) >= abs(dy):
                cx, cy = p[0] + math.copysign(qw / 2, dx), p[1]; np_ = (cx + math.copysign(qw / 2, dx), cy)
            else:
                cx, cy = p[0], p[1] + math.copysign(qh / 2, dy); np_ = (cx, cy + math.copysign(qh / 2, dy))
            self.ax.add_patch(Rectangle((cx - qw / 2, cy - qh / 2), qw, qh, fc="white", ec="black", lw=1.1, zorder=4))
            self.ax.text(cx, cy, qtext, ha="center", va="center", fontsize=self.fs - 2, zorder=5)
            if owner == a:
                pa = np_
            else:
                pb = np_
        self.ax.plot([pa[0], pb[0]], [pa[1], pb[1]], color="black", lw=1.2, zorder=1)
        if mult_a:
            Canvas._label_near(self, pa, pb, mult_a, 0.75, 0.42 * side)
        if mult_b:
            Canvas._label_near(self, pb, pa, mult_b, 0.75, -0.42 * side)
        if name:
            mx, my = (pa[0] + pb[0]) / 2 + name_off[0], (pa[1] + pb[1]) / 2 + name_off[1]
            self.ax.text(mx, my, name, ha="center", va="center", fontsize=self.fs - 1.5, style="italic", zorder=6,
                         bbox=dict(fc="white", ec="none", pad=0.3))
        return ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2)

    def assoc_class(self, mid, cls):
        b = self._edge(cls, mid)
        self.ax.plot([mid[0], b[0]], [mid[1], b[1]], color="black", lw=1.1, ls="--", zorder=1)

    def aggregate_box(self, name, x0, y0, x1, y1):
        self.ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec="black", lw=1.5, zorder=0))
        self.ax.text(x1 - 0.2, y0 + 0.2, name, ha="right", va="bottom", fontsize=self.fs, weight="bold", zorder=5)
        self.shapes[name] = ("rect", (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0)


# ============ Figure 1: delivery side, first draft (Q1) ============
c = C(25, 16, "Figure 1. First draft of Riverbend's delivery side")
c.entity("DEPOT", 2.6, 11.8)
c.rel("ASSIGNED TO", 7.6, 11.8)
c.entity("AGENCY", 13.4, 11.8)
c.rel("COLLECTS FROM", 21.6, 11.8)
c.rel("VISITS", 13.4, 7.9)
c.entity("RUN", 13.4, 4.0)
c.rel("DRIVES", 7.6, 4.0)
c.entity("DRIVER", 2.6, 4.0)
c.entity("VOLUNTEER", 2.6, 8.4)
c.rel("USES", 18.6, 4.0)
c.entity("VAN", 23.0, 4.0)

c.link("DEPOT", "ASSIGNED TO", "1..1", None)
c.link("AGENCY", "ASSIGNED TO", "0..N", None, side=-1)
c.unary("AGENCY", "COLLECTS FROM", "hub", "0..1", "satellite", "0..N")
c.link("AGENCY", "VISITS", "1..N", None, side=-1)
c.link("RUN", "VISITS", "0..N", None, side=1)
c.link("DRIVER", "DRIVES", "1..N", None)
c.link("RUN", "DRIVES", "0..N", None, side=-1)
c.link("RUN", "USES", "0..N", None)
c.link("VAN", "USES", "1..1", None, side=-1)
c.spec_single("VOLUNTEER", "DRIVER", total=False)

c.attr("depot code", 1.0, 13.8, "DEPOT", key=True)
c.attr("name", 4.4, 13.8, "DEPOT")
c.attr("agency number", 10.4, 13.9, "AGENCY", key=True)
c.attr("name", 13.6, 14.3, "AGENCY")
c.attr("phone numbers", 16.9, 13.9, "AGENCY", multi=True)
c.attr("cases delivered", 9.6, 9.6, "AGENCY")
c.attr("stop order", 17.0, 7.9, "VISITS")
c.attr("person ID", 0.0, 10.2, "VOLUNTEER", key=True)
c.attr("background check", 5.2, 10.0, "VOLUNTEER")
c.attr("licence class", 1.6, 2.0, "DRIVER")
c.attr("run number", 11.2, 2.0, "RUN", key=True)
c.attr("run date", 15.4, 2.0, "RUN")
c.attr("van number", 21.2, 2.0, "VAN", key=True)
c.attr("capacity", 24.6, 2.0, "VAN")
c.attr("plate number", 23.6, 6.0, "VAN")
c.save(out("examC_fig1.png"), note=NOTE)

# ============ Figure 2: colleague's UML class diagram (Q3) ============
c = C(24, 16, "Figure 2. A colleague's UML class diagram for agencies, programs and inspections", fs=12)
c.uml_class("Depot", 2.6, 10.0, ["- depotCode: String", "- name: String"])
c.uml_class("Agency", 11.0, 10.0, ["- agencyNo: String", "- name: String", "- phoneNumbers: String[1..*]"])
c.uml_class("Program", 21.6, 10.0, ["- programCode: String", "- name: String"])
c.uml_class("Enrolment", 17.4, 13.7, ["- startDate: Date"])
c.uml_class("Staff", 20.2, 3.4, ["- personID: String", "- jobTitle: String"])
c.uml_class("Inspection", 11.0, 2.6, ["- date: Date", "- result: String"])
c.assoc("Agency", "Depot", "*", "1", name="homeDepot", name_off=(-0.6, 0.5))  # role name at the Depot end (used by the OCL in Q3(c))
mid = c.assoc("Agency", "Program", "*", "*", name="enrols in", name_off=(0, -0.5))
c.assoc_class(mid, "Enrolment")
c.assoc("Staff", "Agency", "1..*", "*", name="coordinates", name_off=(1.5, 0.3))
c.assoc("Agency", "Inspection", "1", "0..1", qualifier=("Agency", "inspectionNo"), side=-1)
# recursive hub / satellites association, drawn as a loop on top of Agency
_k, ax_, ay_, aw_, ah_ = c.shapes["Agency"]
top = ay_ + ah_ / 2
xl, xr = ax_ - 1.2, ax_ + 1.2
c.ax.plot([xl, xl, xr, xr], [top, top + 1.5, top + 1.5, top], color="black", lw=1.2, zorder=1)
c.ax.text(xl - 0.25, top + 0.55, "hub  0..1", ha="right", va="center", fontsize=11, color=CARD, weight="bold")
c.ax.text(xr + 0.25, top + 0.55, "satellites  *", ha="left", va="center", fontsize=11, color=CARD, weight="bold")
c.ax.text(ax_, top + 1.85, "collects from", ha="center", va="center", fontsize=10.5, style="italic")
c.save(out("examC_fig2.png"), note="UML multiplicities sit at the far end, the same place as look-across EER cardinalities (* = 0..N, 1..* = 1..N, 1 = 1..1).")

# ============ Figure 3: agreed model for people, donors, donations, storage (Q4) ============
c = C(27, 22, "Figure 3. Agreed model: people, donors, donations and storage")
c.entity("BUSINESS", 1.0, 17.0)
c.entity("PERSON", 8.6, 17.0)
c.entity("DONOR", 3.4, 12.6)
c.entity("VOLUNTEER", 7.4, 12.6)
c.entity("STAFF", 12.0, 12.6)
c.rel("MANAGES", 16.6, 12.6)
c.entity("DEPOT", 22.0, 12.6)
c.rel("HAS", 22.0, 9.4, ident=True)
c.entity("BAY", 22.0, 6.2, weak=True)
c.rel("GIVES", 3.4, 9.2)
c.entity("DONATION", 8.8, 6.2)
c.rel("RECEIVES", 15.4, 9.4)
c.rel("STORED IN", 15.4, 6.2)
c.rel("CONTAINS", 8.8, 3.3)
c.entity("PRODUCT", 8.8, 0.4)

c.cat("DONOR", ["BUSINESS", "PERSON"], 3.4, 14.9, total=False)
c.spec("PERSON", ["VOLUNTEER", "STAFF"], 9.6, 14.9, disjoint=False, total=False)
c.link("STAFF", "MANAGES", "1..1", None)
c.link("DEPOT", "MANAGES", "0..1", None, side=-1)
c.link("DEPOT", "HAS", "1..1", None, side=1)
c.link("BAY", "HAS", "1..N", None, double=True, side=1)
c.link("DONOR", "GIVES", "1..1", None, side=-1)
c.link("DONATION", "GIVES", "1..N", None, side=-1)
c.link("DEPOT", "RECEIVES", "1..1", None, side=-1, d=1.2)
c.link("DONATION", "RECEIVES", "0..N", None, side=1)
c.link("DONATION", "STORED IN", "0..N", None, side=-1)
c.link("BAY", "STORED IN", "0..1", None, side=1)
c.link("DONATION", "CONTAINS", "0..N", None, side=-1)
c.link("PRODUCT", "CONTAINS", "1..N", None, side=1)

c.attr("business number", 0.4, 19.0, "BUSINESS", key=True)
c.attr("legal name", -0.4, 15.3, "BUSINESS")
c.attr("person ID", 4.8, 18.6, "PERSON", key=True)
c.attr("name", 8.0, 19.4, "PERSON")
c.attr("first name", 6.0, 20.8, "name")
c.attr("last name", 10.0, 20.8, "name")
c.attr("date of birth", 12.6, 18.8, "PERSON")
c.attr("age", 13.4, 17.6, "PERSON", derived=True)
c.attr("email address", 14.4, 16.6, "PERSON")
c.attr("phone numbers", 13.6, 15.5, "PERSON", multi=True)
c.attr("donor number", 0.0, 13.9, "DONOR", key=True)
c.attr("first gift date", 0.0, 10.9, "DONOR")
c.attr("background check", 6.6, 10.8, "VOLUNTEER")
c.attr("job title", 12.0, 10.8, "STAFF")
c.attr("depot code", 18.8, 14.4, "DEPOT", key=True)
c.attr("name", 21.6, 14.6, "DEPOT")
c.attr("address", 24.6, 14.2, "DEPOT")
c.attr("street", 22.4, 16.2, "address")
c.attr("city", 24.6, 16.4, "address")
c.attr("postal code", 26.8, 15.6, "address")
c.attr("bay number", 19.2, 4.4, "BAY", key=True)
c.attr("depot code", 22.0, 4.0, "BAY", borrowed=True)
c.attr("temperature zone", 25.4, 4.8, "BAY")
c.attr("donation number", 4.4, 6.2, "DONATION", key=True)
c.attr("date received", 5.0, 4.4, "DONATION")
c.attr("quantity", 12.6, 3.9, "CONTAINS")
c.attr("best-before date", 12.9, 2.5, "CONTAINS")
c.attr("product code", 4.8, 0.4, "PRODUCT", key=True)
c.attr("description", 8.8, -1.2, "PRODUCT")
c.attr("category", 12.6, 0.4, "PRODUCT")
c.save(out("examC_fig3.png"), note=NOTE + " On BAY: solid underline = partial key, dashed underline = key borrowed from DEPOT.")

# ============ Key figure: Q2 model answer ============
c = C(25, 17, "Key, Q2. Agency kinds, hubs and satellites, inspections")
c.entity("AGENCY", 9.0, 10.8)
c.entity("PANTRY", 3.0, 5.2)
c.entity("SHELTER", 9.0, 5.2)
c.entity("SCHOOL PROGRAM", 15.6, 5.2)
c.spec("AGENCY", ["PANTRY", "SHELTER", "SCHOOL PROGRAM"], 9.0, 8.0, disjoint=False, total=True)
c.attr("agency number", 7.4, 12.9, "AGENCY", key=True)
c.attr("name", 11.0, 12.9, "AGENCY")
c.attr("bed count", 9.0, 3.2, "SHELTER")
c.attr("school board", 15.6, 3.2, "SCHOOL PROGRAM")
c.rel("COLLECTS FROM", 19.2, 10.8)
c.unary("AGENCY", "COLLECTS FROM", "hub", "0..1", "satellite", "0..N")
c.rel("UNDERGOES", 2.4, 10.8, ident=True)
c.entity("INSPECTION", 2.4, 13.6, weak=True)
c.link("AGENCY", "UNDERGOES", "1..1", None)
c.link("INSPECTION", "UNDERGOES", "0..N", None, double=True, side=-1)
c.attr("inspection no", 0.0, 15.5, "INSPECTION", key=True)
c.attr("agency number", 4.4, 15.7, "INSPECTION", borrowed=True)
c.attr("date", 6.6, 14.3, "INSPECTION")
c.attr("result", -0.8, 12.1, "INSPECTION")
c.save(out("examC_key_q2.png"), note=NOTE + " Overlap (o) and total (t): a few agencies run a pantry and a shelter, and every agency is at least one of the three.")

# ============ Key figure: Q3(b) aggregation answer ============
c = C(20, 12, "Key, Q3(b). Coordination as an aggregation")
c.entity("AGENCY", 2.6, 7.6)
c.rel("ENROLS IN", 8.4, 7.6)
c.entity("PROGRAM", 14.4, 7.6)
c.link("AGENCY", "ENROLS IN", "0..N", None)
c.link("PROGRAM", "ENROLS IN", "0..N", None, side=-1)
c.attr("start date", 8.4, 9.4, "ENROLS IN")
c.aggregate_box("ENROLMENT", 0.2, 6.3, 16.8, 10.4)
c.rel("COORDINATES", 8.4, 4.0)
c.entity("STAFF", 8.4, 1.2)
c.link("ENROLMENT", "COORDINATES", "0..N", None, side=-1)
c.link("STAFF", "COORDINATES", "1..1", None, side=-1)
c.save(out("examC_key_q3.png"), note=NOTE + " 1..1 next to STAFF: each enrolment has exactly one coordinator. 0..N next to ENROLMENT: a staff member coordinates zero to many enrolments.")
print("done")
