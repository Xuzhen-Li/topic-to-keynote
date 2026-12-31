---
name: topic-to-keynote
description: End-to-end research talk workflow with four hard quality gates (materials, 3-round content review, figure QA, and render QA) that turns a topic into a verified Markdown slide script and an Apple Keynote Classic White deck.
---

# topic-to-keynote

Turn a talk topic into a verified Markdown slide script (`deck.md`) and a clean Apple Keynote deck built strictly on the built-in **Classic White** theme. Work proceeds through four hard gates. Do not enter the next gate until the current gate passes its checklist.

## When to use

Use this skill for four academic and technical talk occasions:
- **Person introduction:** introducing a speaker, candidate, or research group
- **Literature talk:** journal club, single-paper walkthrough, or topical synthesis
- **Project proposal:** research direction, hypotheses, public-data plan, quantitative gates, and stop rules
- **Teaching:** course lecture, methods workshop, or seminar

Do not use this skill as a cosmetic restyler for unverified slides.

## Model-agnostic roles

Every gate can be executed by any combination of web models (for example, web Gemini), coding agents, local scripts, or the speaker directly. Assign roles explicitly before Gate 1:

| Role | Responsibility | Active gates |
|---|---|---|
| `researcher` | Literature search, DOI/PMID/accession verification, scoop check, real figure and photo sourcing | Gate 1 |
| `writer` | Draft and revise `deck.md`, tighten bullets, write natural spoken Speaker Notes | Gate 2 |
| `reviewer` | Run multi-perspective audits (scientific, audience/logic, language/anti-AI) and log dispositions | Gate 2 |
| `illustrator` | Generate schematics directly with an image model (web Gemini by default) and prepare real paper figures at the right slot ratio | Gate 3 |
| `layout` | Validate `deck.md`, build Classic White `.key`, export `.pdf`, render PNGs, inspect every slide | Gate 4 |

## Demo and deliverable directory contract

Every finished deck or demo directory (for example `demos/31-str/`) must contain all four gate artifacts alongside `deck.md`:

- `materials.md` (Gate 1 output)
- `review_log.md` (Gate 2 output)
- `figure_qa.md` (Gate 3 output)
- `render_qa.md` (Gate 4 output)

A demo without all four files is incomplete and fails acceptance.

---

## Pre-gate scoping (Ask before work)

Settle six groups of questions before entering Gate 1. If the user is away and pre-authorized autonomous defaults, apply the stated defaults and log them at the top of `materials.md`.

1. **Occasion:** Person introduction, literature talk, project proposal, or teaching.
2. **Audience and single claim:** Who is listening, what they already know, and the one claim the deck must establish.
3. **Page count (4 options; default = Option A):**
   - **Option A (default):** Derive from talk length at 55 to 60 seconds per slide.
   - **Option B:** Exact slide count given by the speaker.
   - **Option C:** Preset tier: short (8 to 10 slides), standard (12 to 16 slides), or seminar (25 to 35 slides).
   - **Option D:** Unconstrained length determined by logical sections.
4. **Language mode:** Default = English on-slide text + Chinese Speaker Notes (technical terms kept in English). Alternatives: all English, all Chinese, or bilingual titles with English bullets.
5. **Role assignment:** Confirm which model, bot, script, or person fills `researcher`, `writer`, `reviewer`, `illustrator`, and `layout`.
6. **Boundaries and exclusions:** Private vs public scope, read-only paths, and excluded topics (for example, no target-journal discussion or authorship-order talk in scientific proposals).

---

## Gate 1: Material Dossier (`materials.md`)

**Entry criteria:** Pre-gate scoping answered or defaults logged.

**Required output:** `materials.md` containing:
1. Run metadata (occasion, audience, single claim, slide budget, language mode, role assignment).
2. A per-slide material table with columns:
   `| Slide | Claim | Sources (verified DOI / accession) | Figure Type | Figure Source / URL | License | Status |`
