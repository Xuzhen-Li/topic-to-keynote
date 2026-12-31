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
- `deck.md`（修改后、重新渲染时）: PENDING
- `deck.key`: PENDING
- `deck.pdf`（第 2 轮）: PENDING
