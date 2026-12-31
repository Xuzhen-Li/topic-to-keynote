"""Slide 12 (17-inversions): chr2 single-case diagnostic matrix. Qualitative expectations only, no measurements."""
from style import Canvas, text_mixed, DGRAY

c = Canvas(1600, 1600)
c.text((800, 90), "chr2 case: three explanations kept open", size=48, bold=True)

cols = ["Deletion", "cnLOH", "Assembly error"]
rows = ["Read depth", "Heterozygosity", "Spanning\nlong reads"]
cells = [
    ["Reduced", "Unchanged", "Depends on\nassembly"],
    ["Lost in\ndeleted span", "Lost", "Depends on\nassembly"],
    ["Deletion\njunction", "No junction", "No support\nin reads"],
]
x0, y0 = 400, 200
cw, rh, hh = 390, 330, 140
for j, col in enumerate(cols):
    c.rect([x0 + j * cw, y0, x0 + (j + 1) * cw, y0 + hh], fill="#F3F3F3", outline=DGRAY, width=3)
    c.text((x0 + j * cw + cw / 2, y0 + hh / 2), col, size=44, bold=True)
for i, row in enumerate(rows):
    yy = y0 + hh + i * rh
    c.rect([20, yy, x0, yy + rh], fill="white", outline=DGRAY, width=3)
    c.text((210, yy + rh / 2), row, size=40, bold=True)
    for j in range(3):
        c.rect([x0 + j * cw, yy, x0 + (j + 1) * cw, yy + rh], fill="white", outline=DGRAY, width=3)
        c.text((x0 + j * cw + cw / 2, yy + rh / 2), cells[i][j], size=40)
text_mixed(c, (800, 1450), "Expected patterns only; coordinates not yet verified", size=40, fill=DGRAY)
c.save("slide12.png")
