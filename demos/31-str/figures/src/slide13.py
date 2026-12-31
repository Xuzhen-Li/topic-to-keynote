"""Slide 13 (31-str): pre-locked fallback gates and downstream handoff."""
from style import Canvas, BLUE, ORANGE, GREEN, DGRAY, INK, PALE_BLUE, PALE_ORANGE, PALE_GREEN, PALE_GRAY

c = Canvas(1600, 1600)

def box(x0, y0, x1, y1, text, fill, edge, size=42, bold=False):
    c.rrect([x0, y0, x1, y1], fill=fill, outline=edge, width=4, r=16)
    c.text(((x0 + x1) / 2, (y0 + y1) / 2), text, size=size, bold=bold)

# decision 1
box(380, 60, 1220, 230, "Calibration admits >= 50%\nof loci?", PALE_ORANGE, ORANGE, size=46, bold=True)
c.arrow((600, 230), (380, 360), width=4, head=26)
c.arrow((1000, 230), (1220, 360), width=4, head=26)
c.text((430, 290), "Yes", size=40, fill=GREEN, bold=True)
c.text((1170, 290), "No", size=40, fill=DGRAY, bold=True)
box(60, 360, 760, 540, "Full population\nSTR study", PALE_BLUE, BLUE, size=46, bold=True)
box(860, 360, 1540, 540, "Long-read-only\nSTR atlas", PALE_GRAY, DGRAY, size=46, bold=True)

# decision 2
c.arrow((410, 540), (410, 680), width=4, head=26)
box(60, 680, 900, 850, "Significant eSTR >= 20?", PALE_ORANGE, ORANGE, size=46, bold=True)
c.arrow((300, 850), (240, 980), width=4, head=26)
c.arrow((660, 850), (760, 980), width=4, head=26)
c.text((200, 910), "Yes", size=40, fill=GREEN, bold=True)
c.text((790, 910), "No", size=40, fill=DGRAY, bold=True)
box(60, 980, 440, 1130, "Main figure", PALE_GREEN, GREEN, size=44, bold=True)
box(500, 980, 960, 1130, "Supplementary\nnote", PALE_GRAY, DGRAY, size=42, bold=True)

# handoff
c.text((800, 1230), "Calibrated STR loci handed to", size=44, bold=True)
targets = [(80, "05 Gene PAV"), (580, "06 Pan-NLRome"), (1080, "17 Inversions")]
for x, lab in targets:
    box(x, 1300, x + 440, 1480, lab, "white", BLUE, size=44, bold=True)
    c.arrow((x + 220, 1260), (x + 220, 1296), width=4, head=22)
c.save("slide13.png")
