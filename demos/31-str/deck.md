# Demo A - Genome-wide STR variation in grapevine

Worked slide script for the topic-to-keynote skill (grape open direction 31). About 13 slides, built on Apple Classic White. Each slide has Title, Subtitle, Key Bullets, Footer / Boundary, and Speaker Notes (Chinese). Build in Keynote following Step 4 in the README.

## Slide 1 - Genome-wide STR variation in grapevine

**Subtitle:** Mutation spectra, population structure, and allele-specific effects

**Key Bullets:**

- Grapevine SSRs have only ever served as a few identity markers, leaving genome wide STR length variation unmapped.
- STRs mutate fast and stay weakly linked to SNPs, so they may carry variation that SNP scans miss.
- This talk builds a long read STR catalogue and asks how STR mutation differs between clonal and sexual reproduction.

**Footer / Boundary:** Public data only; identifiers as listed.

**Speaker Notes:** 大家好，今天的报告主题是葡萄全基因组短串联重复序列（STR）变异，主要围绕突变谱、群体结构和等位基因特异性效应展开。过去在葡萄研究中，SSR 一直只被当作少数几个品种鉴定标记，全基因组尺度的 STR 长度变异还没有系统绘制过。由于 STR 突变很快且与 SNP 连锁较弱，它们很可能携带了常规 SNP 扫描漏掉的变异。因此，本次报告先基于长读长数据构建 STR 目录，进而探讨无性繁殖与有性繁殖条件下 STR 突变的差异。

## Slide 2 - Why look at STRs at all

**Subtitle:** A fast-mutating layer that SNP scans tend to miss

**Key Bullets:**

- Grapevine SSRs have mostly served as a small set of identity markers.
- STRs mutate rapidly and remain only weakly linked to nearby SNPs.
- Because of that weak linkage, STRs may carry variation that SNP analyses miss.

**Footer / Boundary:** Scope is STR length variation, not SSR fingerprinting.

**Speaker Notes:** 为什么要专门看葡萄里的 STR 呢？过去在葡萄研究中，SSR 大多只是作为少数几个用于品种鉴定的分子标记。但实际上，STR 的突变速率很快，而且和周围 SNP 的连锁程度很弱。这意味着常规的 SNP 扫描很可能会漏掉这一层变异。这里也先划清边界：我们关注的是全基因组尺度的 STR 长度变异，而不是传统的 SSR 指纹鉴定。

## Slide 3 - The question

**Subtitle:** Catalogue, calibrate, then compare

**Key Bullets:**

- Build a genome wide STR catalogue directly from long read data.
- Genotype that catalogue in resequencing panels only where calibration holds.
- Compare the features of STR mutation under clonal reproduction versus sexual reproduction.

**Footer / Boundary:** Genotype only where calibration holds.

**Speaker Notes:** 我们的核心问题可以概括为三个动作：建目录、做校准、再比较。第一步是用长读长数据构建一份 STR 位点目录。第二步是在重测序群体中对这些位点进行分型，但严格限定在长短读长校准通过的位点上。第三步是比较无性繁殖和有性繁殖条件下 STR 突变的特征差异。

## Slide 4 - Three hypotheses

**Subtitle:** One primary, two supporting

**Key Bullets:**

- H1 (primary): clonal somatic STR mutations and sexual population STR polymorphisms differ in step size distribution, expansion or contraction bias, and motif preference.
- H2: STR population structure recovers the SNP population structure across calibrated loci.
- H3 (supporting): heterozygous STR length differences associate with allele specific expression of nearby genes.

**Footer / Boundary:** H1 is the primary test; H3 is supporting.

**Speaker Notes:** 围绕这个问题，我们提出三个假设，其中一个是主检验，另外两个是辅助检验。主假设 H1 认为，无性系体细胞 STR 突变与有性群体 STR 多态性在步长分布、扩张或收缩偏向以及基序偏好上存在差异。H2 检验的是，在经过校准的位点上，基于 STR 构建的群体结构能否还原基于 SNP 的群体结构。作为辅助假设的 H3 则检验在杂合个体中，STR 长度差异是否与邻近基因的等位基因特异性表达相关。

## Slide 5 - What is already out there

