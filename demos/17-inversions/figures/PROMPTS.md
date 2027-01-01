# Gemini figure prompts: demos/17-inversions

Schematic figures in this folder were generated directly by web Gemini (image mode), in the white infographic style used for the earlier spleen deck: an English title at the top of the figure, several panels, and small biology illustrations. Gemini chose the colours. Each image is 16:9, 2688 x 1512 px. No draw.io file and no drawing script was used.

Real paper figures are unchanged and have no prompt: slides 3, 4, 7 (`slideNN.png`, 1600 x 1600).

All figures were made in one Gemini chat: https://gemini.google.com/app/c8f705ea5ee0a869

The prompt text below is the prepared prompt for each slide. Some slides were redrawn in the same chat after review (spelling, numbers, flow direction, stray text); those follow-up messages are only in the chat.

| Slide | File | Figure content (from the generation log) | Model | Prompt idea |
|---|---|---|---|---|
| 1 | `slide01.png` | Large inversions in grapevine: breakpoints, suppressed recombination, three-part approach. | Helium | Large Inversions in Grapevine Populations |
| 2 | `slide02.png` | Cross-species benchmarks: sunflower (Todesco 2020) and rice (Zhou 2023). | Helium | Cross-Species Benchmarks: Sunflower and Rice |
| 5 | `slide05.png` | Harmonised sample panels from project 08 (KING cutoffs). | Helium | Harmonised Sample Panels from Project 08 |
| 6 | `slide06.png` | Hard data rule: never mix pre-called PRJEB123002 with re-called WGS. | Helium | Hard Data Rule: Never Mix Call Sets |
| 8 | `slide08.png` | Step 1: dual-caller discovery and breakpoint validation. | Helium | Step 1: Dual-Caller Discovery and Breakpoint Validation |
| 9 | `slide09.png` | Step 2: graph genotyping (PanGenie) and 72-genome calibration. | Helium | Step 2: Graph Genotyping and 72-Pair Calibration |
| 10 | `slide10.png` | Step 3: frequency, local PCA and 1,000 matched control windows. | Helium | Step 3: Frequency, Local PCA, and Matched Controls |
| 11 | `slide11.png` | Step 4: recombination suppression (ARG), SINGER age, TAD context. | Helium | Step 4: Recombination Suppression, Age, and 3D Context |
| 12 | `slide12.png` | Single-case discipline: chr2 and chr11. | Helium | Single-Case Discipline: chr2 and chr11 |
| 13 | `slide13.png` | Stop rules, limitations and scope boundary. | Helium | Stop Rules, Limitations, and Scope Boundary |

SHA-256 of the files in this folder:

- `slide01.png`: `42dce83d34e470df4ced97b1a335dfeb2828d0b1cbfb4412cf6d8b375e2287f6`
- `slide02.png`: `87358d185f8201741257fed3b424d050179607343fde9ffbd1b68a1bd6527793`
- `slide05.png`: `a6c4a695d9c4edb1cb92f927deb9e3e58f312dce64567c301e18c84613b12203`
- `slide06.png`: `100f3bee95f845a850b286dd700d4e196107dbade507059b3819ea51bcadc36e`
- `slide08.png`: `ff72b2323ca93a39922b87060efe43326a248a7634c17dad6a9e42d9680f467e`
- `slide09.png`: `2501ee4750607b4c4e9d8a966be03fcf2f00cab3b332227c2e9921ede4f92677`
- `slide10.png`: `51c629de425e384c86380563fce7469295847833dd7a32fb2d27a3ca96d01e37`
- `slide11.png`: `131f57d0bd5d813f5a3eb66378128c0894a8b6009d971af8b2e4ba9e79fe6238`
- `slide12.png`: `4e72ba49309707f30eeefb615bf8d94729472c288d302ddede08449bf3f7ec53`
- `slide13.png`: `0a78c04c2aa07496910b86d18f85bafed70a99924a6ceba46d80f59141e32e0d`

## Prompts

### Slide 1: `slide01.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Large Inversions in Grapevine Populations
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

