# CIE6004 · Computer Vision

课程资料按 Blackboard 归档直接放在本目录；超过 GitHub 单文件限制的文件与单独打包的 PPT 放在 Release：

- Release 页面：<https://github.com/Yuxuan-Leo/cuhksz/releases/tag/cie6004-large-files>

## Release 中的文件

| Release 资产 | 大小 | 对应原来的位置/说明 |
|---|---:|---|
| `CIE6004-LectureSlides-PPT.zip` | 约 1.03 GB | `Content/Lecture Slides/` 下全部 14 个 `.pptx`，解压后得到 `Lecture Slides/` 目录 |
| `xiezong-record.MOV` | 1.60 GB | `Content/透题/3/谢总录.MOV` |
| `project1-release.tar.gz` | 587 MB | `项目/01 Project 1/题目/Project1_release.tar.gz` |
| `assignment2-release.zip` | 287 MB | `项目/02 Project 2/题目/Assignment2_release.zip` |
| `group-project.zip.part01`–`part05` | 合计约 7.99 GB | `项目/03 Group Project/Final/CIE6004组队项目.zip`，合并方法见下 |

> Lecture Slides 的 PDF 版本、笔记、透题录音/视频/文档、作业提交文件都在本目录内。

## 目录结构

- `Assessment Scheme/`：Group Project Requirements
- `Content/`
  - `Lecture Slides/`：各讲 PDF（PPTX 在 Release 的 `CIE6004-LectureSlides-PPT.zip`）
  - `笔记/`：可交互 HTML 笔记与 ipynb
  - `透题/`：考前资料、录音、视频（`谢总录.MOV` 在 Release）
- `项目/`
  - `01 Project 1/`：两次提交文件（题目 tar.gz 在 Release）
  - `02 Project 2/`：提交文件 `submitted.zip`（题目 zip 在 Release）
  - `03 Group Project/`：题目要求 docx（组队项目 Final zip 在 Release 分卷）
- `期中/`：具身期中回忆

## 合并 group-project 分卷

把 `group-project.zip.part01` 到 `part05` 放在同一目录：

Windows cmd：

```
copy /b group-project.zip.part01+group-project.zip.part02+group-project.zip.part03+group-project.zip.part04+group-project.zip.part05 group-project.zip
```

macOS / Linux：

```
cat group-project.zip.part0* > group-project.zip
```

合并后大小：`7,988,942,135` 字节；SHA-256：`82B5C1503CE3BF160B1988E9CFE1FE8507B8DB0C982F515B787EBBEFFA58A6BC`。
Windows 可用 `certutil -hashfile group-project.zip SHA256`，macOS 可用 `shasum -a 256 group-project.zip` 校验。

说明：仅个人学习整理，课件与作业版权归授课教师与学校所有。
