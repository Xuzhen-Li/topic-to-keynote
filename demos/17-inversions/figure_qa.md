# Gate 3 Figure QA Log: demos/17-inversions

> Current figures: 16:9 schematics generated directly by web Gemini, plus the real paper figures listed in `materials.md`. The opening rounds below are historical records of the earlier square figures. See the latest sections at the end for the current review.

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

## Gemini figures (2026-12-31, evening, CST)

The schematic figures were replaced by images generated directly by web Gemini in the white infographic style of the earlier spleen deck (16:9, 2688 x 1512). The Pillow scripts that drew the old square schematics were removed from this folder; `figures/src/prepare_paper_figures.py` stays for the real paper figures. Prompts and the chat link are in `figures/PROMPTS.md`. Real paper figures are unchanged.

Reviewer: executor. Each new image was opened and checked for spelling, numbers and terms against `deck.md`, invented data or fake charts, stray prompt text, and arrow direction. Gemini had already redrawn about 20 images for such problems before delivery.

| Slide | File | Source | Size | Check result |
|---|---|---|---|---|
| 1 | `figures/slide01.png` | Gemini infographic | 2688 x 1512 | PASS: inversion, breakpoints, false flip, graph bubble and suppressed recombination match the slide; PN_T2T |
| 2 | `figures/slide02.png` | Gemini infographic | 2688 x 1512 | PASS: 37 blocks and 1,506 sunflowers (Todesco 2020), 73 assemblies and 1,769 inversions (Zhou 2023) match deck.md |
| 3 | `figures/slide03.png` | real paper figure, unchanged | 1600 x 1600 | PASS (earlier check): Zhou 2019 Fig. 5 preprint, 1600 x 1600 |
| 4 | `figures/slide04.png` | real paper figure, unchanged | 1600 x 1600 | PASS (earlier check): Tattini 2015 Fig. 1, 1600 x 1600 |
| 5 | `figures/slide05.png` | Gemini infographic | 2688 x 1512 | PASS: KING kinship < 0.354 and < 0.0884 match deck.md |
| 6 | `figures/slide06.png` | Gemini infographic | 2688 x 1512 | PASS: PRJEB123002, MAF ≥ 0.05, 429 of 547 accessions and four re-called WGS panels match deck.md; flow keeps the two call sets apart |
| 7 | `figures/slide07.png` | real paper figure, unchanged | 1600 x 1600 | PASS (earlier check): Liu 2024 Fig. 1, 1600 x 1600 |
| 8 | `figures/slide08.png` | Gemini infographic | 2688 x 1512 | PASS: about 130 assemblies, ≥ 50 kb, SyRI and minigraph-cactus, BioSample check match deck.md |
| 9 | `figures/slide09.png` | Gemini infographic | 2688 x 1512 | PASS: PanGenie, 72 genomes PRJNA1021789, MAF ≥ 0.05, ≥ 90% and below 75% match deck.md |
| 10 | `figures/slide10.png` | Gemini infographic | 2688 x 1512 | PASS: three local PCA clusters AA, AB, BB; 1,000 matched windows and p < 0.01 match deck.md; clusters are unlabelled points |
| 11 | `figures/slide11.png` | Gemini infographic | 2688 x 1512 | PASS: Ignatieva 2025, SINGER, inverted repeats and Peng 2026 TAD boundaries match deck.md |
| 12 | `figures/slide12.png` | Gemini infographic | 2688 x 1512 | PASS: chr2 alternatives (deletion, cnLOH, assembly error) left open; chr11 table of read identities is drawn empty, no invented rows; coordinates marked unverified |
| 13 | `figures/slide13.png` | Gemini infographic | 2688 x 1512 | PASS: ≥ 80% candidate failure, European wild sylvestris without T2T assembly, unverified chr11 coordinates match deck.md |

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
| 9 | `figures/slide09.png` | PASS. PanGenie standard and inverted paths, 72 paired genomes, PRJNA1021789, MAF ≥ 0.05, AA, AB, BB and undetermined, pass at concordance ≥ 90%, stop below 75%. The 75% to 90% action remains [待确认] in deck.md and is not filled in on the figure. |
| 11 | `figures/slide11.png` | Unchanged. The incoming candidate failed because the inverted segment did not reverse one haplotype. A corrected redraw was not available. |
| 3, 7 | paper figures | Unchanged. CC BY-NC-ND 4.0, waiting for Jason. |

