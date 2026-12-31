"""Slide 5 (17-inversions): project 08 sample panels."""
from style import Canvas, BLUE, ORANGE, GREEN, DGRAY, INK, PALE_BLUE, PALE_GREEN, PALE_ORANGE

c = Canvas(1600, 1600)
c.rrect([450, 60, 1150, 220], fill="white", outline=INK, width=4, r=16)
c.text((800, 140), "Raw WGS", size=52, bold=True)

c.arrow((800, 220), (800, 330), width=4, head=28)
c.rrect([300, 330, 1300, 560], fill=PALE_BLUE, outline=BLUE, width=4, r=16)
c.text((800, 410), "panel_dedup_clone", size=50, bold=True)
c.text((800, 490), "KING kinship < 0.354", size=42, fill=DGRAY)

c.arrow((800, 560), (800, 670), width=4, head=28)
c.rrect([220, 670, 1380, 920], fill=PALE_GREEN, outline=GREEN, width=4, r=16)
c.text((800, 750), "panel_unrelated_2nd", size=50, bold=True)
c.text((800, 825), "KING kinship < 0.0884", size=42, fill=DGRAY)
c.text((800, 880), "primary panel: SFS, LD, selection", size=40, fill=DGRAY)

# parallel track
c.rrect([220, 1080, 1380, 1330], fill=PALE_ORANGE, outline=ORANGE, width=4, r=16)
c.text((800, 1160), "panel_single_callset", size=50, bold=True)
c.text((800, 1245), "variants re-called from raw reads, one pipeline", size=40, fill=DGRAY)
c.dashed((1500, 140), (1500, 1200), fill=ORANGE, width=4)
c.line([(1150, 140), (1500, 140)], fill=ORANGE, width=4)
c.arrow((1500, 1200), (1385, 1200), fill=ORANGE, width=4, head=26)
c.text((800, 1450), "Parallel track from the same raw reads", size=40, fill=DGRAY)
c.save("slide05.png")
