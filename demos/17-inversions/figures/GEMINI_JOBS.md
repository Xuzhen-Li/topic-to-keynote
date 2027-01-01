# Gemini figure jobs: demos/17-inversions

Status: slides 9 and 11 replaced on 2027-01-01 after visual QA. Slides 3 and 7 remain conditional.

Use web Gemini in image mode, one prompt per image. For the first image, attach an existing Gemini figure from this demo only as a style reference, and use the same chat for the rest of the deck.

1. Save each returned image outside the current slide filename, for example under the name `17-inversions-slideNN-candidate.png` in a separate incoming folder. Do not overwrite the current figure.
2. Open the candidate at full size and at projected size. Check spelling, every number against `deck.md`, arrow directions, repeated labels, and the absence of invented data or chart-like images.
3. Only after it passes, replace the named file in the repository working copy, record the actual prompt and chat link in `PROMPTS.md`, and update `figure_qa.md`. Rebuild the Keynote and PDF on macOS and record a new render review.
4. Jobs marked **conditional** concern existing paper figures with CC BY-NC-ND 4.0 licences. First look for a CC BY or public-domain figure from the discussed paper. Use the schematic only if the owner decides to replace the existing figure; label it as a conceptual summary, never as the paper's result.

## Slide 9: `slide09.png`

Status: **replaced** on 2027-01-01. The accepted candidate keeps AA, AB, BB and undetermined, and the 90% and 75% rules. Previous reason: 图中重复文字多，Consensus 检查门槛分散，页面小字难以在投影中阅读。

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Step 2: graph genotyping and 72-pair calibration
【绘制要求】期刊级白底信息图式科研示意图，沿用此前脾脏报告和所附参考图的画法：图顶放英文标题，清晰分面板，用精细的生物学插画表现科学内容。配色与参考图一致，深蓝灰标题、蓝、青绿、暖橙和自然的葡萄叶与果实颜色。画布 2688×1512 像素。不要深色背景、发光、3D 或圆角方框流程图。

【画法说明，不要写进图里】
左边画一个泛基因组图：节点为序列片段，在两个断点之间分成标准方向和反向两条路径，短读长跨越断点。中间画同一葡萄基因组的长读长和短读长并排比对。右边画四对染色体：两标准、一标准一反向、两反向、一对带问号的未判定染色体。下方单独列出校准门槛。

【允许出现在图内的英文文字】
Step 2: graph genotyping and 72-pair calibration
Left: PanGenie | Standard path | Inverted path
Middle: 72 paired genomes | PRJNA1021789 | Common inversions: MAF ≥ 0.05
Right: AA | AB | BB | Undetermined
Bottom: Pass: concordance ≥ 90% | Stop: concordance < 75%

【文字限制】图中只能写出上面允许的英文文字。Left、Middle、Right、Bottom 只表示位置，竖线只分隔标签，这些位置说明和竖线不要画出来。每个标签只写一次，使用较大的英文无衬线字体。不要添加其他文字、数字、坐标轴、曲线或数据图，不要复制已发表的论文图。
````

## Slide 11: `slide11.png`

Status: **replaced** on 2027-01-01 with the v3 redraw. Inside the inversion, the lower haplotype is the reverse of the upper one. The long-read panel shows one forward reference, dashed lines at both breakpoints, and four long reads that span both breakpoints with the middle segment reversed.

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Step 4: recombination suppression, age, and 3D context
【绘制要求】期刊级白底信息图式科研示意图，沿用此前脾脏报告和所附参考图的画法：图顶放英文标题，清晰分面板，用精细的生物学插画表现科学内容。配色与参考图一致，深蓝灰标题、蓝、青绿、暖橙和自然的葡萄叶与果实颜色。画布 2688×1512 像素。不要深色背景、发光、3D 或圆角方框流程图。

【画法说明，不要写进图里】
左边画两条平行单倍型染色体，中间倒位区段用反向箭头表示，倒位内部两条单倍型的谱系保持连续，倒位外部谱系发生交换。中间画一棵小型谱系树，区分标准单倍型和倒位单倍型，并在旁边画一条长读长跨越倒位断点。右边画一条折叠成染色质环的染色体，标出一个断点；断点两侧画方向相反的短序列。不要画数据图。

