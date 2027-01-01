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


## 第 5 轮（2027-01-01，box 上复查现有 PDF）

复查对象为仓库中现有的 13 页 PDF，未重新构建。文稿、图片和 PDF 均未改动。复查发现：16:9 图与页面标题重复，图宽约为画布的三分之二；部分论文图页的英文标题折成两行，靠近副标题；论文图出处只在演讲者备注中。详细建议见 `review_log.md` 的 2027-01-01 复查记录。以上为保留的改进项，不改变上一轮对重叠和导出结果的记录。

下方清单记录本次复查时的文稿、全部配图和 PDF。可用 `python3 scripts/build_keynote.py demos/17-inversions/deck.md --verify-manifest demos/17-inversions/render_qa.md` 核对。

```json delivery-manifest
{
  "version": 1,
  "files": {
    "deck.md": "778329935d5ec1f9c07a9d5683dad23738830166b17de12f3b4b1ba93adbaefd",
    "figures/slide01.png": "42dce83d34e470df4ced97b1a335dfeb2828d0b1cbfb4412cf6d8b375e2287f6",
    "figures/slide02.png": "87358d185f8201741257fed3b424d050179607343fde9ffbd1b68a1bd6527793",
    "figures/slide03.png": "9bf06e273e85e00e4e37eb6496d5ac95b185566fa76da5adbf2e5db7b0223acc",
    "figures/slide04.png": "e9c6cf3b7989ebb57738b4d3bcad8dd121fe8277b67c43fff0210bbce418b66e",
    "figures/slide05.png": "a6c4a695d9c4edb1cb92f927deb9e3e58f312dce64567c301e18c84613b12203",
    "figures/slide06.png": "100f3bee95f845a850b286dd700d4e196107dbade507059b3819ea51bcadc36e",
    "figures/slide07.png": "98e4620611bf3434ebab5b8e8a90585455dc4fb565aba901eba642c45889b6f2",
    "figures/slide08.png": "ff72b2323ca93a39922b87060efe43326a248a7634c17dad6a9e42d9680f467e",
    "figures/slide09.png": "c6934f043436de0f82fa623748bb4b3957f4f604a4c89a82f0cc7e24d003a8fd",
    "figures/slide10.png": "51c629de425e384c86380563fce7469295847833dd7a32fb2d27a3ca96d01e37",
    "figures/slide11.png": "24f79a8e3521a09e9fac3d354c8053151efe17320371d67c7b7e58df707ee781",
    "figures/slide12.png": "a37bc3eaa1915a5a9ce47ce5301e51622ecb4172c4966841fd2dd40c6a7cef0a",
    "figures/slide13.png": "e39899945674092f70beb535f0a0cb0fcc67c19f47f74692f6a7208b4eea7dd1",
    "deck.pdf": "7584068f8c96ffc0259c2a49605abc4c513986c035778bc2ed136322d5680ecc"
  }
}
```

## 第 6 轮（2027-01-01，box 上更新过渡版 PDF）

- 在上一版 Mac Keynote 导出的 PDF 上，用 PyMuPDF 更新第 3、4、7 页。标题现均为单行，副标题显示论文图出处和许可。已检查修改后的页面，没有重叠或裁切。
- 原 PDF 嵌入的是字体子集。缺少的字形使用 Liberation Serif Bold 或 Liberation Sans Bold，因此部分文字字体与其他页不同。这不是新的 Keynote 导出。
- 前后对比：其余页面的渲染结果不变，全部 13 页嵌入的图片数据不变。
- Mac 上原有的 deck.key 仍是之前的版本。最终交付前需在 macOS 上从当前 deck.md 重新构建 .key 并导出 PDF，然后检查全部页面并追加新的校验清单。
- docs/preview/17-inversions-slide03.png 已从新 PDF 重新生成。第 9、12、13 页的本轮修改只涉及不直接显示在页面上的要点或演讲者备注，因此这些 PDF 页面保持不变。
- 结论：过渡版 PDF 与当前文稿的可见文字一致；Keynote 最终导出待完成。

