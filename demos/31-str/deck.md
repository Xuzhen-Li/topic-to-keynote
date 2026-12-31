# Demo A - Genome-wide STR variation in grapevine

Slide script for grapevine open direction 31 (Apple Classic White, 13 slides). Every slide contains Title, Subtitle, Key Bullets (<= 110 chars each), Footer / Boundary, and Speaker Notes (Chinese). Gate 1 dossier: `materials.md`; Gate 2 audit: `review_log.md`.

## Slide 1 - Genome-wide STR variation in grapevine

**Subtitle:** Long-read calibration, clonal versus sexual mutation, and allele-specific expression

**Key Bullets:**

- In grapevine, SSR work still mostly relies on nine markers to tell one cultivar from another.
- STRs mutate orders of magnitude faster than SNPs and are only weakly linked to nearby variants.
- Paired long and short reads now let us genotype STRs reliably across clonal and sexual lineages.

**Footer / Boundary:** Reference: PN_T2T; calibration set: 72 paired genomes | Scope: public data only.

**Speaker Notes:** 大家好，今天汇报葡萄全基因组短串联重复（STR）变异的研究方案。葡萄里做 SSR 很多年了，但一直停留在九个品种鉴定标记上，全基因组尺度的 STR 长度变异还没有人系统画过。STR 突变速率比 SNP 快好几个数量级，而且和旁边 SNP 连锁很弱，常规 SNP 扫描很容易漏掉这一层变异。现在我们手上有配对的长短读长公开数据，终于可以把目录建准、把短读长误差边界卡死，再去比较无性克隆和有性群体的突变差异。 补充数据编号：PN_T2T reference GCF_030704535.1；72 paired genomes PRJNA1021789。

## Slide 2 - Why STRs expose variation SNP scans miss

**Subtitle:** Fast stepwise slippage breaks linkage with nearby SNPs

**Key Bullets:**

- During replication, the polymerase slips and changes repeat length faster than point mutations arise.
- Repeated changes at the same STR break its linkage to nearby SNPs, so SNP scans often miss these alleles.
- Grapevine offers both century-old clones and sexual wild populations, so we can compare the two directly.

**Footer / Boundary:** Scope: genome-wide STR length variation (1 to 6 bp motifs), not SSR fingerprinting.

**Speaker Notes:** 为什么非要专门看 STR？因为 DNA 复制滑移改变重复单元拷贝数的速度，远高于单碱基点突变。同一个位点反复变长变短，就会把和周围 SNP 之间的连锁不平衡打碎，所以单看 SNP 芯片或者全基因组 SNP 扫描，根本抓不到这批多等位基因变异。葡萄还有一个天然优势：它同时保留了繁殖上百年的无性克隆栽培品种，以及高杂合的有性野生群体，正好适合在同一个基因组里直接对比两种繁殖方式的突变行为。

## Slide 3 - Study design: catalogue, calibrate, compare

**Subtitle:** Three sequential stages with hard stop rules

**Key Bullets:**

- We start with long-read assemblies and catalogue every STR with a 1 to 6 bp motif on PN_T2T.
- We then calibrate short-read callers on 72 paired genomes (PRJNA1021789), grouping loci by motif and length.
- Only calibrated loci enter our tests of mutations, population structure, and allele-specific expression.

**Footer / Boundary:** Hard rule: genotype in population panels only where paired calibration holds.

**Speaker Notes:** 整个设计分三步走，而且每一步都有硬门槛。第一步，先在 PN_T2T 参考基因组上用长读长组装把 1 到 6 bp 基序的 STR 目录建出来。第二步，拿 PRJNA1021789 里 72 份同时有长读长和短读长的配对样本，按基序和重复阵列长度分层做校准，看看短读长到底在哪条线以内可信。第三步，只让校准过关的位点进入下游，去检验克隆和有性突变谱、群体结构以及顺式等位特异表达。 补充数据编号：PN_T2T reference GCF_030704535.1。

## Slide 4 - Three testable hypotheses

**Subtitle:** One primary evolutionary test and two supporting aims

**Key Bullets:**

- Our main hypothesis, H1, is that clonal and sexual STRs differ in mutation steps, direction, and motif.
- H2 predicts that calibrated STRs recover the population structure seen in SNPs and also separate close clones.
- H3 asks whether two alleles with different STR lengths go with different expression of a nearby gene.

