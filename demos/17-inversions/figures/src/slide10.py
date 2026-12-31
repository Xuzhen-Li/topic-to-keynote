"""Slide 10 (17-inversions): local PCA three clusters and matched non-inverted windows. No numeric ticks."""
from style import Canvas, chromosome, BLUE, ORANGE, GREEN, DGRAY, INK, GRAY

c = Canvas(1600, 1600)
c.panel((60, 90), "a")
c.text((150, 90), "Local PCA", size=50, bold=True, anchor="lm")
# axes
c.line([(140, 760), (1460, 760)], fill=DGRAY, width=3)
c.line([(140, 760), (140, 180)], fill=DGRAY, width=3)

def blob(cx, cy, col, pts):
    for dx, dy in pts:
        c.circle(cx + dx, cy + dy, 18, fill=col, outline=col)

p1 = [(-50, -20), (-10, -50), (30, -10), (-30, 30), (20, 40), (60, 10), (-70, 10), (0, 0), (40, 30)]
blob(380, 560, BLUE, p1)
blob(800, 330, GREEN, p1)
blob(1220, 560, ORANGE, p1)
c.text((380, 680), "AA", size=46, bold=True, fill=BLUE)
c.text((800, 450), "AB", size=46, bold=True, fill=GREEN)
c.text((1220, 680), "BB", size=46, bold=True, fill=ORANGE)

c.panel((60, 880), "b")
c.text((150, 880), "Matched comparison", size=50, bold=True, anchor="lm")
y = 1120
chromosome(c, 120, 1480, y, h=60)
# inverted locus
c.d.rectangle([420, y - 46, 760, y + 46], fill=ORANGE)
c.text((590, y), "Inverted locus", size=38, bold=True, fill="white")
# matched windows
for x0 in (860, 1040, 1220):
    c.d.rectangle([x0, y - 40, x0 + 140, y + 40], fill=BLUE)
c.text((1180, y + 120), "Matched non-inverted windows", size=38, fill=BLUE)
c.text((590, y + 120), "Same chromosome arm", size=38, fill=DGRAY)
c.text((800, 1420), "Same background recombination rate", size=42, fill=DGRAY)
c.text((800, 1490), "1,000 matched windows; p < 0.01", size=42)
c.save("slide10.png")
