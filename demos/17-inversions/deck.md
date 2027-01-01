# Demo B - Large inversions in grapevine populations

Slide script for grapevine open direction 17 (Apple Classic White, 13 slides). Every slide contains Title, Subtitle, Key Bullets (<= 110 chars each), Footer / Boundary, and Speaker Notes (Chinese). Gate 1 dossier: `materials.md`; Gate 2 audit: `review_log.md`.

## Slide 1 - Large inversions in grapevine populations

**Subtitle:** Artifact-filtered discovery, graph genotyping, and recombination suppression

**Key Bullets:**

- Megabase-scale inversions suppress recombination in heterozygotes and keep coadapted alleles together.
- Existing grapevine catalogues count inversions between assemblies without filtering out assembly flips.
- Graph genotyping and ancestral recombination graphs let us ask how common inversions are and how they persist.

**Footer / Boundary:** Reference: PN_T2T; public data only; each inversion treated as one locus.

**Speaker Notes:** 大家好，今天汇报葡萄群体大片段染色体倒位的研究方案。兆碱基尺度的大倒位在杂合个体里能压制局部重组，把一组共适应等位基因锁在一起。葡萄里最近已经有人在组装序列间数过倒位，但既没扣掉组装翻转假阳性，也没在千人群体里分型和验证重组抑制。我们这套方案先做严格去伪，再用泛基因组图分型，结合祖先重组图把葡萄大倒位的频率、年龄和维持机制讲清楚。 补充数据编号：PN_T2T reference GCF_030704535.1。

## Slide 2 - Cross-species benchmarks: sunflower and rice

**Subtitle:** What an evolutionary inversion paper needs to establish

**Key Bullets:**

- Todesco 2020 found 37 large haplotype blocks that rarely recombine among 1,506 sunflowers.
- In rice, Zhou 2023 compared 73 genome assemblies and catalogued 1,769 inversions.
- Both studies then genotyped populations and checked linkage disequilibrium and local PCA for each inversion.

**Footer / Boundary:** Cross-species benchmarks frame our analysis; all grapevine metrics are ours to compute.

**Speaker Notes:** 在动手之前，我们先拿两篇植物标杆工作定好验收标准。野生向日葵里，Todesco 2020 在 1,506 份群体中锁定了 37 个不重组单倍型块，证明大倒位可以充当生态适应超基因；亚洲稻里，Zhou 2023 用 73 份组装建出 1,769 个非冗余倒位索引，把断点重复、LD 升高和基因表达串成一条线。这两篇共同说明：只数组装里的倒位远远不够，必须把群体分型、局部 PCA 和重组抑制一起坐实。 References: Todesco 2020, doi:10.1038/s41586-020-2467-6; Zhou 2023, doi:10.1038/s41467-023-37004-y.

## Slide 3 - Overlap audit and project reframing

**Subtitle:** Background: Zhou 2019, Fig. 5 (CC BY-NC-ND 4.0)

**Key Bullets:**

- Wang 2026 used SyRI to count inversions among assemblies of 24 Vitis species.
- Khan 2026 described Mb-scale inversions in Cabernet Sauvignon; another project studies a 2.29 Mb supergene.
- We go further and measure how frequent inversions are across the genome and how old they are.

**Footer / Boundary:** Audit date: 2026-12-28; rerun overlap check before execution; preprints provisional.

**Speaker Notes:** 2026 年 12 月 28 日的撞车复查帮我们把研究定位切得很准。Wang 2026 用 SyRI 统计了 24 个葡萄属物种组装间的结构变异，Khan 2026 报道了赤霞珠里的兆碱基倒位，PRJNA1524368 则聚焦单个 2.29 Mb 的倒位超基因。既然「组装目录」已经有人写了，我们就果断转向他们没做的三件事：先清掉组装翻转伪影，再在群体里测频率和分化，最后检验重组抑制与相对年龄。 右侧这张是 Zhou 2019 的背景图。 Figure credit: Zhou et al. 2019, Nature Plants 5:965-979, Fig. 5, from bioRxiv preprint 10.1101/508119 v2, CC BY-NC-ND 4.0. References: Wang 2026, doi:10.1038/s41477-026-02442-1; Khan 2026, doi:10.1038/s41597-026-06910-3.

