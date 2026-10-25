"""Tiny drawing helpers for (E)ER (Chen style, Lemahieu notation) and UML class diagrams in matplotlib."""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Ellipse, Circle, Arc, FancyBboxPatch

CARD = "#1f3b8a"


class Canvas:
    def __init__(self, w, h, title=None, fs=11):
        self.fig, self.ax = plt.subplots(figsize=((w + 3) * 0.9, (h + 2.2) * 0.9))
        self.ax.set_xlim(-1.8, w + 1.2); self.ax.set_ylim(-2.2, h); self.ax.set_aspect("equal"); self.ax.axis("off")
        self.fs = fs; self.shapes = {}
        if title:
            self.ax.text(w / 2, h - 0.35, title, ha="center", va="center", fontsize=fs + 4, weight="bold")

    # ---------- geometry ----------
    def _edge(self, name, toward):
        """Point where the segment from shape center toward `toward` leaves the shape."""
        kind, x, y, w, h = self.shapes[name]
        tx, ty = toward; dx, dy = tx - x, ty - y
        if dx == 0 and dy == 0:
            return x, y
        if kind == "rect":
            s = min((w / 2) / abs(dx) if dx else 1e9, (h / 2) / abs(dy) if dy else 1e9)
        elif kind == "diamond":
            s = 1 / (abs(dx) / (w / 2) + abs(dy) / (h / 2))
        else:  # ellipse / circle
            s = 1 / math.sqrt((dx / (w / 2)) ** 2 + (dy / (h / 2)) ** 2)
        return x + dx * s, y + dy * s

    def center(self, name):
        return self.shapes[name][1:3]

    def save(self, path, note=None):
        if note:
            import textwrap
            note = chr(10).join(textwrap.wrap(note, 120))
            self.ax.text(-1.6, -2.0, note, fontsize=self.fs - 2, style="italic", va="top")
        self.fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
        plt.close(self.fig)

    # ---------- EER ----------
    def entity(self, name, x, y, weak=False, label=None):
        label = label or name
        w, h = max(2.3, 0.19 * len(label) + 0.8), 0.8
        self.ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec="black", lw=1.6, zorder=3))
        if weak:
            self.ax.add_patch(Rectangle((x - w / 2 + 0.08, y - h / 2 + 0.08), w - 0.16, h - 0.16, fill=False, ec="black", lw=1.1, zorder=4))
        self.ax.text(x, y, label, ha="center", va="center", fontsize=self.fs, weight="bold", zorder=5)
        self.shapes[name] = ("rect", x, y, w, h)

    def rel(self, name, x, y, ident=False, label=None, w=None):
        label = label or name
        w = w or max(2.2, 0.13 * len(label) + 1.2); h = 1.0
        pts = [(x - w / 2, y), (x, y + h / 2), (x + w / 2, y), (x, y - h / 2)]
        self.ax.add_patch(Polygon(pts, closed=True, fc="white", ec="black", lw=1.5, zorder=3))
        if ident:
            k = 0.8
            self.ax.add_patch(Polygon([(x - w / 2 * k, y), (x, y + h / 2 * k), (x + w / 2 * k, y), (x, y - h / 2 * k)], closed=True, fill=False, ec="black", lw=1.1, zorder=4))
        self.ax.text(x, y, label, ha="center", va="center", fontsize=self.fs - 2.5, weight="bold", zorder=5)
        self.shapes[name] = ("diamond", x, y, w, h)

    def attr(self, label, x, y, owner, key=False, partial=False, multi=False, derived=False):
        ox, oy = self.center(owner)
        ex, ey = self._edge(owner, (x, y))
        self.ax.plot([x, ex], [y, ey], color="black", lw=0.9, zorder=1)
        w, h = max(1.4, 0.145 * len(label) + 0.5), 0.6
        ls = "--" if derived else "-"
        self.ax.add_patch(Ellipse((x, y), w, h, fc="white", ec="black", lw=1.1, ls=ls, zorder=3))
        if multi:
            self.ax.add_patch(Ellipse((x, y), w - 0.14, h - 0.12, fill=False, ec="black", lw=0.9, zorder=4))
        self.ax.text(x, y, label, ha="center", va="center", fontsize=self.fs - 2, zorder=5)
        self.shapes.setdefault(label, ("ellipse", x, y, w, h))  # so composite parts can hang off an attribute
        if key or partial:
            half = 0.064 * len(label)
            self.ax.plot([x - half, x + half], [y - 0.15, y - 0.15], color="black", lw=0.9, ls="--" if partial else "-", zorder=5)

    def link(self, a, b, card_a=None, card_b=None, double=False, side=1, d=0.45, perp=0.28):
        """Line between shapes a and b. card_a is drawn next to a (Lemahieu: the participation of a)."""
        pa = self._edge(a, self.center(b)); pb = self._edge(b, self.center(a))
        if double:
            dx, dy = pb[0] - pa[0], pb[1] - pa[1]; L = math.hypot(dx, dy); nx, ny = -dy / L * 0.05, dx / L * 0.05
            for s in (1, -1):
                self.ax.plot([pa[0] + s * nx, pb[0] + s * nx], [pa[1] + s * ny, pb[1] + s * ny], color="black", lw=1.1, zorder=1)
        else:
            self.ax.plot([pa[0], pb[0]], [pa[1], pb[1]], color="black", lw=1.2, zorder=1)
        for card, p, q in ((card_a, pa, pb), (card_b, pb, pa)):
            if card:
                self._label_near(p, q, card, d, perp * side)

    def _label_near(self, p, q, text, d, perp, color=CARD, bold=True):
        dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy) or 1
        ux, uy = dx / L, dy / L
        x = p[0] + ux * d - uy * perp; y = p[1] + uy * d + ux * perp
        self.ax.text(x, y, text, ha="center", va="center", fontsize=self.fs - 1, color=color,
                     weight="bold" if bold else "normal", zorder=6, bbox=dict(fc="white", ec="none", pad=0.4))

    def _subset_mark(self, p, q, frac=0.55):
        """Lemahieu/Elmasri subset arc on a superclass->subclass line, open toward the superclass."""
        x = p[0] + (q[0] - p[0]) * frac; y = p[1] + (q[1] - p[1]) * frac
        ang = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
        self.ax.add_patch(Arc((x, y), 0.42, 0.42, angle=ang, theta1=90, theta2=270, lw=1.3, zorder=2))

    def spec(self, sup, subs, x, y, disjoint=True, total=True):
        """Specialization circle with d/o inside, t/p next to the superclass line."""
        r = 0.27
        self.ax.add_patch(Circle((x, y), r, fc="white", ec="black", lw=1.3, zorder=3))
        self.ax.text(x, y, "d" if disjoint else "o", ha="center", va="center", fontsize=self.fs, zorder=4)
        self.shapes["_spec_%s" % sup] = ("ellipse", x, y, 2 * r, 2 * r)
        ps = self._edge(sup, (x, y)); pc = self._edge("_spec_%s" % sup, ps)
        self.ax.plot([ps[0], pc[0]], [ps[1], pc[1]], color="black", lw=1.3, zorder=1)
        self.ax.text((ps[0] + pc[0]) / 2 + 0.25, (ps[1] + pc[1]) / 2, "t" if total else "p", fontsize=self.fs, zorder=4)
        for s in subs:
            a = self._edge("_spec_%s" % sup, self.center(s)); b = self._edge(s, (x, y))
            self.ax.plot([a[0], b[0]], [a[1], b[1]], color="black", lw=1.3, zorder=1)
            self._subset_mark(b, a, frac=0.45)  # arc opens toward the superclass circle (Lemahieu Fig 3.24)

    def spec_single(self, sup, sub, total=False, label_side=1):
        """One-subclass specialization (as in the EMPLOYEE/MANAGER slide): line + subset arc + t/p."""
        a = self._edge(sup, self.center(sub)); b = self._edge(sub, self.center(sup))
        self.ax.plot([a[0], b[0]], [a[1], b[1]], color="black", lw=1.3, zorder=1)
        self._subset_mark(b, a, frac=0.5)  # arc opens toward the superclass (Lemahieu Fig 3.24)
        self._label_near(a, b, "t" if total else "p", math.hypot(b[0] - a[0], b[1] - a[1]) * 0.5, 0.35 * label_side, color="black", bold=False)

    # ---------- UML ----------
    def uml_class(self, name, x, y, attrs=(), methods=(), label=None, abstract=False, min_w=2.4):
        label = label or name
        lines = [label] + list(attrs) + list(methods)
        w = max(min_w, 0.115 * max(len(s) for s in lines) + 0.5)
        hn, ha, hm = 0.55, max(0.4, 0.36 * len(attrs) + 0.12), max(0.32, 0.36 * len(methods) + 0.08)
        h = hn + ha + hm; top = y + h / 2
        self.ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec="black", lw=1.5, zorder=3))
        for yy in (top - hn, top - hn - ha):
            self.ax.plot([x - w / 2, x + w / 2], [yy, yy], color="black", lw=1.1, zorder=4)
        self.ax.text(x, top - hn / 2, label, ha="center", va="center", fontsize=self.fs - 0.5, weight="bold",
                     style="italic" if abstract else "normal", zorder=5)
        for i, a in enumerate(attrs):
            self.ax.text(x - w / 2 + 0.12, top - hn - 0.26 - 0.36 * i, a, ha="left", va="center", fontsize=self.fs - 2.5, zorder=5)
        for i, m in enumerate(methods):
            self.ax.text(x - w / 2 + 0.12, top - hn - ha - 0.24 - 0.36 * i, m, ha="left", va="center", fontsize=self.fs - 2.5, zorder=5)
        self.shapes[name] = ("rect", x, y, w, h)

    def assoc(self, a, b, mult_a=None, mult_b=None, name=None, name_off=(0, 0.3), compose_at=None,
              qualifier=None, side=1, dashed=False, start=None, end=None):
        """UML association. mult_a is written at a's end. compose_at = a or b (filled diamond on that end).
        qualifier = (owner, text): small qualifier box on the owner's edge."""
        pa = start or self._edge(a, self.center(b)); pb = end or self._edge(b, self.center(a))
        if qualifier:
            owner, qtext = qualifier
            p, q = (pa, pb) if owner == a else (pb, pa)
            qw, qh = max(0.9, 0.11 * len(qtext) + 0.3), 0.42
            dx, dy = q[0] - p[0], q[1] - p[1]
            if abs(dx) >= abs(dy):
                cx, cy = p[0] + math.copysign(qw / 2, dx), p[1]; np_ = (cx + math.copysign(qw / 2, dx), cy)
            else:
                cx, cy = p[0], p[1] + math.copysign(qh / 2, dy); np_ = (cx, cy + math.copysign(qh / 2, dy))
            self.ax.add_patch(Rectangle((cx - qw / 2, cy - qh / 2), qw, qh, fc="white", ec="black", lw=1.1, zorder=4))
            self.ax.text(cx, cy, qtext, ha="center", va="center", fontsize=self.fs - 3, zorder=5)
            if owner == a:
                pa = np_
            else:
                pb = np_
        self.ax.plot([pa[0], pb[0]], [pa[1], pb[1]], color="black", lw=1.2, ls="--" if dashed else "-", zorder=1)
        if compose_at:
            p, q = (pa, pb) if compose_at == a else (pb, pa)
            ang = math.atan2(q[1] - p[1], q[0] - p[0]); L = 0.42; W = 0.16
            tip = p; mid = (p[0] + math.cos(ang) * L / 2, p[1] + math.sin(ang) * L / 2); back = (p[0] + math.cos(ang) * L, p[1] + math.sin(ang) * L)
            s1 = (mid[0] - math.sin(ang) * W, mid[1] + math.cos(ang) * W); s2 = (mid[0] + math.sin(ang) * W, mid[1] - math.cos(ang) * W)
            self.ax.add_patch(Polygon([tip, s1, back, s2], closed=True, fc="black", ec="black", zorder=5))
        if mult_a:
            self._label_near(pa, pb, mult_a, 0.42 if not compose_at == a else 0.7, 0.25 * side)
        if mult_b:
            self._label_near(pb, pa, mult_b, 0.42 if not compose_at == b else 0.7, -0.25 * side)
        if name:
            mx, my = (pa[0] + pb[0]) / 2 + name_off[0], (pa[1] + pb[1]) / 2 + name_off[1]
            self.ax.text(mx, my, name, ha="center", va="center", fontsize=self.fs - 2, style="italic", zorder=6,
                         bbox=dict(fc="white", ec="none", pad=0.3))
        return ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2)

    def assoc_class(self, mid, cls):
        b = self._edge(cls, mid)
        self.ax.plot([mid[0], b[0]], [mid[1], b[1]], color="black", lw=1.0, ls="--", zorder=1)

    def generalization(self, sup, subs, label, bus_y=None, label_dx=0.25):
        kind, x, y, w, h = self.shapes[sup]
        apex = (x, y - h / 2); base_y = apex[1] - 0.38
        self.ax.add_patch(Polygon([apex, (x - 0.24, base_y), (x + 0.24, base_y)], closed=True, fc="white", ec="black", lw=1.3, zorder=4))
        self.ax.text(x + label_dx + 0.2, base_y + 0.15, label, fontsize=self.fs - 2, ha="left", va="center", zorder=5)
        tops = [(self.shapes[s][1], self.shapes[s][2] + self.shapes[s][4] / 2) for s in subs]
        bus_y = bus_y if bus_y is not None else (base_y + max(t[1] for t in tops)) / 2
        self.ax.plot([x, x], [base_y, bus_y], color="black", lw=1.2, zorder=1)
        xs = [t[0] for t in tops] + [x]
        self.ax.plot([min(xs), max(xs)], [bus_y, bus_y], color="black", lw=1.2, zorder=1)
        for tx, ty in tops:
            self.ax.plot([tx, tx], [bus_y, ty], color="black", lw=1.2, zorder=1)

    def note(self, x, y, text, w=None):
        lines = text.split("\n"); w = w or 0.105 * max(len(l) for l in lines) + 0.4; h = 0.34 * len(lines) + 0.25
        self.ax.add_patch(Rectangle((x, y - h), w, h, fc="#fffbe6", ec="black", lw=1.0, zorder=3))
        for i, l in enumerate(lines):
            self.ax.text(x + 0.15, y - 0.28 - 0.34 * i, l, fontsize=self.fs - 3, family="monospace", va="center", zorder=5)


