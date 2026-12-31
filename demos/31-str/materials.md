# Gate 1 Material Dossier: Genome-Wide STR Variation in Grapevine (Project 31)

## Run Metadata
- **Occasion:** Project proposal (open research direction 31)
- **Audience:** Plant genomics and evolutionary biology researchers
- **Single claim:** Calibrated against 72 paired long- and short-read grapevine genomes, a genome-wide STR catalogue distinguishes clonal somatic slippage from sexual population evolution and tests cis-regulatory allele-specific expression.
- **Slide budget:** 13 slides (Option A, ~13 minute talk)
- **Language mode:** English on-slide text + natural spoken Chinese Speaker Notes
- **Role assignment:** Researcher & Reviewer (Grok Bot), Writer (Grok Bot / Gemini), Illustrator (scripts + academic schematic model), Layout (build_keynote.py on macOS Classic White)
- **Exclusions:** No target-journal discussion, no authorship-order talk, no fabricated numbers or DOIs.

## Per-Slide Material Table

| Slide | Claim | Sources (verified DOI / accession) | Figure Type | Figure Source / URL | License | Status |
|---|---|---|---|---|---|---|
| 1 | Grapevine SSR work stopped at nine identity markers; paired long/short reads now enable genome-wide STR calibration. | `GCF_030704535.1`; `PRJNA1021789` | schematic | `figures/slide01.png` (to be drawn, journal style) | Original | schematic_ready |
| 2 | Fast stepwise slippage breaks LD with flanking SNPs, so SNP scans miss STR length variation. | `vitis-open-directions` Project 31 README & `03_project_31.md` | schematic | `figures/slide02.png` (to be drawn, journal style) | Original | schematic_ready |
| 3 | Three-stage design: long-read catalogue, paired short-read calibration, and three gated tests. | `GCF_030704535.1`; `PRJNA1021789` | schematic | `figures/slide03.png` (to be drawn, journal style) | Original | schematic_ready |
| 4 | Three hypotheses: H1 clonal vs sexual mutation spectra (primary), H2 population structure, H3 eSTR ASE (supporting). | Project 31 README & `03_project_31.md` | schematic | `figures/slide04.png` (to be drawn, journal style) | Original | schematic_ready |
| 5 | Overlap audit (2026-12-28) finds only SSR identity markers in grapevine; Peng 2026 provides 3D regulatory context. | Cipriani 2008 `doi:10.1186/1471-2229-8-127`; Peng 2026 `doi:10.1002/advs.202521838` | real paper figure | `figures/slide05.png`: Cipriani et al. 2008, BMC Plant Biol, Fig. 2B (cropped; SSR VVS2 electropherogram), from PMC2625351 | CC BY 2.0 | placed |
| 6 | Arabidopsis, olive, and rice STR studies define the analytical and figure blueprint. | Zhang 2025 `doi:10.1186/s13059-025-03720-5`; Xia 2026 `doi:10.64898/2026.10.21.760403` (preprint); Tan 2025 `doi:10.1016/j.jgg.2025.03.005` | real paper figure | `figures/slide06.png`: Zhang et al. 2025, Genome Biol, Fig. 2 (`/workspace/t2k-realfigs/zhang2025_fig2.png`) | CC BY-NC-ND 4.0 | placed |
| 7 | Public datasets span four tiers: PN_T2T reference, paired truth sets, clonal long reads, WGS panels, and RNA-seq. | `GCF_030704535.1`; `PRJNA1021789`; `PRJNA1219332`; `PRJEB106155`; `PRJEB100755`; `PRJNA393611`; `PRJNA994294`; `PRJEB95058`; `PRJNA1244791`; `PRJEB107006`; `PRJEB123002` (excluded) | schematic | `figures/slide07.png` (to be drawn, journal style) | Original | schematic_ready |
| 8 | Step 1 builds the 1 to 6 bp STR catalogue on PN_T2T with TRGT and inquiSTR and checks 9 VIVC SSR positive controls. | Dolzhenko 2024 `doi:10.1038/s41587-023-02057-3`; De Coster 2026 `doi:10.64898/2026.06.09.731080` (preprint); `GCF_030704535.1` | schematic (fallback) | `figures/slide08.png`, drawn by `figures/src/slide08.py`. TRGT (Dolzhenko 2024, Nat Biotechnol) is not open access (Europe PMC: oa = N), so no paper figure is placed. | Original | drawn |
| 9 | Step 2 calibrates short-read callers (ConSTRain / HipSTR) on 72 paired genomes; requires concordance >= 0.90 and r^2 >= 0.90. | Verbiest 2025 `doi:10.1038/s42003-025-08837-8`; Aliyev 2026 `doi:10.1186/s13059-026-04210-y`; `PRJNA1021789` | schematic (replaces paper figure) | `figures/slide09.png`, drawn by `figures/src/slide09.py`. Replaces Verbiest 2025 Fig. 4 (ConSTRain), CC BY-NC-ND 4.0, whose labels were too small in projection. | Original | drawn |
| 10 | Step 3 calls clonal somatic STR mutations in 24 Pinot noir clones (TRumut) and compares spectrum shape, never raw rates. | Kim 2026 `doi:10.64898/2026.11.23.762899` (preprint); `PRJEB106155` | schematic | `figures/slide10.png` (to be drawn, journal style) | Original | schematic_ready |
| 11 | Step 4 compares STR and SNP population structure on project 08 `panel_unrelated_2nd` within `panel_single_callset`. | Project 08 panels; `PRJEB123002` (do not merge) | schematic | `figures/slide11.png` (to be drawn, journal style) | Original | schematic_ready |
| 12 | Step 5 tests heterozygous STR length versus nearby ASE with a beta-binomial model, personalized reference, and WASP. | `PRJNA1244791`; `PRJEB107006` | schematic | `figures/slide12.png` (to be drawn, journal style) | Original | schematic_ready |
| 13 | Pre-locked stop rules (Gates G1 to G5) define fallback paths and downstream handoff to projects 05, 06, and 17. | Project 31 README Gates G1-G5 & `03_project_31.md` | schematic | `figures/slide13.png` (to be drawn, journal style) | Original | schematic_ready |

