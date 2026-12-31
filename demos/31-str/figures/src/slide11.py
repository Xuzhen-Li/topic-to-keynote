"""Slide 11 (31-str): SNP structure vs calibrated STR structure on panel_unrelated_2nd, with close-clone inset."""
from style import Canvas, BLUE, ORANGE, GREEN, DGRAY, INK, GRAY

c = Canvas(1600, 1600)

def cluster(cx, cy, color, spread=70, n=9, seed=1):
    import random
    rnd = random.Random(seed)
    for _ in range(n):
        a = rnd.uniform(0, 6.283)
        r = spread * (rnd.random() ** 0.5)
        import math
        c.circle(cx + r * math.cos(a), cy + r * math.sin(a) * 0.8, 16, fill=color, outline=color)

panels = [(80, 760, "SNP structure", BLUE, 11), (840, 1520, "Calibrated STR structure", ORANGE, 21)]
for x0, x1, title, col, seed in panels:
    c.rect([x0, 90, x1, 1000], outline="#BFBFBF", width=3)
    c.text(((x0 + x1) / 2, 160), title, size=46, bold=True)
    cx = (x0 + x1) / 2
    cluster(cx - 170, 420, col, seed=seed)
    cluster(cx + 150, 380, col, seed=seed + 1)
    cluster(cx - 20, 700, col, seed=seed + 2)
    # axis lines, no ticks
    c.line([(x0 + 50, 940), (x1 - 40, 940)], fill=DGRAY, width=3)
    c.line([(x0 + 50, 940), (x0 + 50, 240)], fill=DGRAY, width=3)

c.text((800, 1060), "panel_unrelated_2nd within panel_single_callset", size=40, fill=DGRAY)

# inset: close clones
c.rect([80, 1130, 1520, 1540], outline=GREEN, width=4)
c.text((120, 1190), "Close clonal cultivars", size=42, bold=True, fill=GREEN, anchor="lm")
# left: one SNP cluster
cluster(420, 1380, BLUE, spread=60, n=12, seed=5)
c.text((420, 1500), "SNP: one cluster", size=36, fill=DGRAY)
# right: separated STR subclusters
cluster(1000, 1370, ORANGE, spread=38, n=6, seed=6)
cluster(1160, 1400, ORANGE, spread=38, n=6, seed=7)
cluster(1310, 1360, ORANGE, spread=38, n=6, seed=8)
c.text((1160, 1500), "STR: close clones separated", size=36, fill=DGRAY)
c.save("slide11.png")