**Footer / Boundary:** H1 is the primary test; H3 is supporting and bounded by available RNA-seq genotypes.

**Speaker Notes:** 围绕这套数据，我们锁定三个可检验的假设。主假设 H1 问的是：无性克隆积累的体细胞 STR 突变，和野生有性群体里的 STR 多态性，在步长分布、扩增还是收缩偏向以及基序偏好上有没有系统差异。H2 检验校准后的 STR 基因型能不能还原 SNP 群体结构，同时把 SNP 分不开的近缘克隆分开。H3 是辅助目标，检验杂合个体里两条染色体的 STR 长度差，能不能独立解释旁边基因的等位特异表达。

## Slide 5 - Overlap audit: an open gap in grapevine

**Subtitle:** Published grapevine repeat studies stop at identity markers

**Key Bullets:**

- Cipriani 2008 and the VIVC database use nine SSR loci to identify grapevine cultivars.
- Our audit on 2026-12-28 found no genome-wide study of grapevine STR lengths or expression-linked STRs.
- We will use the 3D chromatin maps from Peng 2026 to see which STRs overlap cis-regulatory regions.

**Footer / Boundary:** Rerun overlap search before starting; treat preprints as provisional evidence.

**Speaker Notes:** 我们刚在 2026 年 12 月 28 日做过一轮撞车检索。葡萄里已发表的文献，像 Cipriani 2008 和 VIVC 数据库，都只把九个经典 SSR 当品种身份证用，全基因组 STR 长度变异和 eSTR 在葡萄里目前是零撞车。邻近能借力的新工作是 Peng 2026 的葡萄三维基因组，后面检查 eSTR 调控区时可以拿来对照。当然，正式开跑前我们还会再查一遍最新文献。 Figure credit: Cipriani et al. 2008, BMC Plant Biology 8:127, Fig. 2B (cropped), CC BY 2.0. References: Cipriani 2008, doi:10.1186/1471-2229-8-127; Peng 2026, doi:10.1002/advs.202521838.

## Slide 6 - Cross-species benchmarks in Arabidopsis, olive, and rice

**Subtitle:** Three plant studies define the analytical blueprint

**Key Bullets:**

- In Arabidopsis, Zhang 2025 found that STRs are linked to changes in gene expression and splicing.
- Xia 2026 mapped 117,119 STRs in 212 olive accessions, extending this work to a perennial woody crop.
- Tan 2025 found expression-associated STRs in rice, and together these studies guide our analysis.

**Footer / Boundary:** Cross-species studies frame the design; all grapevine numbers will be produced here.

**Speaker Notes:** 葡萄里没人做，但其他植物已经把分析路子跑通了。拟南芥里 Zhang 2025 系统做了突变积累株系、种内外图谱以及表达和剪接效应；油橄榄里 Xia 2026 在 212 份材料中画出了十一万七千多个多态 STR，证明木本多年生作物里这条路完全可行；水稻里 Tan 2025 也找到了和表达相关的 STR。这三篇帮我们定好了主图骨架，但葡萄的配对校准和克隆对比是我们独有的增量。 Figure credit: Zhang et al. 2025, Genome Biology 26:242, Fig. 2, CC BY-NC-ND 4.0. References: Zhang 2025, doi:10.1186/s13059-025-03720-5; Xia 2026 (bioRxiv), doi:10.64898/2026.10.21.760403; Tan 2025, doi:10.1016/j.jgg.2025.03.005.

## Slide 7 - Public datasets across four analytical tiers

**Subtitle:** One T2T reference, paired truth sets, clonal long reads, and WGS/RNA panels

**Key Bullets:**

- We use PN_T2T as the reference, with 72 paired genomes (PRJNA1021789) and 26 more pairs as the truth set.
- Clonal long reads come from 24 Pinot noir clones, supplemented by HiFi reads from 9 Plastivigne cultivars.
- Population and expression tests use three WGS panels and two RNA-seq sets, excluding the pre-called dataset.

**Footer / Boundary:** Public data only; all accessions verified against ENA/NCBI records.

