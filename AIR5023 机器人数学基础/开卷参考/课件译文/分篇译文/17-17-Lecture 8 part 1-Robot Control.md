## 第 1 页
### 第 8 讲：机器人控制（Lecture 8: Robot Control）

Xiaoqiang JI

## 第 2 页
### 目录

1 机器人控制（Robot Control）
2 示例：视觉伺服控制（Visual Servo Control）
3 示例：PID 控制（PID Control）

## 第 3 页
### 机器人控制（Robot Control）

控制任务（control task）：使机器人执行期望的行为，包括

- 期望的位置；
- 期望的姿态（orientation）；
- 期望的速度、加速度；
- 期望的轨迹（trajectory）；
- 期望的力；
- ……

## 第 4 页
### 规划与控制（Planning vs Control）

- 规划（planning）：给出一条指令——期望的行为是什么？
- 控制（control）：执行该指令——在物理上实现并达到期望的行为。

## 第 5 页
### 控制理论中的研究课题（Topics in Control Theory）

（图：一幅思维导图式的框图，把控制系统研究的两大课题——控制系统的分析与控制系统的综合——及其下属条目用连线组织起来。）

- 控制系统研究的两大课题
- 控制系统的分析
- 控制系统的综合
- 状态空间描述
- 控制系统的设计
- 反馈的思想
- 系统响应分析
- 系统结构分析
- 状态反馈
- 输出反馈
- 动态补偿
- 观测器设计
- 能控性
- 能观性
- 解耦设计
- 稳定性
- ……

## 第 6 页
### 控制理论与机器人控制（Control Theory vs Robot Control）

（图：一幅对比示意图，把「控制理论」（control theory）与「机器人控制」（robot control）两个概念并列对照。）

- control theory：控制理论
- robot control：机器人控制

## 第 7 页
### 控制所需的数学工具（Mathematical Tools for Control）

数学工具：

- 矩阵（matrix）
- 线性矩阵不等式（Linear Matrix Inequality, LMI）——延伸阅读
- 微分方程（differential equation）
- 拉普拉斯变换（Laplace transform）
- Z 变换（Z-Transform，用于离散时间控制）——延伸阅读

按分析方法划分：

- （复）频域（(complex) frequency domain）——古典控制理论（classical control theory）
- 时域（time domain）——现代控制理论（modern control theory）

## 第 8 页
### 控制所需的数学工具（续）（Mathematical Tools for Control - Cont'd）

线性与非线性：

定义

线性控制系统（linear control system）：当所研究的系统可以用线性微分方程进行数学建模时。

定义

非线性控制系统（non-linear control system）：当所研究的系统用非线性微分方程建模时。

非线性控制系统通常会被线性化，以便进行控制器设计。

## 第 9 页
### 开环控制与闭环控制（Open-Loop Control vs. Closed-Loop Control）

开环控制（open-loop control，无反馈（feedback））：

闭环控制（closed-loop control，有反馈）：

（图：两幅控制框图的对比——开环控制没有从输出回到输入的反馈回路，闭环控制则含有反馈回路。）

## 第 10 页
### 控制的数学本质（The Mathematical Nature of Control）

1 首先用微分方程描述系统动力学（differential equation）（建模过程（modelling process））；

2 设计一个控制器，以修正或改变系统的动态行为；

3 从而使得：误差（error）按照我们的期望收敛；

4 最终，系统按照我们的期望运行。

## 第 12 页
### 示例：视觉伺服控制（Example: Visual Servo Control）

视觉伺服控制（visual servo control）：在伺服回路（servo loop）中使用计算机视觉（computer vision）数据来控制机器人的运动。

参考文献（references）（也已上传至 BB，可随意将它们用作你的期末项目（term project））：

1 S. Hutchinson, G. Hager, and P. Corke, "A Tutorial on Visual Servo Control," IEEE Trans. Robot. Autom., vol. 12, no. 5, pp. 651–670, 1996.

2 F. Chaumette and S. Hutchinson, "Visual servo control. I. Basic approaches," IEEE Robot. Autom. Mag., vol. 13, no. 4, pp. 82–90, 2006.

3 F. Chaumette and S. Hutchinson, "Visual servo control. II. Advanced approaches," IEEE Robot. Autom. Mag., vol. 14, no. 1, pp. 109–118, 2007..

