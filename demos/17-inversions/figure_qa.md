# Gate 3 Figure QA Log: demos/17-inversions

Inspect every figure individually before Keynote layout. Academic standard: real paper figures or script plots first; drawn schematics must use pure white background, flat 2D lines, muted palette, clean sans-serif labels (no dark backgrounds, glow, gradients, 3D, or decorative art), legible text, zero fabricated numbers, exact slot ratio.

All schematics were drawn with Pillow scripts in `figures/src/`. No image-generation model was used. Every file is 1600 x 1600 (1:1), matching the square photo slot. Slide 1 uses the Title master, which does not place a figure; `slide01.png` is still drawn and checked.

Reviewer: executor, 2026-12-31 (CST). Each figure was opened at full size, and the set was checked again on the contact sheet `/workspace/t2k-contact/17-inversions_contact.png`.

## Round 1

| Slide | File | Figure Type | Target Ratio | Academic Style | Legibility | No Fabricated Data | Claim Match | Decision |
|---|---|---|---|---|---|---|---|---|
| 1 | `figures/slide01.png` | schematic | 1:1 | PASS | FAIL: arrows on the inverted chromosome were ambiguous | PASS | PASS | FAIL, redraw |
| 2 | `figures/slide02.png` | schematic (replaces non-OA paper figure) | 1:1 | PASS | FAIL: labels collided with the haplotype lines | PASS: no numbers | PASS: non-recombining haplotype block | FAIL, redraw |
| 3 | `figures/slide03.png` | real paper figure | 1:1 | PASS: Zhou 2019 Fig. 5, preprint | PASS | PASS: preprint figure, cropped only | PASS with note: background grape inversion figure; the slide text is about Wang 2026 and Khan 2026 | PASS |
| 4 | `figures/slide04.png` | real paper figure | 1:1 | PASS: Tattini 2015 Fig. 1 | PASS | PASS: published figure, unmodified | PASS: row D shows inversion signatures | PASS |
| 5 | `figures/slide05.png` | schematic | 1:1 | PASS | PASS | PASS: KING thresholds match the slide | PASS | PASS |
| 6 | `figures/slide06.png` | schematic | 1:1 | PASS | PASS | PASS: MAF and accession counts match the slide | PASS | PASS |
| 7 | `figures/slide07.png` | real paper figure | 1:1 | PASS: Liu 2024 Fig. 1 | PASS | PASS: published figure, unmodified | PASS: pangenome assemblies, panel c marks inversions | PASS |
| 8 | `figures/slide08.png` | schematic | 1:1 | PASS | PASS | PASS: ~130 assemblies and >= 50 kb match the slide | PASS | PASS |
| 9 | `figures/slide09.png` | schematic | 1:1 | PASS | FAIL: breakpoint labels and path labels were unclear | PASS: >= 90% and < 75% match the slide | PASS | FAIL, redraw |
| 10 | `figures/slide10.png` | schematic | 1:1 | PASS | PASS | PASS: 1,000 windows and p < 0.01 match the slide; clusters are schematic | PASS | PASS |
| 11 | `figures/slide11.png` | real paper figure | 1:1 | PASS: Ignatieva 2025 Fig. 9 | PASS with note: panel labels are small in the source | PASS: published figure, unmodified | PASS: ARG clades, inversion and age estimate | PASS |
| 12 | `figures/slide12.png` | schematic | 1:1 | PASS | FAIL: cell text overflowed the matrix | PASS: expected patterns only | PASS | FAIL, redraw |
| 13 | `figures/slide13.png` | schematic | 1:1 | PASS | PASS | PASS: thresholds come from the materials brief | PASS | PASS |

Round 1 fixes:
- Slide 1: replaced the ambiguous arrows with one "reference order" arrow and one "reversed order" arrow.
- Slide 2: moved labels off the haplotype lines. This schematic replaces Todesco 2020 Fig. 4, which is from a subscription article and is not placed in the repo.
- Slide 9: clarified the breakpoint nodes and the collinear and inverted path labels.
- Slide 12: resized the matrix cells and text, and rendered the Chinese "[待确认]" with a CJK font.

## Round 2

| Slide | File | Figure Type | Target Ratio | Academic Style | Legibility | No Fabricated Data | Claim Match | Decision |
|---|---|---|---|---|---|---|---|---|
| 1 | `figures/slide01.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 2 | `figures/slide02.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 3 | `figures/slide03.png` | real paper figure | 1:1 | PASS | PASS | PASS | PASS with note above | PASS |
| 4 | `figures/slide04.png` | real paper figure | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 5 | `figures/slide05.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 6 | `figures/slide06.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 7 | `figures/slide07.png` | real paper figure | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 8 | `figures/slide08.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 9 | `figures/slide09.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 10 | `figures/slide10.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 11 | `figures/slide11.png` | real paper figure | 1:1 | PASS | PASS with note: small source labels | PASS | PASS | PASS |
| 12 | `figures/slide12.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |
| 13 | `figures/slide13.png` | schematic | 1:1 | PASS | PASS | PASS | PASS | PASS |

Gate 3 result: PASS, 13 of 13 figures, after two rounds.

Notes:
- Smallest text drawn by the scripts is 36 px on a 1600 px canvas.
- Guo 2025 Fig. 5 was cropped from the preprint but not placed: the bioRxiv banner overlaps panel A, and no slide needs it.
- Paper-figure credits and licences are in the speaker notes of slides 3, 4, 7 and 11, and in `materials.md`.
- `python3 scripts/build_keynote.py demos/17-inversions/deck.md --check`: 0 errors, 0 warnings; every slide resolves its figure.

## Gate 4 round 1 revisions (2026-12-31)

| Slide | Finding in Keynote render | Action | Current decision |
|---|---|---|---|
| 6 | The schematic repeated four WGS accession numbers. | Replaced them with a description of four re-called WGS panels; kept PRJEB123002; changed the inequality to ≥. | PASS |
| 8, 9, 13 | Figures used ASCII `>=`. | Changed to ≥. | PASS |
| 11 | Ignatieva 2025 Fig. 9 has many dense tracks. Every panel spans nearly the full width, so cropping one panel would enlarge the text only slightly. | Replaced with an original conceptual schematic, `figures/src/slide11.py`, covering haplotype recombination, relative age, and TAD boundaries. No panel crop was used in this demo. | PASS: white background, flat, labels ≥ 38 px, marked schematic. |

`figures/src/prepare_paper_figures.py` was rerun after removing slide 11 from it, so rerunning the script does not overwrite the new schematic.
