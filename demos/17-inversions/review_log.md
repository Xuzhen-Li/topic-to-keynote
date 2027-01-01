# Gate 2 Content Review Log: demos/17-inversions/deck.md

Three mandatory review rounds across three independent perspectives: Scientific (科学审稿), Audience & Logic (听众与逻辑), and Language & Conciseness (语言与去 AI 味). Severity: `① Blocker` (must resolve before Gate 2 exit), `② Polish`.

| Round | Perspective | Slide | Severity | Issue | Disposition |
|---|---|---|---|---|---|
| 1 | Scientific | 2, 4 | ① Blocker | Original draft omitted the two cross-species flagship benchmarks (Todesco 2020 sunflower, Zhou 2023 rice) and the assembly-flip artifact filtering layer (P28 HMM-Flagger, P29 same-genotype audit, Tattini 2015 SV signatures). | Revised: replaced generic Slide 2 with cross-species benchmarks (Slide 2) and added SV signatures & artifact risk (Slide 4). |
| 1 | Scientific | 8, 9, 10, 11 | ① Blocker | Original draft lacked concrete quantitative thresholds (>= 50 kb, ~130 assemblies, 72 paired calibration >= 90% pass / < 75% stop, 1,000 matched permutation windows p < 0.01, SINGER relative age, Peng 2026 TAD boundaries). | Revised: integrated all locked numbers and methods from `06_project_17.md` and Project 17 README into Slides 8-11. |
| 1 | Audience & Logic | 1, 2, 3 | ① Blocker | Original Slides 1, 2, and 3 repeated the same generic claim ("inversions suppress recombination", "we shift from a catalogue") and contained meta-phrases ("this talk turns to", "This plan shifts"). | Revised: separated Slide 1 (core problem & method), Slide 2 (cross-species bar), and Slide 3 (2026 grapevine overlap audit & reframing); removed all meta-declarations. |
| 1 | Language | 1, 3-6, 8-12 | ① Blocker | Twelve bullets exceeded the 110-character limit (up to 165 chars). | Revised: tightened every bullet across all 13 slides to <= 98 chars. |
| 2 | Scientific | 13 | ① Blocker | Original closing slide omitted pre-locked stop rules (>= 80% artifact pivot to P29; low-MAF fallback) and the transparent limitation that European wild *sylvestris* lacks chromosome-level assemblies. | Revised: added explicit stop rules and the *sylvestris* short-read-only limitation on Slide 13. |
| 2 | Audience & Logic | 6, 7 | ② Polish | Slide 6 lacked the actual re-called WGS BioProject list, leaving listeners wondering which datasets replace PRJEB123002. | Revised: listed PRJNA393611, PRJNA994294, PRJEB95058, and PRJNA388292 on Slide 6. |
| 2 | Language | 1-13 | ② Polish | Speaker Notes read like rigid translated bullet lists. | Revised: rewrote all 13 Speaker Notes into natural spoken Chinese with smooth slide transitions and zero em dashes. |
| 3 | Scientific | 1-13 | ② Polish | Checked every DOI and BioProject against Project 17 README and `06_project_17.md`; confirmed chr2/chr11 coordinates and CLR citation remain `[待确认]`; confirmed zero target-journal or authorship language. | Passed: no ① blockers remain. |
| 3 | Audience & Logic | 1-13 | ② Polish | Verified clean narrative arc: Core pitch (1) -> Benchmarks & Overlap (2-3) -> Artifact risk & Data rules (4-7) -> 4 Analytical steps (8-11) -> Single cases & Stop rules (12-13). | Passed: no ① blockers remain. |
| 3 | Language | 1-13 | ② Polish | Automated check verified max bullet length <= 98 chars (limit <= 110), zero em dashes, zero AI filler, zero meta self-declarations. | Passed: Gate 2 cleared for Gate 3. |

## Gate 2 Exit Summary
- **Rounds completed:** 3 (all 3 perspectives in every round)
- **Remaining ① blockers:** 0
- **Status:** PASS (ready for Gate 3 Figure QA)


## Follow-up review (2027-01-01, CST)

Reviewer: Grok Bot executor. Round 1 of this follow-up read all 13 slides and their speaker notes and inspected the exported PDF. Round 2 compared the findings with the material dossier and figure records. The deck text, figures, and exported PDF were not changed, so the previously reviewed PDF still matches this deck. The suggestions below are pending the next Mac build.

