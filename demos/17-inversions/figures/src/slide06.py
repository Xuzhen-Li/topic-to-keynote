"""Slide 6 (17-inversions): re-called WGS panels kept separate from pre-called PRJEB123002."""
from style import Canvas, BLUE, ORANGE, DGRAY, INK, PALE_BLUE, PALE_ORANGE

c = Canvas(1600, 1600)
# left lane
c.rrect([60, 120, 720, 900], fill=PALE_BLUE, outline=BLUE, width=4, r=16)
c.text((390, 200), "Re-called WGS panels", size=46, bold=True)
for i, ln in enumerate(["Four WGS panels", "Called from raw reads", "One unified pipeline"]):
    c.text((390, 320 + i * 110), ln, size=44, bold=(i == 0))
c.arrow((390, 900), (390, 1040), fill=BLUE, width=4, head=28)
c.rrect([60, 1040, 720, 1300], fill="white", outline=BLUE, width=4, r=16)
c.text((390, 1130), "SFS / LD", size=46, bold=True)
c.text((390, 1210), "rare variants / load", size=42)

# barrier
c.line([(800, 80), (800, 1440)], fill=ORANGE, width=8)
c.rect([640, 1460, 960, 1550], fill="white", outline=None, width=0)
c.text((800, 1505), "Never merge", size=46, bold=True, fill=ORANGE)

# right lane
c.rrect([880, 120, 1540, 900], fill=PALE_ORANGE, outline=ORANGE, width=4, r=16)
c.text((1210, 200), "Pre-called set", size=46, bold=True)
c.text((1210, 320), "PRJEB123002", size=46, bold=True)
c.text((1210, 440), "MAF ≥ 0.05", size=42, fill=DGRAY)
c.text((1210, 530), "429 of 547 accessions", size=42, fill=DGRAY)
c.text((1210, 600), "reuse Dong 2023 reads", size=42, fill=DGRAY)
c.arrow((1210, 900), (1210, 1040), fill=ORANGE, width=4, head=28)
c.rrect([880, 1040, 1540, 1300], fill="white", outline=ORANGE, width=4, r=16)
c.text((1210, 1170), "Separate audit only", size=46, bold=True)
c.save("slide06.png")
