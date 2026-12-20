# ppt-to-interactive-deck

把英文课程 PPT / PDF 课件完整翻译成中文，并生成**单文件、零外链、可离线打开**的交互式 HTML 课件（多讲 Tab、进度条、页码下拉跳转、← → 键盘翻页、语义提示框、内联 SVG 重绘图与动图）。

## 文件结构

```
ppt-to-interactive-deck/
├─ SKILL.md                     # 技能主说明（DSH / Agent Skills 读取）
├─ scripts/extract_slides.py    # PDF/PPTX 逐页文本 + 图片元数据 + 参考缩略图
├─ assets/template.html         # 可直接改数据用的单文件 HTML 模板
├─ assets/example-output.png    # 成品参考图（课程交互课件样式）
├─ assets/example-csc5001-np-4-lectures.html  # 完整成品示例（CSC5001 第18–21讲，4讲/107页）
└─ README.md
```

## 使用方式

- 在 DSH 对话里直接说「用 `ppt-to-interactive-deck` 把这几份课件变成中文可点击网页」并附上 PDF/PPTX。
- 若手动提取内容：

```powershell
python scripts/extract_slides.py --input deck1.pdf deck2.pptx --out extracted.json --render-dir slides/
```

PDF 会渲染每页参考缩略图（仅用于核对，最终网页必须用 SVG 重绘，不贴原图）；PPTX 会抽取文本与嵌入图片。

- 成品必须：每讲页数 = 原文件页数（含封面/目录/过渡/练习）；图片全部 SVG 重绘；无任何网络请求；浅色/深色自适应；桌面与 390px 手机均无横向溢出。
