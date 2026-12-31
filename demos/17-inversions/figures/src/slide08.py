"""Slide 8 (17-inversions): dual-caller discovery and filtering funnel."""
from style import Canvas, BLUE, ORANGE, GREEN, DGRAY, INK, PALE_BLUE, PALE_GREEN, PALE_ORANGE

c = Canvas(1600, 1600)
steps = [
    ("~130 assemblies", PALE_BLUE, BLUE),
    ("SyRI and minigraph-cactus\ninversions >= 50 kb", PALE_BLUE, BLUE),
    ("Remove project 28 HMM-Flagger masks\nand project 29 false flips", PALE_ORANGE, ORANGE),
    ("Long-read spanning breakpoint\nvalidation (BioSample verified)", PALE_GREEN, GREEN),
]
y = 70
h = 280
gap = 110
for i, (txt, fill, edge) in enumerate(steps):
    inset = i * 70
    c.rrect([80 + inset, y, 1520 - inset, y + h], fill=fill, outline=edge, width=4, r=16)
    c.text((800, y + h / 2), txt, size=46, bold=True)
    if i < len(steps) - 1:
        c.arrow((800, y + h), (800, y + h + gap - 6), width=4, head=28)
    y += h + gap
c.save("slide08.png")
