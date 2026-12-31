"""Place open-licence paper figures for demos/31-str as figures/slideNN.png.

Each paper figure is scaled (LANCZOS) and centred on a white 1600 x 1600 canvas,
so the file matches the 1:1 photo slot. Slide 5 uses only panel B of Cipriani 2008
Fig. 2; the crop does not change the content of that panel.
Slide 9 is now an original schematic, drawn by slide09.py.
Sources and licences are recorded in ../materials.md.
"""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
FIG = HERE.parent

SOURCES = {
    # slide: (source path, note)
    "slide05.png": "/workspace/t2k-gate3-work/oa/1471-2229-8-127-2.jpg",   # Cipriani 2008 Fig. 2, CC BY
    "slide06.png": "/workspace/t2k-realfigs/zhang2025_fig2.png",           # Zhang 2025 Fig. 2, CC BY-NC-ND 4.0
}


# Crop boxes in source pixels: slide 5 = Cipriani 2008 Fig. 2B (SSR VVS2).
CROPS = {
    "slide05.png": (8, 226, 586, 440),
}


def square(src, dst, size=1600, margin=30):
    im = Image.open(src)
    if Path(dst).name in CROPS:
        im = im.crop(CROPS[Path(dst).name])
    if im.mode != "RGB":
        im = im.convert("RGBA")
        bg = Image.new("RGBA", im.size, "white")
        bg.alpha_composite(im)
        im = bg.convert("RGB")
    mw = size - 2 * margin
    s = min(mw / im.width, mw / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.Resampling.LANCZOS)
    c = Image.new("RGB", (size, size), "white")
    c.paste(im, ((size - im.width) // 2, (size - im.height) // 2))
    c.save(dst)
    print("wrote", dst)


if __name__ == "__main__":
    for name, src in SOURCES.items():
        square(src, FIG / name)
