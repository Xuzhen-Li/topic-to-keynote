# topic-to-keynote

[English](README.md) | 中文

一套可复用的方法，把一个报告主题做成干净的 Apple Keynote 幻灯片。全程设了四道硬性质量门槛，确保资料来源、讲稿、配图和最终排版每一步都核验过关，再往下推进。

## 预览

> **已决定：** Jason 于 2027-01-01 决定保留示例中的三张 CC BY-NC-ND 4.0 图片，原样使用并保留署名。见 [图片许可决定](docs/FIGURE_LICENSE_DECISIONS.md)。

用这套方法做的两个示例，题目来自葡萄开放课题。最初都在 Keynote 里用 Classic White 主题生成，再导出 PDF。当前 PDF 包含在 Linux 上做的过渡性文字修改，记录见各示例的 render_qa.md；最终字体和演讲者备注仍需在 Keynote 中重新生成。

| 31 · STR variation ([PDF](demos/31-str/deck.pdf)) | 17 · Large inversions ([PDF](demos/17-inversions/deck.pdf)) |
|---|---|
| ![31-str title](docs/preview/31-str-slide01.png) | ![17-inversions title](docs/preview/17-inversions-slide01.png) |
| ![31-str study design](docs/preview/31-str-slide03.png) | ![17-inversions cross-species benchmarks](docs/preview/17-inversions-slide03.png) |
| ![31-str calibration](docs/preview/31-str-slide09.png) | ![17-inversions graph genotyping](docs/preview/17-inversions-slide09.png) |

## 为什么用 Apple Classic White，而不是手工排版

Classic White 是 Keynote 自带的母版主题。字体、间距和对比度都已经配好了，省得把时间耗在来回挪文本框上，可以专心打磨科研内容。它自带的版式（Title、Title & Bullets、Title, Bullets & Photo、Section、Statement、Big Fact、Quote、Photo、Blank）正好和下面的 Markdown 区块类型顺畅对应。

每种版式能放的字数是固定的。文字放不下，说明该删字了，而不是把字号调小。守住这条规矩，坐在会场最后一排也能看清每一页，图片也能稳稳落进固定的图片区域里，不会在页面上乱飘。

## 四道门槛

整个流程一次只过一道门槛。每过一道，幻灯片目录里就会留下一份核查记录；哪道没过就打回去重改，绝不凑合掩盖问题。

**Gate 1. 资料档案（`materials.md`）**
写幻灯片之前，先把每一页的证据锁死：核验过的 DOI 和数据编号（不确定的标成 `[待确认]`），外加明确的配图类型。讲已发表论文的页面直接用原论文真图；介绍人物的页面用真实照片；数据页用真实数据做出的图；概念示意图则给出具体的绘图说明，绝不编造数字。

**Gate 2. 内容审校（`deck.md` + `review_log.md`）**
按五个区块写完 Markdown 讲稿（Title、Subtitle、Key Bullets <= 110 chars、Footer、Speaker Notes），再从三个角度跑至少三轮审校：科学准确性、听众理解逻辑，以及去掉 AI 废话和破折号的自然人话。只有第 3 轮结束时阻塞性问题为 0，Gate 2 才算通过。

**Gate 3. 图片质检（`figure_qa.md`）**
动手做 Keynote 之前，先逐张单独检查配图。讲论文的页面用真实论文图。示意图由图像模型直接生成（默认网页版 Gemini），做成白底信息图：图顶有英文标题，分面板，配生物学小插画，比例 16:9；不用 draw.io，也不用脚本画方框。只要出现文字模糊、编造数字或长宽比不对，一律退回重画。

**Gate 4. 渲染质检（`render_qa.md`）**
在 Apple Classic White 里排完版，导出 PDF，把每一页转成 PNG，再逐页检查有没有遮挡、溢出、标题裁切或多余留白。如果文字超框，就退回 Gate 2 删字，绝不缩小字号。

## 适用的四种场合

**人物介绍。** 用核实过的照片和简明框架，把来访报告人或课题组方向介绍清楚。

**文献汇报。** 串讲一篇论文或一系列工作，每一条论断都直接挂钩真实的已发表图表和引文。

**课题提案。** 清爽讲清研究问题、公开数据计划、定量门槛和停止规则，不堆砌杂乱内容。

**教学授课。** 准备课堂讲义和方法研讨会，把重心放在节奏控制、清晰图示和口头讲稿上。

## 示例

`demos/` 目录下放了两个完整示例，都来自葡萄基因组学的公开研究方向：

- `demos/31-str/`：全基因组短串联重复序列（STR）变异（13 页）
- `demos/17-inversions/`：葡萄群体中的大片段染色体倒位（13 页）

每个示例目录里都包含 `deck.md`、四道门槛的核查文件（`materials.md`、`review_log.md`、`figure_qa.md`、`render_qa.md`）以及导出的 `deck.pdf`。

## 作为 agent skill 使用

[`skill/SKILL.md`](skill/SKILL.md) 为各类 AI agent（Cursor、Claude、Gemini 或其他能读取 skill 文件的助手）定义好了四道门槛、检查清单和 Classic White 版面尺寸。所有角色（researcher、writer、reviewer、illustrator、layout）都不绑定特定模型，可以自由分给任意模型、bot、脚本或人工来执行。

## 目录结构

```
topic-to-keynote/
├── README.md                 this file
├── USAGE.md / USAGE.zh.md    how to run the four gates, English and Chinese
├── skill/SKILL.md            the gated agent skill
├── templates/                slide script templates and Classic White master geometry
├── scripts/                  Markdown to Keynote validator and builder
├── tests/                    cross-platform regression tests
├── demos/                    worked examples (31-str, 17-inversions) with 4 gate files each
└── docs/DESIGN_NOTES.md      why these rules exist
```

## 许可协议

代码和原创内容采用 MIT 许可，详见 [LICENSE](LICENSE)。第三方论文图保留各示例 `materials.md` 中记录的许可；现有示例中有三张图片为 CC BY-NC-ND 4.0，见 [图片许可决定](docs/FIGURE_LICENSE_DECISIONS.md)。
