# Demo B - Large inversions in grapevine populations

Slide script for grapevine open direction 17 (Apple Classic White, 13 slides). Every slide contains Title, Subtitle, Key Bullets (<= 110 chars each), Footer / Boundary, and Speaker Notes (Chinese). Gate 1 dossier: `materials.md`; Gate 2 audit: `review_log.md`.

## Slide 1 - Large inversions in grapevine populations

**Subtitle:** Artifact-filtered discovery, graph genotyping, and recombination suppression

**Key Bullets:**

- Megabase-scale inversions suppress heterozygote recombination and lock coadapted alleles.
- Existing grapevine SV catalogues count assembly calls without filtering flip artifacts.
- Graph genotyping and ARG tests resolve inversion frequency, age, and maintenance.

**Footer / Boundary:** Reference: GCF_030704535.1; public data only; each inversion treated as one locus.

**Speaker Notes:** 大家好，今天汇报葡萄群体大片段染色体倒位的研究方案。兆碱基尺度的大倒位在杂合个体里能压制局部重组，把一组共适应等位基因锁在一起。葡萄里最近已经有人在组装序列间数过倒位，但既没扣掉组装翻转假阳性，也没在千人群体里分型和验证重组抑制。我们这套方案先做严格去伪，再用泛基因组图分型，结合祖先重组图把葡萄大倒位的频率、年龄和维持机制讲清楚。

## Slide 2 - Cross-species benchmarks: sunflower and rice

**Subtitle:** What an evolutionary inversion paper needs to establish

**Key Bullets:**

- Todesco 2020 (doi:10.1038/s41586-020-2467-6) mapped 37 non-recombining blocks in 1,506 sunflowers.
- Zhou 2023 (doi:10.1038/s41467-023-37004-y) indexed 1,769 inversions across 73 rice assemblies.
- Both pair assembly discovery with population genotyping, LD suppression, and local PCA.

**Footer / Boundary:** Cross-species benchmarks frame our analysis; all grapevine metrics are ours to compute.

**Speaker Notes:** 在动手之前，我们先拿两篇植物标杆工作定好验收标准。野生向日葵里，Todesco 2020 在 1,506 份群体中锁定了 37 个不重组单倍型块，证明大倒位可以充当生态适应超基因；亚洲稻里，Zhou 2023 用 73 份组装建出 1,769 个非冗余倒位索引，把断点重复、LD 升高和基因表达串成一条线。这两篇共同说明：只数组装里的倒位远远不够，必须把群体分型、局部 PCA 和重组抑制一起坐实。

## Slide 3 - Overlap audit and project reframing

**Subtitle:** Move beyond assembly counting to population dynamics

**Key Bullets:**

- Wang 2026 (doi:10.1038/s41477-026-02442-1) counted SyRI inversions across 24 Vitis species.
- Khan 2026 (doi:10.1038/s41597-026-06910-3) reported Mb-scale inversions in Cabernet Sauvignon.
- PRJNA1524368 targets a 2.29 Mb supergene; this study measures genome-wide frequency and age.

**Footer / Boundary:** Audit date: 2026-12-28; rerun overlap check before execution; preprints provisional.

**Speaker Notes:** 2026 年 12 月 28 日的撞车复查帮我们把研究定位切得很准。Wang 2026 用 SyRI 统计了 24 个葡萄属物种组装间的结构变异，Khan 2026 报道了赤霞珠里的兆碱基倒位，PRJNA1524368 则聚焦单个 2.29 Mb 的倒位超基因。既然「组装目录」已经有人写了，我们就果断转向他们没做的三件事：先清掉组装翻转伪影，再在群体里测频率和分化，最后检验重组抑制与相对年龄。 Figure credit: Zhou et al. 2019, Nature Plants 5:965-979, Fig. 5, from bioRxiv preprint 10.1101/508119 v2, CC BY-NC-ND 4.0.

## Slide 4 - SV detection signatures and artifact risk

**Subtitle:** Why raw assembly flips cannot enter population analysis

**Key Bullets:**

- Read pairs, split reads, and assemblies leave distinct inversion signatures (Tattini 2015).
- Unfiltered SyRI calls mix real inversions with scaffolding and assembly-flip artifacts.
- Project 28 HMM-Flagger masks and project 29 same-genotype audits remove false flips first.

**Footer / Boundary:** Tattini 2015 (doi:10.3389/fbioe.2015.00092, CC BY 4.0); filtered candidates only.

**Speaker Notes:** 为什么不能直接拿 SyRI 报出来的倒位往下做？从 Tattini 2015 这张经典的信号图可以看到，双端读长方向异常、跨断点裂解读长和从头组装各自有对应的倒位信号，但在高杂合植物基因组里，脚手架拼装翻转非常容易伪装成大倒位。所以我们在进群体之前，必须先扣掉课题 28 的 HMM-Flagger 错误掩膜，再用课题 29 的同基因型比对把假翻转全部筛出去。 Figure credit: Tattini et al. 2015, Frontiers in Bioengineering and Biotechnology 3:92, Fig. 1, CC BY 4.0.