**Subtitle:** An open gap after an overlap check

**Key Bullets:**

- Literature searches return only conventional SSR marker studies such as Cipriani 2008 (BMC Plant Biol, doi:10.1186/1471-2229-8-127).
- Other search results cover gene family annotations rather than population STR length variation.
- No genome wide grapevine STR length variation study was found in the overlap check.
- Adjacent regulatory context comes from Peng 2026 (Adv Sci, doi:10.1002/advs.202521838).

**Footer / Boundary:** Rerun the search before starting; preprints are provisional evidence.

**Speaker Notes:** 在做重复性检索后，我们发现这一块目前存在明显空白。检索到的葡萄相关文献主要是常规 SSR 标记研究，例如 Cipriani 2008（BMC Plant Biol, doi:10.1186/1471-2229-8-127），以及一些基因家族注释工作，并没有找到葡萄全基因组 STR 长度变异的系统研究。邻近的调控背景可以参考 Peng 2026（Adv Sci, doi:10.1002/advs.202521838）。需要提醒的是，正式启动前需要重新检索一遍文献，而且预印本只作为暂定证据对待。

## Slide 6 - Lessons from other crops

**Subtitle:** Designs that already worked elsewhere

**Key Bullets:**

- Zhang 2025 (Genome Biol, doi:10.1186/s13059-025-03720-5) mapped the Arabidopsis STR landscape, including effects on expression and splicing.
- Xia 2026 (bioRxiv, doi:10.64898/2026.10.21.760403) reported 117,119 polymorphic STRs across 212 olive accessions.
- Tan 2025 (J Genet Genomics, doi:10.1016/j.jgg.2025.03.005) found expression associated STRs in rice.

**Footer / Boundary:** These frame the design; the grapevine numbers are ours to produce.

**Speaker Notes:** 虽然葡萄里还没有同类研究，但其他植物中已经有成熟的设计可供借鉴。Zhang 2025（Genome Biol, doi:10.1186/s13059-025-03720-5）绘制了拟南芥的 STR 图谱，并分析了它们对基因表达和剪接的影响。Xia 2026（bioRxiv, doi:10.64898/2026.10.21.760403）在 212 份油橄榄材料中报道了 117,119 个多态性 STR，而 Tan 2025（J Genet Genomics, doi:10.1016/j.jgg.2025.03.005）在水稻中鉴定到了与表达相关的 STR。这些工作帮我们搭好了研究框架，具体的葡萄数据需要我们自己产出来。

## Slide 7 - The data

**Subtitle:** One reference, one calibration set, several panels

**Key Bullets:**

- Reference genome: GCF_030704535.1 (PN_T2T).
- Calibration set: PRJNA1021789, with 72 samples carrying paired PacBio and Illumina reads.
- Clonal long reads: PRJEB106155, covering 24 Pinot noir clones.
- Extra paired sets: PRJNA1219332 (26 samples) and PRJEB100755 (Plastivigne PacBio HiFi, 9 samples).
- Resequencing panel: PRJNA393611, with 476 samples (dataset DS10).

**Footer / Boundary:** Public data only; accessions exactly as listed.

**Speaker Notes:** 这一页列出全部会用到的公开数据。参考基因组统一采用 GCF_030704535.1（PN_T2T）。核心校准集是 PRJNA1021789，包含 72 个同时具备 PacBio 和 Illumina 配对测序的样本。无性系长读长数据来自 PRJEB106155，包含 24 个黑皮诺无性系；另外还有两组配对数据集，分别是 PRJNA1219332 的 26 个样本和 PRJEB100755 的 9 个 Plastivigne PacBio HiFi 样本。重测序大群体则使用 PRJNA393611 的 476 个样本，即数据集 DS10。

## Slide 8 - Step 1, build the catalogue

**Subtitle:** Long reads first

**Key Bullets:**

- Call STR loci from long read data aligned against PN_T2T.
- Record the repeat motif and the reference length for every locus.
- Treat this catalogue as the backbone for all downstream steps.

**Footer / Boundary:** Catalogue first, genotyping second.

