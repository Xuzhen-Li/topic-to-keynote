"""Slide 9 (31-str): calibrating short-read STR genotypes against long-read truth.
Replaces Verbiest 2025 Fig. 4, whose labels were too small on the projected slide."""
from style import Canvas, BLUE, ORANGE, GREEN, DGRAY, INK, PALE_BLUE, PALE_ORANGE, PALE_GREEN, PALE_GRAY

c = Canvas(1600, 1600)
c.text((800, 90), "Calibrating short-read STR genotypes", size=54, bold=True)

def box(x0, y0, x1, y1, title, sub, fill, edge):
    c.rrect([x0, y0, x1, y1], fill=fill, outline=edge, width=4, r=16)
    cy = (y0 + y1) / 2
    if sub:
        c.text(((x0+x1)/2, cy-34), title, size=48, bold=True)
        c.text(((x0+x1)/2, cy+40), sub, size=38, fill=DGRAY)
    else:
        c.text(((x0+x1)/2, cy), title, size=48, bold=True)

box(80, 190, 1520, 370, "72 genomes with long and short reads", "Grouped by repeat motif and array length", PALE_BLUE, BLUE)
c.arrow((800, 370), (800, 430), width=4)
c.line([(420, 430), (1180, 430)], width=4)
c.arrow((420, 430), (420, 490), width=4)
c.arrow((1180, 430), (1180, 490), width=4)

box(80, 490, 760, 680, "Long-read truth", "TRGT and inquiSTR", PALE_BLUE, BLUE)
box(840, 490, 1520, 680, "Short-read calls", "ConSTRain and HipSTR", PALE_BLUE, BLUE)

c.line([(420, 680), (420, 740), (1180, 740), (1180, 680)], width=4)
c.arrow((800, 740), (800, 800), width=4)

c.rrect([80, 800, 1520, 1110], fill=PALE_ORANGE, outline=ORANGE, width=4, r=16)
c.text((800, 865), "Held-out loci must meet these criteria", size=48, bold=True)
c.text((800, 955), "Concordance ≥ 0.90 and length r² ≥ 0.90", size=44)
c.text((800, 1035), "No association with depth or read length", size=44)

c.line([(800, 1110), (800, 1160)], width=4)
c.line([(420, 1160), (1180, 1160)], width=4)
c.arrow((420, 1160), (420, 1230), width=4)
c.arrow((1180, 1160), (1180, 1230), width=4)

box(80, 1230, 760, 1400, "Keep", "Use in population panels", PALE_GREEN, GREEN)
box(840, 1230, 1520, 1400, "Drop", "Failing motif or length group", PALE_GRAY, DGRAY)

c.text((800, 1490), "Fewer than 50% pass: use long reads only", size=44, bold=True)
c.save("slide09.png")
