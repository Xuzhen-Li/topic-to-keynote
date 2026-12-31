"""Slide 7 (31-str): four tiers of public data feeding the analysis; PRJEB123002 excluded."""
from style import Canvas, BLUE, ORANGE, GREEN, DGRAY, INK, PALE_BLUE, PALE_ORANGE, PALE_GREEN, PALE_GRAY

c = Canvas(1600, 1600)
tiers = [
    ("Reference", ["PN_T2T", "GCF_030704535.1"], PALE_BLUE, BLUE),
    ("Paired truth", ["72 paired: PRJNA1021789", "26 paired: PRJNA1219332"], PALE_BLUE, BLUE),
    ("Clonal long reads", ["24 Pinot noir clones", "PRJEB106155", "9 HiFi: PRJEB100755"], PALE_GREEN, GREEN),
    ("WGS panels + RNA-seq", ["PRJNA393611, PRJNA994294", "PRJEB95058", "PRJNA1244791, PRJEB107006"], PALE_ORANGE, ORANGE),
]
x_left, box_r = 60, 1000
top, bh, gap = 60, 300, 40
mids = []
for i, (title, lines, fill, edge) in enumerate(tiers):
    y0 = top + i * (bh + gap)
    y1 = y0 + bh
    c.rrect([x_left, y0, box_r, y1], fill=fill, outline=edge, width=4, r=16)
    c.text((x_left + 40, y0 + 58), title, size=46, bold=True, anchor="lm")
    for j, ln in enumerate(lines):
        c.text((x_left + 40, y0 + 130 + j * 56), ln, size=38, fill=INK, anchor="lm")
    mids.append((y0 + y1) / 2)

# analysis box
ax0, ay0, ax1, ay1 = 1180, 520, 1560, 900
c.rrect([ax0, ay0, ax1, ay1], fill="white", outline=INK, width=4, r=16)
c.text(((ax0 + ax1) / 2, (ay0 + ay1) / 2), "Analysis", size=50, bold=True)
bus = 1090
c.line([(bus, mids[0]), (bus, mids[-1])], fill=DGRAY, width=4)
for m in mids:
    c.line([(box_r, m), (bus, m)], fill=DGRAY, width=4)
c.arrow((bus, (ay0 + ay1) / 2), (ax0, (ay0 + ay1) / 2), fill=DGRAY, width=4, head=28)

# excluded
ey0, ey1 = 1400, 1550
c.rrect([60, ey0, 1540, ey1], fill=PALE_GRAY, outline=DGRAY, width=4, r=16)
c.text((100, (ey0 + ey1) / 2), "Excluded: PRJEB123002 (pre-called, MAF >= 0.05)", size=42, anchor="lm")
c.cross(1450, (ey0 + ey1) / 2, s=30, fill=ORANGE, width=8)
c.save("slide07.png")
