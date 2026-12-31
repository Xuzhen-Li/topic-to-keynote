# Gate 3 Figure QA Log: demos/31-str

Inspect every figure individually before Keynote layout. Academic standard: real paper figures or script plots first; drawn schematics must use pure white background, flat 2D lines, muted palette, clean sans-serif labels (no dark backgrounds, glow, gradients, 3D, or decorative art), legible text, zero fabricated numbers, exact slot ratio.

All schematics were drawn with Pillow scripts in `figures/src/`. No image-generation model was used. Every file is 1600 x 1600 (1:1), matching the square photo slot. Slide 1 uses the Title master, which does not place a figure; `slide01.png` is still drawn and checked.

Reviewer: executor, 2026-12-31 (CST). Each figure was opened at full size, and the set was checked again on the contact sheet `/workspace/t2k-contact/31-str_contact.png`.

## Round 1

| Slide | File | Figure Type | Target Ratio | Academic Style | Legibility | No Fabricated Data | Claim Match | Decision |
|---|---|---|---|---|---|---|---|---|
| 1 | `figures/slide01.png` | schematic | 1:1 | PASS: white, flat, two colours | PASS | PASS: only "1-6 bp" | PASS: two haplotypes, different STR lengths | PASS |
| 2 | `figures/slide02.png` | schematic | 1:1 | PASS | PASS | PASS | PASS: SNP locus in LD vs STR locus with weak LD | PASS |
| 3 | `figures/slide03.png` | schematic | 1:1 | PASS | FAIL: step number 3 sat on the connector into the H1 row | PASS | PASS | FAIL, redraw |
| 4 | `figures/slide04.png` | schematic | 1:1 | PASS | FAIL: H2 clusters were drawn as wavy lines and did not read as clusters | FAIL risk: bar heights could be read as measured spectra | PASS | FAIL, redraw |
| 5 | `figures/slide05.png` | real paper figure | 1:1 | PASS: Cipriani 2008 Fig. 2 | PASS with note: panel C axis labels are small in the source | PASS: published figure, unmodified | PASS: SSR electropherograms for cultivar identity | PASS |
| 6 | `figures/slide06.png` | real paper figure | 1:1 | PASS: Zhang 2025 Fig. 2 | PASS | PASS: published figure, unmodified | PASS: Arabidopsis STR landscape | PASS |
| 7 | `figures/slide07.png` | schematic | 1:1 | PASS | PASS | PASS: accessions and counts match the slide | PASS | PASS |
| 8 | `figures/slide08.png` | schematic (fallback) | 1:1 | PASS | PASS | PASS | PASS: TRGT and inquiSTR, nine VIVC SSR controls | PASS |
| 9 | `figures/slide09.png` | real paper figure | 1:1 | PASS: Verbiest 2025 Fig. 4 | PASS: workflow labels readable; matrix numbers are the paper's own example | PASS: published figure, unmodified | PASS: ConSTRain genotyping workflow | PASS |
| 10 | `figures/slide10.png` | schematic | 1:1 | PASS | PASS | FAIL risk: bar shapes had no note saying they are schematic | PASS | FAIL, add note |
| 11 | `figures/slide11.png` | schematic | 1:1 | PASS | PASS | PASS: clusters are unlabelled points, no values | PASS | PASS |
| 12 | `figures/slide12.png` | schematic | 1:1 | PASS | PASS | PASS: RNA read stacks equal on both alleles | PASS | PASS |
| 13 | `figures/slide13.png` | schematic | 1:1 | PASS | PASS | PASS: >= 50% and >= 20 are the slide's own gates | PASS | PASS |

Round 1 fixes:
- Slide 3: moved step number 3 to the left of the H1 row, above the connector.
- Slide 4: redrew the H2 clusters as separated point clouds; labelled the H1 bars and H2 clouds "schematic".
- Slide 10: added "Bar shapes are schematic, not measured values".
- Slide 8: materials had planned the TRGT paper figure. That article is not open access, so the slide uses an original schematic instead.

## Round 2

| Slide | File | Figure Type | Target Ratio | Academic Style | Legibility | No Fabricated Data | Claim Match | Decision |
|---|---|---|---|---|---|---|---|---|
| 1 | `figures/slide01.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 2 | `figures/slide02.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 3 | `figures/slide03.png` | schematic | 1:1 | PASS | PASS: number 3 no longer overlaps | PASS | PASS | PASS |
| 4 | `figures/slide04.png` | schematic | 1:1 | PASS | PASS: three clusters per panel | PASS: marked schematic | PASS | PASS |
| 5 | `figures/slide05.png` | real paper figure | 1:1 | PASS | PASS with note: panel C labels stay small because the source is low resolution | PASS | PASS | PASS |
| 6 | `figures/slide06.png` | real paper figure | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 7 | `figures/slide07.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 8 | `figures/slide08.png` | schematic (fallback) | 1:1 | PASS | PASS: smallest label 34 px | PASS | PASS | PASS |
| 9 | `figures/slide09.png` | real paper figure | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 10 | `figures/slide10.png` | schematic | 1:1 | PASS | PASS: note is 32 px | PASS: marked schematic | PASS | PASS |
| 11 | `figures/slide11.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 12 | `figures/slide12.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 13 | `figures/slide13.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |

Gate 3 result: PASS, 13 of 13 figures, after two rounds.

Notes:
- Smallest text drawn by the scripts is 32 px on a 1600 px canvas.
- Paper-figure credits and licences are in the speaker notes of slides 5, 6 and 9, and in `materials.md`.
- `python3 scripts/build_keynote.py demos/31-str/deck.md --check`: 0 errors, 0 warnings; every slide resolves its figure.

## Gate 4 round 1 revisions (2026-12-31)

| Slide | Finding in Keynote render | Action | Current decision |
|---|---|---|---|
| 5 | Cipriani 2008 Fig. 2 panel C was too small to read when projected. | Cropped panel B only (SSR VVS2, an established cultivar identity marker) from source pixels (8, 226, 586, 440) and enlarged it to the full width. Cropping a panel does not alter the content of the figure. Attribution remains CC BY 2.0. | PASS: allele labels and marker name are readable. |
| 7 | The schematic repeated eleven data accessions. | Kept PRJNA1021789 and replaced the other accessions with descriptions; changed the inequality to ≥. | PASS |
| 9 | Verbiest 2025 Fig. 4 is a single connected matrix workflow with small labels. Cropping one part would break the workflow, and the original figure does not show the calibration thresholds. | Replaced with an original schematic, `figures/src/slide09.py`, showing long-read truth, short-read calls, and the calibration gate. | PASS: white background, flat, labels ≥ 38 px, no invented data. |
| 13 | Figure used ASCII `>=`. | Changed to ≥. | PASS |

`figures/src/prepare_paper_figures.py` was rerun after removing slide 9 from it, so rerunning the script does not overwrite the new schematic.
