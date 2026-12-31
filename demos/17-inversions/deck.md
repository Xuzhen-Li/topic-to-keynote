# Demo B - Large inversions in grapevine populations

Worked slide script for the topic-to-keynote skill (grape open direction 17). About 13 slides, built on Apple Classic White. Each slide has Title, Subtitle, Key Bullets, Footer / Boundary, and Speaker Notes (Chinese). Build in Keynote following Step 4 in the README.

## Slide 1 - Large inversions in grapevine populations

**Subtitle:** Discovery, population genotyping, and suppressed recombination

**Key Bullets:**

- A large inversion can suppress recombination and hold allele combinations together across a chromosomal region.
- Grapevine structural variant catalogues already exist, so this talk turns to how common these inversions are, how old they are, and how they persist.
- We genotype inversions through the pangenome graph and test recombination suppression on the ancestral recombination graph.

**Footer / Boundary:** Public data only; identifiers as listed.

**Speaker Notes:** 大家好，今天的报告主题是葡萄群体中的大片段倒位，聚焦于倒位发现、群体分型和重组抑制。大片段倒位能够在倒位区段内抑制重组，从而将特定的等位基因组合锁定在一起。既然葡萄的结构变异目录已经有前人做过，本次报告就把重心转向测定这些倒位的群体频率、年龄以及维持机制。在方法上，我们将通过泛基因组图对倒位进行群体分型，并利用祖先重组图来检验重组抑制。

## Slide 2 - Why inversions matter

**Subtitle:** Structural variants that can lock alleles together

**Key Bullets:**

- A large inversion can suppress recombination across the inverted region.
- That suppression can hold specific allele combinations together over long periods.
- Measuring their population frequency and how they are maintained is therefore worth doing.

**Footer / Boundary:** Scope is large inversions, not every structural variant.

**Speaker Notes:** 为什么要专门研究大片段倒位呢？因为大倒位可以在倒位区段内抑制重组。重组被抑制后，特定的等位基因组合就能在很长时间里被锁定在一起。因此，去测定这些倒位在群体中的频率以及它们是如何维持的，具有明确的研究价值。这里也先界定范围：我们只聚焦大片段倒位，不涵盖所有类型的结构变异。

## Slide 3 - The reframed question

**Subtitle:** From a catalogue to frequency, age and maintenance

**Key Bullets:**

- Other studies already catalogue structural variants across grapevine genomes.
- This plan shifts the focus from building another catalogue to measuring population frequency, age, and maintenance.
- Each inversion is treated as one independent locus throughout the analysis.

**Footer / Boundary:** Each inversion is one independent locus.

**Speaker Notes:** 在问题设计上，我们做了一次转向。既然已有研究在葡萄里做过结构变异目录，我们的重点就不再是重复建一份倒位目录，而是转向测定它们的群体频率、年龄以及维持机制。在后续所有分析中，每一个倒位都会作为一个独立位点来单独处理。

## Slide 4 - What is already out there

**Subtitle:** A recent overlap check

**Key Bullets:**

- Wang 2026 (Nat Plants, doi:10.1038/s41477-026-02442-1) counts structural variants including inversions with SyRI across 24 Vitis species.
- Khan 2026 (Sci Data, doi:10.1038/s41597-026-06910-3) reports Mb scale inversions in Cabernet Sauvignon.
- The project PRJNA1524368 concerns a 2.29 Mb inversion supergene.

**Footer / Boundary:** Rerun the search before starting; preprints are provisional evidence.

**Speaker Notes:** 我们近期做了一次文献查重。Wang 2026（Nat Plants, doi:10.1038/s41477-026-02442-1）用 SyRI 在 24 个葡萄属物种中统计了包括倒位在内的结构变异。Khan 2026（Sci Data, doi:10.1038/s41597-026-06910-3）在赤霞珠中报道了兆碱基级别的倒位。此外，项目 PRJNA1524368 涉及一个 2.29 Mb 的倒位超基因。正式启动前需要重新检索一遍文献，预印本也只作为暂定证据。

