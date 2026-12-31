"""Slide 9 (17-inversions): pangenome graph bubble and four genotype classes, with 72-pair calibration gate."""
from style import Canvas, BLUE, ORANGE, GREEN, DGRAY, PALE_GREEN

c = Canvas(1600, 1600)
c.text((800, 90), "Pangenome graph at an inversion", size=50, bold=True)

yb = 470
bl, br = 470, 1130
c.line([(110, yb), (bl, yb)], fill=DGRAY, width=8)
c.line([(br, yb), (1490, yb)], fill=DGRAY, width=8)

def bez(p0, p1, p2, p3, n=60):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t ** 2 * p2[0] + t ** 3 * p3[0]
        y = (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t ** 2 * p2[1] + t ** 3 * p3[1]
        pts.append((x, y))
    return pts

c.line(bez((bl, yb), (bl + 60, yb - 250), (br - 60, yb - 250), (br, yb)), fill=BLUE, width=8)
c.line(bez((bl, yb), (bl + 60, yb + 250), (br - 60, yb + 250), (br, yb)), fill=ORANGE, width=8)
c.text((800, yb - 290), "Collinear path (AA)", size=44, fill=BLUE, bold=True)
c.text((800, yb + 290), "Inverted path (BB)", size=44, fill=ORANGE, bold=True)
c.circle(bl, yb, 15, fill="#222222", outline="#222222")
c.circle(br, yb, 15, fill="#222222", outline="#222222")
c.text((bl, yb + 60), "Breakpoint", size=36, fill=DGRAY)
c.text((br, yb + 60), "Breakpoint", size=36, fill=DGRAY)

c.arrow((800, 800), (800, 860), width=4, head=26)
classes = [("AA", BLUE), ("AB", GREEN), ("BB", ORANGE), ("Undetermined", DGRAY)]
for i, (lab, col) in enumerate(classes):
    x0 = 70 + i * 380
    c.rrect([x0, 870, x0 + 340, 1030], fill="white", outline=col, width=4, r=14)
    c.text((x0 + 170, 950), lab, size=46 if lab != "Undetermined" else 38, bold=True, fill=col)

c.rrect([120, 1160, 1480, 1500], fill=PALE_GREEN, outline=GREEN, width=4, r=16)
c.text((800, 1240), "Calibration gate", size=48, bold=True)
c.text((800, 1325), "72 paired genomes (PRJNA1021789)", size=42)
c.text((800, 1410), ">= 90% concordance: pass      < 75%: stop", size=42, fill=DGRAY)
c.save("slide09.png")
