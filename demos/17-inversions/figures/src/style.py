"""Shared drawing helpers for journal-style schematics (Pillow only).

Pure white background, flat 2D, thin lines, muted palette, DejaVu Sans labels.
No shadows, gradients, 3D or decorative icons.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BLUE = "#4C72B0"
ORANGE = "#DD8452"
GREEN = "#55A868"
GRAY = "#8C8C8C"
DGRAY = "#4D4D4D"
INK = "#222222"
LIGHT = "#E6E6E6"
PALE_BLUE = "#DCE4F0"
PALE_ORANGE = "#F7E3D6"
PALE_GREEN = "#DDEDE2"
PALE_GRAY = "#F3F3F3"

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

FIGDIR = Path(__file__).resolve().parent.parent


class Canvas:
    def __init__(self, w=1600, h=1600):
        self.w, self.h = w, h
        self.im = Image.new("RGB", (w, h), "white")
        self.d = ImageDraw.Draw(self.im)

    def font(self, size, bold=False):
        return ImageFont.truetype(FONTB if bold else FONT, size)

    def text(self, xy, s, size=40, fill=INK, bold=False, anchor="mm", spacing=8):
        self.d.multiline_text(xy, s, font=self.font(size, bold), fill=fill,
                              anchor=anchor, align="center", spacing=spacing)

    def textw(self, s, size=40, bold=False):
        return self.d.textlength(s, font=self.font(size, bold))

    def rect(self, box, fill=None, outline=INK, width=3):
        self.d.rectangle(box, fill=fill, outline=outline, width=width)

    def rrect(self, box, fill=None, outline=INK, width=3, r=14):
        self.d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

    def line(self, pts, fill=INK, width=3):
        self.d.line(pts, fill=fill, width=width)

    def dashed(self, p0, p1, fill=GRAY, width=3, dash=18, gap=12):
        x0, y0 = p0
        x1, y1 = p1
        L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        if L == 0:
            return
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        t = 0.0
        while t < L:
            e = min(t + dash, L)
            self.d.line([(x0 + ux * t, y0 + uy * t), (x0 + ux * e, y0 + uy * e)], fill=fill, width=width)
            t = e + gap

    def arrow(self, p0, p1, fill=INK, width=3, head=22):
        import math
        x0, y0 = p0
        x1, y1 = p1
        a = math.atan2(y1 - y0, x1 - x0)
        bx, by = x1 - head * math.cos(a), y1 - head * math.sin(a)
        self.d.line([(x0, y0), (bx, by)], fill=fill, width=width)
        left = (bx + head * 0.55 * math.sin(a), by - head * 0.55 * math.cos(a))
        right = (bx - head * 0.55 * math.sin(a), by + head * 0.55 * math.cos(a))
        self.d.polygon([(x1, y1), left, right], fill=fill)

    def circle(self, cx, cy, r, fill=None, outline=INK, width=3):
        self.d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=outline, width=width)

    def cross(self, cx, cy, s=26, fill=ORANGE, width=7):
        self.d.line([(cx - s, cy - s), (cx + s, cy + s)], fill=fill, width=width)
        self.d.line([(cx - s, cy + s), (cx + s, cy - s)], fill=fill, width=width)

    def panel(self, xy, letter, size=60):
        self.text(xy, letter, size=size, bold=True, anchor="lm")

    def save(self, name):
        out = FIGDIR / name
        self.im.save(out, "PNG")
        print("wrote", out, self.im.size)


def chromosome(c, x0, x1, y, h=46, fill="#D9D9D9", outline=DGRAY, width=3):
    """Flat chromosome bar with rounded ends."""
    c.d.rounded_rectangle([x0, y - h / 2, x1, y + h / 2], radius=h / 2, fill=fill, outline=outline, width=width)


def repeats(c, x0, y, n, unit=34, h=64, fill=BLUE, gap=5, outline=None):
    """Draw n tandem repeat units starting at x0; return end x."""
    x = x0
    for _ in range(n):
        c.d.rectangle([x, y - h / 2, x + unit, y + h / 2], fill=fill, outline=outline or fill, width=2)
        x += unit + gap
    return x - gap


CJK = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"


def text_mixed(c, xy, s, size=40, fill=INK, anchor="mm"):
    """Draw a string that mixes Latin (DejaVu Sans) and CJK (Noto Sans CJK SC)."""
    import re
    parts = re.split(r"([\u3000-\u9fff\uff00-\uffef]+)", s)
    f_lat = c.font(size)
    try:
        f_cjk = ImageFont.truetype(CJK, size)
    except Exception:
        f_cjk = f_lat
    widths = [c.d.textlength(p, font=(f_cjk if re.search(r"[\u3000-\u9fff]", p) else f_lat)) for p in parts]
    total = sum(widths)
    x, y = xy
    if anchor[0] == "m":
        x -= total / 2
    for p, w, f in zip(parts, widths, [f_cjk if re.search(r"[\u3000-\u9fff]", p) else f_lat for p in parts]):
        c.d.text((x, y), p, font=f, fill=fill, anchor="l" + anchor[1])
        x += w
