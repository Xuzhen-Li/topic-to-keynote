# Usage Guide

How to run `topic-to-keynote` through its four hard quality gates to produce an Apple Keynote Classic White deck. For full checklists and master geometry, see [skill/SKILL.md](skill/SKILL.md) and [templates/classic_white_masters.md](templates/classic_white_masters.md). For Chinese, see [USAGE.zh.md](USAGE.zh.md).

## 1. Pre-gate scoping (6 questions)

Before Gate 1, settle six items with the speaker (or log pre-authorized defaults):
1. **Occasion:** Person introduction, literature talk, project proposal, or teaching.
2. **Audience and single claim:** Who is in the room and the one claim they should remember.
3. **Page count (default = A):** A. Time-based (55 to 60 s/slide); B. Exact count; C. Tier (8 to 10 / 12 to 16 / 25 to 35); D. Open length.
4. **Language mode:** Default is English slides + Chinese Speaker Notes (technical terms kept in English).
5. **Role assignment:** Assign `researcher`, `writer`, `reviewer`, `illustrator`, and `layout` across any models, bots, scripts, or humans.
6. **Hard boundaries:** Private vs public scope, read-only paths, and excluded topics (such as target journals or authorship order in scientific proposals).

## 2. The four hard gates

Do not move to the next gate until the current gate's output file passes its checklist (full rules in [skill/SKILL.md](skill/SKILL.md)):

| Gate | Output file | What must pass before moving on |
|---|---|---|
| **Gate 1: Materials** | `materials.md` | Every slide has verified DOI/accession sources (or `[待确认]`), a declared figure type (paper figure / real data plot / real photo / schematic), and either a source URL/path or a concrete schematic brief. |
| **Gate 2: Content** | `deck.md` + `review_log.md` | Five blocks per slide, Key Bullets <= 110 chars, natural spoken notes, zero AI filler or em dashes. At least 3 review rounds across 3 perspectives (scientific, audience/logic, language); Round 3 closes with zero `①` blockers. |
| **Gate 3: Figures** | `figure_qa.md` | Every figure checked individually. Schematics are generated directly by an image model (web Gemini by default) in the white infographic style: English title inside the figure, several panels, biology illustrations, 16:9. No draw.io and no script-drawn boxes. Real paper figures are used where a paper is discussed. Check spelling, numbers against `deck.md`, invented data, and fake charts. |
| **Gate 4: Render** | `render_qa.md` | Built in Classic White, exported to PDF, every page rendered to PNG and inspected for overlap, overflow, clipped titles, or dead whitespace. SHA-256 hashes logged. |

Every demo or finished deck directory must contain all four gate files (`materials.md`, `review_log.md`, `figure_qa.md`, `render_qa.md`) alongside `deck.md`.

## 3. Five Markdown blocks per slide

See [templates/deck_page.md.example](templates/deck_page.md.example) for a paper-figure slide and [templates/deck_figure.md.example](templates/deck_figure.md.example) for a 16:9 schematic. Every slide in `deck.md` has:
1. **Title** (<= 10 English words)
2. **Subtitle** (one takeaway or scope line)
3. **Key Bullets** (2 to 4 concrete scientific bullets, <= 110 characters each)
4. **Footer / Boundary** (verified citations, accessions, and scope boundary)
5. **Speaker Notes** (natural spoken script with numbers, caveats, and transitions)

The Footer / Boundary block goes into presenter notes and is not displayed on the projected slide. For paper figures, put a short author-year credit in the visible subtitle and keep the full attribution and licence in Speaker Notes. On `Title, Bullets & Photo`, keep English titles to about 36 characters.

## 4. Figure slots and Classic White rules

Match each figure to its slot before inserting into Keynote:

| Slot type | Master / placement | Target ratio | Pixels |
|---|---|---|---|
| Native square photo | `Title, Bullets & Photo` built-in frame | 1:1 | 1600 x 1600 |
| Right vertical slot | `Title & Bullets` + margin-safe right frame | 3:4 | 1200 x 1600 |
| Bottom horizontal slot | `Title & Bullets` + margin-safe bottom frame | 3:1 | 2400 x 800 |
| Wide photo master | `Photo` or `Title & Photo` built-in frame | 2:1 | 2400 x 1200 |
| Optional figure-only 16:9 schematic | Explicit `Blank`; the figure itself carries the title | 16:9 | 2688 x 1512 |
| Full-figure 16:9 schematic | `Title Only` below the title (cover: `Title & Bullets` below title and subtitle) | 16:9 | 2688 x 1512 |

**Overflow rule:** Never shrink fonts or add hand-placed text boxes to squeeze text in. If a slide overflows in Gate 4, return to Gate 2, tighten `deck.md` or split the slide, and rebuild.

## 5. Validation command

Run the cross-platform validator after Gate 2:

```bash
python3 scripts/build_keynote.py --check demos/31-str/deck.md
```

To see which master and figure box each slide will get, without opening Keynote:

```bash
python3 scripts/build_keynote.py demos/31-str/deck.md --dry-run
```

At Gate 2, figures may still be pending, so a missing declared figure is a warning. Duplicate slide numbers and malformed slide headings are errors.

Before building, run:

```bash
python3 scripts/build_keynote.py demos/31-str/deck.md --check --require-figures
```

`--require-figures` checks figures declared with `Figure Source` or `Figure Slot`. If figures are attached only by filename, also compare the dry run with `materials.md`.

## 6. Build on macOS and record the reviewed output

```bash
python3 scripts/build_keynote.py demos/31-str/deck.md --out /path/to/new-build-directory
```

The builder never overwrites an existing Keynote or PDF file. After inspecting the exported PDF and saving the reviewed copy as `deck.pdf` beside `deck.md`, record its checksums:

```bash
python3 scripts/build_keynote.py demos/31-str/deck.md --manifest
python3 scripts/build_keynote.py demos/31-str/deck.md --verify-manifest demos/31-str/render_qa.md
```

The first command prints JSON. Save it to a new `.json` file, or append it to `render_qa.md` in a fenced block with the info string `json delivery-manifest`. The second command verifies the latest recorded version.

For a new deck, create one folder with `materials.md` and work through the gates in that folder. Start from [the example](templates/deck_page.md.example) and number slides consecutively from 1. If web Gemini cannot generate a figure yet, leave the prompt in `figures/GEMINI_JOBS.md` and keep Gate 3 open.
