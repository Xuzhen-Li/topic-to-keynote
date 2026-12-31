---
name: topic-to-keynote
description: End-to-end research talk workflow that turns a topic into a verified Markdown slide script and an Apple Keynote Classic White deck. Use when preparing a person introduction, literature talk, research proposal, or teaching lecture.
---

# topic-to-keynote

Turn a talk topic into a verified Markdown slide script (`deck.md`) and a clean Apple Keynote deck built strictly on the built-in Classic White theme.

## When to use

Use this skill whenever a user wants to go from a talk topic or rough notes to a finished Keynote presentation across four common academic and technical occasions:
- Person introduction (introducing a speaker, candidate, or lab)
- Literature talk (journal club, paper walkthrough, or topical review)
- Project proposal (research direction, hypotheses, data plan, quantitative gates, and stop rules)
- Teaching (course lecture, workshop, or methods seminar)

Do not use this skill as a standalone visual restyler for slides whose scientific claims have not been verified.

## Roles (model-agnostic)

Assign four roles explicitly at the start of every run. Any role may be handled by a web model (such as web Gemini), a local coding agent, a script, or the user directly.

| Role | Responsibility |
|---|---|
| `researcher` | Verify citations, DOIs, PMIDs, dataset accessions, scoop status, and real open-access figures |
| `writer` | Draft `deck.md`, enforce bullet conciseness, write natural Speaker Notes free of AI phrasing |
| `illustrator` | Generate quantitative plots via code and conceptual schematics via the chosen image model at exact slot ratios |
| `layout` | Map `deck.md` onto Apple Classic White masters in Keynote, check overflow, export PDF, and record hashes |

## Stage 1: Ask (mandatory scoping before work)

Ask six groups of questions before searching or drafting. If the user is away and pre-authorized autonomous defaults, apply the stated defaults and log them in the run header.

1. **Occasion:** Person introduction, literature talk, project proposal, or teaching.
2. **Audience and single claim:** Who is listening, what background they have, and the one claim the deck must establish.
3. **Page count (4 options; default = Option A):**
   - **Option A (default):** Derive from talk length at 55 to 60 seconds per slide.
   - **Option B:** Exact page count provided by the user.
   - **Option C:** Preset tier: short (8 to 10 slides), standard (12 to 16 slides), seminar (25 to 35 slides).
   - **Option D:** Unconstrained length determined by logical sections.
4. **Language mode:** Default = English on-slide text + Chinese Speaker Notes (technical terms untranslated). Alternatives: all English, all Chinese, or bilingual titles with English bullets.
5. **Role assignment:** Confirm which model, bot, or person handles `researcher`, `writer`, `illustrator`, and `layout`.
6. **Boundaries and exclusions:** Confirm private vs public scope, read-only paths, and forbidden content (for example, exclude journal targets and authorship-order talk in scientific proposals).

## Stage 2: Research (source directory)

Collect real, verifiable material tailored to the occasion. Never fabricate a DOI, accession, statistic, or quote. Mark any unverified item explicitly as `[待确认]`.

| Layer / Occasion | Primary sources to check |
|---|---|
| Verification layer (all decks) | Crossref, Europe PMC, PubMed, NCBI Datasets, ENA Portal, GEO/SRA, GitHub repositories |
| Person introduction | Official lab homepage, ORCID, Google Scholar, institutional directory, Wikimedia Commons / official press photos |
| Literature talk | Publisher OA full text, Europe PMC OA figures, bioRxiv/medRxiv (label preprints clearly), supplementary tables, code repos |
| Project proposal / data | NCBI RefSeq/GenBank (`GCF_`/`GCA_`), ENA/SRA (`PRJNA`/`PRJEB`), GEO (`GSE`), ENCODE, FAOSTAT, GBIF, domain databases |
| Teaching | HHMI BioInteractive, NCBI Bookshelf, OpenStax, Wikimedia Commons, PDB Molecule of the Month, Reactome, Our World in Data |