## Slide 4 - Inversion signals and artifacts

**Subtitle:** Figure: Tattini 2015, Fig. 1 (CC BY 4.0)

**Key Bullets:**

- Tattini 2015 showed that read pairs, split reads, and assemblies each reveal inversions in a distinct way.
- Raw SyRI calls mix real inversions with errors from scaffolding and flipped assemblies.
- Before any population analysis, projects 28 and 29 remove error-prone regions and false flips.

**Footer / Boundary:** Tattini 2015 (CC BY 4.0); filtered candidates only.

**Speaker Notes:** 为什么不能直接拿 SyRI 报出来的倒位往下做？从 Tattini 2015 这张经典的信号图可以看到，双端读长方向异常、跨断点裂解读长和从头组装各自有对应的倒位信号，但在高杂合植物基因组里，脚手架拼装翻转非常容易伪装成大倒位。所以我们在进群体之前，必须先扣掉课题 28 的 HMM-Flagger 错误掩膜，再用课题 29 的同基因型比对把假翻转全部筛出去。 Figure credit: Tattini et al. 2015, Frontiers in Bioengineering and Biotechnology 3:92, Fig. 1, CC BY 4.0. References: Tattini 2015, doi:10.3389/fbioe.2015.00092.

## Slide 5 - Harmonised sample panels from project 08

**Subtitle:** Three panels match distinct population-genetic questions

**Key Bullets:**

- First, we remove duplicate clones by retaining samples with KING kinship < 0.354.
- For frequency spectra, linkage disequilibrium, and selection, we use the stricter KING cutoff of < 0.0884.
- A third panel recalls variants from raw reads with one pipeline, so all samples are genotyped alike.

**Footer / Boundary:** Sample panels inherited from project 08; clones removed before population stats.

**Speaker Notes:** 群体样本层面，我们直接复用课题 08 清洗好的三套面板，避免不同分析口径打架。panel_dedup_clone 按 KING 亲缘系数小于 0.354 去掉无性系重复，用来做基础群体分型；panel_unrelated_2nd 把门槛收紧到 0.0884 以下，作为频率谱、连锁不平衡和选择检验的主面板；所有需要统计稀有变异或背景分布的分析，都严格限定在统一重检的 panel_single_callset 里面。

## Slide 6 - Hard data rule: never mix call sets

**Subtitle:** Keep pre-called PRJEB123002 separate from re-called WGS

**Key Bullets:**

- The pre-called PRJEB123002 set kept only MAF ≥ 0.05, and 429 of its 547 accessions reuse Dong 2023 reads.
- We never merge this set with re-called data for frequency spectra, rare variants, load, STRs, or CNVs.
- Our population calls come from four WGS panels, each re-called from the original reads.

**Footer / Boundary:** Pre-called and re-called datasets stay strictly separate from start to finish.

**Speaker Notes:** 这里单独划一条红线：绝不能把不同来源的变异集硬拼在一起。PRJEB123002 这套预检数据集提前做了 MAF 大于等于 0.05 的过滤，而且 547 份材料里有 429 份复用了 Dong 2023 的测序读长。如果把它和重检 WGS 混在一起，位点频率谱、稀有变异和遗传负荷全会失真。我们的群体短读长统一从 PRJNA393611、PRJNA994294、PRJEB95058 和 PRJNA388292 这几套原始数据出发。

## Slide 7 - Reference and core tools

**Subtitle:** Figure: Liu 2024, Fig. 1 (CC BY-NC-ND 4.0)

**Key Bullets:**