## Slide 5 - The sample panels

**Subtitle:** Three panels from project 08, used for different questions

**Key Bullets:**

- panel_dedup_clone removes clones using a KING kinship threshold of less than 0.354.
- panel_unrelated_2nd uses a KING kinship threshold of less than 0.0884 and serves as the primary panel for site frequency spectrum, selection, and recombination work.
- panel_single_callset contains variants called again from raw reads using one unified pipeline.

**Footer / Boundary:** Panels come from project 08.

**Speaker Notes:** 这一页介绍来自 project 08 的三个样本面板，它们分别对应不同的分析需求。panel_dedup_clone 按 KING 亲缘系数小于 0.354 去除无性系重复。panel_unrelated_2nd 按 KING 亲缘系数小于 0.0884 筛选，是用于位点频率谱、选择和重组分析的主面板。panel_single_callset 则是用同一套流程从原始测序读长重新检测变异得到的数据集。

## Slide 6 - One data rule that matters

**Subtitle:** Do not mix call sets

**Key Bullets:**

- Never merge the previously called PRJEB123002 set with newly called WGS data for site frequency spectrum, rare variant, load, STR, or CNV analyses.
- PRJEB123002 is filtered at a MAF of at least 0.05, and 429 of its 547 accessions reuse Dong 2023 reads.
- Keep previously called and newly called datasets strictly separate across all analyses.

**Footer / Boundary:** Pre-called and re-called sets stay separate.

**Speaker Notes:** 这里有一条非常关键的数据使用规则：绝对不能混用不同来源的变异集。PRJEB123002 是预先检测好的变异集，经过了 MAF 大于等于 0.05 的过滤，而且它包含的 547 份材料中有 429 份复用了 Dong 2023 的测序读长。在做位点频率谱、稀有变异、遗传负荷、STR 或 CNV 分析时，绝不能把 PRJEB123002 和重新检测的 WGS 数据合并。预检集和重检集必须全程分开使用。

## Slide 7 - Reference and tools

**Subtitle:** What we align and genotype against

**Key Bullets:**

- Alignments use the PN T2T reference genome (doi:10.1093/hr/uhad061).
- Graph analyses build on the grapevine pangenome (doi:10.1038/s41588-024-01967-5).
- Graph based inversion detection follows Romain 2026 (NAR Genom Bioinform, doi:10.1093/nargab/lqag125).

**Footer / Boundary:** Public references only.

**Speaker Notes:** 这一页列出参考基因组和核心分析工具的依据。基因组比对统一采用 PN T2T 参考基因组（doi:10.1093/hr/uhad061）。泛基因组图分析基于已发表的葡萄泛基因组（doi:10.1038/s41588-024-01967-5）。基于图的倒位检测方法则遵循 Romain 2026（NAR Genom Bioinform, doi:10.1093/nargab/lqag125）。所有参考资源均为公开数据。

## Slide 8 - Step 1, build the inversion catalogue

**Subtitle:** Assemblies first

**Key Bullets:**

- Call inversions with SyRI on haplotype resolved genome alignments (AM06).
- Validate every candidate breakpoint directly with long reads (AM18).
- Never assume a long read run carries the reference genotype if its BioSample differs from the reference accession.

**Footer / Boundary:** Validated breakpoints only.

**Speaker Notes:** 第一步是先从组装序列出发构建倒位目录。我们会在单倍型解析的基因组比对上用 SyRI 检测倒位（对应 AM06），然后用长读长数据逐一验证断点（对应 AM18）。这里有一个细节必须守住：如果某条长读长数据的 BioSample 与参考品种不同，就不能默认它携带参考基因型。只有通过断点验证的倒位才会保留下来。

## Slide 9 - Step 2, genotype through the graph

**Subtitle:** Classify each individual

**Key Bullets:**

