# Scripts (`build_keynote.py`)

`build_keynote.py` validates a `deck.md` slide script (`--check`) and builds an Apple Keynote Classic White `.key` deck plus exported `.pdf` on macOS via JXA (`osascript -l JavaScript`).

Pure Python 3 standard library. No third-party packages required.

## Quick start

1. Validate a deck on any OS (Linux or macOS, without opening Keynote):

```bash
python3 scripts/build_keynote.py demos/31-str/deck.md --check
python3 scripts/build_keynote.py demos/17-inversions/deck.md --check
```

2. Build `.key` and `.pdf` on macOS:

```bash
python3 scripts/build_keynote.py demos/31-str/deck.md --out out/
python3 scripts/build_keynote.py demos/17-inversions/deck.md --out out/
```

## Options

- `--dry-run`: Print the per-slide layout plan (master, figure file and pixel size, figure box, text shown on the slide, text moved to presenter notes) without launching Keynote. Works on any OS.
- `--check`: Parse `deck.md`, verify all five blocks, check bullet counts (recommended 2 to 4 on bullet masters) and bullet lengths (default <= 110 chars), reject em dashes (`—`), and print all detected DOIs, BioProjects, assemblies, and `[待确认]` markers.
- `--strict`: Exit non-zero on warnings as well as errors during `--check` or `--dry-run`.
- `--require-figures`: Turn missing declared figures and declared aspect-ratio mismatches into errors.
- `--manifest`: Print a JSON SHA-256 manifest for the deck, its resolved figures, and `deck.pdf` in the same directory.
- `--verify-manifest FILE`: Compare current files with a saved JSON manifest or the latest `json delivery-manifest` fenced block in Markdown. Exit 1 if anything changed.
- `--app NAME`: Select a specific Keynote application.
- `--out DIR_OR_KEY`: Output directory (default `out/`) or explicit `.key` path. Create-only: if the target `.key` or `.pdf` already exists, a `_YYYYMMDD_HHMMSS` suffix is added automatically so existing files are never overwritten.
- `--figures DIR`: Optional directory containing `slide01.png`, `slide02.png`, etc. (defaults to `<deck_dir>/figures/`). Missing images are left as empty placeholders; fake images are never drawn.
- `--theme NAME`: Keynote theme name (default `Classic White`).
- `--app NAME`: Override Keynote application name. By default the script checks `/Applications/Keynote Creator Studio.app` (`Keynote Creator Studio`) and falls back to `Keynote`.
- `--max-bullet-chars N`: Bullet length warning threshold (default `110`).

## Requirements (for Keynote build)

- macOS with Apple Keynote installed (`/Applications/Keynote Creator Studio.app` or `/Applications/Keynote.app`).
- Python 3.9+.
- **First-run Automation permission:** On the first run, macOS prompts to allow Terminal (or your shell host) to control Keynote (*System Settings > Privacy & Security > Automation*). Approve once; subsequent builds run unattended.

## Supported `deck.md` formats and automatic master inference

The parser accepts both:
- Compact bold-label style (`## Slide N - Title`, `**Subtitle:**`, `**Key Bullets:**`, `**Footer / Boundary:**`, `**Speaker Notes:**`), with optional `Master:` and `Figure Slot:`.
- Explicit subheading style (`## Slide 01`, `- **Master:**`, `- **Figure Slot:**`, `### Title`, `### Subtitle`, `### Key Bullets`, `### Footer`, `### Speaker Notes`).

When `Master:` is omitted, the script infers the Classic White master automatically:
- Slide 1 -> `Title`, or `Title & Bullets` when `slide01` is a 16:9 figure
- Any later slide with a square `figures/slideNN.png` -> `Title, Bullets & Photo`
- Any later slide with a 16:9 `figures/slideNN.png` (aspect ratio within 0.06 of 16:9) -> `Title Only`, figure below the title
- Any later slide without a figure -> `Title & Bullets`

## Layout rules enforced by the script

- Uses only Classic White master placeholders (`defaultTitleItem`, `defaultBodyItem`, and native subtitle/photo slots). Never overrides font family or font size.
- Right vertical figures (`3:4`) narrow the body box on the left and place the image at `x = 960..1824` (preserving the `96 px` right margin).
- Bottom horizontal figures (`3:1`) place the image below the body box from `x = 96` across `1728 px` width (preserving `96 px` left and right margins).
- 16:9 figures are placed large below the native title, inside `x = 96..1824`: content slides from `y = 268` to `y = 984`, the cover from `y = 290` to `y = 984` (below the subtitle). The image is fitted with its aspect ratio kept and centred. Native titles and subtitles remain visible; bullets are cleared from the canvas and appended to presenter notes.
- An explicit `Blank` master on a 16:9 figure slide shows only the figure, inside `y = 96..984` (about `1579 x 888`). Title, subtitle, and bullets move to presenter notes. This layout is opt-in.
- Speaker Notes (plus Footer reference) are written into Keynote `presenterNotes`. Footer text is not displayed on the projected slide.
- If a requested master is missing, a figure cannot be inserted, or an export is missing, the build exits non-zero. Any output already written is kept for inspection.

## Tests

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

Run from the repository root. These tests use only the Python standard library and do not open Keynote.
