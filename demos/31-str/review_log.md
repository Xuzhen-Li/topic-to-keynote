# Gate 2 Content Review Log: demos/31-str/deck.md

Three mandatory review rounds across three independent perspectives: Scientific (科学审稿), Audience & Logic (听众与逻辑), and Language & Conciseness (语言与去 AI 味). Severity: `① Blocker` (must resolve before Gate 2 exit), `② Polish`.

| Round | Perspective | Slide | Severity | Issue | Disposition |
|---|---|---|---|---|---|
| 1 | Scientific | 8, 9 | ① Blocker | Original draft omitted actual long/short-read tools (TRGT, inquiSTR, ConSTRain, TRumut) and quantitative calibration thresholds (concordance >= 0.90, r^2 >= 0.90, < 80 bp cutoff, VIVC 9 SSR controls). | Revised: added verified tool citations from Project 31 README and explicit Gates G1-G4. |
| 1 | Scientific | 10, 12 | ① Blocker | Original draft did not state critical statistical safeguards: comparing spectrum shape rather than raw mutation rates, ONT platform controls for PRJEB106155, personalized ref + WASP + flanking-SNP conditioning, and banning cross-sample OLS. | Revised: added all safeguards to Slides 10 and 12 plus RNA-seq accessions PRJNA1244791 and PRJEB107006. |
| 1 | Audience & Logic | 1, 2 | ① Blocker | Slide 1 and Slide 2 repeated nearly identical bullets verbatim ("SSR identity markers", "mutate fast", "weakly linked to SNPs"). | Revised: focused Slide 1 on the high-level gap and paired-read opportunity, and Slide 2 on the slippage mechanism breaking LD plus grapevine's clonal/sexual contrast. |
| 1 | Language | 1, 4, 5, 6, 13 | ① Blocker | Nine bullets exceeded the 110-character limit (up to 169 chars) and Slide 1 contained meta self-declaration ("This talk builds..."). | Revised: rewrote all bullets <= 106 chars and removed all meta-declarations. |
| 2 | Scientific | 7, 11 | ① Blocker | Slide 7 omitted two WGS panels (PRJNA994294, PRJEB95058) and both RNA-seq datasets; Slide 11 omitted the hard rule banning PRJEB123002 merging and covariate controls (GRM/PCs, study_id, depth, missingness). | Revised: completed Slide 7 four-tier data inventory and added project 08 panel rules + block-jackknife/covariate controls to Slide 11. |
| 2 | Audience & Logic | 13 | ② Polish | Original closing slide stated generic boundaries without concrete fallback triggers (Gates G4/G5 and < 20 eSTR threshold). | Revised: turned Slide 13 into explicit pre-locked fallback rules and downstream handoff (05, 06, 17). |
| 2 | Language | 1-13 | ② Polish | Speaker Notes sounded like literal translations of the English bullets ("大家好，今天的报告主题是……因此，本次报告先基于……"). | Revised: rewrote all 13 Speaker Notes into natural spoken Chinese with clear transitions and no em dashes. |
| 3 | Scientific | 1-13 | ② Polish | Verified every DOI and BioProject accession against Project 31 README and `03_project_31.md`; confirmed zero journal-target or authorship language; confirmed preprints (Xia 2026, De Coster 2026, Kim 2026) are explicitly labeled. | Revised: verified all identifiers; no ① blockers remain. |
| 3 | Audience & Logic | 1-13 | ② Polish | Checked narrative arc: Problem (1-2) -> Design & Hypotheses (3-4) -> Gap & Benchmarks (5-6) -> Data (7) -> 5 Steps (8-12) -> Stop rules & Handoff (13). One core claim per slide. | Passed: no ① blockers remain. |
| 3 | Language | 1-13 | ② Polish | Automated check confirmed max bullet length <= 106 chars (target <= 110), zero em dashes, zero AI filler words, zero meta self-declarations. | Passed: Gate 2 cleared for Gate 3. |

## Gate 2 Exit Summary
- **Rounds completed:** 3 (all 3 perspectives in every round)
- **Remaining ① blockers:** 0
- **Status:** PASS (ready for Gate 3 Figure QA)


## Follow-up review (2027-01-01, CST)

Reviewer: Grok Bot executor. Round 1 of this follow-up read all 13 slides and their speaker notes and inspected the exported PDF. Round 2 compared the findings with the material dossier and figure records. The deck text, figures, and exported PDF were not changed, so the previously reviewed PDF still matches this deck. The suggestions below are pending the next Mac build.

| Slide | Finding | Disposition |
|---|---|---|
| 5, 6 | The English titles wrap onto two lines in the 768 px left column; on slide 6 the title is very close to the subtitle. | Suggested shorter titles for the next Keynote build: slide 5, `STR studies in grapevine`; slide 6, `STR benchmarks in three crops`. |
| 5, 6 | The paper-figure credits are only in presenter notes. | Add `Cipriani 2008, Fig. 2B` and `Zhang 2025, Fig. 2` to the respective visible subtitles at the next rebuild, or otherwise show the credit on the projected slide. |
| 3 | The three-stage design introduces catalogue, calibration, and comparison; slides 8 to 13 expand these into five steps. | Mention this correspondence in the speaker notes at the next revision if the audience is likely to find the numbering confusing. |
| 6 | The Zhang 2025 figure is recorded as CC BY-NC-ND 4.0. | Left unchanged pending an owner decision. A conditional replacement prompt is in `figures/GEMINI_JOBS.md`. |
| 9, 10, 11 | Slide 9 repeats labels; slide 10 draws unmeasured distribution curves; slide 11 draws unmeasured ancestry-like bars. | Queued redraw prompts in `figures/GEMINI_JOBS.md`. Existing images remain in use until replacements pass QA. |

## Applied revisions (2027-01-01, CST)

The preceding follow-up record preserves the findings as first observed. No ① blockers remained from the original three review rounds.

| Slide | Change |
|---|---|
| 5, 6 | Shortened titles now fit on one line. Slide 6 uses 'STR benchmarks in three plants' rather than the previously suggested 'three crops', because Arabidopsis is a model plant. |
| 5, 6 | Visible subtitles now show the paper, figure number, and licence of each displayed figure. The previous subtitles remain available in Git history. |
| 3 | Speaker notes explain how the three stages expand into five steps: catalogue, calibration, and tests of the three hypotheses. |
| 6 | Zhang 2025 remains unchanged pending a decision; see [figure licence decisions](../../docs/FIGURE_LICENSE_DECISIONS.md). |
| 9, 10, 11 | Existing figures remain in use. Redraws are still pending in [GEMINI_JOBS.md](figures/GEMINI_JOBS.md). |

Remaining ① blockers: 0.

## Figure replacement (2027-01-01, CST)

| Slide | Note |
|---|---|
| 9, 10, 11 | Replaced with Gemini candidates that passed visual QA. Slide text was not changed. |
| 6 | Paper figure unchanged, waiting for Jason. |
