# Demo 2: Large Inversions in Grapevine Populations

- **Occasion:** Research proposal talk (12 to 15 minutes)
- **Target length:** 14 slides (~55 to 60 seconds per slide)
- **Theme:** Apple Keynote Classic White (1920 x 1080, 96 px margins)
- **Language mode:** English on-slide text + Chinese Speaker Notes
- **Source baseline:** `vitis-open-directions` Project 17 (verified 2026-12-31)

## Slide Index

| Slide | Master | Figure Slot & Ratio | Core Claim |
|---:|---|---|---|
| 01 | `Title` | None | Talk title, scope, and framing |
| 02 | `Statement` | None | Move from assembly inversion catalogues to population frequency, age, and recombination |
| 03 | `Title & Bullets` | Bottom horizontal (3:1, 2400 x 800) | 2025 to 2026 grapevine studies counted assembly inversions but left population maintenance open |
| 04 | `Title, Bullets & Photo` | Native square (1:1, 1600 x 1600) | Plant inversion theory and sunflower supergenes set the evolutionary framework |
| 05 | `Title & Bullets` | None | Assembly inversion artifacts must be filtered before any biological claim |
| 06 | `Title & Bullets` | Right vertical (3:4, 1200 x 1600) | Discovery panel combines cultivated T1 and East Asian wild assemblies on PN_T2T |
| 07 | `Title Only` | Full canvas (16:9, 2688 x 1512) | Three-stage pipeline: clean discovery, paired breakpoint validation, and population tests |
| 08 | `Title, Bullets & Photo` | Native square (1:1, 1600 x 1600) | Dual-caller discovery (SyRI + minigraph-cactus) plus HMM-Flagger and Project 29 masking |
| 09 | `Title & Bullets` | Right vertical (3:4, 1200 x 1600) | Graph breakpoint genotyping calibrated on 72 paired samples unlocks population panels |
| 10 | `Title, Bullets & Photo` | Native square (1:1, 1600 x 1600) | Recombination suppression tested via LD, ARG haplotype blocks, and matched arm controls |
| 11 | `Title & Bullets` | None | Population differentiation, inversion age, and 3D TAD boundary context |
| 12 | `Title & Bullets` | None | Explicit success criteria, stop rules, and transparent European wild boundary |
| 13 | `Title & Bullets` | Bottom horizontal (3:1, 2400 x 800) | Negative controls, compute budget, and cross-repository reuse |
| 14 | `Big Fact` | None | >= 5 validated polymorphic inversions (>= 50 kb) as the go threshold |

---

## Slide 01

- **Master:** `Title`
- **Figure Slot:** None

### Title
Large Inversions in Grapevine Populations

### Subtitle
Assembly discovery, breakpoint genotyping, and suppressed recombination across Vitis

### Key Bullets
- Proposal talk | 14 slides (~14 minutes)
- Reference genome: PN_T2T (GCF_030704535.1)

### Footer
Project 17 | vitis-open-directions | Verified 2026-12-31

### Speaker Notes
今天汇报葡萄大倒位课题的升级方案。过去两年葡萄高质量基因组爆发，但大多停留在组装间数倒位个数。我们这次把切入点往深里推一步：先用严格质控把组装翻转伪影滤干净，再把真实的大倒位放到大规模群体里做断点分型，最后检验它们是否抑制重组、锁定适应性或抗性位点，并估计倒位年龄。

---

## Slide 02

- **Master:** `Statement`
- **Figure Slot:** None

### Title
Stop counting assembly inversions; test their population frequency, age, and recombination impact

### Subtitle
Catalogues alone cannot separate assembly flip errors from adaptive supergenes

### Key Bullets
- No bullets on Statement master

### Footer
Reframe class: PARTIAL_OVERLAP_REFRAME (audited 2026-12-28 and 2026-12-31)

