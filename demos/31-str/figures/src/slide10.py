"""Slide 10 (31-str): clonal somatic vs sexual population STR mutation spectra, three dimensions. No numeric axes."""
from style import Canvas, BLUE, ORANGE, DGRAY, INK

c = Canvas(1600, 1600)
c.text((560, 110), "Clonal somatic", size=50, bold=True, fill=BLUE)
c.text((560, 170), "(ONT + controls)", size=38, fill=DGRAY)
c.text((1160, 110), "Sexual population", size=50, bold=True, fill=ORANGE)
c.text((1160, 170), "polymorphisms", size=38, fill=DGRAY)

def bars(x0, base, heights, color, w=70, gap=30):
    x = x0
    for hgt in heights:
        c.d.rectangle([x, base - hgt, x + w, base], fill=color)
        x += w + gap

rows = [
    (250, 640, "Step size", "single step vs multi-step", [60, 250, 140, 70], [170, 150, 160, 120]),
    (700, 1090, "Direction", "expansion vs contraction", [240, 110], [150, 190]),
    (1150, 1540, "Motif", "motif preference", [230, 160, 90, 50], [90, 140, 200, 170]),
]
for y0, y1, title, sub, hl, hr in rows:
    c.text((60, y0 + 40), title, size=48, bold=True, anchor="lm")
    c.text((60, y0 + 105), sub, size=34, fill=DGRAY, anchor="lm")
    base = y1 - 30
    c.line([(400, base), (800, base)], fill=INK, width=3)
    bars(440, base, hl, BLUE)
    c.line([(960, base), (1360, base)], fill=INK, width=3)
    bars(1000, base, hr, ORANGE)
    if y1 < 1540:
        c.line([(60, y1 + 20), (1540, y1 + 20)], fill="#D0D0D0", width=3)
c.text((800, 1570), "Bar shapes are schematic, not measured values", size=32, fill=DGRAY)
c.save("slide10.png")
