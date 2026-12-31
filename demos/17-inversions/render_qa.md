# Gate 4 Render QA Log: demos/17-inversions

Build in Apple Keynote (Classic White), export PDF, render every page to PNG, and inspect slide by slide. Text overflow returns to Gate 2 (never shrink fonts); figure mismatch returns to Gate 3.

## 第 1 轮（2026-12-31，CST）

检查对象：Mac Keynote 导出的 `/workspace/t2k-render/17-inversions.pdf`，逐页图 `/workspace/t2k-render/17-inversions/p-NN.png`，拼图 `/workspace/t2k-render/17-inversions_render_sheet.png`。

版式：13 页均无重叠，标题在左栏，图在右侧，版式本身不需要改。问题主要在屏幕文字和部分论文图的可读性。

| 页 | 问题 | 处理 | 退回到哪一关 |
|---|---|---|---|
| 1 | 要点偏清单式；屏幕文字含可省略的 accession 号 | 要点改写为连贯的句子，每条 ≤ 110 字符；移除或合并次要 accession 号，移到 Speaker Notes | Gate 2 |
| 2 | 要点偏清单式；屏幕文字含原始 DOI | 要点改写为连贯的句子，每条 ≤ 110 字符；屏幕上只留作者和年份，完整 DOI 移到本页 Speaker Notes 末尾和 materials.md | Gate 2 |
| 3 | 要点偏清单式；屏幕文字含原始 DOI；屏幕文字含可省略的 accession 号 | 要点改写为连贯的句子，每条 ≤ 110 字符；屏幕上只留作者和年份，完整 DOI 移到本页 Speaker Notes 末尾和 materials.md；移除或合并次要 accession 号，移到 Speaker Notes | Gate 2 |
| 4 | 要点偏清单式；屏幕文字含原始 DOI | 要点改写为连贯的句子，每条 ≤ 110 字符；屏幕上只留作者和年份，完整 DOI 移到本页 Speaker Notes 末尾和 materials.md | Gate 2 |
| 5 | 要点偏清单式 | 要点改写为连贯的句子，每条 ≤ 110 字符 | Gate 2 |
| 6 | 要点偏清单式；符号写法不规范（`>=`）；屏幕文字含可省略的 accession 号；右侧示意图也列出四个 PRJ 号 | 要点改写为连贯的句子，每条 ≤ 110 字符；要点和 Speaker Notes 改为 ≥、≤、r²、FST；移除或合并次要 accession 号，移到 Speaker Notes；示意图改为 four WGS panels 的描述，只保留 PRJEB123002 | Gate 2、Gate 3 |
| 7 | 要点偏清单式；屏幕文字含原始 DOI；屏幕文字含可省略的 accession 号 | 要点改写为连贯的句子，每条 ≤ 110 字符；屏幕上只留作者和年份，完整 DOI 移到本页 Speaker Notes 末尾和 materials.md；移除或合并次要 accession 号，移到 Speaker Notes | Gate 2 |
| 8 | 要点偏清单式；符号写法不规范（`>=`）；示意图内使用 ASCII 不等号 | 要点改写为连贯的句子，每条 ≤ 110 字符；要点和 Speaker Notes 改为 ≥、≤、r²、FST；示意图内改为 ≥ | Gate 2、Gate 3 |
| 9 | 要点偏清单式；符号写法不规范（`>=`）；示意图内使用 ASCII 不等号 | 要点改写为连贯的句子，每条 ≤ 110 字符；要点和 Speaker Notes 改为 ≥、≤、r²、FST；示意图内改为 ≥ | Gate 2、Gate 3 |
| 10 | 要点偏清单式；符号写法不规范（`F_ST`） | 要点改写为连贯的句子，每条 ≤ 110 字符；要点和 Speaker Notes 改为 ≥、≤、r²、FST | Gate 2 |
| 11 | 要点偏清单式；屏幕文字含原始 DOI；Ignatieva 2025 图轨道密集、字太小，裁单个 panel 也放大有限 | 要点改写为连贯的句子，每条 ≤ 110 字符；屏幕上只留作者和年份，完整 DOI 移到本页 Speaker Notes 末尾和 materials.md；换成涵盖重组抑制、相对年龄和 TAD 的示意图 | Gate 2、Gate 3 |
| 12 | 要点偏清单式 | 要点改写为连贯的句子，每条 ≤ 110 字符 | Gate 2 |
| 13 | 要点偏清单式；符号写法不规范（`>=`）；示意图内使用 ASCII 不等号 | 要点改写为连贯的句子，每条 ≤ 110 字符；要点和 Speaker Notes 改为 ≥、≤、r²、FST；示意图内改为 ≥ | Gate 2、Gate 3 |

