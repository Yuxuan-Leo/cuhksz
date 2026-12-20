---
name: ppt-to-interactive-deck
description: >-
  Convert one or more English lecture slide decks (PDF/PPTX) into a single-file,
  responsive Chinese interactive HTML slide deck with lecture tabs, page jump,
  keyboard navigation, semantic callout boxes, redrawn inline SVG diagrams, and
  requestAnimationFrame animations. Use when the user asks to translate lecture
  slides into an interactive webpage, animated HTML deck, clickable study guide,
  or multi-lecture visual notes; also use when the user mentions "PPT 转中文网页",
  "课件转交互网页", "英文 PPT 翻译成 HTML", "把课件做成可点击的网页", or "交互式课件".
---

# PPT / PDF 课件转中文交互动图网页

把一份或多份英文课程幻灯片（PDF / PPTX）完整翻译成中文，生成**单文件、零外部依赖、支持多讲分栏切换与原图 SVG 重绘动画**的交互式 HTML 网页课件。

目标成品风格见 `assets/example-output.png`：浅灰背景 + 白色卡片、顶部标题/页面跳转/键盘提示、多讲 Tab 卡片、进度条、居中的单页课件卡片、底部的「上一页 / 首页 / 末页 / 下一页」。
完整成品示例见 `assets/example-csc5001-np-4-lectures.html`（CSC5001 第 18–21 讲，4 讲 / 107 页，单文件可直接打开）：可对照它的版式、导航与内容密度。

## 核心工作流（按顺序执行）

### 第 1 步：逐页清点，绝不跳页或合并页码
1. 若输入为 PDF/PPTX，先逐页提取文本与页面结构，确认每一份文件的总页数 N，确保生成结果严格包含 `1..N` 全部页面（封面、目录、过渡页、例题、推导、练习、Readings 均须保留）。
2. 记录每一页中出现的图表、流程图、维恩图、数学矩阵、表格与手写批注位置，绝不用占位符敷衍，也不引用外链图片。
3. 可用 `scripts/extract_slides.py` 批量提取：
   `python scripts/extract_slides.py --input deck1.pdf deck2.pptx --out extracted.json --render-dir slides/`
   它会输出每页文本、图片清单与页数统计；`--render-dir` 会把 PDF 每页渲染为参考缩略图，方便视觉核对。
4. 视觉核对所有页面（尤其是公式、图示、表格与跨页推导），确认没有漏页、漏图或被截断的文本。

### 第 2 步：学术化中文翻译（中英对照关键术语）
1. 专业术语采用标准中文译法，并在首次或关键处保留英文原词/缩写（如：`NP-Complete → NP 完全 (NPC)`、`Reduction → 归约`、`Polynomial time → 多项式时间`、`Independent Set → 独立集 (IS)`、`Cross-Entropy → 交叉熵`）。
2. 数学公式保持变量下标、上下标与集合符号准确无误；优先用原生 HTML (`<sub>`, `<sup>`, `<b>`) 与标准 Unicode 数学符号（`∈, ∉, ⊆, ∀, ∃, ≤, ≥, ≠, ⟺, ⇒, ⇐, ∧, ∨, ¬, ∑, ⊤`）排版，确保**完全离线**也能秒开且零乱码。
3. 表格、例题与证明步骤逐行/逐项对齐原页，保留页码对应关系；长证明可用语义色块按「定义 → 引理 → 证明 → 结论」分段。

### 第 3 步：原图 SVG 重绘与交互/动图设计
每张课件原图都要用扁平风内联 `<svg>`（固定 `viewBox`，自适应容器宽度）重绘，并视内容加入对应级别的交互：
- **流程/黑盒转换图**（如归约框图 $I \to f \to B \to h \to h(S)$）：用 `requestAnimationFrame`（基于时间戳 `now - last`，不用 `setInterval`）驱动信号圆点沿路径循环流动。
- **集合/关系图**（如 $P \subseteq NP$ 维恩图、复杂性层级图）：添加交互按钮切换情景（如点击「若 $P = NP$」让圆圈重合塌缩）。
- **图论/算法过程图**（如 MST、3SAT→IS 冲突图、哈密顿路径删边、K-means、矩阵扫描）：支持**点击高亮**节点/归约链，或提供「下一步 / 还原 / 自动演示」按钮展示算法每一步状态变化。
- **对比表格/算例**：用带语义高亮行/列的紧凑表格，并可对重点算例（如背包选品、核采样）做勾选或滑块实时重算。
- 不要直接把原幻灯片截图贴进页面作为成品；如某张照片/复杂图无法忠实重绘，用简化的扁平 SVG 示意图重画并标注「示意」，保证版面干净、文字可读。
- 所有 SVG 使用 `viewBox`，文字留出边距，避免负坐标、重叠或截断；图形与说明文字不得超出卡片。

