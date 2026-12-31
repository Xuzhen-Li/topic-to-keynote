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


## 第 5 轮（2027-01-01，box 上复查现有 PDF）

复查对象为仓库中现有的 13 页 PDF，未重新构建。文稿、图片和 PDF 均未改动。复查发现：16:9 图与页面标题重复，图宽约为画布的三分之二；部分论文图页的英文标题折成两行，靠近副标题；论文图出处只在演讲者备注中。详细建议见 `review_log.md` 的 2027-01-01 复查记录。以上为保留的改进项，不改变上一轮对重叠和导出结果的记录。

下方清单记录本次复查时的文稿、全部配图和 PDF。可用 `python3 scripts/build_keynote.py demos/31-str/deck.md --verify-manifest demos/31-str/render_qa.md` 核对。

```json delivery-manifest
{
  "version": 1,
  "files": {
    "deck.md": "a720b675aba097a5560375e6170c6527d64dc69f56b5378ee543cff96f91e40c",
    "figures/slide01.png": "867c1e207c0c9ac1a3be484baaf0ac109e706c9c9a2dc2e306487b73f63acd90",
    "figures/slide02.png": "65b050e6ac819b897bf9cbfcc93105973bbfa55383f7c114d182195d58e5dc3e",
    "figures/slide03.png": "05f43af282343a74880a67ae2eae6b5930076c2d3610d9f5cd99d4327e067d68",
    "figures/slide04.png": "28560ca62ad9631db50b06340d6159165b5452bc6158ed7ff8e38653688e3057",
    "figures/slide05.png": "ccfa5cdf400447a8866c69b25fa3f7b5e7176cd2bf403dac547c2c8503fe10e6",
    "figures/slide06.png": "1751fb1ae9a3852ce7c44a53fbc1012478ff861a9ec45c07191cbc5defc5fe01",
    "figures/slide07.png": "e75dd65319b3384de5682028f5407ca4551beb39bf0e0a83610e79d4cb871cdf",
    "figures/slide08.png": "cd3780c9b788b89a5f5a8d5904d5cfcadb199c249d2248d5534cdf16f305b830",
    "figures/slide09.png": "bdfc365bca7ee47dd391838a1735de3e928e2931695c4af9745aab96e81ffbdf",
    "figures/slide10.png": "4fb984f2b7bf09f448fb9c8fb325c117f0ea7e5d395ea75ac9c50cfac8da339d",
    "figures/slide11.png": "1500a29dfa5788003180fa2491115ef119da614fa319054ce234c3526a950788",
    "figures/slide12.png": "0fc017fa127fa43527233d1c941e3c6a91fe21c73a870d3139a72540d5457140",
    "figures/slide13.png": "23cef91416afeaf20bd382695d6d83cb90e4936ab4f7e8f668dddf02c56f45b4",
    "deck.pdf": "2c7ffc9d33ace928edfe74bd8cb42d2091cedfd18174cac3eda6b8cdc4c2d695"
  }
}
```

## 第 6 轮（2027-01-01，box 上更新过渡版 PDF）

- 在上一版 Mac Keynote 导出的 PDF 上，用 PyMuPDF 更新第 5、6 页。标题现均为单行，副标题显示论文图出处和许可。已检查修改后的页面，没有重叠或裁切。
- 原 PDF 嵌入的是字体子集。缺少的字形使用 Liberation Serif Bold 或 Liberation Sans Bold，因此部分文字字体与其他页不同。这不是新的 Keynote 导出。
- 前后对比：其余页面的渲染结果不变，全部 13 页嵌入的图片数据不变。
- Mac 上原有的 deck.key 仍是之前的版本。最终交付前需在 macOS 上从当前 deck.md 重新构建 .key 并导出 PDF，然后检查全部页面并追加新的校验清单。
- 结论：过渡版 PDF 与当前文稿的可见文字一致；Keynote 最终导出待完成。