## 第 13 页
### 数学问题的表述（Formulation of the Mathematical Problem）

控制的目标是设计一个控制律（control law），使误差 $e(t)$ 最小：

$$e(t) = s(t) - s^{*}$$

其中：

- $s^{*}$：特征的期望值；
- $s(t)$：图像特征（image features），通常由图像测量（image measurements）、相机内参（camera intrinsic parameters）和/或物体的三维模型计算得到。

为简化起见，考虑：

- 固定的目标位姿（goal pose），以及静止不动的目标（即 $s^{*}$ 为常数）；
- 相机安装在 6 自由度（degree of freedom）机械臂（manipulator）的末端执行器（end-effector）上。

## 第 14 页
### 一个简单的解决方案：速度控制器（A Simple Solution: Velocity Controller）

假设我们知道 $\dot{s}$ 与 $v_c$ 之间的关系：

$$\dot{s} = L v_c$$

其中

- $L$ 是特征雅可比矩阵（feature Jacobian matrix）；
- $v_c$ 是相机的空间速度（spatial velocity）。

于是可以得到相机速度与误差随时间变化之间的关系：

$$\dot{e} = L v_c$$

假设误差按指数形式解耦衰减 $\dot{e} = -\lambda e$，便得到一个比例控制律（proportional control law）：

$$v_c = -\lambda L^{-1} e$$

……

## 第 15 页
### 备注（Memos）

- 验证微分方程 $\dot{e} = -\lambda e$ 的解。
- 现实中更常使用 $L$ 的摩尔-彭若斯伪逆（Moore-Penrose pseudo-inverse）。
- 用什么方法近似 $L$ 和 $L^{+}$？

## 第 17 页
### 二阶线性系统的示例模型（Example Model of a Second-Order Linear System）

已知量：

- $m$：滑块的质量（mass）
- $k$：弹簧的刚度（stiffness）
- $b$：摩擦系数（coefficient of friction）

因此，系统动力学模型为：

$$m\ddot{x} + b\dot{x} + kx = 0$$

……

## 第 18 页
### 开环行为（Open-Loop Behavior）

系统动力学模型：

$$m\ddot{x} + b\dot{x} + kx = 0$$

特征方程（characteristic equation）：

$$ms^{2} + bs + k = 0$$

根（也称为极点（poles））：

$$s_1 = -\frac{b}{2m} + \frac{\sqrt{b^{2} - 4mk}}{2m}$$

$$s_2 = -\frac{b}{2m} - \frac{\sqrt{b^{2} - 4mk}}{2m}$$

## 第 19 页
### 开环行为——三种情形：过阻尼（Open-Loop Behavior - Three Cases: Overdamped）

1. 过阻尼（overdamped）：当 $b^{2} > 4mk$ 时。

摩擦占主导，结果是迟缓的行为。

## 第 20 页
### 开环行为——三种情形：欠阻尼（Open-Loop Behavior - Three Cases: Underdamped）

2. 欠阻尼（underdamped）：当 $b^{2} < 4mk$ 时。

刚度占主导，结果是振荡的行为。

## 第 21 页
### 开环行为——三种情形：临界阻尼（Open-Loop Behavior - Three Cases: Critically Damped）

3. 临界阻尼（critically damped）：当 $b^{2} = 4mk$ 时。

摩擦与刚度达到「平衡」，给出可能的最快的无振荡响应。

## 第 22 页
### 数值示例（Numerical Examples）

滑块初始处于静止状态，并从位置 $x = -1$ 处释放。

- $m = 1$、$b = 5$、$k = 6$，则系统在 $t \ge 0$ 时的运动为：

$$x(t) = -3e^{-2t} + 2e^{-3t}$$

- $m = 1$、$b = 1$、$k = 1$，则系统在 $t \ge 0$ 时的运动为：

$$x(t) = \frac{2\sqrt{3}}{3} e^{-t/2} \cos\left(\frac{\sqrt{3}}{2} t + 120^{\circ}\right)$$

- $m = 1$、$b = 4$、$k = 4$，则系统在 $t \ge 0$ 时的运动为：

$$x(t) = (-1 - 2t) e^{-2t}$$

## 第 23 页
### 闭环控制（Closed-Loop Control）

现在我们用一个传感器（sensor）测量 $x$，并用一个执行器（actuator）对滑块施加力 $f$。