### 第 4 步：组装单文件交互式 HTML 网页
输出一个完整自包含的 `.html` 文件（CSS/JS/SVG 全部内联，无任何外部 CDN、字体、图片请求），结构与视觉规范严格如下：

1. **视觉与主题系统**
   - 使用 CSS 变量定义浅/深色主题（`@media (prefers-color-scheme: dark)`），提供浅/深背景表面（`--surface-0/1/2`）、主次文本（`--text-primary/secondary/muted`）、边框（`--border`）与 5 套语义色板（blue 定义、green 证明/正确、amber 警示/测验、coral 反例/关键注意、purple 定理/核心方法）。
   - 扁平现代风格：圆角卡片（`10px–12px`）、克制的线框与浅底色，不使用重阴影、发光或花哨渐变。
   - 版式参考成品图：页面底色浅灰（如 `#f4f4f1`），内容卡片白色、细灰边框、圆角，蓝色/绿色/黄色/紫色浅底提示框，正文约 15–17px、注释 12–13px，桌面内容区约 1100–1200px 居中，移动端自动换行。
2. **四层界面布局**
   - **顶栏**：总标题 + 当前讲页面直跳 `<select>` 下拉框 + 「键盘 ← → 翻页」提示徽章。
   - **多讲分栏卡片区（Tabs）**：若有多份课件，用自适应网格卡片展示每讲名称、页数与副标题（如 `Lecture 18 · NP与归约 | 28 页 · 基础与概念`）；点击切换讲座并重置到第 1 页。
   - **进度条**：随当前页码 `(curP + 1) / total` 平滑推进，右侧显示 `i / N`。
   - **主课件卡片（Deck）**：顶部标题 + `Lec X · 第 i / N 页` 徽章；正文使用语义色块（`bx-b`, `bx-g`, `bx-a`, `bx-c`, `bx-p`）、双栏对比（`split`）、表格（`stbl`）与内嵌 `<svg>` 原图。
   - **底栏控制**：`← 上一页`、`首页`、`末页`、`下一页 →`；同时监听 `keydown` 的 `ArrowLeft` / `ArrowRight`（注意焦点在 `<select>` 时不冲突）。
3. 建议从 `assets/template.html` 起手：它包含完整的浅色样式、语义色块、Tabs、下拉跳转、进度条、上下页/键盘夹具、rAF 流动圆点示例与响应式媒体查询。把数据放入其中 `LECTURES` 数组即可。
4. 每次翻页只重绘当前页；Tab 切换/键盘/下拉都要更新进度条、标题与页码徽章。页面不留未完成 `TODO`。

### 第 5 步：交付前质量核验
输出 HTML 后，逐项自检：
- [ ] 每份课件的页数与原 PDF/PPTX 页数 **100% 一致**，没有漏页（含封面、目录、过渡页、证明、练习、Readings）。
- [ ] 所有原图均已用 `<svg>` 清晰重绘，文字无重叠、无截断、无负坐标溢出 `viewBox`。
- [ ] 所有 `<script>` 逻辑（Tab 切换、下拉跳转、上下页、首页/末页、键盘方向键、图内交互按钮、rAF 动图）无语法报错。
- [ ] 零外链（无外部 CDN、无 `<img src="http...">`、无外部字体），双击本地 `.html` 即可离线运行。
- [ ] 移动端 390px 宽度下无横向溢出；桌面 1280px 下卡片居中、字号足够大。
- [ ] 本地浏览器控制台无报错；Tab、进度条、键盘翻页、首页/末页均实际点过。

## 输出与交付
- 生成单个 `.html` 文件，文件名建议为 `<课程/主题>_交互课件.html`；若用户要求只要网页，则直接给出成品 HTML（和必要时的源码）。
- 交付前在回答中简述：总页数核对、Tab/导航/图内交互、使用的原图重绘方式、本地测试结果与文件路径。
- 可附带简要使用说明：双击打开；← → 翻页；点击顶部 Tab 切换讲次；下拉框直达页码。
- 参考成品图：`assets/example-output.png`（本 skill 目录内）；完整示例：`assets/example-csc5001-np-4-lectures.html`。

## 反模式（不要做）
- 不要把英文原文直接贴进卡片、不翻译；不要保留大段英文段落（术语与缩写除外）。
- 不要漏掉任何一页或把两页合并成一页。
- 不要使用外链图片、CDN、Google Fonts 或需要联网的 JS 库。
- 不要只做静态文字堆叠：至少有原图 SVG 重绘 + 可点击 Tabs/翻页 + 进度条 + 一处动图或交互演示。
- 不要在 PPT 原图与自行重绘之间混用（输出应是统一的中文重绘卡片风格）。
