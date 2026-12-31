# Gate 1 Material Dossier: Large Inversions in Grapevine Populations (Project 17)

## Run Metadata
- **Occasion:** Project proposal (open research direction 17)
- **Audience:** Evolutionary genomics and plant population genetics researchers
- **Single claim:** Filtering assembly-flip artifacts with read-backed error masks and same-genotype concordance, graph-based breakpoint genotyping across harmonised grapevine genomes resolves polymorphic megabase-scale inversions, their recombination suppression, and their population differentiation.
- **Slide budget:** 13 slides (Option A, ~13 minute talk)
- **Language mode:** English on-slide text + natural spoken Chinese Speaker Notes
- **Role assignment:** Researcher & Reviewer (Grok Bot), Writer (Grok Bot / Gemini), Illustrator (scripts + academic schematic model), Layout (build_keynote.py on macOS Classic White)
- **Exclusions:** No target-journal discussion, no authorship-order talk, no fabricated numbers or DOIs; unknown chr2/chr11 coordinates and CLR citation marked `[待确认]`.

## Per-Slide Material Table

| Slide | Claim | Sources (verified DOI / accession) | Figure Type | Figure Source / URL | License | Status |
|---|---|---|---|---|---|---|
| 1 | Megabase-scale inversions suppress heterozygote recombination; graph genotyping and ARG tests move beyond unfiltered SV counting. | `GCF_030704535.1`; Project 17 README & `06_project_17.md` | schematic | `figures/slide01.png` (to be drawn, journal style) | Original | schematic_ready |
| 2 | Sunflower (Todesco 2020) and rice (Zhou 2023) define the cross-species analytical benchmark for evolutionary inversion studies. | Todesco 2020 `doi:10.1038/s41586-020-2467-6`; Zhou 2023 `doi:10.1038/s41467-023-37004-y` (PMC10030860) | schematic (replaces paper figure) | `figures/slide02.png`, drawn by `figures/src/slide02.py`. Todesco 2020 Fig. 4 is from a subscription article (not open access; the preprint is all rights reserved), so it is not placed in this public repo. | Original | drawn |
| 3 | Recent grapevine studies count assembly inversions (Wang 2026, Khan 2026, PRJNA1524368), leaving genome-wide frequency, age, and maintenance open. | Wang 2026 `doi:10.1038/s41477-026-02442-1`; Khan 2026 `doi:10.1038/s41597-026-06910-3`; `PRJNA1524368` | real paper figure | `figures/slide03.png`: Zhou et al. 2019, Nat Plants, Fig. 5, cropped from the bioRxiv preprint v2 page (`/workspace/t2k-realfigs-src/zhou2019_v2_preprint_b.pdf`, p. 42). Background figure, labelled Zhou 2019, not Wang or Khan. | CC BY-NC-ND 4.0 (preprint) | placed |
| 4 | Distinct read and assembly signatures separate real inversions from scaffolding and assembly-flip artifacts (filtered via P28 and P29). | Tattini 2015 `doi:10.3389/fbioe.2015.00092`; Project 28 & 29 | real paper figure | `figures/slide04.png`: Tattini et al. 2015, Front Bioeng Biotechnol, Fig. 1 (copy from `vitis-open-directions/figures/verified_20261224/S18_commons_sv_detection_signatures.png`) | CC BY 4.0 | placed |
| 5 | Three harmonised sample panels from project 08 match distinct population-genetic tasks (`panel_dedup_clone`, `panel_unrelated_2nd`, `panel_single_callset`). | Project 08 README & Project 17 README | schematic | `figures/slide05.png` (to be drawn, journal style) | Original | schematic_ready |
| 6 | Hard data rule: never merge pre-called `PRJEB123002` (MAF >= 0.05; 429/547 reuse Dong 2023) with re-called WGS panels. | `PRJEB123002`; `PRJNA393611`; `PRJNA994294`; `PRJEB95058`; `PRJNA388292` | schematic | `figures/slide06.png` (to be drawn, journal style) | Original | schematic_ready |
| 7 | Locked reference and graph backbone: PN_T2T (`uhad061`), grapevine pangenome (`s41588-024-01967-5`), and graph inversion calling (Romain 2026). | Shi 2023, PN_T2T `doi:10.1093/hr/uhad061` (`GCF_030704535.1`); Liu 2024, pangenome `doi:10.1038/s41588-024-01967-5`; Romain 2026 `doi:10.1093/nargab/lqag125` | real paper figure | `figures/slide07.png`: Liu et al. 2024, Nat Genet, Fig. 1 (`/workspace/t2k-realfigs/liu2024_fig1.png`) | CC BY-NC-ND 4.0 | placed |
| 8 | Step 1 discovers >= 50 kb inversions with SyRI and minigraph-cactus on ~130 assemblies, filters P28/P29 artifacts, and validates breakpoints with long reads. | Project 17 README (AM06, AM18) & `06_project_17.md` | schematic | `figures/slide08.png` (to be drawn, journal style) | Original | schematic_ready |
| 9 | Step 2 calibrates PanGenie graph genotypes (AM07) on 72 paired genomes (`PRJNA1021789`): requires >= 90% concordance, stops if < 75%. | `PRJNA1021789`; Project 17 README (AM07) & `06_project_17.md` | schematic | `figures/slide09.png` (to be drawn, journal style) | Original | schematic_ready |
| 10 | Step 3 tests classic three-cluster local PCA (AA/AB/BB), F_ST, and inversion-SNP LD against 1,000 matched same-arm control windows. | Project 17 README & `06_project_17.md` | schematic | `figures/slide10.png` (to be drawn, journal style) | Original | schematic_ready |
| 11 | Step 4 tests recombination suppression on the project 10 ARG (Ignatieva 2025), estimates relative age (SINGER), and checks 3D TAD boundaries (Peng 2026). | Ignatieva 2025 `doi:10.1093/molbev/msaf190`; Peng 2026 `doi:10.1002/advs.202521838` | schematic (replaces paper figure) | `figures/slide11.png`, drawn by `figures/src/slide11.py`. Replaces Ignatieva et al. 2025, MBE, Fig. 9 (CC BY 4.0), whose labels were too small in projection. | Original | drawn |
| 12 | Single-case discipline: chr2 keeps deletion, cnLOH, and assembly error open; chr11 awaits preregistered read-identity table; coordinates `[待确认]`. | Project 17 README (`[待确认]` coordinates) | schematic | `figures/slide12.png` (to be drawn, journal style) | Original | schematic_ready |
| 13 | Pre-locked stop rules (>= 80% artifact -> P29 audit; low-MAF -> breakpoint/TAD note), European wild *sylvestris* limitation, and `[待确认]` items. | Project 17 README & `06_project_17.md` | schematic | `figures/slide13.png` (to be drawn, journal style) | Original | schematic_ready |