3. For every slide whose `Figure Type` is `schematic`, an explicit drawing brief specifying visual elements, exact short labels, target slot ratio, and zero invented numbers.

### Source directory by occasion

| Layer / Occasion | Primary sources to check |
|---|---|
| Verification layer (all decks) | Crossref, Europe PMC, PubMed, NCBI Datasets, ENA Portal, GEO/SRA, GitHub repositories |
| Person introduction | Official lab homepage, ORCID, Google Scholar, institutional directory, Wikimedia Commons / official press photos |
| Literature talk | Publisher OA full text, Europe PMC OA figures, bioRxiv/medRxiv (label preprints clearly), supplementary tables, code repos |
| Project proposal / data | NCBI RefSeq/GenBank (`GCF_`/`GCA_`), ENA/SRA (`PRJNA`/`PRJEB`), GEO (`GSE`), ENCODE, FAOSTAT, GBIF, domain databases |
| Teaching | HHMI BioInteractive, NCBI Bookshelf, OpenStax, Wikimedia Commons, PDB Molecule of the Month, Reactome, Our World in Data |

### Hard material rules
- **Published paper discussed -> real paper figure:** Any slide discussing a specific published study must use a real figure from that paper (verified OA / CC BY or properly attributed source), not a redrawn placeholder.
- **Person introduced -> real photo:** Any slide introducing a researcher must use a verified real photograph.
- **Quantitative data -> real data figure:** Any slide showing data distributions, curves, or benchmarks uses a figure made from real data (a published figure or a plot from reproducible code). An image model must never draw a data chart.
- **Concepts and workflows -> schematic:** Reserve generated schematics for conceptual mechanisms, hypotheses, or study workflows without a suitable CC BY / PD diagram.
- **Zero fabrication:** Verify every DOI, PMID, BioProject, and assembly accession via Crossref, Europe PMC, ENA, or NCBI before recording it. Mark unverified items explicitly as `[待确认]`.

### Gate 1 exit checklist
- [ ] Every planned slide has one clear claim and verified supporting sources (or explicit `[待确认]`).
- [ ] Every slide has a declared `Figure Type` (`real paper figure`, `real data plot`, `real photo`, or `schematic`).
- [ ] Every `real paper figure` / `real photo` has a local path or verified URL + license recorded (or `pending` download status with exact URL).
- [ ] Every `schematic` has a concrete, zero-invented-number drawing brief tied to its slot aspect ratio.

**Hard stop:** Do not write `deck.md` until Gate 1 is complete.

---

## Gate 2: Content Review (`deck.md` + `review_log.md`, >= 3 rounds)

**Entry criteria:** Gate 1 `materials.md` complete.

**Required outputs:**
- `deck.md` (single source of truth for all slide text)
- `review_log.md` (single consolidated log of >= 3 review rounds)

### `deck.md` structure (five blocks per slide)
Include a Slide Index table at the top (`| Slide | Master | Figure Slot & Ratio | Core Claim |`) or explicit slide headers compatible with `scripts/build_keynote.py`. Every slide contains:
1. **Title:** Concrete headline (<= 10 English words).
2. **Subtitle:** One framing line stating the takeaway or scope.
3. **Key Bullets:** 2 to 4 concise scientific statements, **<= 110 characters per bullet** (omit on full-photo, quote, or big-fact masters).
4. **Footer / Boundary:** Verified citations, accessions, and scope boundary.
5. **Speaker Notes:** Natural spoken script carrying detailed numbers, caveats, and transitions.

### Anti-AI and scientific writing rules
- No meta self-declarations ("This talk…", "Nothing invented", "Worked demo", "In this presentation we will…"). State the science directly.
- No em dashes (`—`) or arrow glyphs (`->`) in prose sentences.
- No AI marketing filler: `leverage`, `empower`, `seamless`, `robust`, `comprehensive`, `cutting-edge`, `unlock`, `streamline`, `one-stop`, `effortlessly`, `paradigm shift`.
- Keep technical terms in English inside Chinese Speaker Notes; write notes as natural spoken Chinese, not translated bullet lists.
- No target-journal or co-first/authorship-order talk in scientific proposals.

