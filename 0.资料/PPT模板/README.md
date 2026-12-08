# PPT 模板

港中深（CUHK-Shenzhen）紫色 + 金色配色的 Beamer 幻灯片模板，两个语言版本共用同一套主题（`CUHKSZ.sty`）。

| 版本 | 目录 | 说明 |
| --- | --- | --- |
| 中文版 | [中文/](中文/) | 中文正文示例，含编译好的 27 页预览 PDF |
| 英文版 | [English/](English/) | 英文正文示例，编译同样用 XeLaTeX |

两版都需要 TeX Live 或 MiKTeX（`beamer`、`ctex`/`fontenc`、`pstricks` 等），用 XeLaTeX 编译两遍：

```bash
cd 中文      # 或 English
xelatex slide.tex
xelatex slide.tex
```

中文版改动说明、封面色与文件清单见 [中文/README.md](中文/README.md)；英文版见 [English/README.md](English/README.md)。