```json delivery-manifest
{
  "version": 1,
  "files": {
    "deck.md": "22ebef4456a9323a479dc6d26d5b45eaad30ef86b683866b68c4b00c14289f57",
    "figures/slide01.png": "42dce83d34e470df4ced97b1a335dfeb2828d0b1cbfb4412cf6d8b375e2287f6",
    "figures/slide02.png": "87358d185f8201741257fed3b424d050179607343fde9ffbd1b68a1bd6527793",
    "figures/slide03.png": "9bf06e273e85e00e4e37eb6496d5ac95b185566fa76da5adbf2e5db7b0223acc",
    "figures/slide04.png": "e9c6cf3b7989ebb57738b4d3bcad8dd121fe8277b67c43fff0210bbce418b66e",
    "figures/slide05.png": "a6c4a695d9c4edb1cb92f927deb9e3e58f312dce64567c301e18c84613b12203",
    "figures/slide06.png": "100f3bee95f845a850b286dd700d4e196107dbade507059b3819ea51bcadc36e",
    "figures/slide07.png": "98e4620611bf3434ebab5b8e8a90585455dc4fb565aba901eba642c45889b6f2",
    "figures/slide08.png": "ff72b2323ca93a39922b87060efe43326a248a7634c17dad6a9e42d9680f467e",
    "figures/slide09.png": "c6934f043436de0f82fa623748bb4b3957f4f604a4c89a82f0cc7e24d003a8fd",
    "figures/slide10.png": "51c629de425e384c86380563fce7469295847833dd7a32fb2d27a3ca96d01e37",
    "figures/slide11.png": "24f79a8e3521a09e9fac3d354c8053151efe17320371d67c7b7e58df707ee781",
    "figures/slide12.png": "a37bc3eaa1915a5a9ce47ce5301e51622ecb4172c4966841fd2dd40c6a7cef0a",
    "figures/slide13.png": "e39899945674092f70beb535f0a0cb0fcc67c19f47f74692f6a7208b4eea7dd1",
    "deck.pdf": "3ff7361ca3dc5b2856b38af40b68738c0eea4e426f9e378aa5caa6b3fffc23ae"
  }
}
```

## Replacement render review (2027-01-01, CST)

The PDF was updated on Linux by replacing the embedded figure on the changed slides of the previous Keynote export. It is an interim PDF. A fresh Keynote build on macOS is still needed.

Changed slides: 9. The new figures sit in the same box as before, `(323.0, 268.0, 1595.9, 984.0)`. Title and subtitle stay above the figure and do not overlap it. Other pages are pixel-identical to the previous PDF, including the paper-figure slides.

```json delivery-manifest
{
  "version": 1,
  "files": {
    "deck.md": "22ebef4456a9323a479dc6d26d5b45eaad30ef86b683866b68c4b00c14289f57",
    "figures/slide01.png": "42dce83d34e470df4ced97b1a335dfeb2828d0b1cbfb4412cf6d8b375e2287f6",
    "figures/slide02.png": "87358d185f8201741257fed3b424d050179607343fde9ffbd1b68a1bd6527793",
    "figures/slide03.png": "9bf06e273e85e00e4e37eb6496d5ac95b185566fa76da5adbf2e5db7b0223acc",
    "figures/slide04.png": "e9c6cf3b7989ebb57738b4d3bcad8dd121fe8277b67c43fff0210bbce418b66e",
    "figures/slide05.png": "a6c4a695d9c4edb1cb92f927deb9e3e58f312dce64567c301e18c84613b12203",
    "figures/slide06.png": "100f3bee95f845a850b286dd700d4e196107dbade507059b3819ea51bcadc36e",
    "figures/slide07.png": "98e4620611bf3434ebab5b8e8a90585455dc4fb565aba901eba642c45889b6f2",
    "figures/slide08.png": "ff72b2323ca93a39922b87060efe43326a248a7634c17dad6a9e42d9680f467e",
    "figures/slide09.png": "2501ee4750607b4c4e9d8a966be03fcf2f00cab3b332227c2e9921ede4f92677",
    "figures/slide10.png": "51c629de425e384c86380563fce7469295847833dd7a32fb2d27a3ca96d01e37",
    "figures/slide11.png": "24f79a8e3521a09e9fac3d354c8053151efe17320371d67c7b7e58df707ee781",
    "figures/slide12.png": "a37bc3eaa1915a5a9ce47ce5301e51622ecb4172c4966841fd2dd40c6a7cef0a",
    "figures/slide13.png": "e39899945674092f70beb535f0a0cb0fcc67c19f47f74692f6a7208b4eea7dd1",
    "deck.pdf": "1a73197399d8cf494e02c0231509395077a7d296af6f956abae8c2719b243bcb"
  }
}
```

