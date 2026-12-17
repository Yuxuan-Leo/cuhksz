# AIR5058 · Embodied Artificial Intelligence（具身智能）

香港中文大学（深圳）2026 秋季「具身智能」课程资料整理。

## 内容

```
AIR5058 具身智能/
├─ Content/                  课堂讲义
│  ├─ Course Outline.pdf
│  ├─ Lec1 - Intro.pdf
│  ├─ Lec2 - System Components of A Robot.pdf
│  ├─ Lec3 - Robot Kinematics.pdf
│  ├─ Lec4 - Model-Based Autonomy2.pdf
│  ├─ Lec5 - AI in Robots.pdf
│  ├─ Lec6 - Learning-Based Autonomy.pdf
│  ├─ Lec7 - Large Models For Autonomy.pdf
│  └─ AIR5058_Assignment1_Solutions.pdf
├─ 期中/
│  └─ 具身期中回忆.pdf     期中四题回忆版（坐标变换 / 位姿变换 / 视觉与运动学 / RRR 机械臂 D-H 与雅可比）
└─ Assignments/              与 Blackboard 上的作业结构一致
   ├─ 仿真1/
   │  ├─ Assignment1.pdf     第一次作业说明
   │  └─ air5058-lab1-racing/  Simulation 1：车辆竞速 RL
   ├─ 仿真2/
   │  ├─ air5058-lab2-findingCube/
   │  │  ├─ student/             Simulation 2 源码：UR5e + Robotiq 抓取（环境、策略、mesh、报告、demo）
   │  │  └─ AIR5058-Simulation2-submission.zip  提交包（25 MB）
   │  └─ AIR5058_submission/     仿真 2 交付材料（报告、交付说明、SHA256）
   └─ 项目/
      ├─ Project5058.pdf     Final Project 说明
      ├─ AIR5058_Final_.zip  Final 提交包（78 MB，已剔除嵌套的 .git 对象）
      └─ AIR5058_Final_/     原始提交目录（report / video / tmp；code/5058.zip 518 MB 在 Release）
```

两个 lab 目录都是可直接跑的训练代码：`racing/`、`simulation/` 是环境，`baseline/` 是示例策略，`my_policy/` 与 `runs/` 是提交版策略与权重，`report.pdf` 为实验报告，`demo.mp4` 是运行演示；`student/assets/` 里带 UR5e 与 Robotiq 2F85 夹爪的 mesh（obj/stl），可直接在 MuJoCo 里加载。

仿真 2 按课程最新结构整理：`air5058-lab2-findingCube/student/` 是可运行的整套代码，同级的 `AIR5058-Simulation2-submission.zip` 是 Blackboard 提交包原件，`AIR5058_submission/` 存放解压出来的报告与交付说明。

## 期中复习

`期中/具身期中回忆.pdf` 是考后按手写笔记与试题截图整理的回忆版，四道题：

1. 坐标变换：绕轴旋转与齐次变换链
2. 位姿变换：末端执行器相对运动
3. 视觉与运动学：2 自由度平面臂 + 相机相对位姿
4. 机器人运动学：RRR 机械臂的 D-H 参数、E 点坐标、3×3 雅可比与奇异构型

## 课程脉络（按讲义顺序）

1. 课程介绍与具身智能问题定义
2. 机器人的系统组成（感知、执行、控制）
3. 机器人运动学
4. 基于模型的自主体（model-based autonomy）
5. AI in Robots
6. 基于学习的自主体（learning-based autonomy）
7. 大模型驱动的自主体（large models for autonomy）

## 说明

- 讲义、作业与答案版权归授课教师与学校所有，这里只做个人学习备份，请勿外传或商用。
- Final Project 提交包原样是 543 MB（内层 `code/5058.zip` 里 474 MB 是 vendored 依赖的 `.git` 对象），剔除 `.git` / `__pycache__` 后重新打包为 78 MB 的 `项目/AIR5058_Final_.zip`，内容未改动。
- `项目/AIR5058_Final_/` 是原始提交目录（`report/`、`video/`、`tmp/`）；其中 `code/5058.zip`（518 MB）超过 GitHub 单文件限制，放在 Release `air5058-final-large-files`，下载后应放回 `code/5058.zip`，详见该目录 README。
- `提交/` 与 `AIR5058_submission/` 里的 zip 归档未收录（解压后的目录已在仓库里），`__pycache__` 也已排除。
- 同一份讲义上传过多个版本（文件名带 (1)/(2)/(3)/(4) 的），已按页数保留最完整的一版：Lec5 35 页、Lec6 24 页、Lec7 46 页。
- 期中考试的考场名单（PDF）属于个人信息，未放入仓库。