第 1 轮结论：已按上表修改，需在 Keynote 中重新导出 PDF 后做第 2 轮检查。第 1 轮状态：等待重新渲染。

## SHA-256 Audit Trail
- 第 1 轮检查的 PDF `/workspace/t2k-render/17-inversions.pdf`: `5c776c78075a91ae337a37739a9a96b2c76ac01f4e891b339d00a4c97126b381`
- `deck.md`（修改后、重新渲染时）: PENDING
- `deck.key`: PENDING
- `deck.pdf`（第 2 轮）: PENDING

## 第 2 轮（2026-12-31，Keynote 重新导出后逐页检查）
13 页逐页看过，版式无重叠和溢出。发现第 12、13 页屏幕上仍有中文标记「[待确认]」，与英文讲稿不一致，退回 Gate 2/3：要点改为 "unverified"，第 12 页示意图改为 "coordinates not yet verified" 并重画。第 3 页（Zhou 2019 预印本图）和第 7 页（Liu 2024 Fig. 1）原图小字偏小，作为背景图保留。

## 第 3 轮
重新导出后复查第 12、13 页，问题已消除，其余页不变。结论：PASS。deck.md sha256 `778329935d5ec1f9c07a9d5683dad23738830166b17de12f3b4b1ba93adbaefd`，deck.pdf sha256 `0f765f6220355f497047380ca0704576b6b8c7e2e9aecdc63a4ec56d00d7ae43`。

## 第 4 轮（2026-12-31 晚，Gemini 16:9 示意图，Keynote 重新导出后逐页检查）

检查对象：Mac `final_r4` 首次构建（提交 1a53b96）和修正后的 `final_r5` 构建。PDF 拷回 box 后用 poppler 按 72 dpi 逐页导出 PNG。

`final_r4`：`Title Only` 会把副标题画在标题下方（副标题文字约在 y 191 到 249）。16:9 内容图从 y 200 开始，盖住了副标题。封面副标题在 y 249 结束，图从 y 290 开始，封面正常。

修正：`scripts/build_keynote.py` 的 `FULL16_CONTENT_BOX` 改为 `(96, 268, 1728, 716)`，内容页 16:9 图从 y 268 开始，落在副标题下方，底边仍到 y 984。拟合后约为 `(323.6, 268, 1272.9 x 716)`。封面框不变。

`final_r5` 复查 13 页：
- 封面和第 2、5、6、8 到 13 页：标题和副标题完整可见，副标题与图之间有空隙，没有重叠。
- 没有残留的占位文字。要点只出现在论文图页（第 3、4、7 页）左侧，16:9 页的要点已移到演讲者备注。
- 16:9 图在左右边距 96 以内，底边不超过 y 984。左右各 90 px、底部 60 px 没有非白像素。
- 第 3、4、7 页是真实论文图，与仓库里上一版 `deck.pdf` 的对应页逐像素相同。

结论：PASS。

- `deck.key`（Mac final_r5）: `d693da58f5cac357ce379a81c0157d0af6cf6d71301782f45c096cd91dd6d4bd`
- `deck.pdf`（Mac final_r5）: `7584068f8c96ffc0259c2a49605abc4c513986c035778bc2ed136322d5680ecc`
- `deck.md`: `778329935d5ec1f9c07a9d5683dad23738830166b17de12f3b4b1ba93adbaefd`