```json delivery-manifest
{
  "version": 1,
  "files": {
    "deck.md": "8e48edcfb8f672957895771776cc47665826bb89fb297bf1d6b7fdb6cb19cd1b",
    "figures/slide01.png": "867c1e207c0c9ac1a3be484baaf0ac109e706c9c9a2dc2e306487b73f63acd90",
    "figures/slide02.png": "65b050e6ac819b897bf9cbfcc93105973bbfa55383f7c114d182195d58e5dc3e",
    "figures/slide03.png": "05f43af282343a74880a67ae2eae6b5930076c2d3610d9f5cd99d4327e067d68",
    "figures/slide04.png": "28560ca62ad9631db50b06340d6159165b5452bc6158ed7ff8e38653688e3057",
    "figures/slide05.png": "ccfa5cdf400447a8866c69b25fa3f7b5e7176cd2bf403dac547c2c8503fe10e6",
    "figures/slide06.png": "1751fb1ae9a3852ce7c44a53fbc1012478ff861a9ec45c07191cbc5defc5fe01",
    "figures/slide07.png": "e75dd65319b3384de5682028f5407ca4551beb39bf0e0a83610e79d4cb871cdf",
    "figures/slide08.png": "cd3780c9b788b89a5f5a8d5904d5cfcadb199c249d2248d5534cdf16f305b830",
    "figures/slide09.png": "bdfc365bca7ee47dd391838a1735de3e928e2931695c4af9745aab96e81ffbdf",
    "figures/slide10.png": "4fb984f2b7bf09f448fb9c8fb325c117f0ea7e5d395ea75ac9c50cfac8da339d",
    "figures/slide11.png": "1500a29dfa5788003180fa2491115ef119da614fa319054ce234c3526a950788",
    "figures/slide12.png": "0fc017fa127fa43527233d1c941e3c6a91fe21c73a870d3139a72540d5457140",
    "figures/slide13.png": "23cef91416afeaf20bd382695d6d83cb90e4936ab4f7e8f668dddf02c56f45b4",
    "deck.pdf": "15db1e6ae619ace231dcbe6902954f1f64ce506c433f2403af2de766c3d9c729"
  }
}
```

## Replacement render review (2027-01-01, CST)

The PDF was updated on Linux by replacing the embedded figure on the changed slides of the previous Keynote export. It is an interim PDF. A fresh Keynote build on macOS is still needed.

Changed slides: 9, 10 and 11. The new figures sit in the same box as before, `(323.0, 268.0, 1595.9, 984.0)`. Title and subtitle stay above the figure and do not overlap it. Other pages are pixel-identical to the previous PDF, including the paper-figure slides.

```json delivery-manifest
{
  "version": 1,
  "files": {
    "deck.md": "8e48edcfb8f672957895771776cc47665826bb89fb297bf1d6b7fdb6cb19cd1b",
    "figures/slide01.png": "867c1e207c0c9ac1a3be484baaf0ac109e706c9c9a2dc2e306487b73f63acd90",
    "figures/slide02.png": "65b050e6ac819b897bf9cbfcc93105973bbfa55383f7c114d182195d58e5dc3e",
    "figures/slide03.png": "05f43af282343a74880a67ae2eae6b5930076c2d3610d9f5cd99d4327e067d68",
    "figures/slide04.png": "28560ca62ad9631db50b06340d6159165b5452bc6158ed7ff8e38653688e3057",
    "figures/slide05.png": "ccfa5cdf400447a8866c69b25fa3f7b5e7176cd2bf403dac547c2c8503fe10e6",
    "figures/slide06.png": "1751fb1ae9a3852ce7c44a53fbc1012478ff861a9ec45c07191cbc5defc5fe01",
    "figures/slide07.png": "e75dd65319b3384de5682028f5407ca4551beb39bf0e0a83610e79d4cb871cdf",
    "figures/slide08.png": "cd3780c9b788b89a5f5a8d5904d5cfcadb199c249d2248d5534cdf16f305b830",
    "figures/slide09.png": "7384ad2ca7a42c02122bd538e3deb126fa8c52c2c75317ed3dfa2ae05e075f04",
    "figures/slide10.png": "e9defedfbee1b50b54f3f9e826b8a75278fcd55e682169364796481be8ba1dd5",
    "figures/slide11.png": "c7bffd04edf4118e5b967e03363579dcc674357bf2a466a7f821768a19a4382d",
    "figures/slide12.png": "0fc017fa127fa43527233d1c941e3c6a91fe21c73a870d3139a72540d5457140",
    "figures/slide13.png": "23cef91416afeaf20bd382695d6d83cb90e4936ab4f7e8f668dddf02c56f45b4",
    "deck.pdf": "783e4a40e1b1d015ae17e70285bf595af2af041ba78de73e0cabff754c5dc7fb"
  }
}
```