- We align every assembly to PN_T2T, the complete grapevine reference published by Shi 2023.
- We build graph genotypes on the grapevine pangenome of Liu 2024.
- To detect inversions in the graph, we follow the method of Romain 2026.

**Footer / Boundary:** Public references and locked tool versions only.

**Speaker Notes:** 参考骨架和核心工具在开跑前全部锁死。所有组装比对统一落到 PN_T2T（GCF_030704535.1）上；泛基因组图构建依托已发表的葡萄泛基因组框架；基于图的倒位检测与表征遵循 Romain 2026 的方法规范。生产阶段全部在项目目录内锁定工具版本，不裸调外部脚本。 Figure credit: Liu et al. 2024, Nature Genetics 56:2804-2814, Fig. 1, CC BY-NC-ND 4.0. References: Shi 2023 (PN_T2T), doi:10.1093/hr/uhad061; Liu 2024 (grapevine pangenome), doi:10.1038/s41588-024-01967-5; Romain 2026, doi:10.1093/nargab/lqag125.

## Slide 8 - Step 1: dual-caller discovery and breakpoint validation

**Subtitle:** Only read-backed breakpoints survive into the catalogue

**Key Bullets:**

- We run SyRI and minigraph-cactus on about 130 assemblies and keep inversions of ≥ 50 kb that both find.
- From these we subtract assembly-error regions and false flips detected between samples of the same genotype.
- A breakpoint survives only if long reads span it and the sample identity matches.

**Footer / Boundary:** Never assume a long-read run carries the reference genotype if its BioSample differs.

**Speaker Notes:** 第一步做双路发现加断点硬验证。我们在大约 130 份高质量葡萄组装上，同时用 SyRI 和 minigraph-cactus 调用 50 kb 以上的大倒位，取一致候选，再扣掉课题 28 的错误掩膜和课题 29 查出来的同基因型假翻转。剩下来的每一个断点都必须拿跨越断点的长读长逐一验真；而且只要长读长数据的 BioSample 和参考品种对不上，就绝不默认它携带参考基因型。

## Slide 9 - Step 2: graph genotyping and 72-pair calibration

**Subtitle:** Benchmark short-read breakpoint calls before scaling up

**Key Bullets:**

- We calibrate PanGenie graph genotypes on 72 genomes sequenced with both long and short reads (PRJNA1021789).
- For common inversions (MAF ≥ 0.05), we expect short and long reads to agree in ≥ 90% of cases.
- Each sample is called AA, AB, BB, or undetermined, and we stop if concordance falls below 75%.
- If concordance is at least 75% but below 90%, those loci do not enter population short-read genotyping.

**Footer / Boundary:** Clones removed before population genotyping; stop rule locked prior to pilot.

**Speaker Notes:** 第二步在把分型推向千人短读长群体之前，先过 72 对配对长短读长的校准关。我们在 PRJNA1021789 上考核 PanGenie 的断点图分型准确率：多态大倒位（MAF ≥ 0.05）的长短读长一致性必须达到 90% 以上才放行，并把去重个体分到 AA、AB、BB 或无法判定四类。如果短读长断点分型一致性普遍掉到 75% 以下，就立刻止损，不硬做群体频率叙事。 如果一致性达到 75% 但不到 90%，这些位点不进入群体短读长分型，因为方案只允许一致性达到 90% 以上的多态倒位进入后续群体分型；低于 75% 才触发停止短读长群体分型。

## Slide 10 - Step 3: frequency, local PCA, and matched controls

**Subtitle:** Treat each inversion as one independent locus

**Key Bullets:**

- Inside each polymorphic inversion, we look for three local PCA clusters representing AA, AB, and BB.
- In the unrelated panel, we measure how frequent each arrangement is, its FST, and its linkage to nearby SNPs.
- We then compare the inversion with 1,000 matched non-inverted windows on the same chromosome arm (p < 0.01).

**Footer / Boundary:** Matched controls preserve chromosome arm, GC content, repeat density, and background recombination.

