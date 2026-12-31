# Gemini figure jobs: demos/31-str

Status: slides 9, 10 and 11 replaced on 2027-01-01 after visual QA. Slide 6 remains conditional.

Use web Gemini in image mode, one prompt per image. For the first image, attach an existing Gemini figure from this demo only as a style reference, and use the same chat for the rest of the deck.

1. Save each returned image outside the current slide filename, for example under the name `31-str-slideNN-candidate.png` in a separate incoming folder. Do not overwrite the current figure.
2. Open the candidate at full size and at projected size. Check spelling, every number against `deck.md`, arrow directions, repeated labels, and the absence of invented data or chart-like images.
3. Only after it passes, replace the named file in the repository working copy, record the actual prompt and chat link in `PROMPTS.md`, and update `figure_qa.md`. Rebuild the Keynote and PDF on macOS and record a new render review.
4. Jobs marked **conditional** concern existing paper figures with CC BY-NC-ND 4.0 licences. First look for a CC BY or public-domain figure from the discussed paper. Use the schematic only if the owner decides to replace the existing figure; label it as a conceptual summary, never as the paper's result.

## Slide 9: `slide09.png`

Status: **replaced** on 2027-01-01. The accepted candidate removed the repeated labels. Previous reason: 标签反复出现，右侧四段不足 80 bp 的重复序列和两处相同说明占了空间。

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Step 2: calibrated short-read genotyping and stop rules
【绘制要求】期刊级白底信息图式科研示意图，沿用此前脾脏报告和所附参考图的画法：图顶放英文标题，清晰分面板，用精细的生物学插画表现科学内容。配色与参考图一致，深蓝灰标题、蓝、青绿、暖橙和自然的葡萄叶与果实颜色。画布 2688×1512 像素。不要深色背景、发光、3D 或圆角方框流程图。

【画法说明，不要写进图里】
从左到右三部分。左边画葡萄染色体上一段彩色短串联重复序列，下方有几条跨越重复序列的短读长。中间画一段长读长与一组短读长对齐到同一位点，旁边并列三个判据。右边分成两条分支：一条表示舍弃不合格的位点组，另一条表示整体通过率不足时只使用长读长。

【允许出现在图内的英文文字】
Step 2: calibrated short-read genotyping and stop rules
Left: Short-read genotyping | ConSTRain vs HipSTR
Middle: Held-out loci | Concordance ≥ 0.90 | Length r² ≥ 0.90 | No depth or read-length bias
Right: Failed strata | Drop | Fewer than 50% pass | Long reads only

【文字限制】图中只能写出上面允许的英文文字。Left、Middle、Right、Bottom 只表示位置，竖线只分隔标签，这些位置说明和竖线不要画出来。每个标签只写一次，使用较大的英文无衬线字体。不要添加其他文字、数字、坐标轴、曲线或数据图，不要复制已发表的论文图。
````

## Slide 10: `slide10.png`

Status: **replaced** on 2027-01-01. The accepted candidate draws the H1 comparisons as repeat-unit diagrams, not result curves. Previous reason: 右侧六条分布曲线没有坐标，但仍像是已经得到的测量结果，且没有标成假说。

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Step 3: clonal versus sexual mutation spectra (H1)
【绘制要求】期刊级白底信息图式科研示意图，沿用此前脾脏报告和所附参考图的画法：图顶放英文标题，清晰分面板，用精细的生物学插画表现科学内容。配色与参考图一致，深蓝灰标题、蓝、青绿、暖橙和自然的葡萄叶与果实颜色。画布 2688×1512 像素。不要深色背景、发光、3D 或圆角方框流程图。

【画法说明，不要写进图里】
左边上部画一株黑皮诺葡萄通过枝条扦插繁殖出多个克隆，下部画同源染色体片段，彩色重复单元发生长度变化，并画同平台重复测序用于排除测序误差。右边用三个物理序列对照表示待检验的比较维度：不同数量的重复单元、重复序列变长或变短、不同字母组成的基序。画成待检验的假说，不暗示克隆组或有性组的结果方向。不要画任何曲线、柱状图或数据图。

