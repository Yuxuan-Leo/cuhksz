# AIR5023 · Math Fundamentals for Robotics（机器人数学基础）

香港中文大学（深圳）Fall 2026「机器人数学基础」课程资料整理。课程资料版权归课程组与学校所有，仅限校内学习交流，禁止商用与未经授权的转载。

## 目录结构

```
AIR5023 机器人数学基础/
├── course_content/                 Blackboard 原始下载（19 份 Lecture Slides + Syllabus；三次作业题目/答案）
├── 作业/                           个人作业解答
│   ├── HW1/  sol1.md、tex/（LaTeX 解答源码）
│   ├── HW2/  sol2.md、tex/、verify_hw2.py（数值验证脚本）、hw2-v2 PDF/TeX（第 2 次提交版）
│   └── HW3/  sol3.md、tex/、中/英文版 PDF 与 TeX
└── 开卷参考/
    ├── AIR5023_OpenBook_Exam_Guide_v2.pdf
    ├── AIR5023_开卷考试_作业原题与复习课双语详解_30页.pdf
    ├── AIR5023_开卷考试_全知识点完整版_36页(1).pdf
    └── 课件译文/
        ├── AIR5023 课件译文.pdf
        ├── AIR5023 课件译文（合并）.md
        ├── AIR5023 课件译文与作业（合并）.md
        ├── 分篇译文/                每份讲义的单独 markdown（19 个）
        ├── 逐页文本/                每份讲义的逐页抽取文本（19 个）
        └── LaTeX/                   main.tex + latex/ch01–ch10（可重新编译）
```

## 说明

- `course_content/` 里 `Assessment Scheme` 与 `Content` 下各有一份作业 PDF，`5023作业1-3` 与 `Assignment N` 也有重复——这是 Blackboard 站上的原始结构，保持原样。
- 作业的提交记录在原先的本地工作区 `bb1/_submitted/AIR5023/`，未在仓库中重复存档。
- 同步用的 `_bb_sync/` 状态目录不纳入仓库（`.gitignore` 已忽略 `**/_bb_sync/`）。
- 课件译文、复习资料与作业解答均为个人/同学整理，版权归课程组与学校所有，仅供校内学习交流。