## Slide 5 - Harmonised sample panels from project 08

**Subtitle:** Three panels match distinct population-genetic questions

**Key Bullets:**

- panel_dedup_clone removes clonal duplicates using KING kinship < 0.354.
- panel_unrelated_2nd (KING < 0.0884) is the primary panel for SFS, LD, and selection.
- panel_single_callset re-calls variants from raw reads with one unified pipeline.

**Footer / Boundary:** Sample panels inherited from project 08; clones removed before population stats.

**Speaker Notes:** 群体样本层面，我们直接复用课题 08 清洗好的三套面板，避免不同分析口径打架。panel_dedup_clone 按 KING 亲缘系数小于 0.354 去掉无性系重复，用来做基础群体分型；panel_unrelated_2nd 把门槛收紧到 0.0884 以下，作为频率谱、连锁不平衡和选择检验的主面板；所有需要统计稀有变异或背景分布的分析，都严格限定在统一重检的 panel_single_callset 里面。

## Slide 6 - Hard data rule: never mix call sets

**Subtitle:** Keep pre-called PRJEB123002 separate from re-called WGS

**Key Bullets:**

- PRJEB123002 is filtered at MAF >= 0.05 and reuses Dong 2023 reads for 429 of 547 accessions.
- Never merge PRJEB123002 with re-called WGS for SFS, rare-variant, load, STR, or CNV work.
- Population WGS draws from PRJNA393611, PRJNA994294, PRJEB95058, and PRJNA388292.

**Footer / Boundary:** Pre-called and re-called datasets stay strictly separate from start to finish.

**Speaker Notes:** 这里单独划一条红线：绝不能把不同来源的变异集硬拼在一起。PRJEB123002 这套预检数据集提前做了 MAF 大于等于 0.05 的过滤，而且 547 份材料里有 429 份复用了 Dong 2023 的测序读长。如果把它和重检 WGS 混在一起，位点频率谱、稀有变异和遗传负荷全会失真。我们的群体短读长统一从 PRJNA393611、PRJNA994294、PRJEB95058 和 PRJNA388292 这几套原始数据出发。

## Slide 7 - Reference genome, pangenome, and core tools

**Subtitle:** Public backbone locked before discovery

**Key Bullets:**

- Align assemblies to PN_T2T (GCF_030704535.1; doi:10.1093/hr/uhad061).
- Build graph genotypes on the grapevine pangenome (doi:10.1038/s41588-024-01967-5).
- Follow Romain 2026 (doi:10.1093/nargab/lqag125) for graph-based inversion detection.

**Footer / Boundary:** Public references and locked tool versions only.

**Speaker Notes:** 参考骨架和核心工具在开跑前全部锁死。所有组装比对统一落到 PN_T2T（GCF_030704535.1）上；泛基因组图构建依托已发表的葡萄泛基因组框架；基于图的倒位检测与表征遵循 Romain 2026 的方法规范。生产阶段全部在项目目录内锁定工具版本，不裸调外部脚本。 Figure credit: Liu et al. 2024, Nature Genetics 56:2804-2814, Fig. 1, CC BY-NC-ND 4.0.

## Slide 8 - Step 1: dual-caller discovery and breakpoint validation

**Subtitle:** Only read-backed breakpoints survive into the catalogue

**Key Bullets:**

- Call >= 50 kb inversions with SyRI and minigraph-cactus on ~130 assemblies (AM06).
- Subtract project 28 error masks and project 29 same-genotype false flips.
- Validate every candidate breakpoint with spanning long reads (AM18); verify BioSample IDs.

**Footer / Boundary:** Never assume a long-read run carries the reference genotype if its BioSample differs.

**Speaker Notes:** 第一步做双路发现加断点硬验证。我们在大约 130 份高质量葡萄组装上，同时用 SyRI 和 minigraph-cactus 调用 50 kb 以上的大倒位，取一致候选，再扣掉课题 28 的错误掩膜和课题 29 查出来的同基因型假翻转。剩下来的每一个断点都必须拿跨越断点的长读长逐一验真；而且只要长读长数据的 BioSample 和参考品种对不上，就绝不默认它携带参考基因型。

## Slide 9 - Step 2: graph genotyping and 72-pair calibration

**Subtitle:** Benchmark short-read breakpoint calls before scaling up

**Key Bullets:**

- Calibrate PanGenie graph genotypes (AM07) on 72 paired genomes (PRJNA1021789).
- Require >= 90% long-versus-short concordance on polymorphic inversions (MAF >= 0.05).
- Classify deduplicated samples as AA, AB, BB, or undetermined; stop if concordance < 75%.

**Footer / Boundary:** Clones removed before population genotyping; stop rule locked prior to pilot.

