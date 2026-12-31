# Scripts Interface Specification (`build_keynote.py`)

This folder holds the specification for `build_keynote.py`, the local macOS builder that turns a verified `deck.md` plus figure directory into an Apple Keynote Classic White `.key` deck and exported `.pdf`.

The runnable JXA driver will be added in a follow-up commit once macOS Keynote integration tests are finalized.

## Planned CLI interface

```bash
python3 scripts/build_keynote.py \
  --deck demos/31-str/deck.md \
  --figures demos/31-str/figures/ \
  --theme "Classic White" \
  --out build/31-str_20261231.key \
  --pdf build/31-str_20261231.pdf \
  --manifest build/31-str_20261231.sha256.json
```

## Input validation rules

Before opening Keynote, `build_keynote.py` must fail fast if any check fails:
1. Every slide section in `deck.md` defines a valid `Master` from the 17 names in `templates/classic_white_masters.md`.
2. Every slide contains all five required blocks (`Title`, `Subtitle`, `Key Bullets`, `Footer`, `Speaker Notes`).
3. Every referenced figure file exists and matches its declared slot ratio (`1:1`, `3:4`, `3:1`, `2:1`, or `16:9`) within +/- 5%.
4. Target output paths (`--out`, `--pdf`, `--manifest`) do not already exist (create-only safety; never overwrite an existing deck).

## Layout pseudocode (macOS Keynote via JXA)

```python
def build_keynote(deck_path, figures_dir, out_key, out_pdf, manifest_path):
    assert not os.path.exists(out_key), "Refusing to overwrite existing .key"
    assert not os.path.exists(out_pdf), "Refusing to overwrite existing .pdf"

    slides = parse_and_validate_deck(deck_path, figures_dir)

    # 1. Create a new Keynote document using the built-in Classic White theme
    doc = jxa_new_document(theme="Classic White", width=1920, height=1080)

    # 2. Populate each slide using native master placeholders only
    for s in slides:
        slide = jxa_add_slide(doc, master=s.master)
        jxa_set_placeholder_text(slide, role="title", text=s.title)
        jxa_set_placeholder_text(slide, role="subtitle", text=s.subtitle)
        if s.bullets:
            jxa_set_placeholder_bullets(slide, bullets=s.bullets)
        jxa_set_presenter_notes(slide, notes=s.speaker_notes)

        # Place figures strictly into native photo slots or approved 3:4 / 3:1 frames
        if s.figure_path:
            if s.slot == "native_square":
                jxa_replace_photo_placeholder(slide, s.figure_path)
            elif s.slot == "right_vertical_3x4":
                jxa_narrow_bullet_box(slide, max_width=940, left_margin=96)
                jxa_insert_image(slide, s.figure_path, x=1100, y=140, w=724, h=860)
            elif s.slot == "bottom_horizontal_3x1":
                jxa_shorten_bullet_box(slide, max_height=340)
                jxa_insert_image(slide, s.figure_path, x=96, y=640, w=1728, h=340)
            elif s.slot in ("wide_photo_2x1", "full_canvas_16x9"):
                jxa_insert_image_margin_safe(slide, s.figure_path, margin=96)

        # Overflow check: never shrink fonts
        if jxa_detect_text_overflow(slide):
            raise RuntimeError(f"Overflow on Slide {s.index}: return to Stage 3 and edit deck.md")

    # 3. Save .key, export .pdf, and write SHA-256 manifest
    jxa_save_and_export(doc, out_key=out_key, out_pdf=out_pdf)
    write_sha256_manifest(manifest_path, [deck_path, out_key, out_pdf])
```
