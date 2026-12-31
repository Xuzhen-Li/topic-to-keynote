import contextlib
import io
import json
import struct
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_keynote as b

Q = chr(96)

def deck(header="## Slide 1 - Test slide", meta="", title="Test slide"):
    return (
        f"{header}\n\n{meta}\n### Title\n{title}\n\n"
        "### Subtitle\nA framing line\n\n"
        "### Key Bullets\n- First point\n- Second point\n\n"
        "### Footer\nSource note\n\n"
        "### Speaker Notes\n讲稿内容。\n"
    )

class BuildKeynoteTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.path = self.dir / "deck.md"

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, text):
        self.path.write_text(text, encoding="utf-8")

    def image(self, name="slide01.png", w=2688, h=1512):
        folder = self.dir / "figures"
        folder.mkdir(exist_ok=True)
        p = folder / name
        # The builder reads only the PNG signature and IHDR dimensions.
        p.write_bytes(b"\x89PNG\r\n\x1a\n" + b"\x00\x00\x00\rIHDR" + struct.pack(">II", w, h))
        return p

    def check(self, **kw):
        return b.check_deck(self.path, b.parse_deck_md(self.path), **kw)

    def run_cli(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = b.main([str(self.path), *args])
        return code, out.getvalue()

    def test_existing_demos_and_default_layout(self):
        for name in ("31-str", "17-inversions"):
            p = ROOT / "demos" / name / "deck.md"
            slides = b.parse_deck_md(p)
            errors, _ = b.check_deck(p, slides, require_figures=True)
            self.assertEqual(errors, [])
            self.assertEqual(slides[0].master, "Title & Bullets")
            fig = b.resolve_figure_path(slides[0], p, None)
            self.assertEqual(b.planned_figure_frame("full16", fig, 1)["y"], 290.0)
            fig2 = b.resolve_figure_path(slides[1], p, None)
            self.assertEqual(slides[1].master, "Title Only")
            self.assertEqual(b.planned_figure_frame("full16", fig2, 2)["y"], 268.0)

    def test_optional_blank_layout(self):
        self.image()
        self.write(deck(meta="- **Master:** Blank"))
        code, out = self.run_cli("--dry-run")
        self.assertEqual(code, 0)
        self.assertIn("figure only", out)
        self.assertIn("1578.7x888.0", out)
        self.assertIn("title + subtitle + bullets", out)

    def test_duplicate_and_malformed_headings(self):
        self.write(deck() + "\n" + deck())
        errors, _ = self.check()
        self.assertTrue(any("duplicate slide number" in e for e in errors))
        self.write(deck() + "\n" + deck(header="## Slide 2 — Bad separator"))
        errors, _ = self.check()
        self.assertTrue(any("unrecognized slide heading" in e for e in errors))

    def test_following_section_is_not_speaker_notes(self):
        self.write(deck() + "\n## Appendix\nNot part of the slide.\n")
        self.assertEqual(b.parse_deck_md(self.path)[0].speaker_notes, "讲稿内容。")

    def test_quoted_source_and_missing_source(self):
        self.image()
        self.write(deck(meta=f"- **Figure Source:** {Q}figures/slide01.png{Q} (generated schematic)"))
        self.assertEqual(b.parse_deck_md(self.path)[0].figure_source, "figures/slide01.png")
        self.write(deck(meta=f"- **Figure Source:** {Q}figures/missing.png{Q}"))
        errors, _ = self.check()
        self.assertTrue(any("using slide01.png instead" in e for e in errors))

    def test_pending_figure_allowed_until_required(self):
        self.write(deck(meta="- **Figure Slot:** 16:9"))
        errors, warnings = self.check()
        self.assertEqual(errors, [])
        self.assertTrue(any("declared figure is missing" in w for w in warnings))
        errors, _ = self.check(require_figures=True)
        self.assertTrue(any("declared figure is missing" in e for e in errors))

    def test_ratio_mismatch(self):
        self.image(w=1600, h=1600)
        self.write(deck(meta="- **Figure Slot:** 16:9"))
        errors, warnings = self.check()
        self.assertEqual(errors, [])
        self.assertTrue(any("resolves as 'square'" in w for w in warnings))
        errors, _ = self.check(require_figures=True)
        self.assertTrue(errors)

    def test_manifest_detects_changed_deck_and_figure(self):
        self.image()
        self.write(deck())
        code, out = self.run_cli("--manifest")
        self.assertEqual(code, 0)
        json.loads(out)
        md = self.dir / "render_qa.md"
        fence = Q * 3
        md.write_text(f"# Review\n\n{fence}json delivery-manifest\n{out}{fence}\n", encoding="utf-8")
        self.assertEqual(self.run_cli("--verify-manifest", str(md))[0], 0)
        self.write(deck(title="Changed title"))
        self.image(w=1920, h=1080)
        code, out = self.run_cli("--verify-manifest", str(md))
        self.assertEqual(code, 1)
        self.assertIn("deck.md: SHA-256 changed", out)
        self.assertIn("figures/slide01.png: SHA-256 changed", out)

if __name__ == "__main__":
    unittest.main()
