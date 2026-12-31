# Usage Guide

This guide explains how to run the `topic-to-keynote` workflow from initial questions to a finished Classic White Keynote deck. For Chinese, see [USAGE.zh.md](USAGE.zh.md).

## 1. Opening questions (mandatory before drafting)

Before searching literature or writing slides, confirm six items with the speaker:

1. **Occasion:** Person introduction, literature talk, project proposal, or teaching lecture.
2. **Audience and goal:** Who is in the room, what do they already know, and what single claim should they remember.
3. **Page count:** Pick one of four options (default is option A):
   - A. Calculate from talk duration at 55 to 60 seconds per slide (for example, 12 to 15 slides for a 12 to 15 minute talk).
   - B. Fixed slide count given directly by the speaker.
   - C. Three-tier preset: short (8 to 10 slides), standard (12 to 16 slides), or seminar (25 to 35 slides).
   - D. Open length, capped only by section clarity.
4. **Language mode:** Default is English on-slide text with Chinese Speaker Notes. Technical terms stay in English. Other options: all English, all Chinese, or bilingual titles with English bullets.
5. **Role assignment:** Decide who writes text, who verifies references, who generates or collects figures, and who runs Keynote layout. No single model is hard-coded.
6. **Hard boundaries:** Private vs public use, files that must not be modified, and topics to exclude (for example, no journal-target or authorship discussion in scientific proposals).

## 2. The five Markdown blocks per slide

Every slide in `deck.md` is the single source of truth. Each slide uses five fixed blocks:

1. **Title:** Short, concrete slide headline (under 10 words).
2. **Subtitle:** One framing line stating the main takeaway or scope.
3. **Key Bullets:** 2 to 4 concise points (aim for 12 to 18 words per bullet). Omit bullets on full-photo, quote, or big-fact masters.
4. **Footer:** Source citations (Author Year, DOI, or BioProject accession) and scope boundary.
5. **Speaker Notes:** Spoken script in natural language. All detailed numbers, caveats, and transitions belong here rather than on the slide canvas.

See [templates/deck_page.md.example](templates/deck_page.md.example) for an exact copy-paste block.

## 3. Overflow rule: fix text, never shrink fonts

Keynote Classic White masters define exact font sizes, line heights, and placeholder bounds. During Stage 4 (layout):

- Do not reduce body font size below the master default.
- Do not create hand-positioned text boxes to squeeze extra lines onto a slide.
- If bullets wrap past the placeholder boundary, stop layout, return to `deck.md`, tighten the bullets or split the slide into two, and rebuild.

## 4. Figure slots and aspect ratios

Match every figure's aspect ratio to its slide slot before generating or exporting the image. Do not distort or heavily crop figures inside Keynote.

| Slot type | Master / placement | Target ratio | Recommended pixel size | When to use |
|---|---|---|---|---|
| Square master photo | `Title, Bullets & Photo` built-in frame `(960, 100)`, `860 x 880` | 1:1 | 1600 x 1600 | Balanced text on left, single panel on right |
| Right vertical slot | `Title & Bullets` with narrowed bullet box + new frame inside right margin | 3:4 | 1200 x 1600 | Dense left bullets (3 to 4 points) + tall schematic or workflow |
| Bottom horizontal slot | `Title & Bullets` with short top bullets + new frame inside bottom margin | 3:1 | 2400 x 800 | Short top summary (2 points) + wide timeline, locus track, or pipeline |
| Wide photo master | `Photo` or `Title & Photo` built-in frame | 2:1 | 2400 x 1200 | Wide multi-panel data figure with minimal text |
| Full-canvas figure | `Blank` or `Title Only` inside safe margins | 16:9 | 2688 x 1512 | High-information overview diagram or full-screen data plot |

Figure sourcing order:
1. Quantitative data plots: generate from real data with scripts (Python, R, or reproducible code).
2. Published results or real photos: use verified open-access paper figures or verified real photographs with attribution.
3. Conceptual schematics: generate with your chosen image model using its native style. Do not pause for a style sample before batch generation. Enforce three checks only: legible text, real data, and zero fabrication.

## 5. Role assignment table (model-agnostic)

The workflow separates tasks by role so you can combine web models, local agents, and scripts without vendor lock-in:

| Role | Responsibility | Typical runner |
|---|---|---|
| Researcher | Literature search, DOI/PMID/BioProject verification, scoop check, real figure gathering | Search-capable agent or human researcher |
| Writer | Draft `deck.md`, tighten bullets, write natural Speaker Notes without AI filler | Web Gemini, another strong writing model, or human |
| Illustrator | Produce data plots (scripts) and conceptual schematics (image model) at exact slot ratios | Python/R scripts + web Gemini image generation or other image model |
| Layout builder | Validate `deck.md`, populate Classic White masters in Keynote, export PDF, verify visual fit | Local macOS JXA script (`build_keynote.py`) or manual Keynote pass |

## 6. Verification before delivery

Before calling a deck done:
- Confirm every DOI, PMID, BioProject, and genome accession in `deck.md` resolves or is explicitly marked `[待确认]`.
- Check that no slide overflows its Classic White text placeholder.
- Record SHA-256 hashes of `deck.md`, generated figures, `.key`, and exported `.pdf` for auditability.
