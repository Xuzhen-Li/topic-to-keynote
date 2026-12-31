"""Slide 11 (17-inversions): recombination suppression, relative age, and 3D context.
Replaces Ignatieva 2025 Fig. 9, whose labels were too small on the projected slide.
Conceptual schematic; no measured data."""
from style import Canvas, BLUE, ORANGE, GREEN, DGRAY, INK, PALE_BLUE, PALE_ORANGE, PALE_GREEN, LIGHT

c = Canvas(1600, 1600)

# a: haplotypes
c.panel((70, 80), "a")
c.text((150, 80), "Long inherited haplotypes", size=50, bold=True, anchor="lm")

# Two inverted haplotypes share a long block; two standard ones recombine.
for row in range(4):
    y = 170 + row * 82
    if row < 2:
        c.rect([260, y-24, 480, y+24], fill=LIGHT, outline=LIGHT)
        c.rect([480, y-24, 1220, y+24], fill=ORANGE, outline=ORANGE)
        c.rect([1220, y-24, 1480, y+24], fill=LIGHT, outline=LIGHT)
    else:
        segs = [(260, 480), (480, 700), (700, 960), (960, 1220), (1220, 1480)]
        for j, (x0, x1) in enumerate(segs):
            col = BLUE if (j + row) % 2 == 0 else PALE_BLUE
            c.rect([x0, y-24, x1-6, y+24], fill=col, outline=col)
c.text((65, 211), "Inverted", size=38, anchor="lm", fill=INK)
c.text((65, 375), "Standard", size=38, anchor="lm", fill=INK)
c.text((800, 500), "Schematic: test recombination suppression in the ARG", size=40, fill=DGRAY)

c.line([(70, 555), (1530, 555)], fill=LIGHT, width=3)

# b: relative age
c.panel((70, 625), "b")
c.text((150, 625), "Relative age", size=50, bold=True, anchor="lm")

# conceptual tree: left two leaves standard, right three inverted
base = 950
# leaves at x
lx = [200, 420, 760, 1020, 1280]
c.line([(200, base), (200, 900), (420, 900), (420, base)], fill=BLUE, width=4)
c.line([(1020, base), (1020, 900), (1280, 900), (1280, base)], fill=ORANGE, width=4)
c.line([(760, base), (760, 850), (1150, 850)], fill=ORANGE, width=4)
c.line([(1150, 850), (1150, 900)], fill=ORANGE, width=4)
c.line([(310, 900), (310, 760), (955, 760), (955, 850)], fill=DGRAY, width=4)
for i, x in enumerate(lx):
    c.circle(x, base+18, 18, fill=BLUE if i < 2 else ORANGE, outline=BLUE if i < 2 else ORANGE)
c.text((800, 1025), "SINGER estimates age; long reads validate candidates", size=40, fill=DGRAY)

c.line([(70, 1080), (1530, 1080)], fill=LIGHT, width=3)

# c: 3D context
c.panel((70, 1145), "c")
c.text((150, 1145), "Breakpoints and 3D boundaries", size=50, bold=True, anchor="lm")

# TAD triangles
for x0, x1 in [(120, 560), (560, 1060), (1060, 1480)]:
    mid = (x0+x1)/2
    h = (x1-x0)/2 * 0.62
    c.d.polygon([(x0, 1410), (mid, 1410-h), (x1, 1410)], fill=PALE_GREEN)
    c.line([(x0, 1410), (mid, 1410-h), (x1, 1410)], fill=GREEN, width=3)
c.line([(120, 1410), (1480, 1410)], fill=DGRAY, width=6)
for x in [420, 1180]:
    c.line([(x, 1375), (x, 1450)], fill=ORANGE, width=6)

c.rect([150, 1490, 190, 1530], fill=ORANGE, outline=ORANGE)
c.text((210, 1510), "Inversion breakpoint", size=38, anchor="lm")
c.rect([820, 1490, 860, 1530], fill=PALE_GREEN, outline=GREEN, width=3)
c.text((880, 1510), "Chromatin domain (TAD)", size=38, anchor="lm")
c.save("slide11.png")