动力学变为：

$$m\ddot{x} + b\dot{x} + kx = f$$

## 第 24 页
### 控制律（Control Law）

控制器设计

提出一个控制律，它根据传感器反馈计算输出的力：

$$f = -k_p x - k_v \dot{x}$$

于是闭环系统的动力学为：

$$m\ddot{x} + b\dot{x} + kx = -k_p x - k_v \dot{x}$$

或者

$$m\ddot{x} + (b + k_v)\dot{x} + (k + k_p)x = 0$$

我们正是通过调节 $k_p$ 与 $k_d$ 来控制系统的！

## 第 25 页
### 控制框图（Control Diagram）

控制器构成一个闭环系统，其动力学可以通过改变我们的控制器增益（gain）$k_p$ 与 $k_v$ 来调整。

（图：闭环控制的方框图——被控对象与控制器连接成回路，控制器的增益 $k_p$、$k_v$ 决定整个闭环系统的动态特性。）

## 第 26 页
### 控制律分解（Control Law Partitioning）

作为为该系统设计控制律的另一种方式：

$$m\ddot{x} + b\dot{x} + kx = f$$

把控制器分解为两部分：

$$f = \alpha f' + \beta$$

其中

- $\alpha$、$\beta$ 利用关于系统参数（$m$、$b$、$k$）的先验知识（prior knowledge）
- $f'$ 专注于反馈，以改变系统的行为

取 $\alpha = m$ 与 $\beta = b\dot{x} + kx$，系统方程变为：

$$\ddot{x} = f'$$

## 第 27 页
### 控制律分解（Control Law Partitioning）

等效的框图，但这简化了我们的控制器设计！

（图：与上一页等效的控制框图，但把控制器拆成 $\alpha f' + \beta$ 的两部分结构，从而简化控制器设计。）

## 第 28 页
### 从控制单个位置到轨迹跟踪（From Control a Single Position to Trajectory Following）

现在我们的任务是控制滑块去跟踪一条轨迹 $x_d(t)$。

假设：

- 轨迹是光滑的（$\dot{x}_d$ 与 $\ddot{x}_d$ 均存在）；
- 在所有时刻 $t$ 都提供 $x_d$、$\dot{x}_d$ 与 $\ddot{x}_d$。

控制器设计

定义期望轨迹与实际轨迹之间的伺服误差（servo error）为 $e = x_d - x$。于是控制律设计为：

$$f' = \ddot{x}_d + k_v \dot{e} + k_p e$$

该控制器将导致

$$\ddot{e} + k_v \dot{e} + k_p e = 0$$

## 第 29 页
### 轨迹跟踪控制器（Trajectory Following Controller）

（图：轨迹跟踪控制器的框图，把期望轨迹 $x_d(t)$ 及其导数送入控制器，与实测位置相减得到伺服误差后生成控制输入。）

## 第 30 页
### 扰动抑制（Disturbance Rejection）

进一步考虑现实情形：我们的系统/被控对象（plant）受到外部扰动力（disturbance force）或噪声 $f_{dist}$ 的作用。

假设最简单的情形，即 $f_{dist}$ 为常数，则稳态（steady state，$\dot{e} = \ddot{e} = 0$）误差为：$e = f_{dist}/k_p$……

## 第 31 页
### 通过加入积分项消除稳态误差（Eliminating Steady-State Error by Adding Integral Term）

控制器设计

设计一个新的控制律：

$$f' = \ddot{x}_d + k_v \dot{e} + k_p e + k_i \int e \, dt$$

于是误差方程变为：

$$\ddot{e} + k_v \dot{e} + k_p e + k_i \int e \, dt = f_{dist}$$

因此，对于常值扰动 $f_{dist}$，误差变为：

$$\dddot{e} + k_v \ddot{e} + k_p \dot{e} + k_i e = \dot{f}_{dist} = 0$$

在稳态时，

$$e = 0$$

……

## 第 32 页
### PID 控制器（PID Controller）

控制器设计

著名的 PID（比例-积分-微分，Proportional-Integral-Derivative）控制器：

$$u = k_p e + k_i \int e \, dt + k_d \dot{e}$$

其中

- $k_p$：比例增益（proportional gain）
- $k_i$：积分增益（integral gain）
- $k_d$：微分增益（derivative gain）
