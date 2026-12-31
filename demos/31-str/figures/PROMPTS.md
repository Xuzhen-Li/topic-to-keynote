# Gemini figure prompts: demos/31-str

Schematic figures in this folder were generated directly by web Gemini (image mode), in the white infographic style used for the earlier spleen deck: an English title at the top of the figure, several panels, and small biology illustrations. Gemini chose the colours. Each image is 16:9, 2688 x 1512 px. No draw.io file and no drawing script was used.

Real paper figures are unchanged and have no prompt: slides 5, 6 (`slideNN.png`, 1600 x 1600).

All figures were made in one Gemini chat: https://gemini.google.com/app/c8f705ea5ee0a869

The prompt text below is the prepared prompt for each slide. Some slides were redrawn in the same chat after review (spelling, numbers, flow direction, stray text); those follow-up messages are only in the chat.

| Slide | File | Figure content (from the generation log) | Model | Prompt idea |
|---|---|---|---|---|
| 1 | `slide01.png` | Genome-wide STR variation in grapevine: repeat array, long-read calibration, clonal vs sexual, allele-specific expression. | Neon | Genome-wide STR Variation in Grapevine |
| 2 | `slide02.png` | Why STRs expose variation SNP scans miss: slippage, linkage breaks, two natural contrasts. | Neon | Why STRs Expose Variation SNP Scans Miss |
| 3 | `slide03.png` | Study design: catalogue, calibrate, compare with two gates. | Neon | Study Design: Catalogue, Calibrate, Compare |
| 4 | `slide04.png` | Three testable hypotheses H1 to H3. | Neon | Three Testable Hypotheses |
| 7 | `slide07.png` | Public datasets across four tiers (see note: corrected version staged). The saved file had a stray caption line, so the corrected redraw is used here. | Neon | Public Datasets Across Four Analytical Tiers |
| 8 | `slide08.png` | Step 1: long-read STR catalogue (TRGT, inquiSTR, nine VIVC SSR check). | Helium | Step 1: Build the Long-Read STR Catalogue |
| 9 | `slide09.png` | Step 2: calibrated short-read genotyping and stop rules. | Helium | Step 2: Calibrated Short-Read Genotyping and Stop Rules |
| 10 | `slide10.png` | Step 3: clonal vs sexual mutation spectra (H1), neutral shapes. | Helium | Step 3: Clonal versus Sexual Mutation Spectra (H1) |
| 11 | `slide11.png` | Step 4: STR vs SNP population structure (H2). | Helium | Step 4: STR versus SNP Population Structure (H2) |
| 12 | `slide12.png` | Step 5: STR length and allele-specific expression (H3). | Helium | Step 5: STR Length and Allele-Specific Expression (H3) |
| 13 | `slide13.png` | Stop rules, boundaries and handoff to projects 05/06/17. | Helium | Stop Rules, Boundaries, and Downstream Handoff |

SHA-256 of the files in this folder:

- `slide01.png`: `867c1e207c0c9ac1a3be484baaf0ac109e706c9c9a2dc2e306487b73f63acd90`
- `slide02.png`: `65b050e6ac819b897bf9cbfcc93105973bbfa55383f7c114d182195d58e5dc3e`
- `slide03.png`: `05f43af282343a74880a67ae2eae6b5930076c2d3610d9f5cd99d4327e067d68`
- `slide04.png`: `28560ca62ad9631db50b06340d6159165b5452bc6158ed7ff8e38653688e3057`
- `slide07.png`: `e75dd65319b3384de5682028f5407ca4551beb39bf0e0a83610e79d4cb871cdf`
- `slide08.png`: `cd3780c9b788b89a5f5a8d5904d5cfcadb199c249d2248d5534cdf16f305b830`
- `slide09.png`: `7384ad2ca7a42c02122bd538e3deb126fa8c52c2c75317ed3dfa2ae05e075f04`
- `slide10.png`: `e9defedfbee1b50b54f3f9e826b8a75278fcd55e682169364796481be8ba1dd5`
- `slide11.png`: `c7bffd04edf4118e5b967e03363579dcc674357bf2a466a7f821768a19a4382d`
- `slide12.png`: `0fc017fa127fa43527233d1c941e3c6a91fe21c73a870d3139a72540d5457140`
- `slide13.png`: `23cef91416afeaf20bd382695d6d83cb90e4936ab4f7e8f668dddf02c56f45b4`

