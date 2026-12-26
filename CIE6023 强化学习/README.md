# CIE6023 强化学习（Introduction of Reinforcement Learning）

香港中文大学（深圳）2026–27 学年秋季学期（Fall 2026）。课程中文名（教务系统）为「增强学习」，3 学分。

- 授课教师：Yan Jiang（Assistant Professor）
- 教材：Richard S. Sutton & Andrew G. Barto, *Reinforcement Learning: An Introduction* (2nd Edition)，免费在线：<http://www.incompleteideas.net/book/the-book-2nd.html>
- 先修要求：概率与随机过程、最优化、基础编程（Python）

## 目录结构

```
CIE6023 强化学习/
├─ README.md                                 本文件
├─ 期中复习路线.md                            Chapter 1–4 复习主线与考试信息
├─ 板书/
│  └─ RL部分板书.pdf                          课堂板书扫描（16 页：价值函数、备份图等）
├─ Content/
│  ├─ CIE6023 Introduction of Reinforcement Learning-Course Outline-AY26-27 T1.pdf   课程大纲
│  ├─ FoRL2026Fall_Intro.pdf                 Lecture 1：Introduction to RL（40 页）
│  ├─ CIE6023 Midterm Info.pdf               期中考试信息
│  └─ CIE6023 Project Info.pdf               期末项目信息
└─ Assignments/
   ├─ HW01_CIE6023_Introduction_of_Reinforcement_Learning.pdf      Homework 1（Due Sept 16, 2026）
   └─ HW04——CIE6023_Introduction_of_Reinforcement_Learning-5.pdf   Homework 4（Due Oct 28, 2026）
```

> 注：`期中复习路线.md` 中提到的 `90_暂不复习_Ch5_Ch6` 目录不在本次归档范围内；板书已补一份扫描件（`板书/RL部分板书.pdf`，16 页）。

## 考核（2026 Fall，官方文件）

| 项目 | 占比 |
|---|---|
| Homework | 20% |
| Take-home Lab assignments | 20% |
| Mid-term Test | 30% |
| Final Project | 25% |
| Class participation | bonus up to 5% |

- **期中考试**：2026-11-09（周一）15:30–16:50，TB 201 随堂；允许一张手写 A4 cheat sheet，不允许手机、电脑或 iPad；3–5 道题；范围 Chapter 1–4（Basic Probability、Multi-Armed Bandits、Markov Decision Process、Dynamic Programming）。
- **期末项目**：≤2 人小组；11-23 提交 ≤1 页 proposal（3%）；12-2 至 12-16 做 8 分钟报告（12%）；12-27 交 ≤3 页 final report（10%）；评分 Understanding 40% / Reproduction 30% / Improvement 5% / Professionalism 25%；要求复现一篇论文并做扩展或改进，代码与实验需一并提交。

## 14 周教学计划

| 周 | 内容 |
|---|---|
| 1 | Introduction to Reinforcement Learning |
| 2 | Finite Markov Decision Processes (MDPs) |
| 3 | Dynamic Programming |
| 4 | Monte Carlo Methods |
| 5 | Temporal Difference Learning |
| 6 | n-step Bootstrapping |
| 7 | Planning and Learning with Tabular Methods |
| 8 | Mid-Term Exam |
| 9 | On-policy Prediction with Approximation |
| 10 | On-policy Control with Approximation |
| 11 | Off-policy Methods with Approximation |
| 12 | Eligibility Traces |
| 13 | Policy Gradient Methods |
| 14 | Final Project Presentation |

## 选课攻略（同学说法，仅供参考）

来自同学聊天整理：

- **没有课件**，上课就是老师写板书；讲的内容按照发的文件里提到的书（Sutton & Barto）来讲。
- 有期中考试和期末项目汇报；**知道期中考试范围的话，理论上确实可以不去**，期末的时候也还是知道该复习哪些。
- 考试题全部是**简答题**，基本都是**概念题**；可以带一张**双面 A4 纸笔记**（官方文件写的是 single hand-writing A4 cheat sheet）。
- **期末要求复现一篇论文，并做一定优化尝试**。