### Mandatory 3-round, 3-perspective review protocol
After drafting `deck.md`, run **at least three full review rounds**. Each round must audit from **at least three perspectives**:
1. **Scientific reviewer (科学审稿):** Check conceptual accuracy, overclaiming, whether each cited DOI/accession actually supports the statement, and whether quantitative gates and stop rules are explicit.
2. **Audience and logic reviewer (听众与逻辑):** Check the narrative arc across slides, one core claim per slide, slide ordering, redundancy, and pacing.
3. **Language and conciseness reviewer (语言与去 AI 味):** Check de-AI wording, English terminology, bullet length (<= 110 chars), zero em dashes, and natural spoken Speaker Notes.

Log every finding in a single `review_log.md` table with: `Round | Perspective | Slide | Severity (① Blocker / ② Polish) | Issue | Disposition (Revised / Rejected + reason)`.

### Gate 2 exit checklist
- [ ] At least 3 full review rounds logged in `review_log.md` covering all 3 perspectives in each round.
- [ ] Round 3 closes with **zero `①` (blocker) issues** remaining.
- [ ] Every Key Bullet is <= 110 characters; zero em dashes; zero meta self-declarations; zero unverified DOIs/accessions (unknowns marked `[待确认]`).
- [ ] `python3 scripts/build_keynote.py --check <deck.md>` exits 0.

**Hard stop:** Do not generate or finalize figures for layout until Gate 2 passes.

---

## Gate 3: Figure QA (`figure_qa.md`)

**Entry criteria:** Gate 2 passed (`deck.md` locked, Round 3 has zero `①` issues).

**Required output:** `figure_qa.md` (per-slide inspection table: `Slide | File | Figure Type | Target Ratio | Academic Style | Legibility | No Fabricated Data | Claim Match | Decision`).

### Figure aspect ratios tied to Apple Classic White slots

| Slot | Ratio | Target pixels | Master / placement |
|---|---|---|---|
| Native square photo | `1:1` | `1600 x 1600` | `Title, Bullets & Photo` (`960, 100`, `860 x 880`) |
| Right vertical slot | `3:4` | `1200 x 1600` | `Title & Bullets` + margin-safe right image frame |
| Bottom horizontal slot | `3:1` | `2400 x 800` | `Title & Bullets` + margin-safe bottom image frame |
| Wide photo master | `2:1` | `2400 x 1200` | `Photo` or `Title & Photo` |
| Full-figure 16:9 schematic | `16:9` | `2688 x 1512` | `Title Only` below the title; cover on `Title & Bullets` below title and subtitle |

### How schematics are made
- **Default: direct image generation.** Ask web Gemini (image mode) to generate the figure directly. Any other image model can be used the same way. Do not build schematics with draw.io and do not draw them with scripts (for example Pillow boxes and arrows).
- **Style:** the white infographic style of the earlier spleen deck. White background, an English title at the top inside the figure, several panels or tiers, and small biology illustrations (leaves, chromosomes, reads, repeat arrays, breakpoints, alleles). The model picks the colours. Output is 16:9, `2688 x 1512 px`.
- **Prompt template** (Chinese instruction, English labels in the figure):

```text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】<English slide title>
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

<layout and panel contents for this slide, using only terms and numbers from deck.md and materials.md>
【底部】<footer line of the slide, optional>
```

- Save each figure as `figures/slideNN.png`, and record the prompt and the model chat link for each slide in `figures/PROMPTS.md`.
- **Real paper figures:** when a slide discusses a published paper, use the real figure from that paper (square `1600 x 1600` canvas is fine). These stay on the square photo layout.

### Academic visual standard (mandatory for all figures)
- **Real figures first:** Use verified paper figures (with attribution) whenever a slide discusses a paper or shows published results.
- **Schematic style:** Every generated schematic follows the infographic style above: white background, flat drawing, readable labels, no poster or decorative look.
  - **Avoid:** dark full-slide backgrounds, neon or glowing effects, 3D renders, and decorative filler imagery.
