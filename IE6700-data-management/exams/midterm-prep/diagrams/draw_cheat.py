"""Small notation diagrams for the midterm cheat sheet (14-cheat-sheet.docx).
Book examples (Lemahieu Ch 3) in course notation: look-across cardinality, partial key SOLID underline,
borrowed owner key DASHED underline. Shapes are sized tight to the text so the figures stay legible
at one column width (about 6 cm). Run with anaconda python from this folder."""
import math
from matplotlib.patches import Polygon, Rectangle, Ellipse
from diagram_lib import Canvas

FS = 10
S = 0.42                       # inches per data unit
CB = 0.80 * FS / 72 / S        # bold capital width (units) at FS (DejaVu is wide)
CA = 0.60 * (FS - 1) / 72 / S  # attribute char width (units) at FS-1
CR = 0.78 * (FS - 2) / 72 / S


class Tight(Canvas):
    def entity(self, name, x, y, weak=False, label=None):
        label = label or name.strip()
        w, h = CB * len(label) + 0.45, 0.62
        self.ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec="black", lw=1.4, zorder=3))
        if weak:
            self.ax.add_patch(Rectangle((x - w / 2 + 0.07, y - h / 2 + 0.07), w - 0.14, h - 0.14, fill=False, ec="black", lw=1.0, zorder=4))
        self.ax.text(x, y, label, ha="center", va="center", fontsize=self.fs, weight="bold", zorder=5)
        self.shapes[name] = ("rect", x, y, w, h)

    def rel(self, name, x, y, ident=False, label=None, w=None):
        label = label or name
        w = w or CR * len(label) * 1.55 + 0.4; h = 0.8
        pts = [(x - w / 2, y), (x, y + h / 2), (x + w / 2, y), (x, y - h / 2)]
        self.ax.add_patch(Polygon(pts, closed=True, fc="white", ec="black", lw=1.3, zorder=3))
        if ident:
            k = 0.84
            self.ax.add_patch(Polygon([(x - w / 2 * k, y), (x, y + h / 2 * k), (x + w / 2 * k, y), (x, y - h / 2 * k)], closed=True, fill=False, ec="black", lw=1.0, zorder=4))
        self.ax.text(x, y, label, ha="center", va="center", fontsize=self.fs - 2, weight="bold", zorder=5)
        self.shapes[name] = ("diamond", x, y, w, h)

    def attr(self, label, x, y, owner, key=False, borrowed=False, multi=False, derived=False):
        text = label.strip()
        ex, ey = self._edge(owner, (x, y))
        self.ax.plot([x, ex], [y, ey], color="black", lw=0.8, zorder=1)
        w, h = CA * len(text) + 0.42, 0.46
        self.ax.add_patch(Ellipse((x, y), w, h, fc="white", ec="black", lw=1.0, ls="--" if derived else "-", zorder=3))
        if multi:
            self.ax.add_patch(Ellipse((x, y), w - 0.13, h - 0.11, fill=False, ec="black", lw=0.8, zorder=4))
        self.ax.text(x, y, text, ha="center", va="center", fontsize=self.fs - 1, zorder=5)
        self.shapes.setdefault(label, ("ellipse", x, y, w, h))
        if key or borrowed:
            half = CA * len(text) / 2
            self.ax.plot([x - half, x + half], [y - 0.13, y - 0.13], color="black", lw=0.8,
                         ls=(0, (2, 1.4)) if borrowed else "-", zorder=6)

    def uml_class(self, name, x, y, attrs=(), methods=(), label=None, abstract=False):
        label = label or name
        w = max(CB * len(label), max([CA * len(a) for a in attrs] or [0])) + 0.4
        hn, ha = 0.5, max(0.28, 0.32 * len(attrs) + 0.08); hm = 0.24
        h = hn + ha + hm; top = y + h / 2
        self.ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec="black", lw=1.3, zorder=3))
        for yy in (top - hn, top - hn - ha):
            self.ax.plot([x - w / 2, x + w / 2], [yy, yy], color="black", lw=0.9, zorder=4)
        self.ax.text(x, top - hn / 2, label, ha="center", va="center", fontsize=self.fs, weight="bold", zorder=5)
        for i, a in enumerate(attrs):
            self.ax.text(x - w / 2 + 0.1, top - hn - 0.2 - 0.32 * i, a, ha="left", va="center", fontsize=self.fs - 2, zorder=5)
        self.shapes[name] = ("rect", x, y, w, h)


