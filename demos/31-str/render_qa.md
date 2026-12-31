# Gate 4 Render QA Log: demos/31-str

Build in Apple Keynote (Classic White), export PDF, render every page to PNG, and inspect slide by slide. Text overflow returns to Gate 2 (never shrink fonts); figure mismatch returns to Gate 3.

## 第 1 轮（2026-12-31，CST）

检查对象：Mac Keynote 导出的 `/workspace/t2k-render/31-str.pdf`，逐页图 `/workspace/t2k-render/31-str/p-NN.png`，拼图 `/workspace/t2k-render/31-str_render_sheet.png`。

版式：13 页均无重叠，标题在左栏，图在右侧，版式本身不需要改。问题主要在屏幕文字和部分论文图的可读性。

| 页 | 问题 | 处理 | 退回到哪一关 |
|---|---|---|---|
| 1 | 要点偏清单式；屏幕文字含可省略的 accession 号 | 要点改写为连贯的句子，每条 ≤ 110 字符；移除或合并次要 accession 号，移到 Speaker Notes | Gate 2 |
| 2 | 要点偏清单式 | 要点改写为连贯的句子，每条 ≤ 110 字符 | Gate 2 |
| 3 | 要点偏清单式；屏幕文字含可省略的 accession 号 | 要点改写为连贯的句子，每条 ≤ 110 字符；移除或合并次要 accession 号，移到 Speaker Notes | Gate 2 |
| 4 | 要点偏清单式 | 要点改写为连贯的句子，每条 ≤ 110 字符 | Gate 2 |
| 5 | 要点偏清单式；屏幕文字含原始 DOI；Cipriani 2008 图的 panel C 字太小 | 要点改写为连贯的句子，每条 ≤ 110 字符；屏幕上只留作者和年份，完整 DOI 移到本页 Speaker Notes 末尾和 materials.md；只裁出并放大 panel B（VVS2），未改动 panel 内容 | Gate 2、Gate 3 |
| 6 | 要点偏清单式；屏幕文字含原始 DOI | 要点改写为连贯的句子，每条 ≤ 110 字符；屏幕上只留作者和年份，完整 DOI 移到本页 Speaker Notes 末尾和 materials.md | Gate 2 |
| 7 | 要点偏清单式；屏幕文字含可省略的 accession 号；右侧示意图也堆了大量 accession 号 | 要点改写为连贯的句子，每条 ≤ 110 字符；移除或合并次要 accession 号，移到 Speaker Notes；示意图只保留 PRJNA1021789，其余改为描述 | Gate 2、Gate 3 |
| 8 | 要点偏清单式；屏幕文字含原始 DOI | 要点改写为连贯的句子，每条 ≤ 110 字符；屏幕上只留作者和年份，完整 DOI 移到本页 Speaker Notes 末尾和 materials.md | Gate 2 |
| 9 | 要点偏清单式；符号写法不规范（`>=`、`r^2`）；屏幕文字含原始 DOI；ConSTRain 流程图字太小，且是一张不可拆分的流程图 | 要点改写为连贯的句子，每条 ≤ 110 字符；要点和 Speaker Notes 改为 ≥、≤、r²、FST；屏幕上只留作者和年份，完整 DOI 移到本页 Speaker Notes 末尾和 materials.md；换成 Calibrating short-read STR genotypes 示意图 | Gate 2、Gate 3 |
| 10 | 要点偏清单式；屏幕文字含原始 DOI；屏幕文字含可省略的 accession 号 | 要点改写为连贯的句子，每条 ≤ 110 字符；屏幕上只留作者和年份，完整 DOI 移到本页 Speaker Notes 末尾和 materials.md；移除或合并次要 accession 号，移到 Speaker Notes | Gate 2 |
| 11 | 要点偏清单式；符号写法不规范（`>=`）；屏幕文字含可省略的 accession 号 | 要点改写为连贯的句子，每条 ≤ 110 字符；要点和 Speaker Notes 改为 ≥、≤、r²、FST；移除或合并次要 accession 号，移到 Speaker Notes | Gate 2 |
| 12 | 要点偏清单式；屏幕文字含可省略的 accession 号 | 要点改写为连贯的句子，每条 ≤ 110 字符；移除或合并次要 accession 号，移到 Speaker Notes | Gate 2 |
| 13 | 要点偏清单式；示意图内使用 ASCII 不等号 | 要点改写为连贯的句子，每条 ≤ 110 字符；示意图内改为 ≥ | Gate 2、Gate 3 |