## Slide 11 replacement render review (2027-01-01, CST)

The PDF was updated on Linux by replacing the embedded figure on slide 11 of the previous interim PDF. It is an interim PDF. A fresh Keynote build on macOS is still needed.

Slide 11 changed. The figure stays in `(323.0, 268.0, 1595.9, 984.0)`. The title and subtitle stay above the figure and do not overlap it. The other 12 pages are pixel-identical to the previous PDF.

```json delivery-manifest
{
  "version": 1,
  "files": {
    "deck.md": "22ebef4456a9323a479dc6d26d5b45eaad30ef86b683866b68c4b00c14289f57",
    "figures/slide01.png": "42dce83d34e470df4ced97b1a335dfeb2828d0b1cbfb4412cf6d8b375e2287f6",
    "figures/slide02.png": "87358d185f8201741257fed3b424d050179607343fde9ffbd1b68a1bd6527793",
    "figures/slide03.png": "9bf06e273e85e00e4e37eb6496d5ac95b185566fa76da5adbf2e5db7b0223acc",
    "figures/slide04.png": "e9c6cf3b7989ebb57738b4d3bcad8dd121fe8277b67c43fff0210bbce418b66e",
    "figures/slide05.png": "a6c4a695d9c4edb1cb92f927deb9e3e58f312dce64567c301e18c84613b12203",
    "figures/slide06.png": "100f3bee95f845a850b286dd700d4e196107dbade507059b3819ea51bcadc36e",
    "figures/slide07.png": "98e4620611bf3434ebab5b8e8a90585455dc4fb565aba901eba642c45889b6f2",
    "figures/slide08.png": "ff72b2323ca93a39922b87060efe43326a248a7634c17dad6a9e42d9680f467e",
    "figures/slide09.png": "2501ee4750607b4c4e9d8a966be03fcf2f00cab3b332227c2e9921ede4f92677",
    "figures/slide10.png": "51c629de425e384c86380563fce7469295847833dd7a32fb2d27a3ca96d01e37",
    "figures/slide11.png": "2106902d85bbbc86837e839271e904929d8a969c58389e9349d9ea89fb25227f",
    "figures/slide12.png": "a37bc3eaa1915a5a9ce47ce5301e51622ecb4172c4966841fd2dd40c6a7cef0a",
    "figures/slide13.png": "e39899945674092f70beb535f0a0cb0fcc67c19f47f74692f6a7208b4eea7dd1",
    "deck.pdf": "79ae8f0b8cb613747c08813bc2ece46f77a8aef4ec1102a64f58d4eefa55a847"
  }
}
```

## Slide 11 v3 render review (2027-01-01, CST)

The PDF was updated on Linux by replacing the embedded figure on slide 11. It is an interim PDF. A fresh Keynote build on macOS is still needed.

Slide 11 changed. The figure stays in `(323.0, 268.0, 1595.9, 984.0)`. The title and subtitle stay above the figure and do not overlap it. The other 12 pages are pixel-identical to the previous PDF.

