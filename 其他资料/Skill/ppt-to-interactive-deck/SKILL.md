---
name: ppt-to-interactive-deck
description: >-
  Convert lecture slide decks (PDF/PPTX), screenshots, or notes into a single-file,
  offline Chinese interactive HTML: either a multi-lecture interactive slide deck
  (lecture tabs, page jump, keyboard navigation, SVG-redrawn diagrams) or a focused
  algorithm/concept animation (two-panel synchronized SVG, step controls, rAF
  motion, rules cards, full trace table). Use when the user asks to translate
  lecture slides into an interactive webpage, make an animated HTML explainer,
  turn an algorithm or process into a clickable visual, or produce multi-lecture
  visual notes; also when the user mentions "PPT 转中文网页", "课件转交互网页",
  "英文 PPT 翻译成 HTML", "把课件做成可点击的网页", "交互式课件", "画动图",
  "手撕动画", "算法可视化".
---

# PPT / PDF / 截图 / 文字 → 单文件中文交互 HTML

把英文课程幻灯片、题目截图或文字笔记，做成**单文件、零外部依赖、离线双击可开**的中文交互 HTML。按输入选择交付形态：

| 模式 | 适用输入 | 成品形态 |
|---|---|---|
| **模式 A：整份课件 → 交互课件** | 多页 PDF / PPTX（一讲、多讲或整门课） | 多讲 Tab + 页码跳转 + 键盘翻页 + 语义色块 + 内联 SVG 重绘课件 |
| **模式 B：单页/单题/单算法 → 同步动图** | 一页 PPT、一张题图、一个算法/过程/推导 | 双视图同步（结构图 + 状态表）+ rAF 动画 + 步进控制 + 规则卡 + 完整 trace 表 |

> 若输入既有整份课件，又有需要重点讲透的过程：优先用模式 A 做课件框架，把过程做成独立的模式 B 动图页（可在交付里给两个说法/两个文件，或一个 wrapper 分节嵌入）。默认只交付一个 `.html` 文件。

## 参考文件（本 skill 目录内）

- `assets/template.html` —— 模式 A 起点（多讲课件框架、Tabs、翻页、进度条、语义色块、rAF 光点示例）。
- `assets/template-animation.html` —— **模式 B 起点**（双视图同步、步进/播放/速度、键盘、规则卡、可点击 trace 表、rAF 移动光点、响应式）。
- `assets/example-output.png` + `assets/example-csc5001-np-4-lectures.html` —— 模式 A 完整成品示例（CSC5001 第 18–21 讲，4 讲 / 107 页）。
- `assets/prompt-algo-html.md` —— 不安装 skill 时直接粘贴给 DSH / Codex / Claude Code 的备用提示词。
- `scripts/extract_slides.py` —— PDF/PPTX 逐页文本、图片元数据与参考缩略图。
- `scripts/verify_html.py` —— 单文件/零外部依赖的静态自检（交付前运行）。

---

## 模式 A：整份课件 → 中文交互课件

### 第 1 步：逐页清点，绝不跳页或合并页码
1. 若输入为 PDF/PPTX，先逐页提取文本与页面结构，确认总页数 N，结果必须严格包含 `1..N` 全部页面（封面、目录、过渡页、例题、推导、练习、Readings 都要保留）。
2. 记录每一页的图表、流程图、维恩图、数学矩阵、表格与手写批注位置，绝不用占位符敷衍，也不引用外链图片。
3. 运行：
   `python scripts/extract_slides.py --input deck1.pdf deck2.pptx --out extracted.json --render-dir slides/`
   它输出每页文本、图片清单与页数统计；`--render-dir` 渲染 PDF 参考缩略图（只用于核对，**不要把缩略图直接贴进最终网页**）。
4. 视觉核对所有页面（尤其是公式、图示、表格与跨页推导），确认没有漏页、漏图或截断。

### 第 2 步：学术化中文翻译（中英对照关键术语）
1. 专业术语用标准中文译法，首次或关键处保留英文原词/缩写（如 `NP-Complete → NP 完全 (NPC)`、`Reduction → 归约`、`Cross-Entropy → 交叉熵`）。
2. 公式保持下标、上下标与集合符号准确；优先原生 HTML（`<sub>`, `<sup>`）与 Unicode 数学符号；保证离线也能正常显示。
3. 表格、例题与证明步骤逐行对齐原页，保留页码对应关系；长证明可用语义色块按「定义 → 引理 → 证明 → 结论」分段。

