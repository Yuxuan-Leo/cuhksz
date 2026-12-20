# ppt-to-interactive-deck

把英文课程 PPT / PDF 课件、题目截图或文字笔记，做成**单文件、零外链、可离线打开**的中文交互 HTML。支持两种交付形态：

- **模式 A：整份课件 → 多讲交互课件**（多讲 Tab、进度条、页码下拉跳转、← → 键盘翻页、语义提示框、内联 SVG 重绘与动图）。
- **模式 B：单页 / 单题 / 单算法 → 双视图同步动图**（结构图 + 状态表 + 规则卡 + 完整 trace、上一步/播放/下一步/重播/倍速、键盘控制、`requestAnimationFrame` 光点）。

## 文件结构

```
ppt-to-interactive-deck/
├─ SKILL.md                        # 技能主说明（DSH / Agent Skills 读取）
├─ scripts/extract_slides.py       # PDF/PPTX 逐页文本 + 图片元数据 + 参考缩略图
├─ scripts/verify_html.py          # 单文件/零外链/响应式静态自检
├─ assets/template.html            # 模式 A 起点：多讲课件模板
├─ assets/template-animation.html  # 模式 B 起点：Bellman-Ford 双视图同步动图
├─ assets/prompt-algo-html.md      # 免安装备用提示词
├─ assets/example-output.png       # 成品参考图（课程交互课件样式）
├─ assets/example-csc5001-np-4-lectures.html  # 完整成品示例（CSC5001 第18–21讲，4讲/107页）
└─ README.md
```

## 使用方式

- 在 DSH 对话里直接说「用 `ppt-to-interactive-deck` 把这几个课件变成中文可点击网页」或「按这个算法画一张双视图同步动图」并附上文件/截图/步骤。
- 若手动提取内容：

```powershell
python scripts/extract_slides.py --input deck1.pdf deck2.pptx --out extracted.json --render-dir slides/
python scripts/verify_html.py "输出文件.html"
```

PDF 会渲染每页参考缩略图（仅用于核对，最终网页必须用 SVG 重绘，不贴原图）；PPTX 会抽取文本与嵌入图片。

## 两种模式的成品要求

- **模式 A**：每讲页数 = 原文件页数（含封面/目录/过渡/练习）；图片全部 SVG 重绘；无任何网络请求；浅色/深色自适应；桌面与 390px 手机均无横向溢出。
- **模式 B**：步骤数组驱动每一步（左右视图同步）；`requestAnimationFrame` + delta-time 动画、不用 `setInterval` 做帧循环；手动切步自动暂停；键盘 ← → / 空格可用；规则卡与完整 trace 不点动画也能复盘；桌面/手机无页面横向溢出（仅图表容器可横向滚动并给提示）；控制台无报错。

## 已验证

- `assets/template-animation.html`：8 步 Bellman-Ford；上一步/下一步/播放/暂停/重播/速度/键盘/点击 trace 行均正常，第 8 步后自动停止按钮回到「▶ 播放」；桌面 1280 与手机 390 均 `scrollWidth == innerWidth`，控制台无报错。
- `assets/example-csc5001-np-4-lectures.html`：4 讲 107 页；静态检查通过。

## 跨工具复用

DSH 本机技能目录：`%USERPROFILE%\.dsh\skills\ppt-to-interactive-deck\`（本项目安装位置）。  
Claude Code / Codex 等其他工具：把整个 `ppt-to-interactive-deck/` 文件夹复制或链接到该工具当前版本的 skills 目录（以实现/文档为准）；不想安装时可直接使用 `assets/prompt-algo-html.md`。