**Speaker Notes:** 第三步在主面板 panel_unrelated_2nd 里检验群体分化和局部重组抑制。每个真倒位都当作一个独立位点，先看倒位内部的局部 PCA 能不能分出经典的 AA、AB、BB 三个单倍型簇，再算不同排布间的频率、FST 和连锁不平衡 r 方。为了防止基因组背景混杂，每个倒位都和同一染色体臂上、GC 含量、重复密度及背景重组率匹配的 1,000 个非倒位窗口做置换比较，经验 p 值小于 0.01 才算显著。

## Slide 11 - Step 4: recombination suppression, age, and 3D context

**Subtitle:** Pair ARG haplotypes with chromatin TAD boundaries

**Key Bullets:**

- Following Ignatieva 2025, we test for suppressed recombination using the ancestral recombination graph.
- SINGER estimates the relative age of each inversion, and long reads must confirm every candidate.
- We also check breakpoints for inverted repeats and measure their distance to TAD boundaries from Peng 2026.

**Footer / Boundary:** Ignatieva 2025; Peng 2026.

**Speaker Notes:** 第四步往机制和演化时间纵深推进。我们接入课题 10 构建的祖先重组图，按 Ignatieva 2025 的思路用长单倍型块检验重组抑制，并用 SINGER 估算倒位单倍型的相对年龄；任何从 ARG 挑出来的候选区段，仍然必须回过头做长读长断点验证。同时，我们会检验断点前后 5 kb 的反向重复富集情况，并结合 Peng 2026 的葡萄三维基因组，看看真倒位断点是不是系统性避开了 TAD 边界。 Figure: original schematic of recombination, age, and TAD tests. References: Ignatieva 2025, doi:10.1093/molbev/msaf190; Peng 2026, doi:10.1002/advs.202521838.

## Slide 12 - Single-case discipline: chr2 and chr11

**Subtitle:** Hold competing hypotheses open until read validation closes them

**Key Bullets:**

- The chr2 difference between PN_T2T and a cultivar could still be a deletion, cnLOH, or an assembly error.
- For the chr11 candidate, we will decide among explanations using our preregistered table of read identities.
- Exact coordinates are not stated; each case is reported only after spanning-read validation.

**Footer / Boundary:** No single explanation assumed before spanning-read and depth validation.

**Speaker Notes:** 这一页专门展示两个具体单案例的审慎原则：在读长验证拍板之前，绝不先入为主选单一解释。2 号染色体上 PN_T2T 和某个栽培品种之间的差异区段，我们同时保留缺失、拷贝数中性的杂合性丢失和组装错误三种可能，用深度、杂合度和跨越读长逐项排除。11 号染色体的候选区段则等待预注册里的读长身份判定表裁决，两处精确坐标在跨越读长验证锁定之前不写入讲稿，也不给出具体数字。

## Slide 13 - Stop rules, limitations, and scope boundary

**Subtitle:** Pre-locked pivots prevent overclaiming on wild panels

**Key Bullets:**

- If ≥ 80% of candidates fail validation within the same genotype, we switch to an audit of assembly artifacts.
- European wild sylvestris has no T2T assembly yet, so its inversion frequencies rely on short reads.
- The chr11 coordinates are not stated, and CLR reads are used only as supporting evidence.

**Footer / Boundary:** Scope ends at validated inversions, population frequency/LD, ARG suppression, and TAD breakpoint audit.

**Speaker Notes:** 最后把止损方案和透明局限交代清楚。如果 80% 以上的候选大倒位在同基因型审计里被证伪为组装假翻转，我们立刻收手，直接并入课题 29 做一份扎实的组装倒位伪影审计；如果真倒位全是低频私有变异，就收束为断点机制与三维染色质约束研究。局限也要明说：欧洲野生葡萄目前缺染色体级组装，它的倒位频率只能靠短读长断点分型来估计；11 号染色体候选区段的精确坐标不在这里给出。CLR 读长只作为旁证，不引用未经核实的 CLR 阈值文献。
