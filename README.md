# cuhksz

香港中文大学（深圳）26 级课程资料与 PPT 整理。

## 结构

```
0.资料/                    通用资料与工具
  ├─ Skill/                可复用的 AI agent 技能（DSH skill）
  │   ├─ cuhksz-mail-triage/  学校 Outlook 收件箱自动分桶（Graph + 设备码登录）
  │   └─ bb-download/         Blackboard 课程全量归档与校验（指向上游 BradleyMao2/bb-download）
  ├─ PPT模板/              港中深紫金配色的 Beamer 幻灯片模板（含预览 PDF）
  ├─ 港中深 AI 平台        ai.cuhk.edu.cn/chat，学生每天有免费额度
  └─ 彭总的 MAIR 资料汇总  飞书多维表格，内容全但更新偏慢
CIE6004/                   计算机视觉课程资料（按周整理）
AIR5058/                   具身智能：讲义 + 两个仿真 lab 的代码、报告与演示
DDA5001-DAI/               机器学习：Week 1–12 讲义、Tutorial、五次作业与项目
CSC5041/                   数据库导论：22 份课件/教程、两次作业与课程项目包（资料由「大魔王」分享）
```

## 常用

- [CUHKSZ SDS 作业报告模板](https://github.com/Charliechen0829/CUHKSZ_SDS_Report_Template) —— 数据科学学院 LaTeX 报告模板（`main.tex` + `cuhksz-sds.sty`，含示例 PDF 与打包 zip），作业/项目报告可直接套用。

## 说明

- 仅个人学习整理，课件版权归授课教师与学校所有。
- 目录与文件命名尽量与课程一致，方便检索。
- 「0.资料」里的在线资源（港中深 AI 平台、彭总 MAIR 汇总）在 [0.资料/README](0.资料/README.md) 里有详细说明。
- 可复用的技能（邮件整理、课件下载）在 [0.资料/Skill/](0.资料/Skill/README.md)，装到 `~/.dsh/skills/` 即可使用。