- **Per-figure checks (open every image at full size):**
  1. Style matches the infographic standard (no dark, glow, 3D, or decorative look).
  2. All text is spelled correctly and readable at slide scale, and no prompt wording or stray caption is drawn into the image.
  3. Every number, accession, gene, species, and threshold matches `deck.md`; nothing is invented.
  4. No fake data chart: curves, bars, or axes that could be read as measured values are not allowed unless they are a published figure.
  5. Arrows and flow direction are correct, and the content matches the slide's claim and the 16:9 ratio.
- If a check fails, ask the model to redraw that slide in the same chat and check the new image again.

### Gate 3 exit checklist
- [ ] Every slide's figure is inspected individually and logged in `figure_qa.md`.
- [ ] Zero failing figures remain; any failed figure has been redrawn or replaced and re-logged as PASS.

**Hard stop:** Do not build Keynote slides with any uninspected or failed figure.

---

## Gate 4: Render QA (`render_qa.md`)

**Entry criteria:** Gate 3 passed (all figures logged PASS in `figure_qa.md`).

**Required outputs:**
- Built `.key` and exported `.pdf` using Apple Keynote **Classic White** (1920 x 1080 canvas, 96 px safe margins; see `templates/classic_white_masters.md`).
- `render_qa.md` (per-slide visual inspection table from rendered PNGs + SHA-256 checksums of `deck.md`, figures, `.key`, and `.pdf`).

### Hard Apple Classic White layout rules
- Use only the 17 built-in Classic White masters. Preserve native theme fonts, sizes, line spacing, and contrast.
- **Forbidden:** shrinking body font size to fit overflow, or adding hand-placed text boxes outside master placeholders.
- **Permitted adjustment:** slightly narrowing or shortening the native `Title & Bullets` text box inside the 96 px margins to leave clean room for an approved image frame.
- **Permitted image-frame exception:** because Keynote locks aspect ratio on built-in photo placeholders, a new image frame may be placed inside the 96 px margins for right vertical (`3:4`) and bottom horizontal (`3:1`) slots, and for a 16:9 figure below the title.
- **16:9 figures:** `scripts/build_keynote.py` detects a 16:9 `figures/slideNN.png` by its pixel ratio. Content slides use `Title Only` with the native title kept and the figure below it (x 96 to 1824, y 200 to 984, fitted and centred). The cover uses `Title & Bullets` with title and subtitle on top and the figure below (y 290 to 984). Bullets, and the subtitle on `Title Only`, go to presenter notes. The figure already has its own title, so the slide title is not enlarged or repeated. Square paper figures keep `Title, Bullets & Photo`. Run `--dry-run` to print this plan without Keynote.

### Page-by-page PNG inspection checklist
Render every page of the exported PDF to PNG and inspect each slide for:
- [ ] No text overlapping any figure, title, subtitle, or footer.
- [ ] No text overflowing its native placeholder boundary.
- [ ] No unreadable or shrunk text.
- [ ] No awkward dead whitespace or clipped image edges.
- [ ] Title, subtitle, and footer fully visible inside safe margins.

### Rework routing (no shortcuts)
- **Text overflow or crowding -> return to Gate 2.** Cut words or split the slide in `deck.md`, re-verify, and rebuild. Never shrink font sizes.
- **Figure aspect mismatch, blur, or visual clash -> return to Gate 3.** Fix or replace the figure, re-log in `figure_qa.md`, and rebuild.

### Safety and audit trail
- **Create-only safety:** Never delete or overwrite existing user files without explicit permission. Iterate inside the target repository working copy rather than creating proliferating `v1/v2/v3` folders.
- **Audit trail:** Record `sha256sum` for `deck.md`, figure assets, `.key`, and `.pdf` at the bottom of `render_qa.md`.
