# Gate 3 Figure QA Log: demos/31-str

> Current figures: 16:9 schematics generated directly by web Gemini, plus the real paper figures listed in `materials.md`. The opening rounds below are historical records of the earlier square figures. See the latest sections at the end for the current review.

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

## Gemini figures (2026-12-31, evening, CST)

The schematic figures were replaced by images generated directly by web Gemini in the white infographic style of the earlier spleen deck (16:9, 2688 x 1512). The Pillow scripts that drew the old square schematics were removed from this folder; `figures/src/prepare_paper_figures.py` stays for the real paper figures. Prompts and the chat link are in `figures/PROMPTS.md`. Real paper figures are unchanged.

Reviewer: executor. Each new image was opened and checked for spelling, numbers and terms against `deck.md`, invented data or fake charts, stray prompt text, and arrow direction. Gemini had already redrawn about 20 images for such problems before delivery.

| Slide | File | Source | Size | Check result |
|---|---|---|---|---|
| 1 | `figures/slide01.png` | Gemini infographic | 2688 x 1512 | PASS: title and labels spelled correctly; "1 to 6 bp motifs", PN_T2T and 72 paired genomes match deck.md; no data chart |
| 2 | `figures/slide02.png` | Gemini infographic | 2688 x 1512 | PASS: slippage, linkage break and clonal vs sexual panels match the slide; no numbers beyond "1 to 6 bp motifs" |
| 3 | `figures/slide03.png` | Gemini infographic | 2688 x 1512 | PASS: three stages and two gates in order; PRJNA1021789 matches deck.md |
| 4 | `figures/slide04.png` | Gemini infographic | 2688 x 1512 | PASS with note: H1 and H2 marked primary and supporting as in deck.md; cluster dots are unlabelled sketches, not data |
| 5 | `figures/slide05.png` | real paper figure, unchanged | 1600 x 1600 | PASS (earlier check): Cipriani 2008 Fig. 2B, 1600 x 1600 |
| 6 | `figures/slide06.png` | real paper figure, unchanged | 1600 x 1600 | PASS (earlier check): Zhang 2025 Fig. 2, 1600 x 1600 |
| 7 | `figures/slide07.png` | Gemini infographic, corrected redraw | 2688 x 1512 | PASS: stray caption line "Paired long-read and short-read icons" is gone in the corrected file; 72 paired genomes, PRJNA1021789, 26 more pairs, 24 Pinot noir clones and 9 Plastivigne cultivars match deck.md |
| 8 | `figures/slide08.png` | Gemini infographic | 2688 x 1512 | PASS: TRGT (Dolzhenko 2024), inquiSTR (De Coster 2026) and nine VIVC SSR markers match deck.md |
| 9 | `figures/slide09.png` | Gemini infographic | 2688 x 1512 | PASS: concordance ≥ 0.90, r² ≥ 0.90, < 80 bp and 50% match deck.md; ConSTRain, HipSTR, Verbiest 2025, Aliyev 2026 |
| 10 | `figures/slide10.png` | Gemini infographic | 2688 x 1512 | PASS with note: spectrum curves have no axes or values and are labelled by comparison type; 24 Pinot noir clones and "fewer than 10" match deck.md |
| 11 | `figures/slide11.png` | Gemini infographic | 2688 x 1512 | PASS with note: the side-by-side STR and SNP structure panels are drawn as stacked bars with no axis or values; they read as a sketch, but check on the render that they are not taken as measured ancestry |
| 12 | `figures/slide12.png` | Gemini infographic | 2688 x 1512 | PASS: within-heterozygote beta-binomial test, WASP, flanking SNP conditioning and independent genotype count match deck.md |
| 13 | `figures/slide13.png` | Gemini infographic | 2688 x 1512 | PASS: fewer than 20 eSTRs, fewer than 50% retained, projects 05, 06, 17 and 13 match deck.md |

Gemini chat: https://gemini.google.com/app/c8f705ea5ee0a869

Gate 3 result for the new figures: PASS, 13 of 13, with the notes above.

Both demo decks were subsequently rebuilt on the Mac on 2026-12-31, and the exported PDFs were reviewed in `render_qa.md`.


## Follow-up figure review (2027-01-01, CST)

Reviewed the current figures in the exported PDF. Existing images were retained. Pending redraw prompts and conditional replacements for CC BY-NC-ND paper figures are listed in `figures/GEMINI_JOBS.md`. See `review_log.md` for the slide-by-slide findings.

All figure files were retained unchanged when the visible credits were added on 2027-01-01. CC BY-NC-ND figures awaiting a decision are listed in [FIGURE_LICENSE_DECISIONS.md](../../docs/FIGURE_LICENSE_DECISIONS.md).

## Replacement review (2027-01-01, CST)

Re-checked the incoming candidates at full size before replacing the files.

| Slide | File | Decision |
|---|---|---|
| 9 | `figures/slide09.png` | PASS. ConSTRain vs HipSTR, concordance ≥ 0.90, length r² ≥ 0.90, failed strata dropped, and long reads only if fewer than 50% pass. Repeated labels from the previous figure are gone. |
| 10 | `figures/slide10.png` | PASS. 24 Pinot noir clones, TRumut, Oxford Nanopore same-platform replicates, and H1 comparisons by step size, expansion or contraction, and motif preference. No result curves. Stop if fewer than 10 clonal samples pass QC. |
| 11 | `figures/slide11.png` | PASS. Unrelated grapevines, one calling pipeline, pre-called data excluded at MAF 0.05, and the H2 question without ancestry bars. Jackknife blocks of 1 to 5 Mb. |
| 6 | `figures/slide06.png` | Unchanged. CC BY-NC-ND 4.0 paper figure, waiting for Jason. |
