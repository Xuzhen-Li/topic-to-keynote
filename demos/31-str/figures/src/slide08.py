"""Slide 8 (31-str): long-read STR catalogue on PN_T2T.
Schematic fallback: the TRGT paper (Dolzhenko 2024, Nat Biotechnol) is not open access,
and no open-licence figure for this step was collected."""
from style import Canvas, chromosome, repeats, BLUE, ORANGE, GREEN, DGRAY, INK, PALE_BLUE, PALE_ORANGE, PALE_GREEN

c = Canvas(1600, 1600)
c.text((800, 90), "Long-read STR catalogue on PN_T2T", size=50, bold=True)

# reference with STR loci
y = 300
chromosome(c, 120, 1480, y, h=50)
for x0, n in [(300, 4), (720, 6), (1120, 3)]:
    repeats(c, x0, y, n, unit=30, h=80, fill=BLUE, gap=4)
c.text((800, 410), "1 to 6 bp motifs on GCF_030704535.1", size=40, fill=DGRAY)

# error mask
c.d.rectangle([960, y - 60, 1060, y + 60], outline=ORANGE, width=5)
c.text((1010, y - 100), "project 28 error mask", size=34, fill=ORANGE)

c.arrow((800, 470), (800, 560), width=4, head=26)

# two callers
c.rrect([140, 570, 760, 800], fill=PALE_BLUE, outline=BLUE, width=4, r=16)
c.text((450, 650), "TRGT", size=50, bold=True)
c.text((450, 725), "Dolzhenko 2024", size=38, fill=DGRAY)
c.rrect([840, 570, 1460, 800], fill=PALE_BLUE, outline=BLUE, width=4, r=16)
c.text((1150, 650), "inquiSTR", size=50, bold=True)
c.text((1150, 725), "De Coster 2026 (preprint)", size=38, fill=DGRAY)

c.arrow((450, 800), (650, 900), width=4, head=26)
c.arrow((1150, 800), (950, 900), width=4, head=26)
c.rrect([300, 910, 1300, 1090], fill=PALE_GREEN, outline=GREEN, width=4, r=16)
c.text((800, 1000), "Long-read truth set", size=50, bold=True)

c.arrow((800, 1090), (800, 1190), width=4, head=26)
c.rrect([140, 1200, 1460, 1500], fill="white", outline=DGRAY, width=4, r=16)
c.text((800, 1280), "Positive controls: nine VIVC SSR markers", size=44, bold=True)
c.text((800, 1360), "VVMD5, VVMD7, VVMD27, ...", size=40, fill=DGRAY)
c.text((800, 1435), "all nine must be recovered", size=40, fill=DGRAY)
c.save("slide08.png")
