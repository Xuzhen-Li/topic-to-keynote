# Apple Keynote Classic White Masters and Geometry

All measurements come from the built-in Apple Keynote **Classic White** theme sampled on 2026-12-31.

- **Canvas:** `1920 x 1080 px` (16:9 widescreen)
- **Safe margins:** `96 px` left and right (usable width `1728 px`), clean top and bottom breathing room
- **Typography:** Native Classic White serif display titles, bold sans-serif subtitles, and serif body bullets on a pure white background. Never override font sizes to squeeze overflowing bullets.

## All 17 built-in Classic White masters

| # | Exact Master Name | Primary Use | Native Photo Placeholder |
|---:|---|---|---|
| 1 | `Title` | Cover slide: talk title, subtitle, speaker, date | None |
| 2 | `Title & Photo` | Cover or feature slide with wide photo area | Built-in wide photo |
| 3 | `Title & Photo Alt` | Alternate title + photo framing | Built-in photo |
| 4 | `Title & Bullets` | Standard workhorse slide for 2 to 4 bullets (and base for custom 3:4 / 3:1 slots) | None |
| 5 | `Bullets` | Continuation bullets without a top headline | None |
| 6 | `Title, Bullets & Photo` | Split slide: left bullets + right square figure | `(960, 100)`, `860 x 880 px` (~1:1) |
| 7 | `Title, Bullets & Live Video Small` | Split slide with small embedded video placeholder | Live video slot (small) |
| 8 | `Title, Bullets & Live Video Large` | Split slide with large embedded video placeholder | Live video slot (large) |
| 9 | `Section` | Section divider between major talk chapters | None |
| 10 | `Title Only` | Headline above a full-width table or 16:9 figure | None |
| 11 | `Agenda` | Outline or roadmap slide at the start of a talk | None |
| 12 | `Statement` | Single high-impact scientific claim centered on canvas | None |
| 13 | `Big Fact` | Single verified headline number plus short context | None |
| 14 | `Quote` | Short direct quotation with attribution | None |
| 15 | `Photo - 3 Up` | Three side-by-side photographs or parallel result panels | Three equal photo slots |
| 16 | `Photo` | Full-bleed or wide single image (2:1 or 16:9) | Built-in full photo |
| 17 | `Blank` | Full-canvas schematic or data plot inside safe margins | None |

## Approved custom image-frame exceptions (inside 96 px margins)

Because Keynote locks the aspect ratio of native photo placeholders, the following two margin-safe custom image slots are permitted on top of the `Title & Bullets` master. The default 16:9 infographic slot and the optional figure-only `Blank` slot are described below.

1. **Right vertical slot (`3:4`, source `1200 x 1600 px`):** Narrow the native bullet box slightly on the left column and place a newly created vertical image frame on the right, aligned to the `96 px` right margin. Use when a slide has 2 to 4 bullets plus a vertical paper figure or photo.
2. **Bottom horizontal slot (`3:1`, source `2400 x 800 px`):** Keep 2 short bullets across the upper text box and place a newly created wide horizontal image frame below them, spanning between the `96 px` left and right margins. Use for timelines, genomic locus tracks, or linear pipelines.

## Summary of target figure aspect ratios

| Slot | Ratio | Export / Generation Size | Master / Placement |
|---|---|---|---|
| Square native photo | `1:1` | `1600 x 1600 px` | `Title, Bullets & Photo` (`960, 100`, `860 x 880`) |
| Right vertical slot | `3:4` | `1200 x 1600 px` | `Title & Bullets` + margin-safe right frame |
| Bottom horizontal slot | `3:1` | `2400 x 800 px` | `Title & Bullets` + margin-safe bottom frame |
| Wide photo master | `2:1` | `2400 x 1200 px` | `Photo` or `Title & Photo` |
| Full-figure 16:9 schematic | `16:9` | `2688 x 1512 px` | `Title Only` below the title; cover on `Title & Bullets` below title and subtitle |

## 16:9 full-figure slot (generated infographics)

Generated schematics are 16:9 (`2688 x 1512 px`) and carry their own English title, so they need most of the canvas. `scripts/build_keynote.py` picks this slot when a plain `figures/slideNN.png` has an aspect ratio within 0.06 of 16:9.

| Slide | Master | Text on the slide | Figure box (fitted, aspect kept, centred) | Moved to presenter notes |
|---|---|---|---|---|
| Cover (slide 1) | `Title & Bullets` | Native title and subtitle at the top; bullet placeholder cleared | Inside `x 96..1824`, `y 290..984` (1728 x 694). A 16:9 image fits as about `1234 x 694` | Key Bullets |
| Other slides | `Title Only` | Native title and subtitle at the top, unchanged size | Inside `x 96..1824`, `y 268..984` (1728 x 716). A 16:9 image fits as about `1273 x 716` | Key Bullets |

The slide title stays at its native master size and position. It is not enlarged, and no second title is added, because the figure already shows its own title. Square figures (real paper figures, `1600 x 1600`) keep the `Title, Bullets & Photo` layout with bullets on the left.

The Mac render on 2026-12-31 showed that `Title Only` displays its subtitle under the title, with the subtitle text ending near y 249. A figure starting at y 200 covered it, so content slides now start at y 268. The cover subtitle ends near y 249 as well, so y 290 stays.

### Optional figure-only layout

The default 16:9 layout repeats the title in the native slide header and inside the figure. For a dense figure that already contains the correct title, declare `- **Master:** Blank` before the first content subheading of that slide.

| Slide | Master | Text on the slide | Figure box | Moved to presenter notes |
|---|---|---|---|---|
| Any 16:9 slide explicitly set to `Blank` | `Blank` | Figure only | Inside `x 96..1824`, `y 96..984`; a 16:9 image fits as about `1578.7 x 888` at `(170.7, 96)` | Title, Subtitle, Key Bullets; Footer and Speaker Notes are also kept there |

This is about 24% larger in each dimension than the default content-slide figure. The default layout remains unchanged unless `Blank` is declared. Confirm this optional layout on the first Keynote render.

On `Title, Bullets & Photo`, the title, subtitle, and bullets occupy the left column (`x = 96`, width `768`). Keep English titles to roughly 36 characters because a two-line title can sit very close to the subtitle.