第 1 轮结论：已按上表修改，需在 Keynote 中重新导出 PDF 后做第 2 轮检查。第 1 轮状态：等待重新渲染。

## SHA-256 Audit Trail
- 第 1 轮检查的 PDF `/workspace/t2k-render/31-str.pdf`: `80d6e4e70e33ffcb129fbf17208a6450268c8578af33e3b722ed446847e5f718`
- `deck.md`（第 2 轮渲染时）: `a720b675aba097a5560375e6170c6527d64dc69f56b5378ee543cff96f91e40c`
- `deck.key`（第 2 轮，Mac 构建）: `c9beb655fbb68d3e8db805f6031d07433f3886357ee283e6a837e57e122655db`
- `deck.pdf`（第 2 轮）: `bf45ef1f70a90c42e5dd38bcf55f2aeb4647fe9a522542122eb1383efada3747`

## 第 2 轮（2026-12-31，Keynote 重新导出后逐页检查）
13 页逐页看过：标题和副标题在左栏，图在右侧原生图位，没有文字压图、溢出或被遮挡；屏幕上不再有原始 DOI，符号为 ≥、≤、r²；示意图白底扁平、字可读。第 6 页 Zhang 2025 原图的小字仍偏小，作为背景图保留，讲解以左侧要点为准。结论：PASS。

## 第 4 轮（2026-12-31 晚，Gemini 16:9 示意图，Keynote 重新导出后逐页检查）

检查对象：Mac `final_r4` 首次构建（提交 1a53b96）和修正后的 `final_r5` 构建。PDF 拷回 box 后用 poppler 按 72 dpi 逐页导出 PNG。

`final_r4`：`Title Only` 会把副标题画在标题下方（副标题文字约在 y 191 到 249）。16:9 内容图从 y 200 开始，盖住了副标题。31-str 第 7 页图较窄，副标题只在图的左右两侧露出片段。封面副标题在 y 249 结束，图从 y 290 开始，封面正常。

修正：`scripts/build_keynote.py` 的 `FULL16_CONTENT_BOX` 改为 `(96, 268, 1728, 716)`，内容页 16:9 图从 y 268 开始，落在副标题下方，底边仍到 y 984。拟合后约为 `(323.6, 268, 1272.9 x 716)`。封面框不变。

`final_r5` 复查 13 页：
- 封面和第 2、3、4、7 到 13 页：标题和副标题完整可见，副标题与图之间有空隙，没有重叠。
- 没有残留的占位文字。要点只出现在论文图页（第 5、6 页）左侧，16:9 页的要点已移到演讲者备注。
- 16:9 图在左右边距 96 以内，底边不超过 y 984。左右各 90 px、底部 60 px 没有非白像素。
- 第 5、6 页是真实论文图，与仓库里上一版 `deck.pdf` 的对应页逐像素相同。

结论：PASS。

- `deck.key`（Mac final_r5）: `664cf97cbd753ea4efac90ff39a971b6cf4d90265a96acf456bef4bfcdaa9ba5`
- `deck.pdf`（Mac final_r5）: `2c7ffc9d33ace928edfe74bd8cb42d2091cedfd18174cac3eda6b8cdc4c2d695`
- `deck.md`: `a720b675aba097a5560375e6170c6527d64dc69f56b5378ee543cff96f91e40c`