### Speaker Notes
这一页是整个课题的定调。如果只拿几十个基因组跑一遍 SyRI 数出几百个倒位，不仅和 2026 年的新文章撞车，而且其中相当一部分可能是着丝粒周围或重复序列边界的组装翻转假象。真正有演化分量的核心问题是：哪些大倒位在真实自然群体和栽培群体里多态共存、它们有没有在杂合携带者里压低重组、又是什么时候产生的。

---

## Slide 03

- **Master:** `Title & Bullets`
- **Figure Slot:** Bottom horizontal (3:1, 2400 x 800 px) — Timeline of Vitis SV studies from Zhou 2019 to 2026

### Title
Recent Vitis SV papers leave population maintenance open

### Subtitle
Overlap audit defines the exact gap after Zhou 2019, Liu 2024, Guo 2025, and 2026 updates

### Key Bullets
- Zhou 2019, Liu 2024, and Guo 2025 established SV landscapes and Vitis pangenome resources
- Wang 2026 counted SVs with SyRI across 24 Vitis species; Khan 2026 reported Mb-scale Cabernet inversions
- Neither study genotyped inversion breakpoints across de-cloned populations or tested ARG recombination suppression

### Footer
doi:10.1038/s41477-019-0507-8 | doi:10.1038/s41588-024-01967-5 | doi:10.1038/s41588-025-02111-7 | doi:10.1038/s41477-026-02442-1 | doi:10.1038/s41597-026-06910-3

### Speaker Notes
我们对照了从 Zhou 2019 到 2026 年底的全部撞车风险。Liu 2024 和 Guo 2025 建起了葡萄泛基因组和超泛基因组；Wang 2026 用 SyRI 统计了 24 个葡萄属物种的结构变异；Khan 2026 在赤霞珠 T2T 里报道了兆碱基级倒位，另外 PRJNA1524368 也涉及一个 2.29 Mb 倒位超基因。但全属尺度上，把大倒位做完误差审计、再放进大群体分型测重组抑制和年龄的工作，依然是空的。

---

## Slide 04

- **Master:** `Title, Bullets & Photo`
- **Figure Slot:** Native square (1:1, 1600 x 1600 px) — Inversion heterozygote recombination suppression schematic

### Title
Evolutionary framework from theory and sunflower supergenes

### Subtitle
Large inversions protect coadapted allele sets by suppressing recombination in heterozygotes

### Key Bullets
- Kirkpatrick 2010 and Wellenreuther 2018: inversions reduce effective recombination between orientations
- Todesco 2020 (sunflower): massive haploblocks underlie ecotypic differentiation across wild populations
- Each grapevine inversion must be treated as one independent locus against matched chromosome-arm controls

### Footer
doi:10.1371/journal.pbio.1000501 | doi:10.1016/j.tree.2018.04.002 | doi:10.1038/s41586-020-2467-6

### Speaker Notes
理论和跨物种标杆非常明确。Kirkpatrick 2010 和 Wellenreuther 2018 总结了倒位在杂合状态下抑制交换、保护共适应等位基因组合的经典机制；Todesco 2020 在向日葵里证明了兆碱基级倒位超基因驱动生态型分化。需要注意的是统计独立性：一个大倒位里的成千上万个 SNP 高度连锁，检验时必须把整个倒位当作一个独立位点，和同染色体臂、同背景重组率的非倒位窗口配对比较。

---

## Slide 05

- **Master:** `Title & Bullets`
- **Figure Slot:** None

### Title
Assembly flip errors are the primary failure mode

### Subtitle
Masking HMM-Flagger errors and same-genotype assembly discordance comes first

### Key Bullets
- Scaffolding and repeat-flanked gaps frequently generate false Mb-scale inversions in assemblies
- Filter every candidate against Project 28 HMM-Flagger error masks before genotyping
- Cross-check same-genotype re-released assemblies from Project 29 to flag artifactual flips
- Require long-read breakpoint support for every candidate entering population analysis

### Footer
Dependencies: Project 28 (HQ genome inclusion) and Project 29 (same-genotype assembly concordance)

