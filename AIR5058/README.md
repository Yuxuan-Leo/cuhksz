# AIR5058 · Embodied Artificial Intelligence（具身智能）

香港中文大学（深圳）2026 秋季「具身智能」课程资料整理。

## 内容

```
AIR5058/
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
└─ Assignments/              与 Blackboard 上的作业结构一致
   ├─ 仿真1/
   │  ├─ Assignment1.pdf     第一次作业说明
   │  └─ air5058-lab1-racing/  Simulation 1：车辆竞速 RL
   ├─ 仿真2/
   │  ├─ air5058-lab2-findingCube/  Simulation 2：UR5e + Robotiq 抓取
   │  └─ AIR5058_submission/        仿真 2 交付材料（报告、demo、交付说明、SHA256）
   └─ 项目/
      └─ Project5058.pdf     Final Project 说明
```

两个 lab 目录都是可直接跑的训练代码：`racing/`、`simulation/` 是环境，`baseline/` 是示例策略，`my_policy/` 与 `runs/` 是提交版策略与权重，`report.pdf` 为实验报告，`demo.mp4` 是运行演示；`lab2-findingCube/assets/` 里带 UR5e 与 Robotiq 2F85 夹爪的 mesh（obj/stl），可直接在 MuJoCo 里加载。

`仿真2/AIR5058_submission/` 是 Blackboard 提交区里的那份交付包，`demo.mp4` 与 `air5058-lab2-findingCube/demo.mp4` 是同一个文件，仓库里只保留后者，避免重复占空间。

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
- 为控制仓库体积，`Assignments/` 下未收录 Final Project 提交包（原始压缩包约 543 MB，超过 GitHub 单文件 100 MB 限制）、`提交/` 与 `AIR5058_submission/` 里的 zip 归档（内容与解压后的目录重复），以及 `__pycache__`。
- 同一份讲义上传过多个版本（文件名带 (1)/(2)/(3) 的），已按页数保留最完整的一版，删掉重复文件。
- 期中考试的考场名单（PDF）属于个人信息，未放入仓库。