**Speaker Notes:** 这一页把用到的公开数据按四个层级摊开。底座是 PN_T2T 参考基因组，配对真值集有 PRJNA1021789 的 72 对和 PRJNA1219332 的 26 对。无性克隆长读长来自 PRJEB106155 的 24 个黑皮诺克隆，外加 PRJEB100755 的 9 份 Plastivigne HiFi。群体短读长用三大重测序面板，加起来超过一千份，同时立一条死规矩：绝不把预检过的 PRJEB123002 混进来。表达验证则用赤霞珠三口之家和 Plastivigne 16 个品种的 RNA-seq。 数据对应关系：PN_T2T 参考基因组 GCF_030704535.1；群体 WGS 为 PRJNA393611（476 份）、PRJNA994294（324 份）、PRJEB95058（205 份）；RNA-seq 为赤霞珠三口之家 PRJNA1244791 和 Plastivigne PRJEB107006；排除预检数据集 PRJEB123002。

## Slide 8 - Step 1: build the long-read STR catalogue

**Subtitle:** Anchor every locus on PN_T2T before any short-read call

**Key Bullets:**

- We scan PN_T2T for repeats with 1 to 6 bp motifs and remove regions known to contain assembly errors.
- TRGT (Dolzhenko 2024) and inquiSTR (De Coster 2026) genotype the long reads to give us the truth set.
- Before trusting this catalogue, we check that it recovers all nine classic VIVC SSR markers.

**Footer / Boundary:** Dolzhenko 2024; De Coster 2026.

**Speaker Notes:** 第一步先打地基。我们在 PN_T2T 上扫描 1 到 6 bp 的串联重复，立刻扣掉课题 28 标出来的组装错误掩膜区，免得把组装假重复算进来。接着用 TRGT 和 inquiSTR 两套长读长工具在 72 份长读长上分型，形成真值集合。为了确认目录没有偏，必须把 VIVC 经典的九个 SSR 标记当作阳性对照，九个全部准确命中才算过关。 阳性对照包括 VVMD5、VVMD7、VVMD27 等。 References: Dolzhenko 2024, doi:10.1038/s41587-023-02057-3; De Coster 2026, doi:10.64898/2026.06.09.731080.

## Slide 9 - Step 2: calibrated short-read genotyping and stop rules

**Subtitle:** Admit only motif and length strata that pass paired truth gates

**Key Bullets:**

- We genotype short reads with ConSTRain (Verbiest 2025) and benchmark it against HipSTR, following Aliyev 2026.
- Held-out loci must reach concordance ≥ 0.90 and length r² ≥ 0.90, without depth or read-length bias.
- We drop groups that fail, likely those under 80 bp, and use only long reads if fewer than 50% pass.

**Footer / Boundary:** Verbiest 2025; Aliyev 2026.

**Speaker Notes:** 第二步是整套方案最关键的质控闸门。葡萄基因组杂合度高达百分之一到二，短读长直接分型极容易出现等位基因脱扣。所以我们按工具评测 Aliyev 2026 的建议，用 ConSTRain 和 HipSTR 在 72 对配对样本上按基序和总长度分层考核：留出集基因型一致性和长度相关系数都必须达到 0.90 以上，而且不能和测序深度、读长批次相关。不达标的层直接砍掉；如果整体通过率不到一半，就不硬推短读长千人扩展，直接止损转做长读长 STR 图谱。 Figure: original schematic of the calibration workflow. References: Verbiest 2025, doi:10.1038/s42003-025-08837-8; Aliyev 2026, doi:10.1186/s13059-026-04210-y.

## Slide 10 - Step 3: clonal versus sexual mutation spectra (H1)

**Subtitle:** Compare spectrum shape, never raw mutation rates

**Key Bullets:**

- We use TRumut (Kim 2026) to find somatic STR mutations in 24 Pinot noir clones.
- Most of these reads are from Oxford Nanopore, so same-platform replicates control for sequencing errors.
- We compare clonal and sexual mutations by step size, expansion versus contraction, and motif preference.
- If fewer than 10 clonal long-read samples pass quality control, we drop the clonal part of the study.

**Footer / Boundary:** Kim 2026 (bioRxiv); primary test (H1).

