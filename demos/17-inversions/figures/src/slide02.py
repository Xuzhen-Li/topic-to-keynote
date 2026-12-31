"""Slide 2 (17-inversions): concept schematic of non-recombining haplotype blocks (sunflower benchmark).
Replaces Todesco et al. 2020 Fig. 4, which is from a subscription article and is not placed in this public repo.
No numbers."""
from style import Canvas, BLUE, ORANGE, GREEN, DGRAY, INK, GRAY

c = Canvas(1600, 1600)
c.text((800, 100), "Non-recombining haplotype block", size=52, bold=True)
c.text((800, 170), "schematic concept for the sunflower benchmark", size=38, fill=DGRAY)

x0, x1 = 420, 1500
rows_y = [330, 430, 530, 630, 730, 830, 930, 1030]
bx0, bx1 = 800, 1160
for i, y in enumerate(rows_y):
    hap = "A" if i < 4 else "B"
    col = BLUE if hap == "A" else ORANGE
    c.text((360, y), "Haplotype " + hap, size=36, fill=col, anchor="rm")
    c.line([(x0, y), (x1, y)], fill="#CFCFCF", width=10)
    # block interior: shared haplotype colour, no recombination
    c.line([(bx0, y), (bx1, y)], fill=col, width=22)
    # outside block: mixed ancestry ticks indicating recombination
    for k, xx in enumerate(range(x0 + 40, bx0 - 30, 70)):
        if (i + k) % 3 == 0:
            c.line([(xx, y - 16), (xx, y + 16)], fill=DGRAY, width=5)
    for k, xx in enumerate(range(bx1 + 50, x1 - 20, 70)):
        if (i + k) % 2 == 0:
            c.line([(xx, y - 16), (xx, y + 16)], fill=DGRAY, width=5)

# block boundaries
for xx in (bx0 - 20, bx1 + 20):
    c.dashed((xx, 270), (xx, 1090), fill=DGRAY, width=3)
c.text(((bx0 + bx1) / 2, 1150), "Block inherited as a unit", size=40, fill=INK)
c.text(((x0 + bx0) / 2 - 10, 250), "Recombined flanks", size=36, fill=DGRAY)
c.text(((bx1 + x1) / 2 + 10, 250), "Recombined flanks", size=36, fill=DGRAY)

c.line([(120, 1230), (1480, 1230)], fill="#D0D0D0", width=3)
steps = [(300, "Large haplotype\nblocks"), (800, "Suppressed\nrecombination"), (1300, "Association with\necological traits")]
for i, (x, lab) in enumerate(steps):
    c.rrect([x - 210, 1300, x + 210, 1500], fill="white", outline=BLUE, width=4, r=16)
    c.text((x, 1400), lab, size=40, bold=True)
    if i < 2:
        c.arrow((x + 215, 1400), (steps[i + 1][0] - 215, 1400), width=4, head=26)
c.save("slide02.png")