【允许出现在图内的英文文字】
Step 4: recombination suppression, age, and 3D context
Left: Ancestral recombination graph | Inside inversion | Outside inversion
Middle: SINGER: relative age | Long-read confirmation
Right: Inverted repeats at breakpoints | Distance to TAD boundaries

【文字限制】图中只能写出上面允许的英文文字。Left、Middle、Right、Bottom 只表示位置，竖线只分隔标签，这些位置说明和竖线不要画出来。每个标签只写一次，使用较大的英文无衬线字体。不要添加其他文字、数字、坐标轴、曲线或数据图，不要复制已发表的论文图。
````

## Slide 3: `slide03.png`

Status: **conditional**. 现有 Zhou 2019 图来自 CC BY-NC-ND 4.0 预印本，且不是本页讨论的论文。仅在所有者决定替换时使用。

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Overlap audit and project reframing
【绘制要求】期刊级白底信息图式科研示意图，沿用此前脾脏报告和所附参考图的画法：图顶放英文标题，清晰分面板，用精细的生物学插画表现科学内容。配色与参考图一致，深蓝灰标题、蓝、青绿、暖橙和自然的葡萄叶与果实颜色。画布 2688×1512 像素。不要深色背景、发光、3D 或圆角方框流程图。

【画法说明，不要写进图里】
左边画多条并列的葡萄染色体组装，部分区段发生反转，表示组装之间的倒位比较。右边画多株不同的葡萄藤，每株下方画同源染色体，不同植株携带标准或反向排列，并从这些染色体引出一棵谱系树。将右边画成待研究的问题，不暗示结果。不要画数据图。

【允许出现在图内的英文文字】
Overlap audit and project reframing
Left: Published studies | Wang 2026: 24 Vitis species | Khan 2026: Cabernet Sauvignon | 2.29 Mb supergene
Right: Questions in this project | Population frequency | Inversion age

【文字限制】图中只能写出上面允许的英文文字。Left、Middle、Right、Bottom 只表示位置，竖线只分隔标签，这些位置说明和竖线不要画出来。每个标签只写一次，使用较大的英文无衬线字体。不要添加其他文字、数字、坐标轴、曲线或数据图，不要复制已发表的论文图。
````

## Slide 7: `slide07.png`

Status: **conditional**. 现有 Liu 2024 图为 CC BY-NC-ND 4.0。仅在所有者决定替换受限论文图时使用。

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Reference and core tools
【绘制要求】期刊级白底信息图式科研示意图，沿用此前脾脏报告和所附参考图的画法：图顶放英文标题，清晰分面板，用精细的生物学插画表现科学内容。配色与参考图一致，深蓝灰标题、蓝、青绿、暖橙和自然的葡萄叶与果实颜色。画布 2688×1512 像素。不要深色背景、发光、3D 或圆角方框流程图。

【画法说明，不要写进图里】
左边画一条完整的葡萄染色体，多段较短的组装序列与它对齐。中间画葡萄泛基因组图，共享路径在一个位置分成两个分支后重新汇合。右边画同一图结构的放大区域，其中一条分支包含反向序列，测序读长跨越两个连接处。不要仿绘已有论文图。

【允许出现在图内的英文文字】
Reference and core tools
Left: PN_T2T reference | Shi 2023
Middle: Grapevine pangenome | Liu 2024
Right: Graph-based inversion detection | Romain 2026

【文字限制】图中只能写出上面允许的英文文字。Left、Middle、Right、Bottom 只表示位置，竖线只分隔标签，这些位置说明和竖线不要画出来。每个标签只写一次，使用较大的英文无衬线字体。不要添加其他文字、数字、坐标轴、曲线或数据图，不要复制已发表的论文图。
````

## Slides 12 and 13: `slide12.png`, `slide13.png`

Status: **replaced** on 2027-01-01 after three review rounds. The new figures remove the wording that marked coordinates as awaiting verification. Prompts and the Gemini chat are recorded at the end of `PROMPTS.md`.