def fin(c, name, pad=0.06):
    """Crop to the drawn content at exactly S inches per unit (fonts stay in true proportion)."""
    X0, X1, Y0, Y1 = -4, 14, -4, 9
    c.ax.set_xlim(X0, X1); c.ax.set_ylim(Y0, Y1)
    c.fig.set_size_inches((X1 - X0) * S, (Y1 - Y0) * S); c.fig.subplots_adjust(0, 0, 1, 1)
    c.fig.canvas.draw(); r = c.fig.canvas.get_renderer(); inv = c.ax.transData.inverted()
    xs, ys = [], []
    for a in list(c.ax.patches) + list(c.ax.texts) + list(c.ax.lines):
        bb = a.get_window_extent(r)
        (ax0, ay0), (ax1, ay1) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
        xs += [ax0, ax1]; ys += [ay0, ay1]
    x0, x1, y0, y1 = min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad
    c.ax.set_xlim(x0, x1); c.ax.set_ylim(y0, y1)
    c.fig.set_size_inches((x1 - x0) * S, (y1 - y0) * S)
    c.fig.savefig(name, dpi=300, facecolor="white")
    print(name, "width units %.2f  height units %.2f" % (x1 - x0, y1 - y0))


def note(c, x, y, text, ha="left", fs=None):
    c.ax.text(x, y, text, fontsize=fs or FS - 1.5, va="center", ha=ha, zorder=6, linespacing=1.05)


def card(ax, x, y, t, ha="center"):
    ax.text(x, y, t, fontsize=FS - 1, color="#1f3b8a", weight="bold", ha=ha, va="center", zorder=6)


# ---------- 1. weak entity + attribute types (vertical) ----------
c = Tight(6, 6, fs=FS)
c.entity("HOTEL", 2.5, 4.4)
c.rel("BELONGS TO", 2.5, 2.9, ident=True)
c.entity("ROOM", 2.5, 1.4, weak=True)
c.link("HOTEL", "BELONGS TO", None, None)
c.link("ROOM", "BELONGS TO", None, None, double=True)
card(c.ax, 2.85, 3.85, "1..1"); card(c.ax, 2.85, 1.95, "0..N")
c.attr("HNR", 1.2, 5.3, "HOTEL", key=True)
c.attr("Hname", 3.8, 5.3, "HOTEL")
c.attr("Address", 0.1, 4.4, "HOTEL")
c.attr("Street", -0.9, 3.55, "Address")
c.attr("City", 0.55, 3.55, "Address")
c.attr("Email", 4.95, 4.75, "HOTEL", multi=True)
c.attr("Age", 4.75, 3.95, "HOTEL", derived=True)
c.attr("RNR", 0.9, 0.5, "ROOM", key=True)
c.attr("HNR ", 2.5, 0.35, "ROOM", borrowed=True)
c.attr("Beds", 4.1, 0.5, "ROOM")
fin(c, "cheat_er.png")

# ---------- 2. specialization over categorization (stacked) ----------
c = Tight(6, 6, fs=FS)
c.entity("ARTIST", 2.0, 5.4)
c.entity("SINGER", 0.9, 3.4); c.entity("ACTOR", 3.3, 3.4)
c.spec("ARTIST", ["SINGER", "ACTOR"], 2.0, 4.4, disjoint=False, total=False)
note(c, 4.4, 4.4, "o/d in circle\nt/p on super line")
c.entity("PERSON", 0.9, 2.0); c.entity("COMPANY", 3.5, 2.0)
c.entity("ACCT HOLDER", 2.2, 0.0)
c.cat("ACCT HOLDER", ["PERSON", "COMPANY"], 2.2, 1.0, total=False)

note(c, 4.4, 0.9, "u = category\n(union of\nsuperclasses)")
fin(c, "cheat_spec_cat.png")