```json delivery-manifest
{
  "version": 1,
  "files": {
    "deck.md": "22ebef4456a9323a479dc6d26d5b45eaad30ef86b683866b68c4b00c14289f57",
    "figures/slide01.png": "42dce83d34e470df4ced97b1a335dfeb2828d0b1cbfb4412cf6d8b375e2287f6",
    "figures/slide02.png": "87358d185f8201741257fed3b424d050179607343fde9ffbd1b68a1bd6527793",
    "figures/slide03.png": "9bf06e273e85e00e4e37eb6496d5ac95b185566fa76da5adbf2e5db7b0223acc",
    "figures/slide04.png": "e9c6cf3b7989ebb57738b4d3bcad8dd121fe8277b67c43fff0210bbce418b66e",
    "figures/slide05.png": "a6c4a695d9c4edb1cb92f927deb9e3e58f312dce64567c301e18c84613b12203",
    "figures/slide06.png": "100f3bee95f845a850b286dd700d4e196107dbade507059b3819ea51bcadc36e",
    "figures/slide07.png": "98e4620611bf3434ebab5b8e8a90585455dc4fb565aba901eba642c45889b6f2",
    "figures/slide08.png": "ff72b2323ca93a39922b87060efe43326a248a7634c17dad6a9e42d9680f467e",
    "figures/slide09.png": "2501ee4750607b4c4e9d8a966be03fcf2f00cab3b332227c2e9921ede4f92677",
    "figures/slide10.png": "51c629de425e384c86380563fce7469295847833dd7a32fb2d27a3ca96d01e37",
    "figures/slide11.png": "131f57d0bd5d813f5a3eb66378128c0894a8b6009d971af8b2e4ba9e79fe6238",
    "figures/slide12.png": "a37bc3eaa1915a5a9ce47ce5301e51622ecb4172c4966841fd2dd40c6a7cef0a",
    "figures/slide13.png": "e39899945674092f70beb535f0a0cb0fcc67c19f47f74692f6a7208b4eea7dd1",
    "deck.pdf": "0401301f1f21f792e651e7f1f8d75a744af78b8a5aedd9e97c02ce66e9c78243"
  }
}
```

## Slides 12 and 13 interim render review (2027-01-01, CST)

The PDF was made on Linux from the 2027-01-01 Keynote export by replacing the embedded figures on slides 12 and 13. It is an interim PDF. A fresh Keynote build on macOS follows this change.

Only slides 12 and 13 changed at the rendered-pixel comparison. Both figures remain below the title and subtitle.

```json delivery-manifest
{
  "version": 1,
  "files": {
    "deck.md": "60db1b24d5a7cc407c006c2a695de1ea805f02525c1dd160860ef21b9c313058",
    "figures/slide01.png": "42dce83d34e470df4ced97b1a335dfeb2828d0b1cbfb4412cf6d8b375e2287f6",
    "figures/slide02.png": "87358d185f8201741257fed3b424d050179607343fde9ffbd1b68a1bd6527793",
    "figures/slide03.png": "9bf06e273e85e00e4e37eb6496d5ac95b185566fa76da5adbf2e5db7b0223acc",
    "figures/slide04.png": "e9c6cf3b7989ebb57738b4d3bcad8dd121fe8277b67c43fff0210bbce418b66e",
    "figures/slide05.png": "a6c4a695d9c4edb1cb92f927deb9e3e58f312dce64567c301e18c84613b12203",
    "figures/slide06.png": "100f3bee95f845a850b286dd700d4e196107dbade507059b3819ea51bcadc36e",
    "figures/slide07.png": "98e4620611bf3434ebab5b8e8a90585455dc4fb565aba901eba642c45889b6f2",
    "figures/slide08.png": "ff72b2323ca93a39922b87060efe43326a248a7634c17dad6a9e42d9680f467e",
    "figures/slide09.png": "2501ee4750607b4c4e9d8a966be03fcf2f00cab3b332227c2e9921ede4f92677",
    "figures/slide10.png": "51c629de425e384c86380563fce7469295847833dd7a32fb2d27a3ca96d01e37",
    "figures/slide11.png": "131f57d0bd5d813f5a3eb66378128c0894a8b6009d971af8b2e4ba9e79fe6238",
    "figures/slide12.png": "4e72ba49309707f30eeefb615bf8d94729472c288d302ddede08449bf3f7ec53",
    "figures/slide13.png": "0a78c04c2aa07496910b86d18f85bafed70a99924a6ceba46d80f59141e32e0d",
    "deck.pdf": "2f4544052bf58561eb89a0b4d7f4d8b326d5fa8036a899d28247ab24e5c1e294"
  }
}
```
