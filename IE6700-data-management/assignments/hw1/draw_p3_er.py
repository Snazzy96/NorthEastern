"""HW1 Problem 3: Prescriptions-R-X ER diagram (Chen notation, (min,max) like Lemahieu Ch 3).
Usage: python draw_p3_er.py <out.png> [fixed]   ('fixed' = part 2 variant, price on DRUG)"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Ellipse

OUT = sys.argv[1]
FIXED = len(sys.argv) > 2 and sys.argv[2] == "fixed"
fig, ax = plt.subplots(figsize=(18, 11.5))
ax.set_xlim(-0.8, 18.6); ax.set_ylim(-0.4, 11.4); ax.axis("off")
FS = 11

def entity(x, y, name, weak=False):
    w, h = 2.6, 0.8
    ax.add_patch(Rectangle((x - w/2, y - h/2), w, h, fill=True, fc="white", ec="black", lw=1.6, zorder=3))
    if weak:
        ax.add_patch(Rectangle((x - w/2 + 0.08, y - h/2 + 0.08), w - 0.16, h - 0.16, fill=False, ec="black", lw=1.2, zorder=4))
    ax.text(x, y, name, ha="center", va="center", fontsize=FS + 1, weight="bold", zorder=5)

def rel(x, y, name, ident=False):
    w, h = 2.7, 1.1
    pts = [(x - w/2, y), (x, y + h/2), (x + w/2, y), (x, y - h/2)]
    ax.add_patch(Polygon(pts, closed=True, fc="white", ec="black", lw=1.6, zorder=3))
    if ident:
        k = 0.82
        ax.add_patch(Polygon([(x - w/2*k, y), (x, y + h/2*k), (x + w/2*k, y), (x, y - h/2*k)], closed=True, fill=False, ec="black", lw=1.2, zorder=4))
    ax.text(x, y, name, ha="center", va="center", fontsize=FS - 1, weight="bold", zorder=5)

def attr(x, y, name, ox, oy, key=False, partial=False):
    ax.plot([x, ox], [y, oy], color="black", lw=1, zorder=1)
    w = max(1.5, 0.13 * len(name) + 0.5)
    ax.add_patch(Ellipse((x, y), w, 0.62, fc="white", ec="black", lw=1.2, zorder=3))
    t = ax.text(x, y, name, ha="center", va="center", fontsize=FS - 1, zorder=5)
    if key or partial:
        half = 0.065 * len(name)
        ax.plot([x - half, x + half], [y - 0.17, y - 0.17], color="black", lw=1, ls="--" if partial else "-", zorder=5)

def line(a, b, card=None, at=0.18, off=(0.0, 0.25), double=False):
    (x1, y1), (x2, y2) = a, b
    if double:
        ax.plot([x1 - 0.05, x2 - 0.05], [y1, y2], color="black", lw=1.2, zorder=1)
        ax.plot([x1 + 0.05, x2 + 0.05], [y1, y2], color="black", lw=1.2, zorder=1)
    else:
        ax.plot([x1, x2], [y1, y2], color="black", lw=1.2, zorder=1)
    if card:
        cx, cy = x1 + (x2 - x1) * at + off[0], y1 + (y2 - y1) * at + off[1]
        ax.text(cx, cy, card, ha="center", va="center", fontsize=FS, color="#1f3b8a", weight="bold",
                bbox=dict(fc="white", ec="none", pad=0.5), zorder=6)

# positions
DOC, PAT, PRIM = (2.5, 8.8), (2.5, 2.2), (2.5, 5.5)
PRESC, DRUG = (6.6, 5.5), (10.4, 5.5)
CO, MAKES = (14.6, 8.8), (12.5, 7.15)
PHAR, SELLS = (14.6, 2.2), (12.5, 3.85)
CONTRACT = (14.6, 5.5)

# relationship lines with (min,max) next to the entity
line(DOC, PRIM, "1..N", at=0.3, off=(0.45, 0))
line(PAT, PRIM, "1..1", at=0.3, off=(0.45, 0))
line(DOC, PRESC, "0..N", at=0.28, off=(0.3, 0.25))
line(PAT, PRESC, "0..N", at=0.28, off=(0.3, -0.25))
line(DRUG, PRESC, "0..N", at=0.45, off=(0, 0.28))
line(DRUG, MAKES, "1..1", at=0.3, off=(-0.45, 0.1), double=True)
line(CO, MAKES, "0..N", at=0.3, off=(0.0, -0.35))
line(DRUG, SELLS, "0..N", at=0.42, off=(0.6, 0.0))
line(PHAR, SELLS, "1..N", at=0.3, off=(0.0, 0.35))
line(CO, CONTRACT, "0..N", at=0.3, off=(0.45, 0))
line(PHAR, CONTRACT, "0..N", at=0.3, off=(0.45, 0))

entity(*DOC, "DOCTOR"); entity(*PAT, "PATIENT"); entity(*DRUG, "DRUG", weak=True)
entity(*CO, "PHARM_COMPANY"); entity(*PHAR, "PHARMACY")
rel(*PRIM, "PRIMARY_\nPHYSICIAN"); rel(*PRESC, "PRESCRIBES"); rel(*MAKES, "MAKES", ident=True)
rel(*SELLS, "SELLS"); rel(*CONTRACT, "CONTRACT")

# attributes
for (x, n, k) in [(0.2, "SSN", True), (1.85, "Name", False), (3.55, "Specialty", False), (5.35, "YearsExp", False)]:
    attr(x, 10.6, n, *DOC, key=k)
for (x, n, k) in [(0.2, "SSN", True), (1.85, "Name", False), (3.55, "Address", False), (5.2, "Age", False)]:
    attr(x, 0.4, n, *PAT, key=k)
attr(5.7, 7.2, "Date", *PRESC); attr(7.6, 7.2, "Quantity", *PRESC)
attr(8.9, 3.9, "TradeName", *DRUG, partial=True); attr(10.2, 3.2, "Formula", *DRUG)
if FIXED:
    attr(9.55, 6.95, "Price", *DRUG)
else:
    attr(11.0, 2.3, "Price", *SELLS)
attr(13.6, 10.6, "Name", *CO, key=True); attr(15.6, 10.6, "Phone", *CO)
attr(12.9, 0.4, "Name", *PHAR, key=True); attr(14.6, 0.4, "Address", *PHAR); attr(16.3, 0.4, "Phone", *PHAR)
for (y, n) in [(7.3, "StartDate"), (6.3, "EndDate"), (5.3, "Text"), (4.3, "Supervisor")]:
    attr(17.4, y, n, *CONTRACT)

title = "Prescriptions-R-X ER model" + (" (Part 2: fixed price per drug)" if FIXED else "")
ax.text(9, 11.25, title, ha="center", fontsize=FS + 4, weight="bold")
ax.text(-0.4, -0.3, "Cardinalities are min..max for the entity next to them (Lemahieu notation). Double border = weak entity / identifying relationship. "
        "Solid underline = key, dashed underline = partial key.", fontsize=FS - 1, style="italic")
plt.savefig(OUT, dpi=170, bbox_inches="tight", facecolor="white")
print("saved", OUT)