## Schematic Drawing Briefs (Academic Journal Style)

All schematics must follow Gate 3 visual rules: pure white background (`#FFFFFF`), flat 2D vector style, thin crisp lines (1 to 1.5 pt), muted academic palette (slate blue, teal, warm gray, soft ochre), clean small sans-serif labels. No dark backgrounds, no glow, no gradients, no 3D, no decorative poster art, and **zero invented numbers or fake axes**.

- **Slide 1 (`16:9` or `1:1`):** Minimal flat chromosome schematic showing a 2 to 6 bp tandem repeat array (color-coded repeat blocks) varying in copy number between two grapevine haplotypes, paired with a clean minimalist line-art Vitis leaf motif on pure white. Labels: `Haplotype 1`, `Haplotype 2`, `STR motif (1-6 bp)`.
- **Slide 2 (`1:1`, 1600x1600):** Two-row flat comparison diagram. Top row: `SNP locus` (two alleles `A / G`, tight LD bracket with flanking SNPs, `Captured by SNP scan`). Bottom row: `STR locus` (multiple repeat lengths `(AT)n`, dashed weak-LD bracket, `Missed by SNP scan`).
- **Slide 3 (`1:1`, 1600x1600):** Three-step vertical/horizontal box workflow with a hard filter gate: `1. Long-read catalogue (PN_T2T)` -> `2. Paired calibration gate (Keep / Drop)` -> `3. Three tests (H1 Spectra / H2 Structure / H3 ASE)`.
- **Slide 4 (`1:1`, 1600x1600):** Three stacked flat panels labeled `H1 (Primary): Clonal vs Sexual Spectra`, `H2: STR vs SNP Structure`, `H3 (Supporting): Heterozygous STR & ASE`, each with a clean abstract icon (bars without numeric ticks, two small cluster clouds, two haplotypes above a gene arrow).
- **Slide 7 (`1:1`, 1600x1600):** Four-tier data flow diagram on white background: `Reference (PN_T2T)`, `Paired truth (72 + 26)`, `Clonal long reads (24 clones)`, `WGS panels + RNA-seq` feeding into `Analysis pipeline`, with a crossed-out red-bordered box `Excluded: PRJEB123002 (pre-called)`.
- **Slide 10 (`1:1`, 1600x1600):** Side-by-side schematic comparing `Clonal somatic mutations (ONT + controls)` vs `Sexual population polymorphisms` across three conceptual dimensions: `Step size (+/-1 vs multi-step)`, `Expansion / contraction bias`, and `Motif preference`. No numeric axes or fake counts.
- **Slide 11 (`1:1`, 1600x1600):** Paired abstract clustering diagram on white background: `SNP structure` vs `Calibrated STR structure` on `panel_unrelated_2nd`, with a zoom-in inset showing closely related clonal cultivars resolved by STRs. No numeric coordinates.
- **Slide 12 (`1:1`, 1600x1600):** Locus schematic showing `Allele 1 (short STR)` and `Allele 2 (long STR)` upstream of a gene body with `Flanking SNP (conditioned)` and neutral schematic RNA read piles labeled `Allelic expression (beta-binomial + WASP)`. Do NOT depict one allele as consistently higher than the other.
- **Slide 13 (`1:1`, 1600x1600):** Clean flat decision tree: `Calibration >= 50%?` -> Yes: `Full population STR study` + handoff arrows to `05 Gene PAV`, `06 Pan-NLRome`, `17 Inversions`; No: `Long-read-only STR atlas`. Secondary branch: `eSTR >= 20?` -> Yes: `Main figure`; No: `Supplementary note`.

## Gate 3 figure record (2026-12-31)