**Speaker Notes:** 第二步在把分型推向千人短读长群体之前，先过 72 对配对长短读长的校准关。我们在 PRJNA1021789 上考核 PanGenie 的断点图分型准确率：多态大倒位（MAF >= 0.05）的长短读长一致性必须达到 90% 以上才放行，并把去重个体分到 AA、AB、BB 或无法判定四类。如果短读长断点分型一致性普遍掉到 75% 以下，就立刻止损，不硬做群体频率叙事。

## Slide 10 - Step 3: frequency, local PCA, and matched controls

**Subtitle:** Treat each inversion as one independent locus

**Key Bullets:**

- Check classic three-cluster local PCA (AA, AB, BB) inside each polymorphic inversion.
- Measure arrangement frequency, F_ST, and inversion-SNP LD in panel_unrelated_2nd.
- Compare against 1,000 matched non-inverted windows on the same arm (p < 0.01).

**Footer / Boundary:** Matched controls preserve chromosome arm, GC content, repeat density, and background recombination.

**Speaker Notes:** 第三步在主面板 panel_unrelated_2nd 里检验群体分化和局部重组抑制。每个真倒位都当作一个独立位点，先看倒位内部的局部 PCA 能不能分出经典的 AA、AB、BB 三个单倍型簇，再算不同排布间的频率、F_ST 和连锁不平衡 r 方。为了防止基因组背景混杂，每个倒位都和同一染色体臂上、GC 含量、重复密度及背景重组率匹配的 1,000 个非倒位窗口做置换比较，经验 p 值小于 0.01 才算显著。

## Slide 11 - Step 4: recombination suppression, age, and 3D context

**Subtitle:** Pair ARG haplotypes with chromatin TAD boundaries

**Key Bullets:**

- Test recombination suppression on the project 10 ARG following Ignatieva 2025 (MBE).
- Estimate relative inversion age with SINGER; validate all ARG candidates by long reads.
- Test breakpoint inverted repeats and TAD boundary distance using Peng 2026 (Adv Sci).

**Footer / Boundary:** Ignatieva 2025 (doi:10.1093/molbev/msaf190); Peng 2026 (doi:10.1002/advs.202521838).

**Speaker Notes:** 第四步往机制和演化时间纵深推进。我们接入课题 10 构建的祖先重组图，按 Ignatieva 2025 的思路用长单倍型块检验重组抑制，并用 SINGER 估算倒位单倍型的相对年龄；任何从 ARG 挑出来的候选区段，仍然必须回过头做长读长断点验证。同时，我们会检验断点前后 5 kb 的反向重复富集情况，并结合 Peng 2026 的葡萄三维基因组，看看真倒位断点是不是系统性避开了 TAD 边界。 Figure credit: Ignatieva et al. 2025, Molecular Biology and Evolution, Fig. 9, CC BY 4.0.

## Slide 12 - Single-case discipline: chr2 and chr11

**Subtitle:** Hold competing hypotheses open until read validation closes them

**Key Bullets:**

- Chr2 PN_T2T vs cultivar case keeps three causes open: deletion, cnLOH, or assembly error.
- Chr11 candidate waits on the preregistered read-identity decision table.
- Exact genomic coordinates for both cases remain marked [待确认] until locked.

**Footer / Boundary:** No single explanation assumed before spanning-read and depth validation.

**Speaker Notes:** 这一页专门展示两个具体单案例的审慎原则：在读长验证拍板之前，绝不先入为主选单一解释。2 号染色体上 PN_T2T 和某个栽培品种之间的差异区段，我们同时保留缺失、拷贝数中性的杂合性丢失和组装错误三种可能，用深度、杂合度和跨越读长逐项排除。11 号染色体的候选区段则等待预注册里的读长身份判定表裁决，两处精确坐标目前都老实标为「待确认」。

## Slide 13 - Stop rules, limitations, and scope boundary

**Subtitle:** Pre-locked pivots prevent overclaiming on wild panels

**Key Bullets:**

- Pivot to an artifact audit if >= 80% of candidates fail same-genotype validation.
- European wild sylvestris lacks T2T assemblies; its frequencies rely on short-read breakpoints.
- Unknown chr11 coordinates and CLR threshold citation stay marked [待确认] until verified.

**Footer / Boundary:** Scope ends at validated inversions, population frequency/LD, ARG suppression, and TAD breakpoint audit.

**Speaker Notes:** 最后把止损方案和透明局限交代清楚。如果 80% 以上的候选大倒位在同基因型审计里被证伪为组装假翻转，我们立刻收手，直接并入课题 29 做一份扎实的组装倒位伪影审计；如果真倒位全是低频私有变异，就收束为断点机制与三维染色质约束研究。局限也要明说：欧洲野生葡萄目前缺染色体级组装，它的倒位频率只能靠短读长断点分型来估计；11 号染色体坐标和 CLR 阈值文献在核验前一律保持「待确认」。
