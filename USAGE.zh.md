# 使用指南（中文对照）

本文件说明如何按 `topic-to-keynote` 的四道硬关卡，把一个题目做成基于 Apple Classic White 母版的 Keynote 成品。完整检查清单见 [skill/SKILL.md](skill/SKILL.md)，母版参数见 [templates/classic_white_masters.md](templates/classic_white_masters.md)，英文版见 [USAGE.md](USAGE.md)。

## 1. 开头必问的六组问题（入关前确认）

进入第一关之前，先和演讲者确认以下六项（若演讲者授权自动默认值，则把默认值记在 `materials.md` 开头）：
1. **场合**：人物介绍、文献讲解、课题立项汇报，还是课程讲授。
2. **听众与核心结论**：台下是谁、已知什么背景、整场报告最希望记住哪一个判断。
3. **页数方式（默认 A）**：A. 按时长折算（每页 55 至 60 秒）；B. 直接指定页数；C. 三档预设（8 至 10 页 / 12 至 16 页 / 25 至 35 页）；D. 不限页数。
4. **语言模式**：默认「正文英文 + 中文备注」，专业术语保留英文。
5. **角色分工**：把 `researcher`、`writer`、`reviewer`、`illustrator`、`layout` 分配给任意模型、bot、脚本或人。
6. **硬边界**：私用或公开范围、只读文件，以及禁写内容（例如科研汇报不谈期刊目标和署名顺序）。

## 2. 四道硬关卡（不过关不进下一关）

详细规则和准入/准出清单见 [skill/SKILL.md](skill/SKILL.md)：

| 关卡 | 产出文件 | 过关硬标准 |
|---|---|---|
| **Gate 1 素材关** | `materials.md` | 每页锁定经核验的 DOI/登录号（核不到标 `[待确认]`）、配图类型（论文真图 / 真实数据图 / 真实照片 / 示意图），并给出本地路径、URL 或不含编造数字的画图说明。 |
| **Gate 2 内容关** | `deck.md` + `review_log.md` | 每页五块齐全，Key Bullets 每条不超过 110 字符，去 AI 味、零破折号、口语化备注。至少做 3 轮审稿，每轮覆盖科学、听众逻辑、语言三个视角；第 3 轮无 ① 级阻断问题。 |
| **Gate 3 图片关** | `figure_qa.md` | 逐张单审。示意图由图像模型直接生成（默认网页版 Gemini），采用白底信息图风格：图顶有英文标题，分面板，配生物学小插画，16:9。不用 draw.io，也不用脚本画方框。讲到论文的页面用论文真图。检查拼写、数字是否与 `deck.md` 一致、有没有编造的数据和假数据图。 |
| **Gate 4 成品关** | `render_qa.md` | 套用 Classic White 生成 `.key` 并导出 `.pdf`，逐页渲染 PNG 检查重叠、溢出、字小、大块空白和标题遮挡，并记录 SHA-256 校验值。 |

每个 demo 或正式交付目录都必须齐备这四个文件（`materials.md`、`review_log.md`、`figure_qa.md`、`render_qa.md`），缺一不可。

## 3. 每页 Markdown 的五个固定块

论文图页模板见 [templates/deck_page.md.example](templates/deck_page.md.example)，16:9 示意图页模板见 [templates/deck_figure.md.example](templates/deck_figure.md.example)。`deck.md` 每页包含：
1. **Title**：简短具体的页标题（不超过 10 个英文词）。
2. **Subtitle**：一句话点明本页结论或范围。
3. **Key Bullets**：2 至 4 条具体科学陈述，每条不超过 110 字符。
4. **Footer / Boundary**：已核验的出处、登录号与范围边界。
5. **Speaker Notes**：像人讲话的中文演讲备注，把数字、限制条件和页面之间的过渡放进备注。

Footer / Boundary 写入演讲者备注，不显示在投影页面上。论文图可在页面副标题中标注作者和年份，完整出处与许可写进演讲者备注。`Title, Bullets & Photo` 页面的英文标题尽量控制在约 36 个字符内。

## 4. 图位比例与 Classic White 排版红线

| 图位类型 | 母版与位置 | 目标比例 | 推荐像素 |
|---|---|---|---|
| 母版方形图位 | `Title, Bullets & Photo` 原生图框 | 1:1 | 1600 x 1600 |
| 右侧竖图位 | `Title & Bullets` + 右侧版心内新建图框 | 3:4 | 1200 x 1600 |
| 下方横图位 | `Title & Bullets` + 下方版心内新建图框 | 3:1 | 2400 x 800 |
| 宽幅图母版 | `Photo` 或 `Title & Photo` 原生图框 | 2:1 | 2400 x 1200 |
| 可选的 16:9 纯图页 | 明确指定 `Blank`，标题由图片本身提供 | 16:9 | 2688 x 1512 |
| 16:9 整幅示意图 | `Title Only`，图放在标题下方（封面用 `Title & Bullets`，图放在标题和副标题下方） | 16:9 | 2688 x 1512 |

**溢出红线**：严禁缩字号或手摆文本框硬塞。Gate 4 查出文字溢出或拥挤，一律退回 Gate 2 删字或拆页，再重新生成。

## 5. 校验命令

Gate 2 完成后运行跨平台校验脚本：

```bash
python3 scripts/build_keynote.py --check demos/31-str/deck.md
```

想在不打开 Keynote 的情况下查看每页会用哪个母版、图放在哪里，可以运行：

```bash
python3 scripts/build_keynote.py demos/31-str/deck.md --dry-run
```

Gate 2 时图片可能尚未生成，因此已声明但缺失的图片只报警告。重复页码和无法识别的幻灯片标题会报错。

## 6. 构建与交付核对

```bash
python3 scripts/build_keynote.py demos/31-str/deck.md --check --require-figures
python3 scripts/build_keynote.py demos/31-str/deck.md --out /path/to/new-build-directory
python3 scripts/build_keynote.py demos/31-str/deck.md --verify-manifest demos/31-str/render_qa.md
```

第一条命令检查通过 `Figure Source` 或 `Figure Slot` 声明的图片；只按文件名自动匹配的图片，还要用 `--dry-run` 对照 `materials.md`。第二条命令在 macOS 上生成 Keynote 和 PDF，不会覆盖已有文件。第三条命令核对最近一次记录的渲染版本与当前文稿、图片和 PDF 是否一致。检查完新 PDF 后，用 `--manifest` 输出新的校验清单。

网页版 Gemini 暂时无法画图时，把提示词留在 `figures/GEMINI_JOBS.md`，保留现有图片，等新图通过检查后再替换。
