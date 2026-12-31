"""Slide 13 (17-inversions): pre-locked stop rules."""
from style import Canvas, BLUE, ORANGE, GREEN, DGRAY, PALE_BLUE, PALE_ORANGE, PALE_GREEN, PALE_GRAY

c = Canvas(1600, 1600)

def box(x0, y0, x1, y1, text, fill, edge, size=42):
    c.rrect([x0, y0, x1, y1], fill=fill, outline=edge, width=4, r=16)
    c.text(((x0 + x1) / 2, (y0 + y1) / 2), text, size=size, bold=True)

box(180, 60, 1420, 280, ">= 80% assembly-flip artifacts\nor < 75% concordance?", PALE_ORANGE, ORANGE, size=48)
c.arrow((500, 280), (380, 420), width=4, head=26)
c.arrow((1100, 280), (1220, 420), width=4, head=26)
c.text((360, 340), "Yes", size=42, bold=True, fill=DGRAY)
c.text((1240, 340), "No", size=42, bold=True, fill=GREEN)
box(60, 420, 720, 640, "Pivot to project 29\nartifact audit", PALE_GRAY, DGRAY, size=44)

box(800, 420, 1540, 700, "Polymorphic (MAF >= 0.05)\nand >= 2 suppressed loci?", PALE_ORANGE, ORANGE, size=42)
c.arrow((1040, 700), (960, 860), width=4, head=26)
c.arrow((1320, 700), (1400, 860), width=4, head=26)
c.text((930, 780), "Yes", size=42, bold=True, fill=GREEN)
c.text((1450, 780), "No", size=42, bold=True, fill=DGRAY)
box(760, 860, 1160, 1160, "Full population\nand evolutionary\nstudy", PALE_BLUE, BLUE, size=40)
box(1200, 860, 1560, 1160, "Breakpoint\nmechanism and\n3D TAD study", PALE_GREEN, GREEN, size=40)
c.save("slide13.png")