| Slide | Finding | Disposition |
|---|---|---|
| 3, 4, 7 | Paper credits appear only in presenter notes. Slide 3 uses a background figure from Zhou 2019 rather than Wang 2026 or Khan 2026. | For the next rebuild, name the displayed figure in the visible subtitle, especially `Background: Zhou 2019, Fig. 5` on slide 3. |
| 4, 7 | The English titles wrap onto two lines and sit close to the subtitles. | Suggested shorter titles: slide 4, `Inversion signals and artifacts`; slide 7, `Reference and core tools`. |
| 9 | The slide specifies passing at ≥ 90% and stopping below 75%, but does not say what happens between 75% and 90%. | Left unchanged because neither the deck nor the dossier defines that interval. The speaker should decide this before treating the rule as complete. [待确认] |
| 12, 13 | The dossier marks chr2/chr11 coordinates and the CLR citation as `[待确认]`. The deck describes them as unverified in words. | Keep these items explicitly unverified in the next revision and restore the `[待确认]` marker in the speaker notes. |
| 3, 7 | The Zhou 2019 and Liu 2024 figures are recorded as CC BY-NC-ND 4.0. The Zhou image was cropped from a preprint page. | Left unchanged pending an owner decision. Conditional replacement prompts are in `figures/GEMINI_JOBS.md`. |
| 9, 11 | The figures repeat labels and contain small text at projected size. | Queued redraw prompts in `figures/GEMINI_JOBS.md`. Existing images remain in use until replacements pass QA. |

## Applied revisions (2027-01-01, CST)

The preceding follow-up record preserves the findings as first observed. No ① blockers remained from the original three review rounds.

| Slide | Change |
|---|---|
| 3, 4, 7 | Visible subtitles now show the paper, figure number, and licence of each displayed figure. Slide 3 identifies Zhou 2019 as a background figure. |
| 4, 7 | Shortened titles now fit on one line. |
| 9 | Neither the project 17 specification nor the Project 17 README defines an action for concordance of at least 75% and below 90%. Added an explicit [待确认] bullet and speaker note. As with the other bullets on this 16:9 slide, the builder moves this text into presenter notes. |
| 12, 13 | Restored explicit [待确认] markers for the unverified coordinates and CLR citation in the speaker notes. |
| 3, 7 | Zhou 2019 and Liu 2024 remain unchanged pending a decision; see [figure licence decisions](../../docs/FIGURE_LICENSE_DECISIONS.md). |
| 9, 11 | Existing figures remain in use. Redraws are still pending in [GEMINI_JOBS.md](figures/GEMINI_JOBS.md). |

Remaining ① blockers: 0. The marked scientific unknowns still require confirmation.

## Figure replacement (2027-01-01, CST)

| Slide | Note |
|---|---|
| 9 | Replaced with a Gemini candidate that passed visual QA. Slide text was not changed. The 75% to 90% action remains [待确认]. |
| 11 | Not replaced. The candidate did not show the inversion on one haplotype. |
| 3, 7 | Paper figures unchanged, waiting for Jason. |

## Slide 11 figure replacement (2027-01-01, CST)

| Slide | Note |
|---|---|
| 11 | Replaced with the corrected Gemini redraw. The inversion is now visible as a reversed haplotype. Slide text was not changed. |

## Slide 11 v3 figure replacement (2027-01-01, CST)

| Slide | Note |
|---|---|
| 11 | Replaced with the v3 redraw. The long-read panel now shows reads spanning both breakpoints, with the inverted middle reversed. Slide text was not changed. |

## Scientific details settled (2027-01-01, CST)

| Slide | Decision | Basis |
|---|---|---|
| 9 | Concordance of at least 75% but below 90%: those loci do not enter population short-read genotyping. | Project 17 specification `06_project_17.md`: polymorphic inversions enter population genotyping only when concordance is at least 90%; short-read population genotyping stops when concordance is generally below 75%. The middle band is therefore not a pass. No new number was added. |
| 12 | Exact chr2 and chr11 coordinates are not stated. | Project 17 `STATUS.md` leaves the chromosome 11 coordinates unconfirmed, and no coordinate was found in the project record. |
| 13 | chr11 coordinates are not stated. CLR reads are described only as supporting evidence, with no threshold citation. | `STATUS.md` records the CLR threshold citation as unconfirmed, and records one PN40024 CLR run as side evidence only. |

## Slides 12 and 13 figure replacement (2027-01-01, CST)

| Slide | Note |
|---|---|
| 12 | Replaced with a Gemini redraw. Coordinates are reported after spanning-read validation fixes the loci. Three review rounds are recorded in figure_qa.md. Slide text was not changed. |
| 13 | Replaced with a Gemini redraw. The figure shows the concordance rules and describes CLR reads as supporting evidence only. Three review rounds are recorded in figure_qa.md. Slide text was not changed. |
