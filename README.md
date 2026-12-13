# cuhksz

香港中文大学（深圳）26 级课程资料与 PPT 整理。

## 结构

```
0.资料/                    通用资料与工具
  ├─ Skill/                可复用的 AI agent 技能（DSH skill）
  │   ├─ cuhksz-mail-triage/  学校 Outlook 收件箱自动分桶（Graph + 设备码登录）
  │   └─ bb-download/         Blackboard 课程全量归档与校验（指向上游 BradleyMao2/bb-download）
  ├─ PPT模板/中文/         港中深紫金配色的 Beamer 幻灯片模板（中文版，含预览 PDF）
  ├─ PPT模板/English/      同一套模板的英文版（XeLaTeX 编译）
  ├─ 港中深 AI 平台        ai.cuhk.edu.cn/chat，学生每天有免费额度
  └─ 彭总的 MAIR 资料汇总  飞书多维表格，内容全但更新偏慢
CIE6004/                   计算机视觉课程资料（按周整理；大文件见 Release）
AIR5058/                   具身智能：讲义 + 两个仿真 lab 的代码、报告与演示
DDA5001-DAI/              机器学习：Week 1–12 讲义、Tutorial、五次作业与项目
DDA5001-LiXiao/           机器学习（LiXiao 班）：讲义、作业、项目、复习手册；Tutorial 录屏见 Release
CSC5041/                 数据库导论：22 份课件/教程、两次作业与课程项目包
AIR5011/                 深度学习：Topic 1–10 讲义、Tutorial、作业与期末项目；复习手册 + 2025 样卷
CSC5051/                 自然语言处理：Lecture、作业与 Final Project 资料
```

## 选课攻略（个人向）

> 下面是个人体验与同学之间的说法，**仅供参考**；每学期的考核方式都可能变，以当年的教学安排与老师通知为准。

- **CIE6004 图像处理与计算机视觉**：以前不考试，26 级新加了占 40 分的考试。老师说不点名，但会在课上**随机两次**透露考试题和范围，所以课还是要去。
- **HCI 人机交互**：没有作业也没有考试，比较适合拿来凑学分；代价是上课时间在早上，而且「导图」那类事情比较多。
- **CSC5001 算法设计与分析**：老师一开始讲得比较抽象，说过「点名不算学分」，但后来还是签了好几次到（大概是投诉太多）。期中考试题和复习题基本一模一样；整体讲课一般，建议主要靠自学——LeetCode 加 PPT，考试题基本和 PPT 一致。Tutorial 可去可不去，练习题基本都是 LeetCode 上的原题，助教也多是照着念。
- **CSC5041 数据库导论**：选过的人说挺水，本人没选，有待考察。
- **DDA5001 机器学习**：据说 25 级出得很难，考试前会发一份样卷，务必做。开头几次课不太重要、内容也基本是数学。lixiao 老师人很好。
- **AIR5023 机器人数学基础**：本质是一门大线代课。老师人挺好，期末开卷，考核是三次作业加一个小组展示项目——有人做运动控制，做 VLA 的小组基本都围绕 π0.5 展开。想水过去不难，但只靠看 PPT 会比较吃力；据说 25 级期末直接出的作业题。老师不点名，课上还说「看 PPT 就懂了」。
- **AIR5058 具身智能**：VLA 部分讲得很少，整体可能更偏机械；选之前建议先翻一下考试题再决定。老师人很好、非常好说话。
- **CSC5051 自然语言处理**：事儿少、好过；但有随机签到加分，最好还是去上课。

## 常用

- [CUHKSZ SDS 作业报告模板](https://github.com/Charliechen0829/CUHKSZ_SDS_Report_Template) —— 数据科学学院 LaTeX 报告模板（`main.tex` + `cuhksz-sds.sty`，含示例 PDF 与打包 zip），作业/项目报告可直接套用。

## 说明

- 仅个人学习整理，课件版权归授课教师与学校所有。
- 目录与文件命名尽量与课程一致，方便检索。
- 「0.资料」里的在线资源（港中深 AI 平台、彭总 MAIR 汇总）在 [0.资料/README](0.资料/README.md) 里有详细说明。
- 可复用的技能（邮件整理、课件下载）在 [0.资料/Skill/](0.资料/Skill/README.md)，装到 `~/.dsh/skills/` 即可使用。

## 参与整理

- 发起、选题与校对：**Yuxuan-Leo**
- 结构化整理、索引与文字校对：[![DeepSeek](https://img.shields.io/badge/DeepSeek-Harness-4D6BFE?logo=deepseek&logoColor=white)](https://www.deepseek.com/)（DeepSeek Harness 智能体）

> 课程内容、课件与作业版权归授课教师与学校所有，这里只做访问方式的整理。

## DDA5001-LiXiao（机器学习 · 李肖老师班）
- `Content/` 讲义、作业、期末项目与其它材料
- `Information/` 课程信息
- `Tutorial Recordings/` 三次 Tutorial 录屏（Tutorial 1 分卷，见目录内 README）
- `复习资料/机器学习期末复习手册.pdf`：某匿名大佬整理，**未经允许禁止外传**

> 另见 `DDA5001-DAI/`（同课程另一班）与根目录 `README.md` 的选课说明。




