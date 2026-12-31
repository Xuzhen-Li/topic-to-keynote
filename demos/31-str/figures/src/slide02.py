"""Slide 2 (31-str): SNP locus (tight LD with neighbours) vs STR locus (slippage, weak LD)."""
from style import Canvas, chromosome, repeats, BLUE, ORANGE, GREEN, GRAY, DGRAY, INK

c = Canvas(1600, 1600)

def snp_tick(x, y, color=DGRAY, h=70):
    c.line([(x, y - h / 2), (x, y + h / 2)], fill=color, width=6)

def bracket(x0, x1, y, label, color, dashed=False):
    if dashed:
        c.dashed((x0, y), (x1, y), fill=color, width=4)
    else:
        c.line([(x0, y), (x1, y)], fill=color, width=4)
    c.line([(x0, y), (x0, y - 18)], fill=color, width=4)
    c.line([(x1, y), (x1, y - 18)], fill=color, width=4)
    c.text(((x0 + x1) / 2, y + 48), label, size=40, fill=color)

# Panel a: SNP
c.panel((70, 110), "a")
c.text((160, 110), "SNP locus", size=54, bold=True, anchor="lm")
for y, allele in [(300, "Allele A"), (470, "Allele G")]:
    chromosome(c, 120, 1480, y)
    for x in (260, 520, 1080, 1340):
        snp_tick(x, y)
    c.line([(800, y - 40), (800, y + 40)], fill=ORANGE, width=12)
    c.text((90, y), "", size=10)
c.text((800, 215), "A / G", size=42, fill=ORANGE)
bracket(520, 1080, 560, "strong LD with flanking SNPs", DGRAY)
c.text((800, 680), "Captured by SNP scan", size=46, fill=BLUE, bold=True)

c.line([(70, 760), (1530, 760)], fill="#CCCCCC", width=3)

# Panel b: STR
c.panel((70, 850), "b")
c.text((160, 850), "STR locus", size=54, bold=True, anchor="lm")
for y, n in [(1030, 4), (1210, 7)]:
    chromosome(c, 120, 1480, y)
    for x in (260, 440, 1180, 1360):
        snp_tick(x, y, color=GREEN)
    w = n * 34 + (n - 1) * 5
    repeats(c, 800 - w / 2, y, n, unit=34, h=76, fill=BLUE, gap=5)
c.text((800, 940), "repeat length (AT)n", size=42, fill=BLUE)
bracket(440, 1180, 1300, "weak LD with flanking SNPs", DGRAY, dashed=True)
c.text((800, 1440), "STR alleles missed by SNP scan", size=46, fill=ORANGE, bold=True)
c.save("slide02.png")