## Prompts

### Slide 1: `slide01.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Genome-wide STR Variation in Grapevine
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

左右两栏的主题封面式布局。
【左侧】grapevine illustration (leaf and grape cluster) -> a chromosome with a zoom-in to a short tandem repeat array (row of repeat units). Label: Short tandem repeats (STRs), 1 to 6 bp motifs.
【右侧】three stacked mini panels:
- Long-read calibration: one long read spanning the whole repeat array versus short reads.
- Clonal versus sexual mutation: a clonal lineage (one founder, near-identical descendants) and a sexual population.
- Allele-specific expression: two alleles with different STR lengths next to one gene.
【底部】Reference: PN_T2T; calibration set: 72 paired genomes | Scope: public data only.
````

### Slide 2: `slide02.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Why STRs Expose Variation SNP Scans Miss
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

左中右三栏。
【左侧】Fast stepwise slippage: template and nascent DNA strands at a repeat array; the polymerase slips and one repeat unit loops out, so repeat length changes faster than point mutations arise.
【中间】Linkage breaks: several haplotypes share the same nearby SNPs, but repeated changes at the same STR give different lengths, so SNP scans often miss these alleles.
【右侧】Two natural contrasts in grapevine: century-old clones (one founder vine propagated by cuttings) versus sexual wild populations (seedlings), compared directly.
【底部】Scope: genome-wide STR length variation (1 to 6 bp motifs), not SSR fingerprinting.
````

### Slide 3: `slide03.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Study Design: Catalogue, Calibrate, Compare
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

从左到右三阶段流程，每阶段配基因组小插画，阶段之间有硬性关卡标记。
【Stage 1 Catalogue】long-read assemblies on the PN_T2T chromosome; every STR with a 1 to 6 bp motif marked.
【Stage 2 Calibrate】short-read callers calibrated on 72 paired genomes (PRJNA1021789); loci grouped by motif and length; a gate icon.
【Stage 3 Compare】only calibrated loci enter three tests: mutations, population structure, allele-specific expression.
【底部】Hard rule: genotype in population panels only where paired calibration holds.
````

### Slide 4: `slide04.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Three Testable Hypotheses
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

三列并排，H1 列最突出（标 Primary test），H2、H3 标 Supporting。
【H1, primary】clonal lineage and sexual pedigree icons with STR alleles; clonal and sexual STRs differ in mutation steps, direction, and motif.
【H2】calibrated STRs recover the population structure seen in SNPs and also separate close clones (two side-by-side cluster sketches, STR and SNP, no axes or values).
【H3】two alleles with different STR lengths beside a nearby gene, with a question mark: do they go with different expression?
【底部】H1 is the primary test; H3 is supporting and bounded by available RNA-seq genotypes.
````

### Slide 7: `slide07.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Public Datasets Across Four Analytical Tiers
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

上中下分层，四层数据，每层配测序或植物小插画。
【Tier 1 Reference】PN_T2T chromosome set.
【Tier 2 Truth set】72 paired genomes (PRJNA1021789) and 26 more pairs, paired long-read and short-read icons.
【Tier 3 Clonal long reads】24 Pinot noir clones, supplemented by HiFi reads from 9 Plastivigne cultivars.
【Tier 4 Population and expression】three WGS panels and two RNA-seq sets; a crossed-out icon: pre-called dataset excluded.
【底部】Public data only; all accessions verified against ENA/NCBI records.
````

### Slide 8: `slide08.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Step 1: Build the Long-Read STR Catalogue
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

从上到下三层。
【上】Scan PN_T2T for repeats with 1 to 6 bp motifs; hatched regions known to contain assembly errors are removed.
【中】Long reads spanning repeat arrays are genotyped by TRGT (Dolzhenko 2024) and inquiSTR (De Coster 2026) to give the truth set.
【下】Sanity check before trusting the catalogue: it recovers all nine classic VIVC SSR markers (checklist icon).
【底部】Anchor every locus on PN_T2T before any short-read call.
````