### 第 3 步：原图 SVG 重绘与交互设计
每张课件原图用扁平风内联 `<svg>`（固定 `viewBox`，自适应容器宽度）重绘，并加入合适交互：
- 流程/黑盒图：`requestAnimationFrame` 驱动信号圆点沿路径运动（**不用 `setInterval` 做动画循环**）。
- 集合/关系图：按钮切换情景（如「若 P=NP」让圆圈重合）。
- 图论/算法过程图：点击高亮或「下一步 / 还原 / 自动演示」展示状态变化；步骤多的过程按模式 B 处理。
- 对比表格/算例：语义高亮行/列；可对重点算例做勾选或滑块重算。
- 原图若包含照片/复杂图片，用简化扁平 SVG 重画并标注「示意」；不要直接贴幻灯片截图当成品。
- 所有 SVG 文字留边距，避免负坐标、重叠、截断，图形不超出卡片。

### 第 4 步：组装单文件交互式 HTML
输出完整自包含 `.html`（CSS/JS/SVG 全部内联，无 CDN、无外部字体、无外部图片请求）：
1. **视觉与主题**：CSS 变量定义浅/深色（`prefers-color-scheme`）；页面底色浅灰（`#f4f4f1`）、内容卡片白色、细边框圆角；5 套语义色板（blue 定义、green 正确、amber 警示、coral 反例、purple 核心）；正文 15–17px，注释 12–13px；桌面内容区约 1100–1200px 居中。
2. **四层布局**：顶栏（总标题 + 页码下拉 + 键盘提示）；多讲 Tab 卡片（讲名 + 页数 + 副标题）；进度条与 `i / N`；主课件卡片（标题 + 页码徽章 + 语义色块 + 双栏 + 表格 + SVG）；底栏 `上一页 / 首页 / 末页 / 下一页`，监听 ← →。
3. 从 `assets/template.html` 起手：把数据填入 `LECTURES` 数组；每次翻页只重绘当前页；Tab/键盘/下拉均更新进度条、标题、页码徽章。
4. 不留 `TODO`。

### 第 5 步：交付前质量核验
- [ ] 每份课件页数与原文件 **100% 一致**，无漏页（含封面、目录、过渡、证明、练习、Readings）。
- [ ] 所有原图均已用 `<svg>` 清晰重绘，无文字重叠/截断/溢出。
- [ ] Tab、下拉跳转、上下页、首页/末页、图内交互、rAF 动画无语法报错。
- [ ] 零外链（无 CDN/外部字体/外部图片），本地双击可离线运行。
- [ ] 390px 手机无横向溢出；1280px 桌面卡片居中、字号足够。
- [ ] 浏览器控制台无报错（实际点过控件；不能只靠静态检查）。

---

## 模式 B：单页/单题/单算法 → 双视图同步动图

从 `assets/template-animation.html` 起手：保留引擎（步骤切换、进度、键盘、光点），替换 `NODES / EDGES / STEPS / RULES`（通用项目可抽象为任意结构）。demo 用 Bellman-Ford 展示「原图 + 距离表 + 规则 + trace」。

### 第 1 步：抽取模型与步骤表（不编造）
1. 从输入中逐项核对节点、边、方向、权重、公式、下标、单位、操作顺序；不确定处标「待确认」或在页面中明示假设，**不要自行补全不存在的数值**。
2. 把过程预先写成不可变步骤数组。每一步至少包含：
   - `i` / 轮次或阶段；
   - 全量状态快照（如距离表、栈、队列、DP 行、当前指针）；
   - 本步高亮的边/节点/格子（可空）；
   - 白话说明（正在检查什么、触发哪条规则、为什么更新）；
   - 可选：被更新的字段、易错提示。
3. 每一步一个状态，渲染函数只读当前步骤，避免手工改 DOM 导致左右视图不同步。
4. 复杂度、页数对应、循环轮数（如 Bellman-Ford 的 n−1 轮 + 负环判定）要与题目/课件一致。

### 第 2 步：双视图与动画
- **结构视图**：原图/原结构 SVG（固定 `viewBox`，移动端容器内可横向滚动）；高亮当前边/节点；一个沿当前边移动的光点（`requestAnimationFrame` + 时间差，不用 `setInterval` 做帧循环）。
- **状态视图**：距离表/DP 表/栈/树/结果卡片，当前更新项用绿色高亮；显示当前步骤白话解释与易错点。
- 可选第三个速查区：规则卡（2–4 张）+ 完整 trace 表（每一步一行，点击行可跳到该步；不点动画也能复盘）。
- 动画插值用 delta time（如 `dt = Math.min(0.05, (now-last)/1000)`）；速度档 `0.6× / 1× / 2×` 同时影响步进计时与光点速度。