# ---------- additions for the midterm-prep kit ----------
def _ext_cat(self, sub, supers, x, y, total=False):
    """Categorization (union type): circle with 'u'; subset arc on the SUBCLASS line (Elmasri/Lemahieu)."""
    r = 0.27
    self.ax.add_patch(Circle((x, y), r, fc="white", ec="black", lw=1.3, zorder=3))
    self.ax.text(x, y, "u", ha="center", va="center", fontsize=self.fs, zorder=4)
    key = "_cat_%s" % sub
    self.shapes[key] = ("ellipse", x, y, 2 * r, 2 * r)
    for s in supers:
        a = self._edge(key, self.center(s)); b = self._edge(s, (x, y))
        self.ax.plot([a[0], b[0]], [a[1], b[1]], color="black", lw=1.3, zorder=1)
    a = self._edge(key, self.center(sub)); b = self._edge(sub, (x, y))
    if total:
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); nx, ny = -dy / L * 0.05, dx / L * 0.05
        for sgn in (1, -1):
            self.ax.plot([a[0] + sgn * nx, b[0] + sgn * nx], [a[1] + sgn * ny, b[1] + sgn * ny], color="black", lw=1.1, zorder=1)
    else:
        self.ax.plot([a[0], b[0]], [a[1], b[1]], color="black", lw=1.3, zorder=1)
    self._subset_mark(b, a, frac=0.4)