左右两栏的主题封面式布局。
【左侧】grapevine illustration (leaf and grape cluster) -> two homologous chromosomes: standard arrangement and a megabase-scale inverted segment with breakpoints; in the heterozygote, recombination inside the inversion is suppressed and coadapted alleles stay together.
【右侧】three stacked mini panels: Artifact-filtered discovery (assemblies, false flips removed); Graph genotyping (pangenome graph bubble); Recombination suppression (ancestral recombination graph sketch).
【底部】Reference: PN_T2T; public data only; each inversion treated as one locus.
````

### Slide 2: `slide02.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Cross-Species Benchmarks: Sunflower and Rice
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

三栏。
【左侧 Sunflower】sunflower illustration; Todesco 2020 found 37 large haplotype blocks that rarely recombine among 1,506 sunflowers.
【中间 Rice】rice illustration; Zhou 2023 compared 73 genome assemblies and catalogued 1,769 inversions.
【右侧 What both did】genotyped populations, then checked linkage disequilibrium (triangle heat map sketch, no values) and local PCA (three clusters sketch) for each inversion.
【底部】Cross-species benchmarks frame our analysis; all grapevine metrics are ours to compute.
````

### Slide 5: `slide05.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Harmonised Sample Panels from Project 08
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

三栏，每栏配葡萄样本小插画。
【Panel 1】Remove duplicate clones: retain samples with KING kinship < 0.354.
【Panel 2】Unrelated panel: stricter KING cutoff < 0.0884, used for frequency spectra, linkage disequilibrium, and selection.
【Panel 3】Single-pipeline panel: variants recalled from raw reads with one pipeline, so all samples are genotyped alike.
【底部】Sample panels inherited from project 08; clones removed before population stats.
````

### Slide 6: `slide06.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Hard Data Rule: Never Mix Call Sets
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

左右两栏，中间一道粗分隔线标 Never merge。
【左侧】Pre-called PRJEB123002: kept only MAF ≥ 0.05; 429 of its 547 accessions reuse Dong 2023 reads.
【右侧】Re-called WGS: four WGS panels, each re-called from the original reads, used for our population calls.
【中间】Never merged for frequency spectra, rare variants, load, STRs, or CNVs.
【底部】Pre-called and re-called datasets stay strictly separate from start to finish.
````

### Slide 8: `slide08.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Step 1: Dual-Caller Discovery and Breakpoint Validation
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

从左到右三步。
【Step A】SyRI and minigraph-cactus run on about 130 assemblies; keep inversions of ≥ 50 kb that both find (overlap sketch).
【Step B】Subtract assembly-error regions and false flips detected between samples of the same genotype (hatched regions removed).
【Step C】A breakpoint survives only if long reads span it and the sample identity matches.
【底部】Never assume a long-read run carries the reference genotype if its BioSample differs.
````

### Slide 9: `slide09.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Step 2: Graph Genotyping and 72-Pair Calibration
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

左中右三栏。
【左侧】Pangenome graph bubble at an inversion with standard and inverted paths; short reads across breakpoints; PanGenie graph genotypes.
【中间】Calibration on 72 genomes sequenced with both long and short reads (PRJNA1021789): for common inversions (MAF ≥ 0.05), short and long reads should agree in ≥ 90% of cases.
【右侧】Each sample called AA, AB, BB, or undetermined; stop if concordance falls below 75%.
【底部】Clones removed before population genotyping; stop rule locked prior to pilot.
````

### Slide 10: `slide10.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Step 3: Frequency, Local PCA, and Matched Controls
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

左右两栏。
【左侧】Inside each polymorphic inversion, look for three local PCA clusters representing AA, AB, and BB (cluster sketch, no axes values).
【右侧】In the unrelated panel, measure arrangement frequency, FST, and linkage to nearby SNPs; compare the inversion with 1,000 matched non-inverted windows on the same chromosome arm (p < 0.01).
【底部】Matched controls preserve chromosome arm, GC content, repeat density, and background recombination.
````