**Speaker Notes:** 第三步直接检验主假设 H1。我们在 24 个黑皮诺无性克隆的长读长数据上用 TRumut 检出体细胞 STR 突变。这里有两个技术坑必须提前说清：第一，PRJEB106155 以 ONT 为主，必须做同平台对照排除测序误差；第二，体细胞突变和群体多态的时间尺度不同，所以绝对不直接比原始突变速率，只比谱形特征，也就是单步还是多步跳跃、偏扩张还是偏收缩、偏好哪种基序。如果质控后合格的克隆样本不到 10 份，这条支线直接砍掉。 克隆样本不足 10 份即停止，对应 Gate G5。 References: Kim 2026 (bioRxiv), doi:10.64898/2026.11.23.762899.

## Slide 11 - Step 4: STR versus SNP population structure (H2)

**Subtitle:** Test concordance on harmonised unrelated panels

**Key Bullets:**

- We compare STRs and SNPs in project 08's unrelated panel, using variants called by a single pipeline.
- We keep the pre-called dataset out of this analysis, because it already discarded variants below MAF 0.05.
- We compare populations with equal-sized samples and estimate uncertainty from 1 to 5 Mb jackknife blocks.
- Individual models adjust for relatedness, study batch, sequencing depth, and missing data.

**Footer / Boundary:** Only calibrated loci enter; panels inherited from project 08.

**Speaker Notes:** 第四步检验 H2，看校准后的 STR 能不能还原 SNP 的群体结构，并带来额外的近缘分辨率。所有比较都在课题 08 的 panel_unrelated_2nd 里完成，而且全部来自统一重检的 panel_single_callset，严禁混入 MAF 截断过的 PRJEB123002。群体间比较用等样本量抽样或超几何投影，置信区间用 1 到 5 Mb 的区块刀切法来算，个体回归模型里把亲缘矩阵、研究批次、测序深度和缺失率全部作为协变量控制住。 个体模型协变量：GRM 或 ≥ 10 个主成分、study_id、mean_depth、missing_rate。

## Slide 12 - Step 5: STR length and allele-specific expression (H3)

**Subtitle:** Within-heterozygote beta-binomial tests with strict controls

**Key Bullets:**

- In heterozygous plants, a beta-binomial model tests whether STR length relates to allele-specific expression.
- We map RNA-seq from the Cabernet Sauvignon trio and Plastivigne to personalized references and apply WASP.
- We condition on flanking SNPs and report the number of independent genotypes behind every test.

**Footer / Boundary:** Supporting aim (H3); independent genotype count reported transparently.

**Speaker Notes:** 第五步检验辅助假设 H3，看 STR 长度能不能影响旁边基因的表达。因为现有公开 RNA-seq 的独立基因型数量有限，跨样本直接做线性回归很容易出假阳性，所以我们严禁跨样本 OLS，只在杂合个体内部用 β-二项模型做等位特异表达检验。比对时必须建个性化参考基因组并用 WASP 去掉比对偏好，同时把连锁的侧翼 SNP 放进条件检验里排除混杂，并老老实实汇报独立基因型的个数。 补充数据编号：Cabernet Sauvignon trio RNA-seq PRJNA1244791；Plastivigne 16 cultivars RNA-seq PRJEB107006。

## Slide 13 - Stop rules, boundaries, and downstream handoff

**Subtitle:** Pre-locked gates define fallback paths before any run

**Key Bullets:**

- We make no claims about agronomic traits beyond cis-regulation of gene expression.
- If fewer than 20 eSTRs are significant, that analysis goes to the supplement.
- If short-read calibration retains fewer than 50% of loci, we report a long-read STR atlas instead.
- Calibrated loci go to projects 05, 06, and 17, which study gene presence, resistance genes, and inversions.

**Footer / Boundary:** Scope ends at catalogue, calibrated genotypes, and H1 to H3; somatic SNPs belong to project 13.

**Speaker Notes:** 最后把所有止损线和边界一次性锁死。如果短读长校准通过率低于 50%，直接降级为长读长 STR 图谱，不勉强推千人群体；如果显著 eSTR 不足 20 个，就把表达部分收进补充材料，正文聚焦校准基准和克隆与有性演化模型。我们不做超出顺式表达关联的农艺性状外推，体细胞 SNP 也明确划给课题 13。产出的校准位点集最终会无缝交给下游的基因 PAV、抗病基因泛基因组和大倒位课题使用。