【允许出现在图内的英文文字】
Step 3: clonal versus sexual mutation spectra (H1)
Left: 24 Pinot noir clones | TRumut: somatic STR mutations | Oxford Nanopore | Same-platform replicates
Right: Hypothesis H1 | Step size | Expansion or contraction | Motif preference
Bottom: Stop if fewer than 10 clonal samples pass QC

【文字限制】图中只能写出上面允许的英文文字。Left、Middle、Right、Bottom 只表示位置，竖线只分隔标签，这些位置说明和竖线不要画出来。每个标签只写一次，使用较大的英文无衬线字体。不要添加其他文字、数字、坐标轴、曲线或数据图，不要复制已发表的论文图。
````

## Slide 11: `slide11.png`

Status: **replaced** on 2027-01-01. The accepted candidate asks whether STR and SNP show the same population structure, without ancestry bars. Previous reason: 右侧无标注的堆叠祖先成分条形图容易被当成真实群体结构结果。

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】Step 4: STR versus SNP population structure (H2)
【绘制要求】期刊级白底信息图式科研示意图，沿用此前脾脏报告和所附参考图的画法：图顶放英文标题，清晰分面板，用精细的生物学插画表现科学内容。配色与参考图一致，深蓝灰标题、蓝、青绿、暖橙和自然的葡萄叶与果实颜色。画布 2688×1512 像素。不要深色背景、发光、3D 或圆角方框流程图。

【画法说明，不要写进图里】
左边画一组葡萄果实和染色体，染色体同时标出 STR 和 SNP，用同一套测序读长进行变异检出；另一组数据放在旁边并与流程分开。右边画两组并列的染色体：上面一条标彩色重复序列代表 STR，下面一条标单个碱基位点代表 SNP。它们都指向同一个未知问题，用问号表示待检验。下方画染色体被划分成连续区段。不要画祖先成分条形图、PCA 或任何数据图。

【允许出现在图内的英文文字】
Step 4: STR versus SNP population structure (H2)
Left: Unrelated grapevines | Single calling pipeline | Pre-called data excluded | Pre-called filter: MAF 0.05
Right: Hypothesis H2 | STR | SNP | Same population structure?
Bottom: Jackknife blocks of 1 to 5 Mb

【文字限制】图中只能写出上面允许的英文文字。Left、Middle、Right、Bottom 只表示位置，竖线只分隔标签，这些位置说明和竖线不要画出来。每个标签只写一次，使用较大的英文无衬线字体。不要添加其他文字、数字、坐标轴、曲线或数据图，不要复制已发表的论文图。
````

## Slide 6: `slide06.png`

Status: **conditional**. 现有 Zhang 2025 图为 CC BY-NC-ND 4.0。仅在所有者决定替换受限论文图时使用。

````text
请直接生成一张 16:9 高清科研示意图（直接出图，不要做 PPT 演示文稿，不要输出大段文字稿，不要画假数据图，不要用破折号）。

【页面主题】STR benchmarks in three plants
【绘制要求】期刊级白底信息图式科研示意图，沿用此前脾脏报告和所附参考图的画法：图顶放英文标题，清晰分面板，用精细的生物学插画表现科学内容。配色与参考图一致，深蓝灰标题、蓝、青绿、暖橙和自然的葡萄叶与果实颜色。画布 2688×1512 像素。不要深色背景、发光、3D 或圆角方框流程图。

【画法说明，不要写进图里】
从左到右画拟南芥、橄榄枝和水稻植株，各配一小段染色体。拟南芥染色体上的重复序列位于基因附近，旁边画出转录本；橄榄染色体上标出多处重复序列；水稻染色体上的重复序列与一段 mRNA 相连。三部分是文献概念概述，不仿绘任何原论文图，不画数据图。

【允许出现在图内的英文文字】
STR benchmarks in three plants
Left: Arabidopsis | Zhang 2025 | Gene expression and splicing
Middle: Olive | Xia 2026 | 117,119 STRs in 212 accessions
Right: Rice | Tan 2025 | Expression-associated STRs

【文字限制】图中只能写出上面允许的英文文字。Left、Middle、Right、Bottom 只表示位置，竖线只分隔标签，这些位置说明和竖线不要画出来。每个标签只写一次，使用较大的英文无衬线字体。不要添加其他文字、数字、坐标轴、曲线或数据图，不要复制已发表的论文图。
````