### Speaker Notes
做大倒位最容易翻车的地方就是把组装错误当成生物学发现。很多大倒位恰好卡在重复序列或着丝粒附近，脚手架定向一错就会冒出一个假倒位。所以我们加了两道硬滤网：先用课题 28 的 HMM-Flagger 把组装错配区全部掩膜掉，再拿课题 29 里同一基因型重复发布的组装（如 Chardonnay、Riesling、Cabernet Sauvignon）做一致性核对，同基因型都不一致的倒位直接判死刑。

---

## Slide 06

- **Master:** `Title & Bullets`
- **Figure Slot:** Right vertical (3:4, 1200 x 1600 px) — Assembly panel composition and coverage map

### Title
Discovery panel spans cultivated T1 and East Asian wild Vitis

### Subtitle
Over 120 high-quality assemblies align to PN_T2T after pilot testing on 12 genomes

### Key Bullets
- Pilot phase: validate calling and masking scripts on P2_pilot_12 before scaling
- Full panel: 20+ cultivated T1 assemblies plus 100+ East Asian wild T1/T2 assemblies
- Reference backbone: PN_T2T (GCF_030704535.1; Shi et al. 2023)
- Transparent boundary: European wild sylvestris enters via short-read breakpoint genotyping, not assembly discovery

### Footer
Reference: Shi 2023 (doi:10.1093/hr/uhad061) | Population panels: Project 08 (dedup_clone & unrelated_2nd)

### Speaker Notes
我们的组装发现面板先在 12 份试点基因组上跑通流程，再扩到 20 份以上栽培 T1 组装和 100 份以上东亚野生 T1/T2 组装，全部统一比对到 PN_T2T 参考基因组。这里必须坦诚说明一个数据边界：欧洲野生葡萄目前在严格纳入规则下仍缺少足够的染色体级组装，因此它不参与组装端发现，而是通过短读长断点分型来估计等位基因频率，并在文章局限性中如实说明。

---

## Slide 07

- **Master:** `Title Only`
- **Figure Slot:** Full canvas (16:9, 2688 x 1512 px) — Three-stage pipeline schematic (Discovery -> Breakpoint Genotyping -> Evolutionary Tests)

### Title
Three-stage pipeline from clean discovery to recombination tests

### Subtitle
Dual callers, paired-sample breakpoint calibration, and multi-signal evolutionary tests

### Key Bullets
- No bullets on Title Only full-canvas diagram slide

### Footer
Outputs: candidate_inversions_clean.bed | inversion_genotypes_pop.vcf.gz | inversion_recomb_selection_summary.tsv

### Speaker Notes
整套流程分成三段，每段都有明确中间产物。第一段产出过滤后的干净大倒位清单 candidate_inversions_clean.bed；第二段在 72 对配对样本上验证图分型准确率，达标后输出全群体倒位基因型 VCF；第三段整合 LD 重组图谱、祖先重组图 ARG、群体分化 Fst 和 3D 基因组 TAD 边界，输出综合统计汇总表。

---

## Slide 08

- **Master:** `Title, Bullets & Photo`
- **Figure Slot:** Native square (1:1, 1600 x 1600 px) — SyRI + minigraph-cactus consensus dotplot schematic

### Title
Dual-caller discovery filters candidates >= 50 kb

### Subtitle
Combining whole-genome alignment and pangenome graph detection raises specificity

### Key Bullets
- Call inversions >= 50 kb against PN_T2T with both SyRI (Goel 2019) and minigraph-cactus
- Follow graph-based inversion detection practices from Romain 2026
- Discard calls overlapping HMM-Flagger error intervals or Project 29 discordant flips
- Retain only breakpoint-resolved candidates supported by spanning long reads

### Footer
SyRI: doi:10.1186/s13059-019-1911-0 | Graph detection: Romain 2026 (doi:10.1093/nargab/lqag125)