def _ext_aggregate(self, name, members, pad=0.5, label=None):
    """Aggregation: box around the listed shapes; registers the box as shape `name` so link() can attach to it."""
    xs0 = [self.shapes[m][1] - self.shapes[m][3] / 2 for m in members]; xs1 = [self.shapes[m][1] + self.shapes[m][3] / 2 for m in members]
    ys0 = [self.shapes[m][2] - self.shapes[m][4] / 2 for m in members]; ys1 = [self.shapes[m][2] + self.shapes[m][4] / 2 for m in members]
    x0, x1, y0, y1 = min(xs0) - pad, max(xs1) + pad, min(ys0) - pad, max(ys1) + pad
    self.ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec="black", lw=1.4, zorder=2))
    self.ax.text(x1 - 0.1, y0 + 0.12, label or name, ha="right", va="bottom", fontsize=self.fs - 1, weight="bold", zorder=5)
    self.shapes[name] = ("rect", (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0)


def _ext_caption(self, text):
    self.ax.text(-1.6, -1.2, text, fontsize=self.fs - 1.5, va="top", ha="left", wrap=True, zorder=6)


Canvas.cat = _ext_cat
Canvas.aggregate = _ext_aggregate
Canvas.caption = _ext_caption


# ---------- additions for Milestone 2 ----------
def _ext_wide_entity(self, name, x, y, w, label=None):
    """Entity box with a fixed width (so several relationship lines can land on separate spots)."""
    label = label or name
    h = 0.8
    self.ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec="black", lw=1.6, zorder=3))
    self.ax.text(x, y, label, ha="center", va="center", fontsize=self.fs, weight="bold", zorder=5)
    self.shapes[name] = ("rect", x, y, w, h)