### Slide 11: `slide11.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Step 4: Recombination Suppression, Age, and 3D Context
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

三栏。
【左侧】Following Ignatieva 2025, test suppressed recombination with the ancestral recombination graph (long unbroken lineages inside the inversion, frequent breaks outside).
【中间】SINGER estimates the relative age of each inversion; long reads must confirm every candidate.
【右侧】Breakpoints checked for inverted repeats; distance to TAD boundaries from Peng 2026 (chromatin domain triangle sketch).
【底部】Ignatieva 2025; Peng 2026.
````

### Slide 12: `slide12.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Single-Case Discipline: chr2 and chr11
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

左右两栏。
【左侧 chr2】The difference between PN_T2T and a cultivar could still be a deletion, cnLOH, or an assembly error: three equal competing explanations, each with a question mark, none chosen.
【右侧 chr11】The candidate is decided with our preregistered table of read identities (table icon, no entries).
【下方】Until both cases are locked, exact coordinates stay marked as unverified.
【底部】No single explanation assumed before spanning-read and depth validation.
````

### Slide 13: `slide13.png`

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Stop Rules, Limitations, and Scope Boundary
【绘制要求】保留下列逻辑结构与科学内容；配色和视觉设计由你自由决定。白底信息图式科研示意图，图顶放英文标题，分面板或分层，配生物学小插画（葡萄叶片、葡萄串、染色体、测序 reads、重复序列阵列、倒位断点、等位基因等）。不添加未提供的事实、数值或数据图，不复制已发表的论文图。图内所有标题、标注和文字一律使用英文。

三栏。
【左侧】If ≥ 80% of candidates fail validation within the same genotype, switch to an audit of assembly artifacts (decision branch).
【中间】European wild sylvestris has no T2T assembly yet, so its inversion frequencies rely on short reads.
【右侧】The chr11 coordinates and the citation for the CLR threshold remain unverified until checked.
【底部】Scope ends at validated inversions, population frequency/LD, ARG suppression, and TAD breakpoint audit.
````

## Replacement figure (2027-01-01, CST)

Slide 9 was replaced with a Gemini candidate that passed visual QA. The prompt text is the job text in `GEMINI_JOBS.md`. Slides 3, 7 and 11 were not replaced.

| Slide | File | sha256 |
|---|---|---|
| 9 | `slide09.png` | `2501ee4750607b4c4e9d8a966be03fcf2f00cab3b332227c2e9921ede4f92677` |

## Slide 11 corrected redraw (2027-01-01, CST)

`slide11.png` was replaced with the corrected Gemini redraw. Chat: https://gemini.google.com/app/a228ee903b72bc0b

| Slide | File | sha256 |
|---|---|---|
| 11 | `slide11.png` | `2106902d85bbbc86837e839271e904929d8a969c58389e9349d9ea89fb25227f` |

## Slide 11 v3 redraw (2027-01-01, CST)

`slide11.png` was replaced with the v3 Gemini redraw, which corrects the long-read confirmation panel. Chat: https://gemini.google.com/app/a228ee903b72bc0b

| Slide | File | sha256 |
|---|---|---|
| 11 | `slide11.png` | `131f57d0bd5d813f5a3eb66378128c0894a8b6009d971af8b2e4ba9e79fe6238` |

## Slides 12 and 13 redraw (2027-01-01, CST)

Both figures were redrawn with web Gemini to match the current slide text. Chat: https://gemini.google.com/app/e32332cbf490cac6

| Slide | File | sha256 |
|---|---|---|
| 12 | `slide12.png` | `4e72ba49309707f30eeefb615bf8d94729472c288d302ddede08449bf3f7ec53` |
| 13 | `slide13.png` | `0a78c04c2aa07496910b86d18f85bafed70a99924a6ceba46d80f59141e32e0d` |

