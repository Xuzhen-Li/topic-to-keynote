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