Schematics were drawn with Pillow scripts in `figures/src/` (one script per figure, shared `style.py`). No image-generation model was used. Paper figures were scaled and centred on a white 1600 x 1600 canvas by `figures/src/prepare_paper_figures.py`; the figure content itself was not edited.

| Slide | File | Type | Attribution and licence |
|---|---|---|---|
| 1 | `figures/slide01.png` | schematic | Original drawing for this repo (MIT). The Title master does not place a figure, so this file is kept for completeness. |
| 2 | `figures/slide02.png` | schematic | Original drawing for this repo (MIT). |
| 3 | `figures/slide03.png` | schematic | Original drawing for this repo (MIT). |
| 4 | `figures/slide04.png` | schematic | Original drawing for this repo (MIT). Bar shapes and clusters are schematic, not measured values. |
| 5 | `figures/slide05.png` | real paper figure | Cipriani G, Marrazzo MT, Di Gaspero G, Pfeiffer A, Morgante M, Testolin R. A set of microsatellite markers with long core repeat optimized for grape (Vitis spp.) genotyping. BMC Plant Biology 8:127 (2008). Fig. 2B (cropped panel). doi:10.1186/1471-2229-8-127. CC BY 2.0. |
| 6 | `figures/slide06.png` | real paper figure | Zhang Z et al. Mutations of short tandem repeats explain abundant trait heritability in Arabidopsis. Genome Biology 26:242 (2025). Fig. 2. doi:10.1186/s13059-025-03720-5. CC BY-NC-ND 4.0. |
| 7 | `figures/slide07.png` | schematic | Original drawing for this repo (MIT). |
| 8 | `figures/slide08.png` | schematic (fallback) | Original drawing for this repo (MIT). Used because the TRGT paper is not open access. |
| 9 | `figures/slide09.png` | schematic | Original drawing for this repo (MIT). Replaces Verbiest et al. 2025, Communications Biology, Fig. 4 (ConSTRain; doi:10.1038/s42003-025-08837-8; CC BY-NC-ND 4.0), which was too small to read in projection. |
| 10 | `figures/slide10.png` | schematic | Original drawing for this repo (MIT). Bar shapes are schematic, not measured values. |
| 11 | `figures/slide11.png` | schematic | Original drawing for this repo (MIT). Clusters are schematic, not measured values. |
| 12 | `figures/slide12.png` | schematic | Original drawing for this repo (MIT). RNA read stacks are drawn equal on both alleles on purpose. |
| 13 | `figures/slide13.png` | schematic | Original drawing for this repo (MIT). |

Licence note: CC BY-NC-ND allows sharing with attribution for non-commercial use and does not allow distributing modified versions. The figures are placed unmodified apart from proportional scaling and white padding.

## Identifiers moved off the slides after Gate 4 round 1 (2026-12-31)

Slides now cite papers as author and year. The full DOIs and the accessions removed from the screen are kept here and in the corresponding Speaker Notes.

| Slide | DOIs moved to Speaker Notes | Accessions moved to Speaker Notes |
|---|---|---|
| 1 | none | `GCF_030704535.1` (PN_T2T reference); `PRJNA1021789` (72 paired genomes) |
| 3 | none | `GCF_030704535.1` (PN_T2T reference) |
| 5 | Cipriani 2008, `doi:10.1186/1471-2229-8-127`; Peng 2026, `doi:10.1002/advs.202521838` | none |
| 6 | Zhang 2025, `doi:10.1186/s13059-025-03720-5`; Xia 2026 (bioRxiv), `doi:10.64898/2026.10.21.760403`; Tan 2025, `doi:10.1016/j.jgg.2025.03.005` | none |
| 7 | none | `GCF_030704535.1` (PN_T2T reference); `PRJNA1219332` (26 paired genomes); `PRJEB106155` (24 Pinot noir clones); `PRJEB100755` (9 Plastivigne HiFi); `PRJNA393611` (population WGS (476)); `PRJNA994294` (population WGS (324)); `PRJEB95058` (population WGS (205)); `PRJEB123002` (pre-called set, kept separate); `PRJNA1244791` (Cabernet Sauvignon trio RNA-seq); `PRJEB107006` (Plastivigne 16 cultivars RNA-seq) |
| 8 | Dolzhenko 2024, `doi:10.1038/s41587-023-02057-3`; De Coster 2026, `doi:10.64898/2026.06.09.731080` | none |
| 9 | Verbiest 2025, `doi:10.1038/s42003-025-08837-8`; Aliyev 2026, `doi:10.1186/s13059-026-04210-y` | none |
| 10 | Kim 2026 (bioRxiv), `doi:10.64898/2026.11.23.762899` | `PRJEB106155` (24 Pinot noir clones) |
| 11 | none | `PRJEB123002` (pre-called set, kept separate) |
| 12 | none | `PRJNA1244791` (Cabernet Sauvignon trio RNA-seq); `PRJEB107006` (Plastivigne 16 cultivars RNA-seq) |
