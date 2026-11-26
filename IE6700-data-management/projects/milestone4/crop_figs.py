"""Cuts the raw Compass captures (screenshots/raw/) into the figure images used in the paper.

Each figure is one or more crops of real captures, pasted onto a white canvas without scaling,
so the text stays at the size Compass drew it. Coordinates are physical pixels of the raw PNGs.
Usage: python crop_figs.py
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "screenshots", "raw")
OUT = os.path.join(HERE, "screenshots")
GAP = 30


def crop(name, box):
    return Image.open(os.path.join(RAW, name + ".png")).convert("RGB").crop(box)


def hcat(*ims, gap=GAP, valign="top"):
    w = sum(i.width for i in ims) + gap * (len(ims) - 1)
    h = max(i.height for i in ims)
    out = Image.new("RGB", (w, h), "white")
    x = 0
    for i in ims:
        y = 0 if valign == "top" else (h - i.height) // 2
        out.paste(i, (x, y))
        x += i.width + gap
    return out


def vcat(*ims, gap=GAP):
    w = max(i.width for i in ims)
    h = sum(i.height for i in ims) + gap * (len(ims) - 1)
    out = Image.new("RGB", (w, h), "white")
    y = 0
    for i in ims:
        out.paste(i, (0, y))
        y += i.height + gap
    return out


def grid(ims, cols, gap=12):
    rows = [hcat(*ims[r:r + cols], gap=gap) for r in range(0, len(ims), cols)]
    return vcat(*rows, gap=gap)


def border(im, color=(200, 200, 200)):
    out = Image.new("RGB", (im.width + 4, im.height + 4), color)
    out.paste(im, (2, 2))
    return out


def save(im, name):
    im.save(os.path.join(OUT, name))
    print(name, im.size)


# Figure 1: connection dialog (left) and the connected confirmation (right)
dialog = crop("raw_01_new_connection", (165, 330, 1468, 902))
welcome = crop("raw_02_connected", (1276, 690, 2040, 840))
sidebar = crop("raw_02_connected", (33, 396, 583, 605))
save(hcat(border(dialog), vcat(border(welcome), border(sidebar))), "fig_connect.png")

# Figure 2: database view, Properties and storage columns cut out
db_name = crop("db_structure", (465, 210, 960, 870))
db_counts = crop("db_structure", (1755, 290, 2300, 870))   # starts below the shell and create buttons
db = Image.new("RGB", (db_name.width + db_counts.width, db_name.height), "white")
db.paste(db_name, (0, 0)); db.paste(db_counts, (db_name.width, 80))
save(border(db), "fig_database.png")

# Figure 3: Compass import dialog for tickets.csv, field and type review scrolled left and right
head = crop("imp_tickets_a", (141, 297, 1100, 792))
fields_a = crop("imp_tickets_a", (141, 836, 2059, 1072))
fields_c = crop("imp_tickets_c", (141, 907, 2059, 1072))
save(border(vcat(head, fields_a, fields_c, gap=10)), "fig_import.png")

# Figure 4: documents after import, one ticket (left) and properties with the embedded address (right)
t_strip = crop("tickets_docs", (465, 210, 1650, 368))
t_doc = crop("tickets_docs", (548, 900, 1853, 1448))
p_strip = crop("properties_docs", (465, 222, 1180, 270))
p_doc1 = crop("properties_docs", (540, 630, 1180, 948))
p_doc3 = crop("properties_docs", (540, 1403, 1180, 1688))
save(hcat(border(vcat(t_strip, t_doc, gap=10)), border(vcat(p_strip, p_doc1, p_doc3, gap=10))), "fig_documents.png")

# Query 1 and 2: Compass filter / project / sort bar above the result table
save(border(vcat(crop("q1_full", (477, 412, 2005, 615)), crop("q1_full", (465, 937, 2655, 1388)), gap=20)), "fig_q1.png")
q2_query = vcat(crop("q2_full", (477, 412, 2005, 480)), crop("q2_full", (477, 480, 2075, 615)), gap=0)  # filter row stops before the Generate query link
save(border(vcat(q2_query, crop("q2_full", (465, 937, 2370, 1388)), gap=20)), "fig_q2.png")

# Query 3: stage bar, pipeline text, and the 10 result documents tiled in two columns
q3_bar = crop("q3_edit", (465, 405, 1440, 480))
q3_code = crop("q3_edit", (480, 636, 1530, 1296))
q3_cards = [crop("q3_edit", (1690, 772 + 246 * i, 2150, 946 + 246 * i)) for i in range(10)]
q3_right = grid(q3_cards, 2, gap=8)
save(border(vcat(q3_bar, hcat(q3_code, q3_right), gap=10)), "fig_q3.png")

# Query 4: stage bar, pipeline text, and the four output documents
q4_bar = crop("q4_full", (585, 420, 1155, 468))
q4_code = crop("q4_full", (495, 648, 1500, 1323))
q4_cards = [crop("q4_full", (1770, 772 + 178 * i, 2160, 884 + 178 * i)) for i in range(4)]
q4_right = vcat(crop("q4_full", (1680, 648, 2025, 720)), *q4_cards, gap=10)
save(border(vcat(q4_bar, hcat(q4_code, q4_right), gap=10)), "fig_q4.png")