# ---------- 3. aggregation (box vertical) ----------
c = Tight(6, 6, fs=FS)
c.entity("CONSULTANT", 1.6, 4.6)
c.rel("WORKS ON", 1.6, 3.35)
c.entity("PROJECT", 1.6, 2.1)
c.link("CONSULTANT", "WORKS ON", None, None); c.link("PROJECT", "WORKS ON", None, None)
card(c.ax, 2.0, 4.05, "1..M"); card(c.ax, 2.0, 2.65, "0..N")
c.aggregate("PARTICIPATION", ["CONSULTANT", "WORKS ON", "PROJECT"], pad=0.22, label=" ")
c.ax.text(1.6, 1.25, "PARTICIPATION", ha="center", va="center", fontsize=FS - 1, weight="bold")
c.rel("BASED ON", 5.0, 3.35)
c.entity("CONTRACT", 5.0, 1.75)
c.link("PARTICIPATION", "BASED ON", None, None)
c.link("CONTRACT", "BASED ON", None, None)
card(c.ax, 3.65, 3.6, "1..M"); card(c.ax, 5.4, 2.35, "1..1")
c.attr("date", 5.0, 4.75, "PARTICIPATION")
fin(c, "cheat_agg.png")

# ---------- 4. UML: qualified association + generalization ----------
u = Tight(6, 6, fs=FS)
u.uml_class("ROOM", 0.7, 3.6, [])
u.uml_class("HOTEL", 5.6, 3.6, [])
u.assoc("ROOM", "HOTEL", "0..1", "1", name="belongs to", name_off=(-0.3, -0.3), qualifier=("HOTEL", "RNR"))
u.uml_class("ARTIST", 1.6, 1.6, [])
kind, x, y, ww, hh = u.shapes["ARTIST"]
ap = (x, y - hh / 2)
u.ax.add_patch(Polygon([ap, (x - 0.2, ap[1] - 0.32), (x + 0.2, ap[1] - 0.32)], closed=True, fc="white", ec="black", lw=1.1, zorder=4))
u.ax.text(x + 0.3, ap[1] - 0.16, "{partial; overlap}", fontsize=FS - 1, va="center")
u.ax.plot([x, x], [ap[1] - 0.32, ap[1] - 0.6], color="black", lw=1.0)
u.ax.plot([x - 1.1, x + 1.1], [ap[1] - 0.6, ap[1] - 0.6], color="black", lw=1.0)
for xx, lab in ((x - 1.1, "SINGER"), (x + 1.1, "ACTOR")):
    u.uml_class(lab, xx, ap[1] - 0.6 - 0.62, [])
fin(u, "cheat_uml1.png")

# ---------- 5. UML: composition, shared aggregation, association class ----------
u = Tight(6, 6, fs=FS)


def diamond_at(ax, p, q, filled):
    ang = math.atan2(q[1] - p[1], q[0] - p[0]); L = 0.42; W = 0.15
    mid = (p[0] + math.cos(ang) * L / 2, p[1] + math.sin(ang) * L / 2)
    back = (p[0] + math.cos(ang) * L, p[1] + math.sin(ang) * L)
    s1 = (mid[0] - math.sin(ang) * W, mid[1] + math.cos(ang) * W); s2 = (mid[0] + math.sin(ang) * W, mid[1] - math.cos(ang) * W)
    ax.add_patch(Polygon([p, s1, back, s2], closed=True, fc="black" if filled else "white", ec="black", lw=1.0, zorder=5))


rows = [("BANK", "ACCOUNT", True, "1", "1..*"), ("COMPANY", "CONSULTANT", False, "*", "*")]
yy = 4.4
for a, b, filled, ma, mb in rows:
    u.uml_class(a, 1.1, yy, []); u.uml_class(b, 6.2, yy, [])
    pa = u._edge(a, u.center(b)); pb = u._edge(b, u.center(a))
    u.ax.plot([pa[0], pb[0]], [pa[1], pb[1]], color="black", lw=1.0)
    diamond_at(u.ax, pa, pb, filled)
    card(u.ax, pa[0] + 0.62, pa[1] + 0.2, ma); card(u.ax, pb[0] - 0.3, pb[1] + 0.2, mb)
    yy -= 1.3
u.uml_class("SUPPLIER", 1.1, yy, []); u.uml_class("PRODUCT", 6.2, yy, [])
mid = u.assoc("SUPPLIER", "PRODUCT", "*", "*")
u.uml_class("SUPPLIES", 3.65, yy - 1.25, ["- price"])
u.assoc_class(mid, "SUPPLIES")
fin(u, "cheat_uml2.png")
print("cheat diagrams done")
