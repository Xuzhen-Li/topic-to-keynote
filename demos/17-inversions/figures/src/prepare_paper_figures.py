"""Place open-licence paper figures for demos/17-inversions as figures/slideNN.png.

Each paper figure is kept unmodified and only scaled (LANCZOS) and centred on a
white 1600 x 1600 canvas, so the file matches the 1:1 photo slot.
Zhou 2019 Fig. 5 is cropped from the bioRxiv preprint page (CC BY-NC-ND 4.0),
not from the subscription published article.
Sources and licences are recorded in ../materials.md.
"""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
FIG = HERE.parent
WORK = Path("/workspace/t2k-gate3-work")

SOURCES = {
    "slide03.png": WORK / "zhou2019_fig5_preprint.png",          # Zhou 2019 preprint Fig. 5, CC BY-NC-ND 4.0
    "slide04.png": WORK / "oa" / "tattini_repo.png",             # Tattini 2015 Fig. 1, CC BY 4.0
    "slide07.png": Path("/workspace/t2k-realfigs/liu2024_fig1.png"),  # Liu 2024 Fig. 1, CC BY-NC-ND 4.0
    "slide11.png": WORK / "oa" / "msaf190f9.jpg",                # Ignatieva 2025 Fig. 9, CC BY 4.0
}


def crop_zhou():
    page = WORK / "zhou300-42.png"  # pdftoppm -r 300 -f 42 -l 42 of zhou2019_v2_preprint_b.pdf
    im = Image.open(page).convert("RGB")
    im.crop((340, 470, 2200, 2560)).save(WORK / "zhou2019_fig5_preprint.png")


def square(src, dst, size=1600, margin=30):
    im = Image.open(src)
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
    crop_zhou()
    for name, src in SOURCES.items():
        square(src, FIG / name)
