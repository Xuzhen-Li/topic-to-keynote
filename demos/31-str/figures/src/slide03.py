"""Slide 3 (31-str): catalogue, calibration gate, three tests."""
from style import Canvas, BLUE, ORANGE, GREEN, DGRAY, INK, PALE_BLUE, PALE_ORANGE, PALE_GREEN, LIGHT

c = Canvas(1600, 1600)
cx = 800
boxes = [
    (110, 330, "1", "Long-read STR catalogue", "PN_T2T (GCF_030704535.1)", PALE_BLUE, BLUE),
    (640, 900, "2", "Paired calibration gate", "72 paired genomes (PRJNA1021789)", PALE_ORANGE, ORANGE),
]
for y0, y1, num, title, sub, fill, edge in boxes:
    c.rrect([170, y0, 1430, y1], fill=fill, outline=edge, width=4, r=18)
    c.circle(270, (y0 + y1) / 2, 52, fill="white", outline=edge, width=4)
    c.text((270, (y0 + y1) / 2), num, size=56, bold=True, fill=edge)
    c.text((370, (y0 + y1) / 2 - 36), title, size=52, bold=True, anchor="lm")
    c.text((370, (y0 + y1) / 2 + 42), sub, size=40, fill=DGRAY, anchor="lm")

c.arrow((cx, 330), (cx, 630), width=4, head=28)

# gate outcomes
c.arrow((cx, 900), (cx, 1010), width=4, head=28)
c.line([(440, 1010), (1160, 1010)], fill=INK, width=4)
c.arrow((440, 1010), (440, 1100), width=4, head=28)
c.arrow((1160, 1010), (1160, 1100), width=4, head=28)
c.rrect([250, 1100, 630, 1230], fill="white", outline=GREEN, width=4, r=14)
c.text((440, 1165), "Keep", size=50, bold=True, fill=GREEN)
c.rrect([970, 1100, 1350, 1230], fill="white", outline=DGRAY, width=4, r=14)
c.text((1160, 1165), "Drop", size=50, bold=True, fill=DGRAY)

# three tests from Keep
c.arrow((440, 1230), (440, 1300), width=4, head=26)
c.line([(300, 1300), (1300, 1300)], fill=INK, width=4)
tests = [(300, "H1", "Spectra"), (800, "H2", "Structure"), (1300, "H3", "ASE")]
for x, h, name in tests:
    c.arrow((x, 1300), (x, 1360), width=4, head=24)
    c.rrect([x - 200, 1360, x + 200, 1520], fill=PALE_GREEN, outline=GREEN, width=4, r=14)
    c.text((x, 1412), h, size=48, bold=True)
    c.text((x, 1474), name, size=40, fill=DGRAY)
c.circle(150, 1252, 40, fill="white", outline=GREEN, width=4)
c.text((150, 1252), "3", size=46, bold=True, fill=GREEN)
c.save("slide03.png")
