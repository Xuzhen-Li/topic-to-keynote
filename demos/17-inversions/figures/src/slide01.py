"""Slide 1 (17-inversions): standard vs inverted homolog; recombination suppressed in heterozygotes."""
from style import Canvas, BLUE, ORANGE, GREEN, DGRAY, INK

c = Canvas(1600, 1600)

def chrom(y, segments, x0=260, w=250, h=90):
    x = x0
    for lab, col in segments:
        c.d.rectangle([x, y - h / 2, x + w - 8, y + h / 2], fill=col, outline=col)
        c.text((x + (w - 8) / 2, y), lab, size=52, bold=True, fill="white")
        x += w
    # end caps
    c.d.rounded_rectangle([x0 - 40, y - h / 2, x0 + 4, y + h / 2], radius=20, fill="#D9D9D9", outline=DGRAY, width=3)
    c.d.rounded_rectangle([x - 8, y - h / 2, x + 36, y + h / 2], radius=20, fill="#D9D9D9", outline=DGRAY, width=3)

c.text((120, 300), "Standard", size=50, bold=True, anchor="lm")
chrom(440, [("A", BLUE), ("B", GREEN), ("C", GREEN), ("D", BLUE)])
c.text((120, 860), "Inverted", size=50, bold=True, anchor="lm")
chrom(1000, [("A", BLUE), ("C", GREEN), ("B", GREEN), ("D", BLUE)])

# inversion bracket over B-C on inverted row
x_b0 = 260 + 250
x_b1 = 260 + 3 * 250 - 8
yb = 1090
c.line([(x_b0, yb), (x_b1, yb)], fill=ORANGE, width=5)
c.line([(x_b0, yb), (x_b0, yb - 22)], fill=ORANGE, width=5)
c.line([(x_b1, yb), (x_b1, yb - 22)], fill=ORANGE, width=5)
c.text(((x_b0 + x_b1) / 2, yb + 60), "Inverted segment", size=44, fill=ORANGE)

# orientation arrows above B and C on inverted
c.arrow((x_b1 - 20, 900), (x_b0 + 20, 900), fill=DGRAY, width=5, head=28)
c.text(((x_b0 + x_b1) / 2, 850), "reversed order", size=38, fill=DGRAY)
c.arrow((x_b0 + 20, 330), (x_b1 - 20, 330), fill=DGRAY, width=5, head=28)
c.text(((x_b0 + x_b1) / 2, 280), "reference order", size=38, fill=DGRAY)

c.cross(800, 720, s=34, fill=ORANGE, width=9)
c.text((800, 790), "", size=10)
c.text((800, 1340), "Suppressed recombination", size=50, bold=True)
c.text((800, 1410), "in heterozygotes", size=46)
c.save("slide01.png")