def _ext_link_pt(self, a, pt, card_a=None, card_pt=None, side=1, d=0.45, perp=0.28, double=False):
    """Line from shape a's edge to a fixed point (e.g. a chosen spot on a wide entity's edge).
    card_a sits next to a, card_pt next to the point."""
    pa = self._edge(a, pt)
    if double:
        dx, dy = pt[0] - pa[0], pt[1] - pa[1]; L = math.hypot(dx, dy); nx, ny = -dy / L * 0.05, dx / L * 0.05
        for s in (1, -1):
            self.ax.plot([pa[0] + s * nx, pt[0] + s * nx], [pa[1] + s * ny, pt[1] + s * ny], color="black", lw=1.1, zorder=1)
    else:
        self.ax.plot([pa[0], pt[0]], [pa[1], pt[1]], color="black", lw=1.2, zorder=1)
    if card_a:
        self._label_near(pa, pt, card_a, d, perp * side)
    if card_pt:
        self._label_near(pt, pa, card_pt, d, -perp * side)


def _ext_path(self, pts, card_end=None, side=1, d=0.45, perp=0.28):
    """Polyline (for routing a relationship line around other shapes). card_end sits near the LAST point."""
    xs, ys = zip(*pts)
    self.ax.plot(xs, ys, color="black", lw=1.2, zorder=1)
    if card_end:
        self._label_near(pts[-1], pts[-2], card_end, d, perp * side)


Canvas.wide_entity = _ext_wide_entity
Canvas.link_pt = _ext_link_pt
Canvas.path = _ext_path
