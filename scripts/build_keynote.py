#!/usr/bin/env python3
"""Build an Apple Keynote (Classic White) deck and PDF from a topic-to-keynote deck.md.

Pure Python 3 standard library. Runs in two modes:
  1. --check : cross-platform validation (no Keynote required).
  1b. --dry-run : print the per-slide layout plan (master, figure box, notes) without Keynote.
  2. build   : macOS only, drives Keynote Creator Studio / Keynote via JXA (osascript).

Create-only safety: never overwrites an existing .key or .pdf output file.
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime
import hashlib
import json
import os
import platform
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Optional, Tuple


CLASSIC_WHITE_MASTERS = [
    "Title",
    "Title & Photo",
    "Title & Photo Alt",
    "Title & Bullets",
    "Bullets",
    "Title, Bullets & Photo",
    "Title, Bullets & Live Video Small",
    "Title, Bullets & Live Video Large",
    "Section",
    "Title Only",
    "Agenda",
    "Statement",
    "Big Fact",
    "Quote",
    "Photo - 3 Up",
    "Photo",
    "Blank",
]

MASTER_ALIASES = {
    "title + bullets": "Title & Bullets",
    "title and bullets": "Title & Bullets",
    "title, bullets and photo": "Title, Bullets & Photo",
    "title + photo": "Title & Photo",
    "title and photo": "Title & Photo",
    "photo 3 up": "Photo - 3 Up",
}

NON_BULLET_MASTERS = {
    "Title",
    "Title & Photo",
    "Title & Photo Alt",
    "Section",
    "Title Only",
    "Statement",
    "Big Fact",
    "Quote",
    "Photo - 3 Up",
    "Photo",
    "Blank",
}

PLACEHOLDER_BULLET_RE = re.compile(r"^no bullets on .+ master$", re.IGNORECASE)

IDENTIFIER_PATTERNS = {
    "DOI": re.compile(r"\b10\.\d{4,9}/[A-Za-z0-9._;()/:-]+"),
    "BioProject": re.compile(r"\bPRJ(?:NA|EB|DB)\d+\b"),
    "Assembly": re.compile(r"\bGC[FA]_\d+\.\d+\b"),
    "GEO": re.compile(r"\bGSE\d+\b"),
    "PMID": re.compile(r"\bPMID[:\s]*\d+\b", re.IGNORECASE),
    "Pending": re.compile(r"\[待确认\]"),
}


@dataclasses.dataclass
class Slide:
    index: int
    master: str = ""
    figure_slot: str = ""
    figure_source: str = ""
    figure_kind: str = ""
    explicit_master: bool = False
    title: str = ""
    subtitle: str = ""
    bullets: List[str] = dataclasses.field(default_factory=list)
    footer: str = ""
    speaker_notes: str = ""
    raw_lines: List[str] = dataclasses.field(default_factory=list)



IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".pdf")


def _first_existing(paths: List[Path]) -> Optional[Path]:
    for c in paths:
        if c.is_file():
            return c.resolve()
    return None


def resolve_figure(slide: Slide, deck_path: Path, figures_dir: Optional[Path]) -> Tuple[Optional[Path], str]:
    """Return (path, kind). kind is 'tall' (3:4), 'wide' (3:1), 'square' (1:1), 'full16' (16:9), or ''.

    Lookup order:
      1. Explicit Figure Source, if the file exists. Kind comes from a _tall/_wide suffix, else 'square'.
      2. figures/slideNN_tall.*  -> right vertical 3:4
      3. figures/slideNN_wide.*  -> bottom horizontal 3:1
      4. figures/slideNN.*       -> native square photo 1:1
    If Figure Slot names a slot, prefer the matching variant when that file exists.
    """
    search_dir = figures_dir or (deck_path.parent / "figures")
    if slide.figure_source:
        p = Path(slide.figure_source)
        cands = [p if p.is_absolute() else deck_path.parent / p]
        if figures_dir:
            cands.append(figures_dir / p.name)
        hit = _first_existing(cands)
        if hit:
            stem = hit.stem.lower()
            if stem.endswith("_tall"):
                return hit, "tall"
            if stem.endswith("_wide"):
                return hit, "wide"
            return hit, classify_plain_figure(hit)

    def variants(suffix: str) -> List[Path]:
        out: List[Path] = []
        for stem in (f"slide{slide.index:02d}{suffix}", f"slide{slide.index}{suffix}"):
            for ext in IMAGE_EXTS:
                out.append(search_dir / f"{stem}{ext}")
        return out

    tall = _first_existing(variants("_tall"))
    wide = _first_existing(variants("_wide"))
    square = _first_existing(variants(""))

    slot = slide.figure_slot.lower()
    if ("right vertical" in slot or "3:4" in slot) and tall:
        return tall, "tall"
    if ("bottom horizontal" in slot or "3:1" in slot) and wide:
        return wide, "wide"
    if tall:
        return tall, "tall"
    if wide:
        return wide, "wide"
    if square:
        return square, classify_plain_figure(square)
    return None, ""


# A plain figures/slideNN.* file is 'full16' when its pixel aspect ratio is close to 16:9
# (for example 2688 x 1512 Gemini infographics) and 'square' otherwise.
FULL16_RATIO = 16.0 / 9.0
FULL16_TOLERANCE = 0.06


def classify_plain_figure(path: Path) -> str:
    size = image_pixel_size(path)
    if size and size[1] > 0:
        ratio = size[0] / size[1]
        if abs(ratio - FULL16_RATIO) <= FULL16_TOLERANCE:
            return "full16"
    return "square"


def resolve_figure_path(slide: Slide, deck_path: Path, figures_dir: Optional[Path]) -> Optional[Path]:
    return resolve_figure(slide, deck_path, figures_dir)[0]


def image_pixel_size(path: Path) -> Optional[Tuple[int, int]]:
    """Read PNG or JPEG pixel size with the standard library. None if unknown."""
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        w, h = struct.unpack(">II", data[16:24])
        return int(w), int(h)
    if data[:2] == b"\xff\xd8":
        i = 2
        n = len(data)
        while i + 9 < n:
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
                i += 2
                continue
            if i + 4 > n:
                break
            seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                if i + 9 <= n:
                    h, w = struct.unpack(">HH", data[i + 5 : i + 9])
                    return int(w), int(h)
                break
            i += 2 + seg_len
    return None


def fit_in_box(img_w: float, img_h: float, box_x: float, box_y: float, box_w: float, box_h: float) -> Tuple[float, float, float, float]:
    """Scale proportionally to fit inside the box and center the result."""
    if img_w <= 0 or img_h <= 0:
        return box_x, box_y, box_w, box_h
    scale = min(box_w / img_w, box_h / img_h)
    w = img_w * scale
    h = img_h * scale
    x = box_x + (box_w - w) / 2.0
    y = box_y + (box_h - h) / 2.0
    return round(x, 1), round(y, 1), round(w, 1), round(h, 1)


# Regions inside the 96 px margins on a 1920 x 1080 canvas.
RIGHT_VERTICAL_BOX = (960.0, 120.0, 864.0, 864.0)      # x 960..1824
BOTTOM_HORIZONTAL_BOX = (96.0, 600.0, 1728.0, 384.0)   # below body, down to y=984
NATIVE_PHOTO_BOX = (960.0, 100.0, 860.0, 880.0)
# 16:9 full-figure slides. Content slides use Title Only: the native title stays at the top
# and the figure fills the area below it. The cover uses Title & Bullets so the title and
# subtitle stay at the top; its bullets are cleared from the canvas and moved to notes.
# Title Only shows its subtitle under the title (subtitle text ends near y 249), so the
# figure starts at y 268, below the subtitle. Starting at y 200 covered the subtitle.
FULL16_CONTENT_BOX = (96.0, 268.0, 1728.0, 716.0)   # x 96..1824, y 268..984
FULL16_COVER_BOX = (96.0, 290.0, 1728.0, 694.0)     # x 96..1824, y 290..984, below the subtitle
# Optional figure-only layout: the author explicitly selects Blank and the image carries its
# own title. All four safe margins are 96 px; the native slide text moves to presenter notes.
FULL16_BLANK_BOX = (96.0, 96.0, 1728.0, 888.0)


def planned_figure_frame(kind: str, path: Optional[Path], slide_index: int = 0, master: str = "") -> Optional[Dict[str, float]]:
    if path and kind == "full16":
        if master == "Blank":
            box = FULL16_BLANK_BOX
        else:
            box = FULL16_COVER_BOX if slide_index == 1 else FULL16_CONTENT_BOX
        size = image_pixel_size(path)
        iw, ih = size if size else (16.0, 9.0)
        x, y, w, h = fit_in_box(float(iw), float(ih), *box)
        return {"x": x, "y": y, "width": w, "height": h}
    if not path or kind not in ("tall", "wide"):
        return None
    box = RIGHT_VERTICAL_BOX if kind == "tall" else BOTTOM_HORIZONTAL_BOX
    size = image_pixel_size(path)
    if size:
        iw, ih = size
    else:
        iw, ih = (3.0, 4.0) if kind == "tall" else (3.0, 1.0)
    x, y, w, h = fit_in_box(float(iw), float(ih), *box)
    return {"x": x, "y": y, "width": w, "height": h}



def photo_fallback_frame(path: Optional[Path]) -> Dict[str, float]:
    """Right-side image starting at y=260, width 860 when it fits, scaled proportionally."""
    slot_x, slot_y, slot_w, slot_h = 960.0, 260.0, 860.0, 724.0  # down to y=984
    size = image_pixel_size(path) if path else None
    iw, ih = size if size else (1.0, 1.0)
    # Prefer width 860. If that makes the image taller than the slot, scale to the slot height.
    w = slot_w
    h = slot_w * (float(ih) / float(iw)) if iw else slot_w
    if h > slot_h:
        scale = slot_h / h
        w = w * scale
        h = slot_h
    x = slot_x + (slot_w - w) / 2.0
    y = slot_y
    return {"x": round(x, 1), "y": round(y, 1), "width": round(w, 1), "height": round(h, 1)}


def infer_or_normalize_master(name: str, slide_index: int, figure_kind: str) -> str:
    cleaned = name.strip().strip(chr(96)).strip()
    if cleaned:
        low = cleaned.lower()
        if low in MASTER_ALIASES:
            cleaned = MASTER_ALIASES[low]
        else:
            for m in CLASSIC_WHITE_MASTERS:
                if m.lower() == low:
                    cleaned = m
                    break
    # A 16:9 figure carries its own title, so the slide keeps only the native master title.
    # Cover: Title & Bullets (title + subtitle on top, bullets moved to notes).
    # Other slides: Title Only (subtitle and bullets moved to notes).
    if figure_kind == "full16":
        if slide_index == 1:
            if not cleaned or cleaned in ("Title", "Title & Bullets", "Title, Bullets & Photo"):
                return "Title & Bullets"
            return cleaned
        if not cleaned or cleaned in ("Title & Bullets", "Title, Bullets & Photo", "Bullets", "Title Only"):
            return "Title Only"
        return cleaned
    if slide_index == 1 and (not cleaned or cleaned == "Title"):
        return "Title"
    # A square figure goes to the photo master, unless the author chose a
    # non-bullet master (Section, Statement, ...). Wide/tall figures stay on Title & Bullets.
    if figure_kind == "square" and slide_index != 1:
        if not cleaned or cleaned in ("Title & Bullets", "Title, Bullets & Photo", "Bullets"):
            return "Title, Bullets & Photo"
    if figure_kind in ("tall", "wide") and slide_index != 1:
        if not cleaned or cleaned in ("Title, Bullets & Photo", "Bullets"):
            return "Title & Bullets"
    if cleaned:
        return cleaned
    if slide_index == 1:
        return "Title"
    return "Title & Bullets"


def parse_deck_md(path: Path, figures_dir: Optional[Path] = None) -> List[Slide]:
    """Parse both Format A (bold labels + inline slide title, optional Master/Figure Slot)
    and Format B (### subheadings + explicit Master/Figure Slot).
    """
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()

    slide_header_re = re.compile(r"^##\s+Slide\s+(\d+)(?:\s*[-:]\s*(.*))?$", re.IGNORECASE)
    meta_re = re.compile(r"^-\s+\*\*(Master|Figure Slot|Figure Source):\*\*\s*(.+)$", re.IGNORECASE)
    bold_field_re = re.compile(
        r"^\*\*(Title|Subtitle|Key Bullets|Footer(?:\s*/\s*Boundary)?|Speaker Notes):\*\*\s*(.*)$",
        re.IGNORECASE,
    )
    h3_field_re = re.compile(
        r"^###\s+(Title|Subtitle|Key Bullets|Footer(?:\s*/\s*Boundary)?|Speaker Notes)\s*$",
        re.IGNORECASE,
    )

    chunks: List[Tuple[int, str, List[str]]] = []
    cur_idx: Optional[int] = None
    cur_inline_title = ""
    cur_lines: List[str] = []

    for line in lines:
        m = slide_header_re.match(line.strip())
        if m:
            if cur_idx is not None:
                chunks.append((cur_idx, cur_inline_title, cur_lines))
            cur_idx = int(m.group(1))
            cur_inline_title = (m.group(2) or "").strip()
            cur_lines = []
        elif cur_idx is not None and re.match(r"^##\s+", line.strip()):
            # A new level-2 section ends the previous slide. Malformed slide headings
            # are reported by structural_checks(); other sections are not slide text.
            chunks.append((cur_idx, cur_inline_title, cur_lines))
            cur_idx = None
        elif cur_idx is not None:
            if line.strip() == "---":
                continue
            cur_lines.append(line)

    if cur_idx is not None:
        chunks.append((cur_idx, cur_inline_title, cur_lines))

    slides: List[Slide] = []
    for idx, inline_title, s_lines in chunks:
        slide = Slide(index=idx, title=inline_title, raw_lines=list(s_lines))
        active_field: Optional[str] = None
        buf: Dict[str, List[str]] = {
            "title": [],
            "subtitle": [],
            "bullets": [],
            "footer": [],
            "notes": [],
        }

        def field_key(raw_name: str) -> str:
            low = raw_name.strip().lower()
            if low.startswith("title"):
                return "title"
            if low.startswith("subtitle"):
                return "subtitle"
            if low.startswith("key bullets"):
                return "bullets"
            if low.startswith("footer"):
                return "footer"
            return "notes"

        for raw_line in s_lines:
            stripped = raw_line.strip()
            if not stripped:
                continue

            mm = meta_re.match(stripped)
            if mm and active_field is None:
                m_key = mm.group(1).strip().lower()
                m_val = mm.group(2).strip()
                if m_key == "master":
                    slide.master = m_val
                elif m_key == "figure slot":
                    slide.figure_slot = "" if m_val.lower() == "none" else m_val
                elif m_key == "figure source":
                    quoted = re.match(r"^`([^`]+)`(?:\s.*)?$", m_val)
                    value = quoted.group(1).strip() if quoted else m_val.strip(chr(96))
                    slide.figure_source = "" if value.lower() == "none" else value
                continue

            mh = h3_field_re.match(stripped)
            if mh:
                active_field = field_key(mh.group(1))
                continue

            mb = bold_field_re.match(stripped)
            if mb:
                active_field = field_key(mb.group(1))
                rest = mb.group(2).strip()
                if rest:
                    buf[active_field].append(rest)
                continue

            if active_field == "bullets":
                if stripped.startswith("- ") or stripped.startswith("* "):
                    item = stripped[2:].strip()
                    if not PLACEHOLDER_BULLET_RE.match(item):
                        buf["bullets"].append(item)
                else:
                    if buf["bullets"]:
                        buf["bullets"][-1] += " " + stripped
                    elif not PLACEHOLDER_BULLET_RE.match(stripped):
                        buf["bullets"].append(stripped)
            elif active_field is not None:
                buf[active_field].append(stripped)

        if buf["title"]:
            slide.title = " ".join(buf["title"]).strip()
        slide.subtitle = " ".join(buf["subtitle"]).strip()
        slide.bullets = buf["bullets"]
        slide.footer = " ".join(buf["footer"]).strip()
        slide.speaker_notes = "\n".join(buf["notes"]).strip()

        slide.explicit_master = bool(slide.master.strip())
        _, fig_kind = resolve_figure(slide, path, figures_dir)
        slide.figure_kind = fig_kind
        slide.master = infer_or_normalize_master(slide.master, idx, fig_kind)
        slides.append(slide)

    return slides


def extract_identifiers(text: str) -> Dict[str, List[str]]:
    found: Dict[str, List[str]] = {}
    for label, pat in IDENTIFIER_PATTERNS.items():
        hits = sorted({m.group(0).rstrip(".,;)]") for m in pat.finditer(text)})
        found[label] = hits
    return found


AI_FILLER_RE = re.compile(
    r"\b(?:leverag(?:e|es|ed|ing)|empowers?|empowering|seamless(?:ly)?|robust|"
    r"comprehensive|cutting-edge|unlock(?:s|ed|ing)?|streamlin(?:e|es|ed|ing)|"
    r"one-stop|effortlessly|paradigm shift)\b",
    re.IGNORECASE,
)
META_RE = re.compile(
    r"\b(?:this talk|this presentation|in this presentation|worked demo|nothing invented)\b"
    r"|^(?:今天汇报|本次汇报|本报告)",
    re.IGNORECASE,
)


def structural_checks(deck_path: Path) -> List[str]:
    errors: List[str] = []
    valid = re.compile(r"^##\s+Slide\s+(\d+)(?:\s*[-:]\s*(.*))?$", re.IGNORECASE)
    for n, line in enumerate(deck_path.read_text(encoding="utf-8").splitlines(), start=1):
        s = line.strip()
        if re.match(r"^#{1,6}\s*Slide\b", s, re.IGNORECASE) and not valid.match(s):
            errors.append(
                f"Line {n}: unrecognized slide heading {s!r}; use '## Slide N - Title' or '## Slide N'"
            )
    return errors


def check_deck(
    deck_path: Path,
    slides: List[Slide],
    min_bullets: int = 2,
    max_bullets: int = 4,
    max_bullet_chars: int = 110,
    figures_dir: Optional[Path] = None,
    require_figures: bool = False,
) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []

    errors.extend(structural_checks(deck_path))
    if not slides:
        errors.append("No '## Slide N' sections found.")
        return errors, warnings

    seen: Dict[int, int] = {}
    for position, s in enumerate(slides, start=1):
        tag = f"Slide {s.index:02d}"
        if s.index in seen:
            errors.append(f"{tag}: duplicate slide number (positions {seen[s.index]} and {position})")
        else:
            seen[s.index] = position
        if s.index != position:
            warnings.append(
                f"{tag}: slide is at position {position}; number slides consecutively from 1"
            )

        fig, kind = resolve_figure(s, deck_path, figures_dir)
        if s.figure_source:
            src = Path(s.figure_source)
            candidates = [src if src.is_absolute() else deck_path.parent / src]
            if figures_dir:
                candidates.append(figures_dir / src.name)
            if not any(c.is_file() for c in candidates):
                fallback = f"; using {fig.name} instead" if fig else ""
                msg = f"{tag}: Figure Source not found: {s.figure_source}{fallback}"
                (errors if require_figures or fig else warnings).append(msg)
        if not fig and (s.figure_slot or s.figure_source):
            msg = f"{tag}: declared figure is missing"
            (errors if require_figures else warnings).append(msg)
        if fig:
            declared = s.figure_slot.lower()
            expected = ""
            if "16:9" in declared:
                expected = "full16"
            elif "3:4" in declared:
                expected = "tall"
            elif "3:1" in declared:
                expected = "wide"
            elif "1:1" in declared:
                expected = "square"
            if expected and kind != expected:
                errors_target = errors if require_figures else warnings
                errors_target.append(
                    f"{tag}: Figure Slot declares '{s.figure_slot}', but {fig.name} resolves as '{kind}'"
                )
            if fig.suffix.lower() in (".png", ".jpg", ".jpeg"):
                size = image_pixel_size(fig)
                if not size or size[0] <= 0 or size[1] <= 0:
                    errors.append(f"{tag}: cannot read raster image dimensions: {fig.name}")
                elif kind == "full16" and size[0] < 1280:
                    warnings.append(
                        f"{tag}: {fig.name} is only {size[0]} px wide; use a higher-resolution 16:9 image"
                    )
            if s.master == "Title":
                warnings.append(f"{tag}: Title master does not place {fig.name}")
        elif s.master == "Blank" and s.explicit_master:
            msg = f"{tag}: Blank master selected but no figure was found"
            (errors if require_figures else warnings).append(msg)

        if s.title and not re.search(r"[\u3400-\u9fff]", s.title):
            words = len(s.title.split())
            if words > 10:
                warnings.append(f"{tag}: title has {words} words (maximum 10)")
        if s.master == "Title, Bullets & Photo" and fig:
            # Observed in the demo renders: the 768 px left column usually wraps
            # English titles longer than about 36 characters.
            if len(s.title) > 36 and not re.search(r"[\u3400-\u9fff]", s.title):
                warnings.append(
                    f"{tag}: title has {len(s.title)} characters; above 36 it may wrap in the left column "
                    "of Title, Bullets & Photo"
                )

        visible = [s.title, s.subtitle, *s.bullets, s.footer]
        all_text = "\n".join([*visible, s.speaker_notes])
        filler = sorted({m.group(0).lower() for m in AI_FILLER_RE.finditer(all_text)})
        if filler:
            warnings.append(f"{tag}: wording to review for AI filler: {', '.join(filler)}")
        meta = sorted({m.group(0) for value in [*visible, s.speaker_notes] for m in META_RE.finditer(value)})
        if meta:
            warnings.append(f"{tag}: meta wording to review: {', '.join(meta)}")
        if "[待确认]" in all_text:
            warnings.append(f"{tag}: contains unverified content marked [待确认]")
        if s.master not in CLASSIC_WHITE_MASTERS:
            errors.append(f"{tag}: unknown Classic White master '{s.master}'")
        if not s.title:
            errors.append(f"{tag}: missing Title")
        if not s.subtitle:
            warnings.append(f"{tag}: missing Subtitle")
        else:
            first_letter = next((ch for ch in s.subtitle if ch.isalpha()), "")
            if first_letter and first_letter.islower():
                warnings.append(f"{tag}: subtitle starts with a lowercase letter ({s.subtitle[:40]})")
        if not s.footer:
            warnings.append(f"{tag}: missing Footer")
        if not s.speaker_notes:
            errors.append(f"{tag}: missing Speaker Notes")

        if s.master not in NON_BULLET_MASTERS:
            n_b = len(s.bullets)
            if n_b < min_bullets or n_b > max_bullets:
                warnings.append(
                    f"{tag} ({s.master}): {n_b} bullets (recommended {min_bullets}-{max_bullets})"
                )
        for bi, b in enumerate(s.bullets, start=1):
            if len(b) > max_bullet_chars:
                warnings.append(
                    f"{tag} bullet {bi}: {len(b)} chars > {max_bullet_chars} ({b[:55]}...)"
                )

        for field_name, val in [
            ("Title", s.title),
            ("Subtitle", s.subtitle),
            ("Footer", s.footer),
            ("Figure Slot", s.figure_slot),
            ("Speaker Notes", s.speaker_notes),
        ]:
            if "—" in val:
                errors.append(f"{tag} {field_name}: forbidden em dash (—) found")
            if "->" in val:
                warnings.append(f"{tag} {field_name}: ASCII arrow (->) found")
        for bi, b in enumerate(s.bullets, start=1):
            if "—" in b:
                errors.append(f"{tag} bullet {bi}: forbidden em dash (—) found")
            if "->" in b:
                warnings.append(f"{tag} bullet {bi}: ASCII arrow (->) found")

    return errors, warnings


def classify_figure_slot(slide: Slide) -> str:
    if slide.figure_kind == "full16":
        return "full_16x9"
    if slide.figure_kind == "tall":
        return "right_vertical"
    if slide.figure_kind == "wide":
        return "bottom_horizontal"
    if slide.figure_kind == "square":
        return "native_photo"
    low = slide.figure_slot.lower()
    if "right vertical" in low or "3:4" in low:
        return "right_vertical"
    if "bottom horizontal" in low or "3:1" in low:
        return "bottom_horizontal"
    if "full canvas" in low or "16:9" in low or slide.master in ("Blank", "Title Only"):
        return "full_canvas"
    if slide.master in ("Title, Bullets & Photo", "Photo", "Title & Photo", "Title & Photo Alt"):
        return "native_photo"
    return "native_photo"


def unique_output_pair(out_arg: Path, deck_path: Path) -> Tuple[Path, Path]:
    """Return create-only (.key, .pdf) paths; append timestamp if either exists."""
    if out_arg.suffix.lower() == ".key":
        out_dir = out_arg.parent
        base_name = out_arg.stem
    else:
        out_dir = out_arg
        parent_slug = deck_path.parent.name if deck_path.stem.startswith("deck") else deck_path.stem
        base_name = re.sub(r"[^A-Za-z0-9._-]+", "_", parent_slug).strip("_") or "deck"

    out_dir.mkdir(parents=True, exist_ok=True)
    key_path = out_dir / f"{base_name}.key"
    pdf_path = out_dir / f"{base_name}.pdf"

    if key_path.exists() or pdf_path.exists():
        stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        key_path = out_dir / f"{base_name}_{stamp}.key"
        pdf_path = out_dir / f"{base_name}_{stamp}.pdf"
        n = 2
        while key_path.exists() or pdf_path.exists():
            key_path = out_dir / f"{base_name}_{stamp}_{n}.key"
            pdf_path = out_dir / f"{base_name}_{stamp}_{n}.pdf"
            n += 1

    return key_path.resolve(), pdf_path.resolve()


def detect_keynote_app(override: Optional[str] = None) -> str:
    if override:
        return override
    for app_path, app_name in [
        ("/Applications/Keynote Creator Studio.app", "Keynote Creator Studio"),
        ("/Applications/Keynote.app", "Keynote"),
    ]:
        if os.path.exists(app_path):
            return app_name
    return "Keynote"


JXA_DRIVER = r"""
ObjC.import("Foundation");

function run(argv) {
  if (argv.length < 1) {
    throw new Error("Usage: osascript -l JavaScript driver.js <payload.json>");
  }
  const nsStr = $.NSString.stringWithContentsOfFileEncodingError(
    argv[0], $.NSUTF8StringEncoding, null
  );
  const spec = JSON.parse(ObjC.unwrap(nsStr));

  let app = null;
  const appCandidates = spec.appCandidates || ["Keynote Creator Studio", "Keynote"];
  for (const name of appCandidates) {
    try {
      const candidate = Application(name);
      candidate.includeStandardAdditions = true;
      candidate.themes();
      app = candidate;
      break;
    } catch (e) {}
  }
  if (!app) {
    throw new Error("Could not connect to Keynote (" + appCandidates.join(", ") + ")");
  }
  app.activate();

  const themes = app.themes();
  let targetTheme = null;
  for (let i = 0; i < themes.length; i++) {
    const tName = themes[i].name();
    if (tName === spec.theme || tName.toLowerCase() === spec.theme.toLowerCase()) {
      targetTheme = themes[i];
      break;
    }
  }
  if (!targetTheme) {
    throw new Error("Theme not found in Keynote: " + spec.theme);
  }

  const doc = app.Document({
    documentTheme: targetTheme,
    width: 1920,
    height: 1080
  });
  app.documents.push(doc);

  function getLayouts(d) {
    try {
      const ms = d.masterSlides();
      if (ms && ms.length > 0) return ms;
    } catch (e) {}
    try {
      const sl = d.slideLayouts();
      if (sl && sl.length > 0) return sl;
    } catch (e) {}
    return [];
  }

  const layouts = getLayouts(doc);
  function findLayout(name) {
    for (let i = 0; i < layouts.length; i++) {
      if (layouts[i].name() === name) return layouts[i];
    }
    const low = name.toLowerCase();
    for (let i = 0; i < layouts.length; i++) {
      if (layouts[i].name().toLowerCase() === low) return layouts[i];
    }
    throw new Error("Classic White master not found: " + name);
  }

  function applyLayout(slide, layout) {
    if (!layout) return;
    try { slide.baseSlide = layout; return; } catch (e) {}
    try { slide.baseLayout = layout; } catch (e) {}
  }

  function sameItem(a, b) {
    if (!a || !b) return false;
    try {
      const pa = a.position(), pb = b.position();
      return Math.abs(pa.x - pb.x) < 2 && Math.abs(pa.y - pb.y) < 2;
    } catch (e) {
      return false;
    }
  }

  function itemY(item) {
    try { return item.position().y; } catch (e) { return null; }
  }

  // Try to reveal a hidden subtitle placeholder. Returns property names that accepted true.
  function tryShowSubtitle(slide) {
    const tried = [];
    const props = ["subtitleShowing", "showSubtitle", "subtitleVisible"];
    for (let i = 0; i < props.length; i++) {
      try {
        slide[props[i]] = true;
        tried.push(props[i]);
      } catch (e) {}
    }
    return tried;
  }

  // Find the subtitle placeholder among text items.
  // Classic White Title & Bullets geometry: title y~61, subtitle y~188 h~66, bullets from y~316.
  // Never return the title item or the body item.
  function findSubtitleItem(slide, titleItem, bodyItem) {
    let items = [];
    try { items = slide.textItems() || []; } catch (e) { return null; }
    let best = null;
    let bestDist = 1e9;
    for (let k = 0; k < items.length; k++) {
      const it = items[k];
      if (sameItem(it, titleItem) || sameItem(it, bodyItem)) continue;
      const y = itemY(it);
      if (y === null) continue;
      if (y >= 140 && y <= 270) {
        const dist = Math.abs(y - 188);
        if (dist < bestDist) {
          best = it;
          bestDist = dist;
        }
      }
    }
    return best;
  }

  const builtSlides = [];
  for (let i = 0; i < spec.slides.length; i++) {
    const s = spec.slides[i];
    const layout = findLayout(s.master);
    let slide;
    if (i === 0) {
      slide = doc.slides[0];
      applyLayout(slide, layout);
    } else {
      slide = app.Slide({ baseSlide: layout });
      doc.slides.push(slide);
    }

    const figureOnly = s.master === "Blank" && s.figureSlotKind === "full_16x9" && !!s.figurePath;
    let titleItem = null;
    try {
      titleItem = slide.defaultTitleItem();
      if (titleItem && s.title && !figureOnly) titleItem.objectText = s.title;
    } catch (e) {}

    let bodyItem = null;
    try { bodyItem = slide.defaultBodyItem(); } catch (e) {}

    let subtitleWhere = "none";
    let subtitleItem = null;
    const notesPrefix = [];

    if (figureOnly) {
      // The generated figure already carries its title. Keep every Markdown text block
      // for the speaker, and do not add native text over the image.
      notesPrefix.push("[Slide title] " + s.title);
      if (s.subtitle) notesPrefix.push("[Subtitle] " + s.subtitle);
      subtitleWhere = s.subtitle ? "notes (figure-only Blank master)" : "none";
    } else if (s.master === "Title") {
      // Title master: title + subtitle only.
      // The area directly under the title is defaultBodyItem, the subtitle placeholder.
      // The small box lower on the slide is not used.
      // Key Bullets are not placed on the slide; they are prepended to presenter notes.
      if (s.subtitle) {
        if (bodyItem) {
          try {
            bodyItem.objectText = s.subtitle;
            subtitleItem = bodyItem;
            subtitleWhere = "title-master defaultBodyItem (subtitle placeholder)";
          } catch (e) {
            subtitleWhere = "notes (could not write Title subtitle placeholder)";
            notesPrefix.push("[Subtitle] " + s.subtitle);
          }
        } else {
          subtitleWhere = "notes (Title master has no body/subtitle placeholder)";
          notesPrefix.push("[Subtitle] " + s.subtitle);
        }
      }
      if (s.bullets && s.bullets.length > 0) {
        notesPrefix.push("[Slide bullets, not shown on Title master]\n- " + s.bullets.join("\n- "));
      }
    } else {
      // Body gets bullets only. Subtitle is never mixed into bullets.
      if (bodyItem && s.bullets && s.bullets.length > 0) {
        try { bodyItem.objectText = s.bullets.join("\n"); } catch (e) {}
      }

      if (s.subtitle) {
        // Attempt order for the subtitle placeholder:
        //   1. Turn subtitle display on (subtitleShowing / showSubtitle / subtitleVisible).
        //   2. Look through textItems for a placeholder in the subtitle band (y 140..270),
        //      excluding defaultTitleItem and defaultBodyItem.
        //   3. If still missing, do not put the subtitle on the slide. Append it to presenter notes.
        const shown = tryShowSubtitle(slide);
        const subItem = findSubtitleItem(slide, titleItem, bodyItem);
        let placed = false;
        if (subItem) {
          try {
            subItem.objectText = s.subtitle;
            subtitleItem = subItem;
            placed = true;
            subtitleWhere = "subtitle placeholder" + (shown.length ? " (enabled via " + shown.join(",") + ")" : "");
          } catch (e) {
            placed = false;
          }
        }
        if (!placed) {
          subtitleWhere = "notes (subtitle placeholder not found; not mixed into bullets)";
          notesPrefix.push("[Subtitle] " + s.subtitle);
        }
      }
    }

    // Title, Bullets & Photo with a figure: title and subtitle are full-width and centered
    // on the master, so the right image covers them. Move both boxes into the left column
    // (x=96, width=768) and left-align them. Keep each box's master y. Bullets already use
    // that left column. If resizing the title or subtitle box fails, leave the header alone
    // and move the image down to y=260 instead (see figure placement below).
    let photoHeaderPath = "not a photo slide";
    let photoHeaderFailed = false;
    if (s.master === "Title, Bullets & Photo" && s.figurePath) {
      function fitLeftColumn(item) {
        if (!item) return false;
        try {
          const y = item.position().y;
          item.position = { x: 96, y: y };
          item.width = 768;
          try { item.alignment = "left"; } catch (eAlign) {}
          const p = item.position();
          const w = item.width();
          return Math.abs(p.x - 96) < 4 && Math.abs(w - 768) < 4;
        } catch (e) {
          return false;
        }
      }
      const titleOk = fitLeftColumn(titleItem);
      const subtitleOk = (!s.subtitle || !subtitleItem) ? true : fitLeftColumn(subtitleItem);
      if (bodyItem) {
        try {
          bodyItem.position = { x: 96, y: bodyItem.position().y };
          bodyItem.width = 768;
        } catch (e) {}
      }
      if (titleOk && subtitleOk) {
        photoHeaderPath = "left column: title and subtitle x=96 width=768";
      } else {
        photoHeaderFailed = true;
        photoHeaderPath = "fallback: header resize failed, image moved to y=260";
      }
    } else if (s.master === "Title, Bullets & Photo" && bodyItem) {
      try {
        bodyItem.position = { x: 96, y: bodyItem.position().y };
        bodyItem.width = 768;
      } catch (e) {}
      photoHeaderPath = "no figure; bullets left column only";
    }
    if (s.figureSlotKind === "right_vertical" && bodyItem) {
      try {
        bodyItem.position = { x: 96, y: bodyItem.position().y };
        bodyItem.width = 816;
      } catch (e) {}
    }

    // 16:9 full-figure slide: the figure fills the canvas below the title, so bullets
    // (and, on Title Only, the subtitle when it has no placeholder) go to presenter notes.
    const isFull16 = s.figureSlotKind === "full_16x9" && !!s.figurePath;
    if (isFull16 && bodyItem && s.master !== "Title") {
      try { bodyItem.objectText = ""; } catch (e) {}
    }
    if (isFull16 && s.bullets && s.bullets.length > 0 && s.master !== "Title") {
      notesPrefix.push("[Slide bullets, moved to notes on 16:9 figure slide]\n- " + s.bullets.join("\n- "));
    }

    const notesParts = notesPrefix.slice();
    if (s.speakerNotes) notesParts.push(s.speakerNotes);
    if (s.footer) notesParts.push("[Footer] " + s.footer);
    if (notesParts.length > 0) {
      try { slide.presenterNotes = notesParts.join("\n\n"); } catch (e) {}
    }

    let figureWhere = "none";
    if (isFull16 && s.figureFrame) {
      try {
        const img16 = app.Image({
          file: Path(s.figurePath),
          position: { x: s.figureFrame.x, y: s.figureFrame.y },
          width: s.figureFrame.width,
          height: s.figureFrame.height
        });
        slide.images.push(img16);
        figureWhere = "16:9 full figure (" + s.figureFrame.x + "," + s.figureFrame.y + " " + s.figureFrame.width + "x" + s.figureFrame.height + ")";
      } catch (e) {
        figureWhere = "failed: " + e;
      }
    } else if (s.figurePath && s.master !== "Title") {
      const imgFile = Path(s.figurePath);
      if (s.figureSlotKind === "native_photo") {
        let replaced = false;
        try {
          const imgs = slide.images();
          if (imgs && imgs.length > 0) {
            imgs[0].fileName = imgFile;
            replaced = true;
          }
        } catch (e) {}
        if (!replaced) {
          try {
            const img = app.Image({ file: imgFile, position: { x: 960, y: 100 }, width: 860 });
            slide.images.push(img);
            replaced = true;
          } catch (e) {}
        }
        figureWhere = replaced ? "native photo placeholder (960,100 860x880)" : "failed";
        if (replaced && photoHeaderFailed && s.figureFallbackFrame) {
          try {
            const imgs2 = slide.images();
            if (imgs2 && imgs2.length > 0) {
              const im = imgs2[0];
              im.position = { x: s.figureFallbackFrame.x, y: s.figureFallbackFrame.y };
              im.width = s.figureFallbackFrame.width;
              im.height = s.figureFallbackFrame.height;
              figureWhere = "fallback right image from y=260 (" + s.figureFallbackFrame.x + "," + s.figureFallbackFrame.y + " " + s.figureFallbackFrame.width + "x" + s.figureFallbackFrame.height + ")";
            }
          } catch (e) {
            figureWhere = "fallback image move failed: " + e;
          }
        }
      } else if (s.figureFrame) {
        try {
          const img = app.Image({
            file: imgFile,
            position: { x: s.figureFrame.x, y: s.figureFrame.y },
            width: s.figureFrame.width,
            height: s.figureFrame.height
          });
          slide.images.push(img);
          figureWhere = s.figureSlotKind + " frame (" + s.figureFrame.x + "," + s.figureFrame.y + " " + s.figureFrame.width + "x" + s.figureFrame.height + ")";
        } catch (e) {
          figureWhere = "failed: " + e;
        }
      }
    } else if (s.figurePath && s.master === "Title") {
      figureWhere = "skipped on Title master";
    }

    builtSlides.push({
      index: s.index,
      master: s.master,
      subtitleWhere: subtitleWhere,
      figure: figureWhere,
      photoHeader: photoHeaderPath
    });
  }

  doc.save({ in: Path(spec.outKey) });
  doc.export({ to: Path(spec.outPdf), as: "PDF" });

  return JSON.stringify({
    status: "ok",
    app: app.name(),
    slides: builtSlides.length,
    outKey: spec.outKey,
    outPdf: spec.outPdf,
    placement: builtSlides
  });
}
"""


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate deck.md (--check) or build an Apple Keynote Classic White deck + PDF on macOS."
    )
    parser.add_argument("deck", type=Path, help="Path to deck.md")
    parser.add_argument("--out", type=Path, default=Path("out"), help="Output directory or .key path (create-only)")
    parser.add_argument("--figures", type=Path, default=None, help="Optional figures directory (default: <deck_dir>/figures)")
    parser.add_argument("--theme", default="Classic White", help="Keynote theme name (default: Classic White)")
    parser.add_argument("--app", default=None, help="Keynote app name override (default: auto-detect Keynote Creator Studio / Keynote)")
    parser.add_argument("--check", action="store_true", help="Validate deck.md only; do not launch Keynote")
    parser.add_argument("--dry-run", action="store_true", help="Print the per-slide layout plan (master, figure box, text moved to notes) without launching Keynote")
    parser.add_argument("--require-figures", action="store_true", help="Require declared figures and reject declared slot mismatches (use before building)")
    parser.add_argument("--manifest", action="store_true", help="Print a JSON checksum manifest of the deck and its figures; do not launch Keynote")
    parser.add_argument("--verify-manifest", type=Path, default=None, help="Verify a previously saved JSON manifest against current deck, figures and included exports")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on warnings as well as errors")
    parser.add_argument("--max-bullet-chars", type=int, default=110, help="Warn when a bullet exceeds N chars (default: 110)")
    args = parser.parse_args(argv)

    if not args.deck.is_file():
        print(f"ERROR: deck file not found: {args.deck}", file=sys.stderr)
        return 2

    raw_text = args.deck.read_text(encoding="utf-8")
    slides = parse_deck_md(args.deck, args.figures)

    if args.manifest or args.verify_manifest:
        current = delivery_manifest(args.deck, slides, args.figures)
        if args.verify_manifest:
            try:
                saved = load_manifest(args.verify_manifest)
            except (OSError, ValueError) as exc:
                print(f"ERROR: cannot read manifest: {exc}", file=sys.stderr)
                return 2
            changed = verify_manifest(args.deck, saved, current, args.figures)
            if changed:
                for item in changed:
                    print(f"[STALE] {item}")
                return 1
            print("Manifest matches current deck, figures and recorded exports.")
            return 0
        print(json.dumps(current, ensure_ascii=False, indent=2))
        return 0

    errors, warnings = check_deck(
        args.deck, slides, max_bullet_chars=args.max_bullet_chars,
        figures_dir=args.figures, require_figures=args.require_figures,
    )
    identifiers = extract_identifiers(raw_text)

    print(f"Deck: {args.deck}")
    print(f"Slides parsed: {len(slides)}")
    for s in slides:
        fig, fig_kind = resolve_figure(s, args.deck, args.figures)
        fig_note = (fig.name + " [" + fig_kind + "]") if fig else "none"
        print(f"  Slide {s.index:02d} | {s.master:<24} | bullets={len(s.bullets)} | fig={fig_note} | {s.title[:50]}")

    print("\nIdentifiers found:")
    for label, hits in identifiers.items():
        if hits:
            print(f"  {label} ({len(hits)}): {', '.join(hits)}")
        else:
            print(f"  {label} (0): none")

    print(f"\nCheck summary: {len(errors)} error(s), {len(warnings)} warning(s)")
    for e in errors:
        print(f"  [ERROR] {e}")
    for w in warnings:
        print(f"  [WARN]  {w}")

    if args.dry_run:
        print("\nDry-run layout plan (no Keynote):")
        for s in slides:
            fig, kind = resolve_figure(s, args.deck, args.figures)
            slot = classify_figure_slot(s)
            if fig and kind == "full16":
                fr = planned_figure_frame(kind, fig, s.index, s.master)
                box = f"({fr['x']},{fr['y']} {fr['width']}x{fr['height']})"
                if s.master == "Blank":
                    shown = "figure only (title inside figure)"
                    moved = "title + subtitle + bullets"
                elif s.index == 1:
                    shown = "title + subtitle on slide"
                    moved = "bullets" if s.bullets else "none"
                else:
                    shown = "title + subtitle on slide"
                    moved = "bullets" if s.bullets else "none"
            elif fig and kind == "square":
                if s.master == "Title":
                    box = "not placed (Title master)"
                else:
                    box = "native photo placeholder (960,100 860x880)"
                shown = "title + subtitle + bullets" if s.index != 1 else "title + subtitle"
                moved = "none"
            elif fig and kind in ("tall", "wide"):
                fr = planned_figure_frame(kind, fig, s.index)
                box = f"{slot} ({fr['x']},{fr['y']} {fr['width']}x{fr['height']})"
                shown = "title + subtitle + bullets"
                moved = "none"
            else:
                box = "none"
                shown = "title + subtitle" if s.master == "Title" else "title + subtitle + bullets"
                moved = "bullets" if s.master == "Title" and s.bullets else "none"
            size = image_pixel_size(fig) if fig else None
            size_s = f"{size[0]}x{size[1]}" if size else "-"
            print(
                f"  Slide {s.index:02d} | {s.master:<24} | figure: {(fig.name if fig else 'none')} [{kind or '-'} {size_s}]"
                f" | box: {box} | on slide: {shown} | to notes: {moved}"
            )
        if errors or (args.strict and warnings):
            return 1
        return 0

    if args.check:
        if errors or (args.strict and warnings):
            return 1
        return 0

    if errors:
        print("\nAborting Keynote build because --check reported errors. Fix deck.md first.", file=sys.stderr)
        return 1

    if platform.system() != "Darwin":
        print(
            "\nERROR: Keynote JXA build requires macOS (Darwin). Run with --check on Linux, or run build on macOS.",
            file=sys.stderr,
        )
        return 2

    out_key, out_pdf = unique_output_pair(args.out, args.deck)
    detected_app = detect_keynote_app(args.app)
    app_candidates = [detected_app] + [a for a in ("Keynote Creator Studio", "Keynote") if a != detected_app]

    payload = {
        "theme": args.theme,
        "appCandidates": app_candidates,
        "outKey": str(out_key),
        "outPdf": str(out_pdf),
        "slides": [
            {
                "index": s.index,
                "master": s.master,
                "title": s.title,
                "subtitle": s.subtitle,
                "bullets": s.bullets,
                "footer": s.footer,
                "speakerNotes": s.speaker_notes,
                "figurePath": str(p) if (p := resolve_figure(s, args.deck, args.figures)[0]) else None,
                "figureSlotKind": classify_figure_slot(s),
                "figureFrame": planned_figure_frame(s.figure_kind, resolve_figure(s, args.deck, args.figures)[0], s.index, s.master),
                "figureFallbackFrame": photo_fallback_frame(resolve_figure(s, args.deck, args.figures)[0]) if s.figure_kind == "square" else None,
            }
            for s in slides
        ],
    }

    with tempfile.TemporaryDirectory(prefix="t2k_jxa_") as tmpdir:
        jxa_file = Path(tmpdir) / "build_keynote.js"
        payload_file = Path(tmpdir) / "payload.json"
        jxa_file.write_text(JXA_DRIVER, encoding="utf-8")
        payload_file.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

        proc = subprocess.run(
            ["osascript", "-l", "JavaScript", str(jxa_file), str(payload_file)],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            print("ERROR: Keynote JXA failed:", file=sys.stderr)
            print(proc.stderr or proc.stdout, file=sys.stderr)
            return proc.returncode

        build_failures: List[str] = []
        try:
            build_report = json.loads(proc.stdout.strip())
            placements = build_report.get("placement", [])
            if len(placements) != len(slides):
                build_failures.append(
                    f"Keynote reported {len(placements)} slides; expected {len(slides)}"
                )
            for entry, row in zip(payload["slides"], placements):
                state = str(row.get("figure", ""))
                if entry["figurePath"] and (
                    state in ("none", "failed", "skipped on Title master")
                    or state.startswith("failed:")
                    or state.startswith("fallback image move failed:")
                ):
                    build_failures.append(f"Slide {int(entry['index']):02d}: figure {state}")
        except (ValueError, TypeError, AttributeError, KeyError):
            build_failures.append("Keynote did not return a readable placement report")
        if not out_key.exists():
            build_failures.append(f"Keynote file missing: {out_key}")
        if not out_pdf.is_file():
            build_failures.append(f"PDF export missing: {out_pdf}")
        if build_failures:
            print("\nKeynote build finished with problems; outputs were kept for inspection:")
            for failure in build_failures:
                print(f"  [ERROR] {failure}")
        else:
            print("\nKeynote build succeeded:")
        print(proc.stdout.strip())
        try:
            report = json.loads(proc.stdout.strip())
            print("\nSubtitle and figure placement:")
            for row in report.get("placement", []):
                print(
                    f"  Slide {int(row['index']):02d} | {row.get('master')} | subtitle: {row.get('subtitleWhere')} | figure: {row.get('figure')} | photo header: {row.get('photoHeader')}"
                )
        except Exception:
            pass
        if out_key.is_file():
            print(f"  .key: {out_key} (sha256: {sha256_file(out_key)})")
        if out_pdf.is_file():
            print(f"  .pdf: {out_pdf} (sha256: {sha256_file(out_pdf)})")

    return 1 if build_failures else 0


def portable_path(path: Path, base: Path) -> str:
    return Path(os.path.relpath(path.resolve(), base.resolve())).as_posix()


def delivery_manifest(deck_path: Path, slides: List[Slide], figures_dir: Optional[Path]) -> Dict:
    base = deck_path.resolve().parent
    files: Dict[str, str] = {}

    def add(path: Path) -> None:
        files[portable_path(path, base)] = sha256_file(path)

    add(deck_path)
    for s in slides:
        fig = resolve_figure_path(s, deck_path, figures_dir)
        if fig:
            add(fig)
    pdf = base / "deck.pdf"
    if pdf.is_file():
        add(pdf)
    return {"version": 1, "files": files}


def load_manifest(path: Path) -> Dict:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".md":
        blocks = re.findall(
            r"\x60\x60\x60(?:json)? delivery-manifest\n(.*?)\x60\x60\x60",
            text, re.S,
        )
        if not blocks:
            # Markdown fenced blocks use the info string: json delivery-manifest
            raise ValueError("no fenced json delivery-manifest block found")
        text = blocks[-1]
    data = json.loads(text)
    if not isinstance(data, dict) or data.get("version") != 1 or not isinstance(data.get("files"), dict):
        raise ValueError("expected a version 1 delivery manifest")
    return data


def verify_manifest(deck_path: Path, saved: Dict, current: Dict, figures_dir: Optional[Path]) -> List[str]:
    changes: List[str] = []
    old = saved["files"]
    new = current["files"]
    for name in sorted(set(old) | set(new)):
        if name not in old:
            changes.append(f"{name}: not recorded in manifest")
        elif name not in new:
            changes.append(f"{name}: missing or no longer used")
        elif old[name] != new[name]:
            changes.append(f"{name}: SHA-256 changed")
    return changes


if __name__ == "__main__":
    raise SystemExit(main())