### Slide 9: `slide09.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Step 2: Calibrated Short-Read Genotyping and Stop Rules
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

左中右三栏。
【左侧】Short reads over repeat arrays genotyped with ConSTRain (Verbiest 2025), benchmarked against HipSTR, following Aliyev 2026.
【中间】Paired truth gate on held-out loci: concordance ≥ 0.90 and length r² ≥ 0.90, without depth or read-length bias. Strata by motif and length pass or fail.
【右侧】Stop rules: drop groups that fail (likely those under 80 bp); if fewer than 50% pass, use only long reads.
【底部】Admit only motif and length strata that pass paired truth gates.
````

### Slide 10: `slide10.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Step 3: Clonal versus Sexual Mutation Spectra (H1)
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

左右两栏。
【左侧】24 Pinot noir clones from one founder vine; TRumut (Kim 2026) finds somatic STR mutations; most reads are Oxford Nanopore, so same-platform replicates control for sequencing errors.
【右侧】Compare spectrum shape, never raw mutation rates: clonal versus sexual mutations by step size, expansion versus contraction, and motif preference (conceptual shapes only, no values, no implied direction).
【底部】Stop rule: if fewer than 10 clonal long-read samples pass quality control, drop the clonal part of the study.
````

### Slide 11: `slide11.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Step 4: STR versus SNP Population Structure (H2)
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

左右两栏加底部注释。
【左侧】Project 08 unrelated panel, variants called by a single pipeline; the pre-called dataset is kept out because it already discarded variants below MAF 0.05 (crossed-out icon).
【右侧】STR structure and SNP structure compared side by side (schematic clusters or ancestry bars, no axes or values); equal-sized population samples; uncertainty from 1 to 5 Mb jackknife blocks along a chromosome.
【下方】Individual models adjust for relatedness, study batch, sequencing depth, and missing data.
【底部】Only calibrated loci enter; panels inherited from project 08.
````

### Slide 12: `slide12.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Step 5: STR Length and Allele-Specific Expression (H3)
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

左中右三栏。
【左侧】A heterozygous plant: two haplotypes with different STR lengths upstream of the same gene.
【中间】RNA-seq from the Cabernet Sauvignon trio and Plastivigne mapped to personalized references, with WASP to remove mapping bias; reads split by allele.
【右侧】Within-heterozygote beta-binomial test of whether STR length relates to allele-specific expression; condition on flanking SNPs; report the number of independent genotypes behind every test. No result drawn, only the test.
【底部】Supporting aim (H3); independent genotype count reported transparently.
````

### Slide 13: `slide13.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Stop Rules, Boundaries, and Downstream Handoff
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

上下两段。
【上段】Pre-locked gates as decision branches:
- If fewer than 20 eSTRs are significant, that analysis goes to the supplement.
- If short-read calibration retains fewer than 50% of loci, report a long-read STR atlas instead.
- No claims about agronomic traits beyond cis-regulation of gene expression.
【下段】Calibrated loci hand off to projects 05 (gene presence), 06 (resistance genes), and 17 (inversions), each with a small genomic icon.
【底部】Scope ends at catalogue, calibrated genotypes, and H1 to H3; somatic SNPs belong to project 13.
````

## Replacement figures (2027-01-01, CST)

Slides 9, 10 and 11 were replaced with Gemini candidates that passed visual QA. The prompt text for those candidates is the job text in `GEMINI_JOBS.md`. Slide 6 was not replaced.

| Slide | File | sha256 |
|---|---|---|
| 9 | `slide09.png` | `7384ad2ca7a42c02122bd538e3deb126fa8c52c2c75317ed3dfa2ae05e075f04` |
| 10 | `slide10.png` | `e9defedfbee1b50b54f3f9e826b8a75278fcd55e682169364796481be8ba1dd5` |
| 11 | `slide11.png` | `c7bffd04edf4118e5b967e03363579dcc674357bf2a466a7f821768a19a4382d` |