### Redraw prompt for slide 12

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Single-Case Discipline: chr2 and chr11
【绘制要求】沿用此前脾脏报告的白底信息图风格，并参考所附的风格图。白色背景，扁平，细线，低饱和色，不要发光、暗底、渐变或 3D。图顶放英文标题，分面板，用葡萄叶片、葡萄串、染色体和测序 reads 等生物学插画直接表现科学内容。画布 2688×1512 像素。

【画法说明，不要写进图里】
左右两栏。左栏直接画 PN_T2T 和栽培品种的两条染色体，两条之间有一个差异区段，下方画三个并列的染色体示意：一个是该区段缺失，一个是拷贝数不变但杂合位点变成相同颜色，一个是两个片段被错误拼接。三个示意地位相同，各自标一个问号，不选中任何一个。旁边放葡萄叶片。右栏画 chr11 染色体，旁边是跨越断点的长读长和一个没有填入内容的空白表格。右栏不要让任何一个解释看起来已经成立。两栏共享底部的一条浅色细线区域，画一条长读长跨越两个断点。chr2 差异区段和 chr11 候选区段都不要标注坐标。

【允许出现在图内的英文文字】
Single-Case Discipline: chr2 and chr11
Left: chr2: PN_T2T versus a cultivar | Deletion ? | cnLOH ? | Assembly error ?
Right: chr11 candidate | Spanning long reads | Preregistered table of read identities
Bottom: Coordinates reported after spanning-read validation fixes the loci | No single explanation before read and depth validation

【文字限制】图中只能写出上面允许的英文文字。Left、Middle、Right、Bottom 只表示位置，竖线只分隔标签，这些位置说明和竖线不要画出来。每个标签只写一次，使用较大、清晰的英文无衬线字体。不要添加其他文字、数字、坐标、坐标轴、曲线或数据图，不要复制已发表的论文图。整张图不能出现 unverified、pending、[待确认] 或其他表示“未核实”“待确认”的字样（不分大小写），也不要画警告标志。
````

### Redraw prompt for slide 13

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Stop Rules, Limitations, and Scope Boundary
【绘制要求】沿用此前脾脏报告的白底信息图风格，并参考所附的风格图。白色背景，扁平，细线，低饱和色，不要发光、暗底、渐变或 3D。图顶放英文标题，分面板，用葡萄叶片、葡萄串、染色体和测序 reads 等生物学插画直接表现科学内容。画布 2688×1512 像素。

【画法说明，不要写进图里】
三栏，再加一条底部区域。左栏画同一基因型的两条葡萄染色体，其中一条的一个区段发生可疑翻转，并从这里用箭头指向组装伪影审查；区分这只是满足停止条件时的转向。中间栏画一串欧洲野生葡萄，旁边是几段不连续的基因组片段和一段倒位染色体上较短的 reads。右栏画 chr11，长读长横跨两个断点，另有两条 CLR 读长与它们并排，作为辅助证据。底部横向画出一致性决策：一致性达到 90% 的候选进入群体分型，低于 90% 的候选在入口前停止，用停止符号挡住。不要画具体坐标。

【允许出现在图内的英文文字】
Stop Rules, Limitations, and Scope Boundary
Left: Stop rule | ≥ 80% of candidates fail same-genotype validation | Audit assembly artifacts
Middle: European wild sylvestris | No T2T assembly yet | Inversion frequencies from short reads
Right: chr11 and CLR reads | Coordinates reported after spanning-read validation fixes the locus | CLR reads: supporting evidence only
Bottom: Concordance ≥ 90%: population short-read genotyping | Concordance < 90%: excluded from population short-read genotyping | Population-wide concordance < 75%: stop population short-read genotyping

【文字限制】图中只能写出上面允许的英文文字。Left、Middle、Right、Bottom 只表示位置，竖线只分隔标签，这些位置说明和竖线不要画出来。每个标签只写一次，使用较大、清晰的英文无衬线字体。不要添加其他文字、数字、坐标、坐标轴、曲线或数据图，不要复制已发表的论文图。整张图不能出现 unverified、pending、[待确认] 或其他表示“未核实”“待确认”的字样（不分大小写），也不要画警告标志。
````
