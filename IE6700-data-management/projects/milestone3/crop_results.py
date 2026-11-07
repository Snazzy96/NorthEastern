"""Crops Workbench screenshots for the Milestone 3 paper.

Query shots keep the result tab, the grid (header plus every row), and the status line
"OK, N records retrieved". Empty grid space between the last row and the status bar is cut out.
Usage: python crop_results.py <src_dir> <out_dir>
"""
import sys
import os
import numpy as np
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)


def crop_query(name, dst):
    im = Image.open(os.path.join(src, name)).convert("RGB")
    a = np.asarray(im).astype(int)
    gray = a.mean(axis=2)
    H, W = gray.shape
    # blue underline of the active "Result #1" tab: a solid blue line across x 180 to 320
    def is_blue(y, x):
        return a[y, x, 2] > a[y, x, 0] + 40 and a[y, x, 2] > 90
    blue = [y for y in range(600, H - 100) if all(is_blue(y, x) for x in range(180, 321, 20))]
    top = blue[0] - 6
    # status bar band near the bottom
    status_top, status_bot = H - 75, H - 12
    # row separators: rows whose median brightness over the first column is a line color
    med = np.median(gray[:, 20:260], axis=1)
    seps = [y for y in range(top + 40, status_top) if 46 <= med[y] <= 70]
    last = max(seps)
    # grid right edge: rightmost line pixel on the last separator
    line = gray[last, :]
    right = max(x for x in range(W - 60) if 46 <= line[x] <= 75)
    width = min(W, max(right + 24, 560))
    part1 = im.crop((0, top, width, last + 6))
    part2 = im.crop((0, status_top, width, status_bot))
    canvas = Image.new("RGB", (width, part1.height + part2.height), (31, 31, 31))
    canvas.paste(part1, (0, 0))
    canvas.paste(part2, (0, part1.height))
    canvas.save(os.path.join(out, dst))
    print(dst, canvas.size, "grid right", right, "rows to", last)


def crop_window(name, dst, top=105):
    """Full window shots (DDL, data load, trigger): drop the title bar and menu."""
    im = Image.open(os.path.join(src, name)).convert("RGB")
    c = im.crop((0, top, im.width, im.height))
    c.save(os.path.join(out, dst))
    print(dst, c.size)


crop_window("fig1_ddl.png", "fig_ddl_full.png")
# Figure 1: three panels cut from that one screenshot, so the important parts print large enough to read
ddl = Image.open(os.path.join(src, "fig1_ddl.png")).convert("RGB")
tree = ddl.crop((16, 610, 490, 1392))           # SCHEMAS > homerelay > Tables > the 14 tables
editor = ddl.crop((517, 300, 1877, 704))        # top of the script: CREATE DATABASE and the first CREATE TABLE
result = ddl.crop((517, 1404, 1877, 1508))      # last output lines, ending in "25 statements executed successfully"
right = Image.new("RGB", (1360, editor.height + 12 + result.height), (255, 255, 255))
right.paste(editor, (0, 0))
right.paste(result, (0, editor.height + 12))
panel = Image.new("RGB", (tree.width + 30 + right.width, max(tree.height, right.height)), (255, 255, 255))
panel.paste(tree, (0, 0))
panel.paste(right, (tree.width + 30, 0))
panel.save(os.path.join(out, "fig_ddl.png"))
print("fig_ddl.png", panel.size)
for name, dst in [("q0c.png", "res_counts.png"), ("q1.png", "res_q1.png"), ("q2.png", "res_q2.png"),
                  ("q3.png", "res_q3.png"), ("q5.png", "res_q4.png"), ("q6.png", "res_q5.png"),
                  ("q7.png", "res_q6.png"), ("q8.png", "res_q7.png")]:
    crop_query(name, dst)   # the Workbench run had 8 queries, the old Q4 was dropped from the paper

# Figure 2: row counts on the left, trigger test on the right, one image at the same scale
counts = Image.open(os.path.join(out, "res_counts.png")).convert("RGB")
raw = Image.open(os.path.join(src, "trig.png")).convert("RGB")
top_strip = raw.crop((0, 262, 1260, 455))      # tab name and the four SQL lines
err_strip = raw.crop((0, 912, 1260, 1012))     # Output tab and the error line
trig = Image.new("RGB", (1260, top_strip.height + err_strip.height), (31, 31, 31))
trig.paste(top_strip, (0, 0))
trig.paste(err_strip, (0, top_strip.height))
gap = 40
fig = Image.new("RGB", (counts.width + gap + trig.width, max(counts.height, trig.height)), (255, 255, 255))  # trigger panel sits at the top right
fig.paste(counts, (0, 0))
fig.paste(trig, (counts.width + gap, 0))
fig.save(os.path.join(out, "fig_counts_trigger.png"))
print("fig_counts_trigger.png", fig.size)