## Stage 3: Draft `deck.md` (single source of truth)

Write `deck.md` completely before touching Keynote.

### Required file header
Include a Slide Index table at the top of `deck.md`:
`| Slide | Master | Figure Slot & Ratio | Core Claim |`

### Required five blocks per slide
Every slide must contain:
1. `### Title` (concise headline, <= 10 English words)
2. `### Subtitle` (one framing line)
3. `### Key Bullets` (2 to 4 short bullets, ~12 to 18 words each; omit on full-photo, quote, or big-fact masters)
4. `### Footer` (verified citations, accessions, and scope boundary)
5. `### Speaker Notes` (natural spoken script carrying full numerical detail, caveats, and transitions)

### Style and anti-AI check (run before Stage 4)
- Ban em dashes (`—`) and arrow glyphs (`->`) in prose sentences.
- Ban AI marketing filler: `leverage`, `empower`, `seamless`, `robust`, `comprehensive`, `cutting-edge`, `unlock`, `streamline`, `one-stop`, `effortlessly`, `paradigm shift`.
- Keep technical terms in English without forced translation.
- No journal-target or co-first authorship talk in scientific proposals.

## Stage 4: Build Keynote (Apple Classic White rules)

Build the deck exclusively on the built-in Apple Keynote **Classic White** theme (1920 x 1080 canvas, 96 px safe margins). See `templates/classic_white_masters.md` for all 17 master names and geometry.

### Hard layout rules
- Use only the 17 built-in Classic White masters. Preserve native theme fonts, font sizes, line spacing, and contrast.
- **Forbidden:** shrinking body font size to fit overflow, or creating hand-placed text boxes outside master placeholders.
- **Permitted adjustment:** slightly narrowing or shortening the native `Title & Bullets` text box inside the 96 px margins to leave clean room for an approved image frame.
- **Permitted image-frame exception:** because Keynote locks aspect ratio on built-in photo placeholders, you may create a new image frame inside the 96 px margins for two specific layouts: right vertical image (`3:4`) and bottom horizontal image (`3:1`).

### Figure aspect ratios tied to slot

| Slot | Ratio | Target pixels | Master / placement |
|---|---|---|---|
| Native square photo | `1:1` | `1600 x 1600` | `Title, Bullets & Photo` (`960, 100`, `860 x 880`) |
| Right vertical slot | `3:4` | `1200 x 1600` | `Title & Bullets` + margin-safe right image frame |
| Bottom horizontal slot | `3:1` | `2400 x 800` | `Title & Bullets` + margin-safe bottom image frame |
| Wide photo master | `2:1` | `2400 x 1200` | `Photo` or `Title & Photo` |
| Full-canvas figure | `16:9` | `2688 x 1512` | `Blank` or `Title Only` inside margins |

## Figure rules

1. **Data figures via scripts:** Generate plots, distributions, and benchmarks from real data using Python, R, or reproducible scripts.
2. **Real figures first:** When discussing a published paper or a person, use a verified open-access paper figure or verified real photograph with attribution before drawing anything new.
3. **Schematics via image model:** For conceptual mechanisms or workflows not available as CC BY / PD diagrams, generate directly using the active image model's default style (such as web Gemini). Do not pause to ask the user to approve a style sample before batch generation.
4. **Non-negotiable QA:** Every figure must pass three checks: legible text, real data/labels, and zero fabricated numbers or citations. Match the exact target ratio before inserting into Keynote.

## Rework loop and audit trail

- **Overflow rework loop:** If any slide overflows its Classic White text placeholder or collides with an image frame during Stage 4, do not tweak fonts. Stop layout, edit `deck.md` in Stage 3 (tighten bullets or split the slide), and rebuild.
- **Create-only safety:** Never overwrite or delete existing user files without explicit permission. Write new versioned outputs when iterating.
- **Audit trail:** Compute and record `sha256sum` for `deck.md`, figure assets, the built `.key` file, and the exported `.pdf` at the end of every build.