### Speaker Notes
在发现端，我们只关注 50 kb 以上的大倒位，并且要求 SyRI 全基因组比对和 minigraph-cactus 泛基因组图两条路交叉验证，图上倒位提取遵循 Romain 2026 的最新规范。双路都命中的候选，再过 HMM-Flagger 掩膜和课题 29 同基因型一致性筛查，最后必须有跨越断点的长读长直接支持，才算进入下一步。

---

## Slide 09

- **Master:** `Title & Bullets`
- **Figure Slot:** Right vertical (3:4, 1200 x 1600 px) — Paired breakpoint genotyping workflow (PanGenie + discordant pairs)

### Title
Paired-sample calibration gates population genotyping

### Subtitle
Only inversions achieving >= 90% concordance on 72 paired samples enter population panels

### Key Bullets
- Genotype breakpoints with PanGenie local graphs plus discordant read-pair support
- Calibrate against long-read truth on 72 paired samples in PRJNA1021789
- Keep only inversions reaching >= 90% long-vs-short genotype concordance
- Genotype passing loci on Project 08 panel_dedup_clone and panel_unrelated_2nd (never merge PRJEB123002)

### Footer
Calibration set: PRJNA1021789 | Starter code: vitis-pangenome/pipeline/10_syri_pan_sv_merge.py

### Speaker Notes
把组装发现推向几百上千份短读长重测序样本，关键是断点分型能不能打准。我们结合 PanGenie 局部图分型和异常配对短读长信号，先在 PRJNA1021789 的 72 对长短读长样本上做硬校准。只有基因型一致性达到 90% 以上的倒位，才允许放进课题 08 的去克隆与去二级亲缘面板跑全群体分型，同样严禁混拼预过滤的 PRJEB123002。

---

## Slide 10

- **Master:** `Title, Bullets & Photo`
- **Figure Slot:** Native square (1:1, 1600 x 1600 px) — LD triangle and ARG haplotype block suppression diagram

### Title
Testing recombination suppression with LD and ARG blocks

### Subtitle
Two independent signals confirm whether heterozygous inversions suppress crossovers

### Key Bullets
- Compare internal LD (r^2) inside each inversion against equal-length flanking windows from Project 24
- Test long haplotype blocks on the ancestral recombination graph (Project 10; Ignatieva 2025)
- Validate ARG-derived suppression candidates with long-read breakpoint evidence
- Benchmark every locus against 1,000 matched non-inverted windows on the same chromosome arm

### Footer
ARG method: Ignatieva 2025 (doi:10.1093/molbev/msaf190) | Plot templates: paper-viz ld-triangle & genome-dotplot

### Speaker Notes
检验重组抑制我们准备了两条互相独立的证据链。第一条对接课题 24 的 LD 重组图谱，看倒位内部的连锁不平衡是否显著高于同染色体侧翼等长窗口；第二条对接课题 10 的祖先重组图 ARG，按 Ignatieva 2025 的方法检测长单倍型块。每个候选倒位都要跟同染色体臂、同 GC 含量和同重复密度的 1,000 个随机非倒位窗口做置换比较，避免把着丝粒周边本身的低重组误判为倒位效应。

---

## Slide 11

- **Master:** `Title & Bullets`
- **Figure Slot:** None

### Title
Differentiation, age estimation, and 3D genome context

### Subtitle
Link polymorphic inversions to geography, domestication, and chromatin architecture

### Key Bullets
- Compute Fst outliers between cultivated vs wild and East Asian vs North American vs European groups
- Estimate relative inversion age using SINGER genealogies from Project 10
- Test whether validated breakpoints avoid TAD boundaries using grapevine 3D genome maps (Peng 2026)
- Screen suppressed intervals for resistance clusters and adaptive trait loci

### Footer
3D genome: Peng 2026 (doi:10.1002/advs.202521838) | Adjacent record: PRJNA1524368 (2.29 Mb supergene)

