"""Slide 1 (31-str): cover schematic. Two grapevine haplotypes with STR arrays of different copy number."""
from style import Canvas, chromosome, repeats, BLUE, ORANGE, DGRAY, INK

c = Canvas(1600, 1600)
rows = [("Haplotype 1", 560, 5), ("Haplotype 2", 1040, 8)]
for label, y, n in rows:
    c.text((120, y - 150), label, size=52, bold=True, anchor="lm")
    chromosome(c, 120, 1480, y, h=54)
    start = 560
    end = repeats(c, start, y, n, unit=44, h=92, fill=BLUE, gap=6)
    # bracket under the array
    yb = y + 90
    c.line([(start, yb), (end, yb)], fill=DGRAY, width=3)
    c.line([(start, yb - 14), (start, yb)], fill=DGRAY, width=3)
    c.line([(end, yb - 14), (end, yb)], fill=DGRAY, width=3)
    c.text(((start + end) / 2, yb + 50), "STR array", size=42, fill=DGRAY)
c.text((800, 1420), "STR motif (1-6 bp)", size=46, fill=INK)
# motif legend swatch
c.d.rectangle([470, 1398, 514, 1442], fill=BLUE)
c.save("slide01.png")