### 第 3 步：控制条与键盘
- 上一步、播放/暂停、下一步、重播/复位、速度选择、当前步骤 `i / N` 与进度条。
- 键盘 `ArrowLeft` / `ArrowRight` 切步，`Space` 播放/暂停（焦点在按钮/下拉时避免重复触发）。
- **手动点「上一步/下一步」或 trace 行必须自动暂停**，防止用户还没看完就被自动推进。
- 最后一步播放自动停止；到头/到尾时对应按钮禁用；步骤小圆点/按钮可直接跳转。

### 第 4 步：实现约束
- 单 `.html` 文件；无 CDN、无外部字体、无 `<img src="http...">`、无 `fetch`、无外部 CSS/JS。
- 术语用中文（关键处保留英文缩写）；正文 15–17px，控件可点按（≥约 36px 高）；浅色/深色均可读。
- 响应式：桌面双栏，≤840px 单栏；图表在自身容器内 `overflow-x:auto` 且给「左右滑动查看完整图」提示，**页面本身不能有横向溢出**（390px）。
- 无障碍基础：按钮 `<button type="button">`、必要的 `aria-label` / `aria-pressed`、可见 focus 样式；表格行可键盘 Enter/Space 触发。
- 无 `TODO` / 占位内容。

### 第 5 步：交付前核验（真实执行）
1. 运行静态检查：
   `python scripts/verify_html.py "<输出文件.html>"`
   必须无 `ERROR`（外部依赖、缺 viewport 等）；`WARN` 逐条处理或说明。
2. 浏览器核对（优先 headless Chrome/Edge；无浏览器时明确说明未验证）：
   - 步骤数与 `STEPS` 一致，从第 1 步点到末尾，状态表/SVG 高亮/光点同步；
   - 上一步/下一步/播放暂停/重播/速度/键盘 ← →/Space/trace 行点击都有效，手动切步会暂停；
   - 桌面 1280px 与手机 390px 页面 `scrollWidth <= innerWidth`（仅图表容器可滚动）；
   - 控制台无报错。
3. 对照输入复核至少 3 个关键步骤的数值/公式（例如初始状态、一次更新、最后结果）。
4. 回答中只报告实际验证过的结果；没跑过的检查不要写成已验证。

---

## 通用交付规范

- 生成单个 `.html` 文件（如 `<主题>_交互动图.html` / `<课程>_交互课件.html`），保存到当前工作区；若用户明确要求代码块，则可同时贴出。
- 交付说明建议包含：文件路径、模式 A 或 B、页数/步骤数核对、交互与动画类型、实际自检结果（命令输出/浏览器要点）。
- 交付前自检硬项：**单文件零外链、页数/步数一致、无控制台错误、390px 无页面横向溢出、数值与输入一致**。
- 模式 B 的示例参考：`assets/template-animation.html`；模式 A 的完整成品参考：`assets/example-csc5001-np-4-lectures.html`。

## 跨工具复用（可选）

本 skill 是标准 `SKILL.md` 目录，可整包复用：

- **DSH**：本机目录为 `%USERPROFILE%\.dsh\skills\ppt-to-interactive-deck\`（Linux/macOS 为 `~/.dsh/skills/ppt-to-interactive-deck/`）。
- **Claude Code / Codex 等其他工具**：把整个 `ppt-to-interactive-deck/` 文件夹复制或链接到该工具当前版本的 skills 目录（以实现/文档为准；不同版本路径可能不同）。Windows 可在目标不存在时用目录联接：
  `cmd /c mklink /J "%USERPROFILE%\.claude\skills\ppt-to-interactive-deck" "%USERPROFILE%\.dsh\skills\ppt-to-interactive-deck"`
  或直接复制文件夹。
- **完全不想安装**：用 `assets/prompt-algo-html.md` 的提示词直接粘贴给任意智能体。

## 反模式（不要做）

- 不要把英文原文大段直接贴进卡片不翻译；不要漏页或把两页合并成一页。
- 不要用外链图片/字体/CDN/联网 JS 库；不要把原幻灯片截图直接贴进最终网页当重绘图。
- 不要只做静态文字堆叠（模式 A 至少要有 SVG 重绘 + Tabs/翻页 + 进度条 + 一处动图/交互）。
- 模式 B 不要手改 DOM 造成左右视图不一致；不要用 `setInterval` 做帧循环；不要无步骤数组的即兴动画。
- 不要声称"已验证/已测试"却没有实际运行静态检查或浏览器检查；也不要省略输入里的步骤/数值。
- 不要把交互控件只放在顶部却无法在手机上操作；不要出现文字重叠、超出卡片或被裁切。