## Slide 11 corrected redraw (2027-01-01, CST)

Checked `17-inversions-slide11-candidate_v2.png` at full size and in crops.

| Slide | File | Decision |
|---|---|---|
| 11 | `figures/slide11.png` | PASS. Inside the inversion, the upper haplotype reads orange, teal, orange, blue, purple, with an arrow to the right. The lower haplotype reads purple, blue, orange, teal, orange, with an arrow to the left. The lower order is the reverse of the upper order. Crossing lineage ribbons are outside the inverted segment. The SINGER tree separates two haplotype groups. Right panel shows opposite arrows at the breakpoint repeats and a distance marker toward a chromatin loop. Note, not a blocker: the long-read confirmation panel still draws a mirrored sequence on one chromosome, and the reads below do not clearly span a breakpoint. This was already recorded as a suggestion on the earlier candidate. |

## Slide 11 v3 review (2027-01-01, CST)

Checked `17-inversions-slide11-candidate_v3.png` at full size and in crops.

| Slide | File | Decision |
|---|---|---|
| 11 | `figures/slide11.png` | PASS. Left panel still shows the inversion: upper segment orange, teal, orange, blue, purple with a right arrow; lower segment purple, blue, orange, teal, orange with a left arrow. Crossing ribbons stay outside the inverted segment. Long-read panel: one forward reference, middle orange, teal, orange, blue, purple, dashed lines at both breakpoints. Four long reads extend past both dashed lines. Between those lines each read reads purple, blue, orange, teal, orange, the reverse of the reference middle, and a left arrow marks that reversal. The flanks of the reads match the reference flanks. The SINGER tree and the right panel match the previous accepted drawing. |

## Slides 12 and 13 redraw review (2027-01-01, CST)

Candidates: slide 12 sha256 `4e72ba49309707f30eeefb615bf8d94729472c288d302ddede08449bf3f7ec53`; slide 13 sha256 `0a78c04c2aa07496910b86d18f85bafed70a99924a6ceba46d80f59141e32e0d`. Both are 2688 x 1512.

| Round | Slide | Check | Decision |
|---|---|---|---|
| 1 | 12 | Scientific content at full size and in crops. chr2 keeps deletion, cnLOH and assembly error side by side, each with a question mark. cnLOH shows two identical chromosome copies. chr11 spanning reads cover both breakpoints, and their middle segments are reversed relative to the reference. | PASS |
| 1 | 13 | Scientific content at full size and in crops. The same-genotype stop rule remains ≥ 80%. European wild sylvestris frequencies rely on short reads. Concordance ≥ 90% enters population short-read genotyping; concordance < 90% is excluded; population-wide concordance < 75% stops population short-read genotyping. CLR reads are supporting evidence only. | PASS |
| 2 | 12, 13 | Consistency with deck.md and the redraw request. Coordinates are reported after spanning-read validation. No coordinates or data charts were added. None of unverified, pending or [待确认] appears. The empty chr11 table is the decision-table icon, as in the previous figure, and its caption names it; it contains no invented read calls. The blank octagons on slide 13 are stop symbols, and each has a caption stating the rule. | PASS |
| 3 | 12, 13 | Projected size, about 1273 x 716. Both figures have white backgrounds, flat drawings, thin lines and muted colours. Labels are spelled correctly, readable and not repeated within either figure. Polish note, not a blocker: the deletion icon on slide 12 retains a connecting line across the missing segment, and the CLR reads on slide 13 do not show the reversed internal segments drawn above them. | PASS |

Remaining blockers: 0.