- Genotype the validated inversions through the pangenome graph (AM07).
- Classify each deduplicated individual as heterozygous, homozygous inverted, homozygous not inverted, or undetermined.
- Remove clones before running population genotyping.

**Footer / Boundary:** Clones removed before genotyping.

**Speaker Notes:** 第二步是通过泛基因组图对群体个体进行分型，对应流程 AM07。在去除无性系重复之后，每个去重个体都会被分型为四种状态之一：杂合倒位、纯合倒位、纯合非倒位，或者无法判定。这一步的前提是先完成去重，再做群体分型。

## Slide 10 - Step 3, frequency and differentiation

**Subtitle:** How common, how structured

**Key Bullets:**

- Compute arrangement frequencies for each inversion in the primary panel.
- Measure genetic differentiation between arrangements alongside inversion and SNP linkage disequilibrium.
- Compare each inversion against matched non inverted regions on the same chromosome arm with the same background recombination rate.

**Footer / Boundary:** Matched-region comparison for each inversion.

**Speaker Notes:** 第三步是在主面板中统计倒位的频率和分化特征。我们会计算每种倒位排布的群体频率，同时测定不同排布之间的遗传分化以及倒位与 SNP 之间的连锁不平衡。为了控制基因组背景差异，每一个倒位都会与同一染色体臂上、背景重组率相同的非倒位区域做配对比较。

## Slide 11 - Step 4, suppressed recombination and age

**Subtitle:** Reading the haplotypes

**Key Bullets:**

- Test recombination suppression using long haplotype blocks on the ancestral recombination graph from project 10.
- Follow the ARG framework in Ignatieva 2025 (MBE, doi:10.1093/molbev/msaf190).
- Any suppression candidate flagged by the ARG still requires long read breakpoint validation.

**Footer / Boundary:** ARG candidates need breakpoint validation.

**Speaker Notes:** 第四步从单倍型层面检验重组抑制并推断倒位年龄。我们会利用 project 10 构建的祖先重组图（ARG），参考 Ignatieva 2025（MBE, doi:10.1093/molbev/msaf190）的方法，通过长单倍型块来检验重组抑制。需要强调的是，从 ARG 中筛选出的重组抑制候选区段，仍然必须经过长读长断点验证。

## Slide 12 - A worked single case

**Subtitle:** Hold several explanations open

**Key Bullets:**

- For a chromosome 2 region comparing PN T2T against one cultivar, keep three explanations open: deletion, copy neutral loss of heterozygosity, and assembly problem.
- A chromosome 11 case waits on a reads identity decision table written into the preregistration.
- Exact genomic coordinates for both cases are marked as `[待确认]`.

**Footer / Boundary:** No single explanation assumed before validation.

**Speaker Notes:** 这一页展示两个具体的单案例处理原则，核心是在验证前不预设单一解释。针对 PN T2T 与某栽培品种在 2 号染色体上的一个区段，我们同时保留三种可能解释：缺失、拷贝数中性的杂合性丢失，以及组装问题。11 号染色体的案例则等待写入预注册方案的读长身份判定表来裁决。两个案例的精确坐标目前都标注为 `[待确认]`。

## Slide 13 - Boundaries and next steps

**Subtitle:** Where this stops

**Key Bullets:**

- Report only validated inversions together with their matched background comparisons.
- Keep previously called and newly called datasets separate from start to finish.
- Mark every unknown item as `[待确认]`, including the chromosome 11 coordinates and the CLR threshold citation.

**Footer / Boundary:** Scope ends at validated inversions, their frequency and LD, and the recombination test.

**Speaker Notes:** 最后明确整个方案的边界和后续收口。我们只报告经过验证的倒位及其配对背景比较结果，并全程保持预检变异集与重检变异集相互独立。所有尚未确定的信息都会明确标为 `[待确认]`，例如 11 号染色体的精确坐标以及 CLR 阈值的参考文献。本项目的范围到此为止，涵盖验证后的倒位、频率与连锁不平衡分析，以及重组抑制检验。
