# topic-to-keynote

English | [中文](README.zh.md)

A repeatable way to go from a talk topic to a clean Apple Keynote deck, enforced by four hard quality gates so the sources, script, figures, and final layout are each verified before moving on.

## Preview

> **Decision:** Jason decided on 2027-01-01 to keep the three CC BY-NC-ND 4.0 demo figures, used as they are, with their credits. See [the figure licence decision](docs/FIGURE_LICENSE_DECISIONS.md).

Two demo decks built with this skill from grape open research topics. Each was built in Keynote with the Classic White theme, then exported to PDF. The current PDFs include interim text edits made on Linux, recorded in the render_qa.md file of each demo. A new Keynote export is still needed to restore consistent fonts and update presenter notes.

| 31 · STR variation ([PDF](demos/31-str/deck.pdf)) | 17 · Large inversions ([PDF](demos/17-inversions/deck.pdf)) |
|---|---|
| ![31-str title](docs/preview/31-str-slide01.png) | ![17-inversions title](docs/preview/17-inversions-slide01.png) |
| ![31-str study design](docs/preview/31-str-slide03.png) | ![17-inversions cross-species benchmarks](docs/preview/17-inversions-slide03.png) |
| ![31-str calibration](docs/preview/31-str-slide09.png) | ![17-inversions graph genotyping](docs/preview/17-inversions-slide09.png) |

## Why Apple Classic White, not hand-made layouts

Classic White is a built-in Keynote master theme. Its typography, spacing, and contrast are already set, so your time goes into the science rather than nudging boxes around. Its named layouts (Title, Title & Bullets, Title, Bullets & Photo, Section, Statement, Big Fact, Quote, Photo, Blank) map cleanly onto the Markdown block types below.

Each layout holds a fixed amount of text. When words do not fit, that is a signal to cut words, not shrink the font. Following that rule keeps every slide readable from the back of a room, and figures drop into defined image regions instead of floating on the page.

## The four gates

Work moves forward one gate at a time. Each gate produces a checked file in the deck folder, and a failure sends the deck back rather than papering over the problem.

**Gate 1. Material dossier (`materials.md`)**
Before writing slides, lock the evidence for every page: verified DOIs and accessions (unknowns marked `[待确认]`), plus the exact figure type. Slides about a published paper use a real figure from that paper; person slides use a real photo; data slides use a figure made from real data; conceptual slides get a concrete drawing brief with zero invented numbers.

**Gate 2. Content review (`deck.md` + `review_log.md`)**
Write the five-block Markdown script (Title, Subtitle, Key Bullets <= 110 chars, Footer, Speaker Notes) and run at least three review rounds from three perspectives: scientific accuracy, audience logic, and plain human language without AI filler or em dashes. Gate 2 passes only when Round 3 closes with zero blocker issues.

**Gate 3. Figure QA (`figure_qa.md`)**
Check every figure on its own before touching Keynote. Slides about a paper use the real paper figure. Schematics are generated directly by an image model (web Gemini by default) as white infographics with an English title, several panels, and biology illustrations, at 16:9; draw.io and script-drawn boxes are not used. Reject and redraw any figure with illegible text, invented numbers, or wrong aspect ratio.

**Gate 4. Render QA (`render_qa.md`)**
Build the deck in Apple Classic White, export PDF, render every page to PNG, and inspect slide by slide for overlap, overflow, clipped titles, or wasted space. If text overflows, go back to Gate 2 and cut words; never shrink the font.

## Four occasions this fits

**Person introduction.** Introduce a visiting speaker or lab focus clearly with verified photos and concise framing.

**Literature talk.** Walk through a paper or body of work with every claim tied to its real published figures and citations.

**Project proposal.** Present a research question, public data plan, quantitative gates, and stop rules without clutter.

**Teaching.** Build lectures and methods seminars where pacing, clear diagrams, and spoken notes matter most.

## Demos

Two worked demos sit under `demos/`, both drawn from open research directions in grapevine genomics:

- `demos/31-str/`: genome-wide short tandem repeat (STR) variation (13 slides)
- `demos/17-inversions/`: large chromosomal inversions in grapevine populations (13 slides)

Each demo directory holds `deck.md` plus the four gate files (`materials.md`, `review_log.md`, `figure_qa.md`, `render_qa.md`) and rendered `deck.pdf`.

## Use it as an agent skill

[`skill/SKILL.md`](skill/SKILL.md) defines the four gates, checklists, and Classic White geometry for any AI agent (Cursor, Claude, Gemini, or any assistant that reads skill files). Every role (researcher, writer, reviewer, illustrator, layout) is model-agnostic and can be assigned to any model, bot, script, or person.

## Repository layout

```
topic-to-keynote/
├── README.md                 this file
├── USAGE.md / USAGE.zh.md    how to run the four gates, English and Chinese
├── skill/SKILL.md            the gated agent skill
├── templates/                slide script templates and Classic White master geometry
├── scripts/                  Markdown to Keynote validator and builder
├── tests/                    cross-platform regression tests
├── demos/                    worked examples (31-str, 17-inversions) with 4 gate files each
└── docs/DESIGN_NOTES.md      why these rules exist
```

## License

Code and original material are released under MIT. See [LICENSE](LICENSE). Third-party paper figures retain the licences recorded in each demo's `materials.md`. Three existing demo figures are CC BY-NC-ND 4.0. See [the figure licence decision](docs/FIGURE_LICENSE_DECISIONS.md).