**Speaker Notes:** 第一步是先用长读长数据构建 STR 目录。我们将长读长数据比对到 PN_T2T 参考基因组上，检测出 STR 位点，并逐一记录每个位点的重复基序和参考长度。这份目录会作为后续所有分析的骨架，严格遵守先建目录、再做分型的顺序。

## Slide 9 - Step 2, calibrated short-read genotyping

**Subtitle:** Keep only loci you can trust

**Key Bullets:**

- Genotype STRs in the short read panels, stratified by motif and reference length.
- Keep only loci where long read versus short read calibration holds.
- Follow Aliyev 2026 (Genome Biol, doi:10.1186/s13059-026-04210-y) for tool choice.

**Footer / Boundary:** Drop loci that fail calibration.

**Speaker Notes:** 第二步是在短读长重测序群体中进行经过校准的分型。我们会按基序和长度分层对短读长面板做 STR 分型，只保留那些在长短读长配对数据上校准一致的位点。分型工具的选择参考 Aliyev 2026（Genome Biol, doi:10.1186/s13059-026-04210-y）。凡是校准不通过的位点，一律直接剔除。

## Slide 10 - Step 3, clonal versus sexual mutation spectra

**Subtitle:** Testing H1

**Key Bullets:**

- Compare clonal somatic STR mutations against sexual population STR polymorphisms.
- Measure step size distribution, expansion versus contraction bias, and motif preference.
- Derive the clonal somatic set from the Pinot noir clone long reads.

**Footer / Boundary:** This is the primary comparison (H1).

**Speaker Notes:** 第三步直接检验主假设 H1，也就是比较无性繁殖与有性繁殖的 STR 突变谱。具体会对比无性系体细胞 STR 突变和有性群体 STR 多态性在步长分布、扩张与收缩偏向以及基序偏好上的异同。其中，无性系突变集合来自黑皮诺无性系的长读长数据。这是整个课题最核心的对比分析。

## Slide 11 - Step 4, does STR structure match SNP structure

**Subtitle:** Testing H2

**Key Bullets:**

- Build population structure directly from the calibrated STR genotypes.
- Compare the STR structure with SNP population structure on the same samples.
- Agreement across calibrated loci is the test of H2.

**Footer / Boundary:** Only calibrated loci enter the comparison.

**Speaker Notes:** 第四步检验 H2，看基于 STR 的群体结构是否和基于 SNP 的结果一致。我们会用校准后的 STR 基因型推断群体结构，并在同一批样本上与基于 SNP 的群体结构直接对照。两者在校准位点上能否吻合，就是对 H2 的检验，未通过校准的位点不会进入这一步比较。

## Slide 12 - Step 5, STR length and allele-specific expression

**Subtitle:** Testing H3

**Key Bullets:**

- Look at heterozygous individuals that carry an STR length difference.
- Test whether that length difference associates with allele specific expression of a nearby gene.
- Use a beta binomial model, which requires matched RNA-seq data.

**Footer / Boundary:** Supporting aim (H3), not the main claim.

**Speaker Notes:** 第五步检验辅助假设 H3，即 STR 长度变异与等位基因特异性表达的关系。在杂合个体中，我们用 beta-binomial 模型检验某个 STR 的长度差异是否与邻近基因的等位基因特异性表达相关。这一步需要配对的 RNA-seq 数据支持，而且它属于辅助目标，不是整篇工作的核心主张。

## Slide 13 - Boundaries and next steps

**Subtitle:** Where this stops, and who it hands off to

**Key Bullets:**

- Report only what calibration supports, with no trait claims beyond the expression association.
- Hand the calibrated loci to downstream grapevine projects: gene PAV 05, pan-NLRome 06, and large inversions 17.
- Mark any unknown detail as `[待确认]` rather than filling it in by guess.

**Footer / Boundary:** Scope ends at the catalogue, the calibrated genotyping, and the three tests.

**Speaker Notes:** 最后明确一下整个方案的边界和后续衔接。我们只报告校准结果能够支撑的结论，除了表达关联之外，不做任何额外的农艺性状推论。产出的校准位点集合会交接给下游的葡萄项目，包括 gene PAV 05、pan-NLRome 06 和 large inversions 17。过程中遇到的任何待定信息都会如实标注为 `[待确认]`，本项目的范围到此为止，涵盖目录构建、校准分型和三项检验。
