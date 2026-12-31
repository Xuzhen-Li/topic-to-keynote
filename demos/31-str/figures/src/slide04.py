"""Slide 4 (31-str): three hypotheses H1 (primary), H2, H3 (supporting)."""
from style import Canvas, chromosome, repeats, BLUE, ORANGE, GREEN, DGRAY, INK, GRAY

c = Canvas(1600, 1600)
bands = [
    (60, 540, "H1 (primary)", "Clonal vs sexual spectra"),
    (580, 1060, "H2", "STR vs SNP structure"),
    (1100, 1560, "H3 (supporting)", "Heterozygous STR and ASE"),
]
for y0, y1, h, title in bands:
    c.rect([50, y0, 1550, y1], fill=None, outline="#BFBFBF", width=3)
    c.text((90, y0 + 60), h, size=50, bold=True, anchor="lm")
    c.text((90, y0 + 125), title, size=40, fill=DGRAY, anchor="lm")

# H1: two schematic step-size distributions, no axes numbers
def bars(x0, base, heights, color, w=54, gap=26):
    x = x0
    for hgt in heights:
        c.d.rectangle([x, base - hgt, x + w, base], fill=color)
        x += w + gap
    return x - gap

base = 470
c.line([(130, base), (700, base)], fill=INK, width=3)
bars(170, base, [70, 190, 120, 60], BLUE)
c.text((415, 510), "Clonal somatic", size=38, fill=DGRAY)
c.line([(880, base), (1450, base)], fill=INK, width=3)
bars(920, base, [150, 110, 130, 100], ORANGE)
c.text((1165, 510), "Sexual population", size=38, fill=DGRAY)
c.text((800, 250), "step size, bias, motif (schematic)", size=38, fill=DGRAY)

# H2: two cluster clouds, abstract
import math, random
def cloud(cx, cy, color, seed, spread=55, n=9):
    rnd = random.Random(seed)
    for _ in range(n):
        a = rnd.uniform(0, 6.283)
        r = spread * (rnd.random() ** 0.5)
        c.circle(cx + r * math.cos(a), cy + r * math.sin(a), 16, fill=color, outline=color)

for k, (dx, dy) in enumerate([(-170, -30), (40, 40), (210, -40)]):
    cloud(470 + dx, 850 + dy, BLUE, seed=10 + k)
    cloud(1200 + dx, 850 + dy, ORANGE, seed=20 + k)
c.text((480, 1015), "SNP structure", size=38, fill=DGRAY)
c.text((1230, 1015), "Calibrated STR structure", size=38, fill=DGRAY)
c.text((800, 700), "schematic", size=32, fill=DGRAY)

# H3: two haplotypes above a gene arrow
for y, n, lab in [(1290, 3, "Allele 1"), (1400, 6, "Allele 2")]:
    chromosome(c, 120, 900, y, h=40)
    w = n * 30 + (n - 1) * 5
    repeats(c, 330, y, n, unit=30, h=62, fill=BLUE, gap=5)
    c.text((110, y), "", size=10)
c.arrow((960, 1345), (1480, 1345), fill=GREEN, width=6, head=34)
c.text((1220, 1410), "Nearby gene", size=38, fill=GREEN)
c.text((1220, 1270), "Allelic expression", size=38, fill=DGRAY)
c.save("slide04.png")
