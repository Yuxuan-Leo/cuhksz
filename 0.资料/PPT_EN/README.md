# CUHKSZ Beamer 模板

港中深（CUHK-Shenzhen）紫色 + 金色配色的 Beamer 幻灯片模板，用来做组会 / 课程汇报 / 学术会议报告。

## 文件

| 文件 | 说明 |
| --- | --- |
| `slide.tex` | 主文件，按里面的示例改 `\author` `\title` `\institute` `\date` 即可 |
| `CUHKSZ.sty` | 主题样式（配色 `cuhksz1` 紫 / `cuhksz2` 金 / `cuhksz3` 米） |
| `ref.bib` | 参考文献示例 |
| `pic/CUHKSZ-Logo.png` | 封面用的校徽 |
| `slide.pdf` | 编译好的预览（27 页） |

## 编译

需要 TeX Live 或 MiKTeX（含 `ctex`、`beamer`、`pstricks` 等宏包），**用 XeLaTeX**：

```bash
xelatex slide.tex
xelatex slide.tex   # 第二遍生成目录和参考文献
```

VS Code 里装 LaTeX Workshop，选 XeLaTeX 配方即可。

## 相比原模板改了三处

1. 封面校徽从 `pic/CUHKSZ-Logo.pdf` 改成 `pic/CUHKSZ-Logo.png`（原 PDF 未随包提供）。
2. 注释掉「图形与分栏」页里引用的 `pic/dtmf.pdf`（同样缺文件）。
3. 结尾 `\calligra Thanks!` 改成 `\itshape Thanks!`，避免部分 TeX 发行版缺 calligra 字体报错。

模板本体来自 [latexstudio](https://www.latexstudio.net/archives/4051.html) 的 THU Beamer 主题改编，仅调整了配色与校徽，致谢原作者。