### Speaker Notes
确认哪些倒位真的抑制重组后，我们往前再推三步。第一看群体频率分化，在栽培和野生、以及东亚、北美、欧洲谱系间找极端 Fst 位点；第二借助课题 10 的 SINGER 谱系推断倒位相对年龄，看它是驯化前古老多态还是驯化后近期扩散；第三结合 Peng 2026 的葡萄单倍型 3D 基因组图谱，检查真实倒位断点是不是倾向于避开 TAD 拓扑结构域边界，并筛查倒位内部富集的抗性或适应性基因。

---

## Slide 12

- **Master:** `Title & Bullets`
- **Figure Slot:** None

### Title
Success criteria and explicit stop rules

### Subtitle
Clear quantitative boundaries prevent chasing assembly artifacts

### Key Bullets
- Success: >= 5 validated polymorphic inversions (MAF >= 0.05, concordance >= 90%) with >= 2 showing recombination suppression (permutation p < 0.01)
- Stop rule 1: if >= 80% of candidates fail Project 29 same-genotype checks as flip errors, halt population genotyping
- Stop rule 2: if short-read breakpoint concordance falls broadly below 75%, pivot to an assembly inversion artifact audit with Project 29

### Footer
Pre-registration policy: lock thresholds before running full-panel calls

### Speaker Notes
同样，这个课题也有非常硬的成立与止损线。成立标准是：至少拿到 5 个长读长验证通过、短读长分型一致性达到 90%、且群体 MAF 达到 5% 以上的多态大倒位，其中至少 2 个在置换检验下显示显著重组抑制和清晰频率分化。反过来，如果超过八成候选在同基因型复查里被证伪为组装翻转，或者短读长分型普遍跌破 75%，就立刻停止群体分型，干脆跟课题 29 合并做成一篇组装倒位伪影审计。

---

## Slide 13

- **Master:** `Title & Bullets`
- **Figure Slot:** Bottom horizontal (3:1, 2400 x 800 px) — Controls, compute budget, and repository integration bar

### Title
Controls, compute budget, and repository reuse

### Subtitle
Existing pipelines and plotting templates accelerate execution from day one

### Key Bullets
- Controls: 1,000 matched non-inverted windows and Project 29 false flips (negative); literature-confirmed Vitis rearrangements (positive)
- Compute estimate: 1,000 to 2,000 CPU-h for ~130 assembly alignments; 3,000 to 6,000 CPU-h for 1,000 short-read graph calls; 1 to 2 TB storage
- Repo reuse: vitis-pangenome (10_syri_pan_sv_merge.py, 15_pangenie_genotype.sh), vitis-popgen, qbar, and paper-viz

### Footer
Dependencies: Project 08, Project 24, Project 28, and Project 29

### Speaker Notes
资源和复用路径已经打通。阴性对照用匹配非倒位窗口和课题 29 已知假翻转集，阳性对照用文献已验证的葡萄属大重排区域。算力总计在四千到八千 CPU 小时左右，存储一到两 TB。代码层面直接复用现有 vitis-pangenome 里的 SyRI 合并和 PanGenie 分型脚本，下游统计和作图直接接 vitis-popgen、qbar 和 paper-viz 的 LD 三角图与点阵图模板。

---

## Slide 14

- **Master:** `Big Fact`
- **Figure Slot:** None

### Title
>= 5 validated inversions

### Subtitle
First milestone: run P2_pilot_12 dual calling plus HMM-Flagger masking to test artifact rate

### Key Bullets
- No bullets on Big Fact master

### Footer
Next step: P2_pilot_12 pilot run | Gate before scaling to 130 assemblies and 1,000 WGS samples

### Speaker Notes
总结成一句话：五个经过长短读长双重验证的多态大倒位，是我们往全群体放大的门槛。第一步先在 12 份试点组装上跑完 SyRI、minigraph-cactus 和 HMM-Flagger 掩膜，摸清伪影比例。试点干净再放大到 130 份组装和上千份重测序群体。谢谢。
