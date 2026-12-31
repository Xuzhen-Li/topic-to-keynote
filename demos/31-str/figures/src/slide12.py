"""Slide 12 (31-str): heterozygous STR length and allele-specific expression, flanking SNP conditioned. Neutral: neither allele drawn higher."""
from style import Canvas, chromosome, repeats, BLUE, ORANGE, GREEN, DGRAY, INK, GRAY

c = Canvas(1600, 1600)
rows = [(520, 3, "Allele 1 (short STR)"), (860, 6, "Allele 2 (long STR)")]
for y, n, lab in rows:
    c.text((100, y - 110), lab, size=44, bold=True, anchor="lm")
    chromosome(c, 100, 1500, y, h=46)
    repeats(c, 300, y, n, unit=36, h=76, fill=BLUE, gap=5)
    # flanking SNP
    c.line([(760, y - 42), (760, y + 42)], fill=ORANGE, width=10)
    # gene
    c.arrow((900, y), (1460, y), fill=GREEN, width=8, head=36)

c.text((760, 330), "Flanking SNP", size=38, fill=ORANGE)
c.text((760, 380), "(conditioned)", size=36, fill=ORANGE)
c.text((1180, 330), "Nearby gene", size=40, fill=GREEN)

# RNA read piles, equal schematic stacks
def reads(x0, y, n, color=DGRAY):
    for i in range(n):
        yy = y + i * 26
        c.line([(x0, yy), (x0 + 300, yy)], fill=color, width=8)

reads(1030, 600, 4)
c.text((1360, 640), "RNA reads", size=36, fill=DGRAY, anchor="lm")
reads(1030, 940, 4)
c.text((1360, 980), "RNA reads", size=36, fill=DGRAY, anchor="lm")
c.text((800, 1180), "Allelic expression: beta-binomial + WASP", size=44, bold=True)
c.save("slide12.png")