## Schematic Drawing Briefs (Academic Journal Style)

All schematics must follow Gate 3 visual rules: pure white background (`#FFFFFF`), flat 2D vector style, thin crisp lines (1 to 1.5 pt), muted academic palette (slate blue, teal, warm gray, muted coral), clean small sans-serif labels. No dark backgrounds, no glow, no gradients, no 3D, no decorative poster art, and **zero invented numbers or fake axes**.

- **Slide 1 (`16:9` or `1:1`):** Minimal flat academic chromosome diagram showing two aligned homologs: `Standard (A-B-C-D)` and `Inverted (A-C-B-D)` with reversed orientation arrow across the inverted segment and a crisp `X` symbol labeled `Suppressed recombination in heterozygotes`.
- **Slide 5 (`1:1`, 1600x1600):** Clean flat three-panel filtering funnel from Project 08: `Raw WGS` -> `panel_dedup_clone (KING < 0.354)` -> `panel_unrelated_2nd (KING < 0.0884; primary SFS/LD/selection)`, alongside a parallel track `panel_single_callset (re-called from raw reads)`.
- **Slide 6 (`1:1`, 1600x1600):** Flat two-lane separation diagram with a bold vertical barrier labeled `Never merge`: left lane `Re-called WGS panels (PRJNA393611, PRJNA994294, PRJEB95058, PRJNA388292)` -> `SFS / LD / Rare variants / Load`; right lane `Pre-called PRJEB123002 (MAF >= 0.05; 429/547 reuse Dong 2023)` -> `Separate audit only`.
- **Slide 8 (`1:1`, 1600x1600):** Four-stage horizontal/vertical filtering funnel: `~130 assemblies` -> `SyRI ∩ minigraph-cactus (>= 50 kb)` -> `Remove P28 HMM-Flagger & P29 false flips` -> `Long-read spanning breakpoint validation (BioSample verified)`.
- **Slide 9 (`1:1`, 1600x1600):** Flat pangenome graph bubble diagram showing a split between `Collinear path (AA)` and `Inverted path (BB)`, with short reads mapping across breakpoints into four classification boxes: `AA`, `AB`, `BB`, `Undetermined`, plus a calibration gate box `72 paired genomes (PRJNA1021789): >= 90% pass, < 75% stop`.
- **Slide 10 (`1:1`, 1600x1600):** Two-panel flat conceptual schematic (no numeric ticks): left panel shows `Local PCA` with three distinct clean clusters labeled `AA`, `AB`, `BB`; right panel shows a chromosome arm with an `Inverted locus` compared against `Matched non-inverted windows (same arm, same background recombination)`.
- **Slide 12 (`1:1`, 1600x1600):** Clean flat 3x3 diagnostic matrix table for the chr2 single-case discipline: columns `Deletion`, `cnLOH`, `Assembly error`; rows `Read depth`, `Heterozygosity`, `Spanning long reads`, with schematic check/drop icons (no invented numeric measurements).
- **Slide 13 (`1:1`, 1600x1600):** Flat decision tree of pre-locked stop rules: `>= 80% assembly-flip artifacts or < 75% concordance?` -> Yes: `Pivot to P29 artifact audit`; No -> `Polymorphic (MAF >= 0.05) & >= 2 suppressed loci?` -> Yes: `Full population & evolutionary study`; No: `Breakpoint mechanism & 3D TAD boundary study`.

## Gate 3 figure record (2026-12-31)

Schematics were drawn with Pillow scripts in `figures/src/` (one script per figure, shared `style.py`). No image-generation model was used. Paper figures were scaled and centred on a white 1600 x 1600 canvas by `figures/src/prepare_paper_figures.py`; the figure content itself was not edited.

| Slide | File | Type | Attribution and licence |
|---|---|---|---|
| 1 | `figures/slide01.png` | schematic | Original drawing for this repo (MIT). The Title master does not place a figure, so this file is kept for completeness. |
| 2 | `figures/slide02.png` | schematic | Original drawing for this repo (MIT). Concept of a non-recombining haplotype block, no numbers. Used instead of Todesco et al. 2020, Nature, Fig. 4, because that article is not open access and its preprint is all rights reserved. |
| 3 | `figures/slide03.png` | real paper figure | Zhou Y, Minio A, Massonnet M, et al. The population genetics of structural variants in grapevine domestication. Nature Plants 5:965-979 (2019). Fig. 5, from the bioRxiv preprint 10.1101/508119 v2. CC BY-NC-ND 4.0. The published article is not open access, so the preprint version is used. |
| 4 | `figures/slide04.png` | real paper figure | Tattini L, D'Aurizio R, Magi A. Detection of genomic structural variants from next-generation sequencing data. Frontiers in Bioengineering and Biotechnology 3:92 (2015). Fig. 1. doi:10.3389/fbioe.2015.00092. CC BY 4.0. |
| 5 | `figures/slide05.png` | schematic | Original drawing for this repo (MIT). |
| 6 | `figures/slide06.png` | schematic | Original drawing for this repo (MIT). |
| 7 | `figures/slide07.png` | real paper figure | Liu Z et al. Grapevine pangenome facilitates trait genetics and genomic breeding. Nature Genetics 56:2804-2814 (2024). Fig. 1. doi:10.1038/s41588-024-01967-5. CC BY-NC-ND 4.0. |
| 8 | `figures/slide08.png` | schematic | Original drawing for this repo (MIT). |
| 9 | `figures/slide09.png` | schematic | Original drawing for this repo (MIT). |
| 10 | `figures/slide10.png` | schematic | Original drawing for this repo (MIT). Clusters are schematic, not measured values. |
| 11 | `figures/slide11.png` | schematic | Original drawing for this repo (MIT). Conceptual schematic, no measured data. Replaces Ignatieva A et al. 2025, Molecular Biology and Evolution, Fig. 9 (doi:10.1093/molbev/msaf190; CC BY 4.0), which was too small to read in projection. |
| 12 | `figures/slide12.png` | schematic | Original drawing for this repo (MIT). Matrix cells give expected patterns, not measurements. |
| 13 | `figures/slide13.png` | schematic | Original drawing for this repo (MIT). |

Guo et al. 2025 Fig. 5 (preprint CC BY-NC-ND 4.0) was cropped from the preprint page but not placed: the bioRxiv licence banner overlaps the top of panel A, and no slide in the current deck is about that figure. The crop stays outside the repo in `/workspace/t2k-gate3-work/`.

## Identifiers moved off the slides after Gate 4 round 1 (2026-12-31)

Slides now cite papers as author and year. The full DOIs and the accessions removed from the screen are kept here and in the corresponding Speaker Notes.

| Slide | DOIs moved to Speaker Notes | Accessions moved to Speaker Notes |
|---|---|---|
| 1 | none | `GCF_030704535.1` (PN_T2T reference) |
| 2 | Todesco 2020, `doi:10.1038/s41586-020-2467-6`; Zhou 2023, `doi:10.1038/s41467-023-37004-y` | none |
| 3 | Wang 2026, `doi:10.1038/s41477-026-02442-1`; Khan 2026, `doi:10.1038/s41597-026-06910-3` | `PRJNA1524368` (2.29 Mb supergene project) |
| 4 | Tattini 2015, `doi:10.3389/fbioe.2015.00092` | none |
| 6 | none | `PRJNA393611` (population WGS (476)); `PRJNA994294` (population WGS (324)); `PRJEB95058` (population WGS (205)); `PRJNA388292` (population WGS) |
| 7 | Shi 2023 (PN_T2T), `doi:10.1093/hr/uhad061`; Liu 2024 (grapevine pangenome), `doi:10.1038/s41588-024-01967-5`; Romain 2026, `doi:10.1093/nargab/lqag125` | `GCF_030704535.1` (PN_T2T reference) |
| 11 | Ignatieva 2025, `doi:10.1093/molbev/msaf190`; Peng 2026, `doi:10.1002/advs.202521838` | none |
