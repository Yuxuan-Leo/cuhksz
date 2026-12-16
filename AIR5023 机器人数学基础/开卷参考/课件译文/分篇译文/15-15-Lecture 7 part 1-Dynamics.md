## 第 1 页

### 第 7 讲：动力学（Lecture 7: Dynamics）

Xiaoqiang JI

## 第 2 页

1 机器人动力学（Robot Dynamics）

2 刚体动力学（Dynamics of Rigid Bodies）

## 第 3 页

### 运动学与动力学（Kinematics and Dynamics）

**定义**

运动学（Kinematics）：力学中研究物体运动的分支，不涉及引起该运动的力。

- 即"运动的几何"，用各连杆（link）的刚体变换来描述
- 例如：末端执行器（end-effector，例如夹爪）相对机械臂（manipulator）的基座位于何处？末端指针指向哪个方向？

**定义**

动力学（Dynamics）：力学中研究物体在力的作用下的运动的分支。

- 动力学运动方程（equation of motion）给出作用在机器人机构上的驱动力与接触力，同由此产生的加速度与运动轨迹之间的关系。

## 第 4 页

### 在力域中重新审视雅可比矩阵（Revisiting Jacobian in the Force Domain）

虚功原理（principle of virtual work）：

笛卡尔空间中做的功 = 关节空间中做的功

$$F \cdot \delta\chi = \tau \cdot \delta q$$

其中，

- $F$ 是作用在末端执行器上的 $6 \times 1$ 力—力矩向量
- $\delta\chi$ 是末端执行器的 $6 \times 1$ 无穷小笛卡尔位移
- $\tau$ 是关节处力矩构成的 $6 \times 1$ 向量
- $\delta q$ 是无穷小关节位移构成的 $6 \times 1$ 向量

## 第 5 页

### 重新审视雅可比矩阵（续）（Revisiting Jacobian - Cont'd）

把点积改写为：

$$F^T \delta\chi = \tau^T \delta q$$

回顾雅可比矩阵（Jacobian）：

$$\delta\chi = J\,\delta q$$

于是，

$$F^T J\,\delta\theta = \tau^T \delta q$$

该式必须对任意的 $\delta q$ 都成立，因此：

$$F^T J = \tau^T$$

对两边取转置，得到：

$$\tau = J^T F$$

## 第 6 页

### 重新审视雅可比矩阵（续）（Revisiting Jacobian - Cont'd）

$$\tau = J^T F$$

**Remark（注记）**

- 雅可比矩阵的转置把作用在手部的笛卡尔力映射为等价的关节力矩。
- 使我们能够在不计算任何逆运动学函数的情况下，把一个笛卡尔量转换为关节空间量。
- 延伸阅读：可查阅"转置雅可比矩阵作为逆运动学问题之解"的相关内容。

## 第 7 页

### 动力学中要解决的问题（Problems to Solve in Dynamics）

- 计算在一组关节力矩或外力的作用下机器人将如何运动。
  - 给定力矩向量或力向量，计算机械臂由此产生的运动；
  - 与正运动学（forward kinematics）类似；
  - 对机器人仿真（simulation）有用。
- 计算为使机器人到达期望的/给定的轨迹（trajectory）点所需的关节力矩或外力。
  - 与逆运动学（inverse kinematics）类似；
  - 对机器人控制（control）有用。

## 第 8 页

### 动力学不只涉及机械臂（Dynamics Involves more than Manipulators）

- 空间机器人（玉兔）
- 移动机器人（ASCENTO）
- 飞行机器人（canfly）
- 微型机器人（helical）

（图：本页为四幅机器人照片，分别展示空间机器人"玉兔"、移动机器人"ASCENTO"、飞行机器人"canfly"与螺旋式微型机器人"helical"，用来说明动力学建模的对象并不限于机械臂。）

## 第 9 页

### 数学工具（Mathematical Tools）

建立动力学模型的数学工具（Mathematical Tools for Dynamics Formulation）：

- 牛顿—欧拉方程（Newton-Euler equations）
  - 牛顿方程（平动）
  - 欧拉方程（转动）
- 拉格朗日方程（Lagrangian equations）
  - 从能量的角度建立动力学模型

两种工具都会给出相同的结果（即动力学方程）。

## 第 10 页

1 机器人动力学（Robot Dynamics）

2 刚体动力学（Dynamics of Rigid Bodies）

## 第 11 页

### 描述运动——位置向量的微分（Describing Motion - Differentiation of Position Vectors）

向量 $Q$ 相对坐标系（frame）$\{B\}$ 的导数：

$${}^B V_Q = {}^B\dot{Q} = \lim_{\Delta t \to 0} \frac{{}^B Q(t + \Delta t) - {}^B Q(t)}{\Delta t}$$

必须明确指出是在哪个坐标系中对向量求导。

当用坐标系 $\{A\}$ 来表述时：

$${}^A V_Q = \frac{{}^A d}{dt}\left({}^B Q\right)$$

为简便起见，我们通常直接写成并使用右侧的记号：

$${}^A V_Q = {}^A R_B\,{}^B V_Q$$

## 第 12 页

### 仅有线速度的情形（Linear Velocity Alone）

坐标系 $\{B\}$ 相对坐标系 $\{A\}$ 以速度 ${}^A V_{BORG}$ 平动。

假设姿态 ${}^A R_B$ 不随时间变化，则

$${}^A V_Q = {}^A V_{BORG} + {}^A R_B\,{}^B V_Q$$

## 第 13 页

### 描述运动——仅有角速度向量的情形（Describing Motion - Angular Velocity Vector Alone）

- 角速度向量（angular velocity vector）$\Omega$ 是一个向量。
- ${}^A\Omega_B$ 的方向表示 $\{B\}$ 相对 $\{A\}$ 的瞬时转轴；
- ${}^A\Omega_B$ 的大小表示转动的速率。

坐标系 $\{B\}$ 相对坐标系 $\{A\}$ 以角速度 ${}^A\Omega_B$ 转动。

## 第 14 页

### 转动速度（Rotation Velocity）

- 只考虑转动：固定在坐标系 $\{B\}$ 中的向量 ${}^B Q$，相对坐标系 $\{A\}$ 以角速度 ${}^A\Omega_B$ 转动。
- 在坐标系 $\{B\}$ 内观察，${}^B V_Q = 0$。
- 从 $\{A\}$ 观察时，向量随时间如何变化？换句话说，${}^A V_Q$ 是什么？

## 第 15 页

### 从坐标系 {A} 观察的转动速度（Rotation Velocity Viewed from Frame {A}）

（图：本页为示意图，画出固定于坐标系 {B} 的向量随 {B} 相对 {A} 转动的情形，说明从 {A} 观察时该向量的时间变化率与角速度、位置向量之间的叉积关系。）

## 第 16 页

### 转动速度（续）（Rotation Velocity - Cont'd）

从坐标系 $\{A\}$ 观察：

1. ${}^A Q$ 的微分变化必须同时垂直于 ${}^A\Omega_B$ 和 ${}^A Q$。
2. 该微分变化的量值为

$$|\Delta Q| = \left(|{}^A Q|\sin\theta\right)\left(|{}^A\Omega_B|\Delta t\right)$$

因此，我们得到叉积形式：

$${}^A V_Q = {}^A\Omega_B \times {}^A Q$$

## 第 17 页

### 转动速度（续）——一般情形（Rotation Velocity - Cont'd General Case）

现在考虑更一般的情形：向量 $Q$ 相对坐标系 $\{B\}$ 也在变化，不再是固定的，于是还要再加一项：

$${}^A V_Q = {}^A{}_B V_Q + {}^A\Omega_B \times {}^A Q$$

把它改写为：

$${}^A V_Q = {}^A R_B\,{}^B V_Q + {}^A\Omega_B \times {}^A R_B\,{}^B Q$$

再进一步考虑更一般的情形：原点之间也在平动（不重合）：

$${}^A V_Q = {}^A V_{BORG} + {}^A R_B\,{}^B V_Q + {}^A\Omega_B \times {}^A R_B\,{}^B Q$$

↑ 这是从静止坐标系观察运动坐标系中向量之导数的最终结果……

## 第 18 页

### 对角速度的另一种理解（Another Understanding of Angular Velocity）

我们的旋转矩阵（rotation matrix）$R$ 是正交矩阵（orthogonal matrix），因此：

$$R R^T = I_{3 \times 3}$$

求导得到：

$$\dot{R}R^T + R\dot{R}^T = 0_{3 \times 3}$$

它也可以写成：

$$\dot{R}R^T + \left(\dot{R}R^T\right)^T = 0_{3 \times 3}$$

定义

$$S = \dot{R}R^T$$

则

$$S + S^T = 0_{3 \times 3}$$

$S$ 是一个反对称矩阵（skew-symmetric matrix），并且 $S = \dot{R}R^{-1}$。

## 第 19 页

### 对角速度的另一种理解（续）（Another Understanding of Angular Velocity - Cont'd）

现在考虑一个固定在坐标系 $\{B\}$ 中的向量 ${}^B P$，它在坐标系 $\{A\}$ 中的描述是：

$${}^A P = {}^A R_B\,{}^B P$$

如果坐标系 $\{B\}$ 在转动（即导数 ${}^A\dot{R}_B$ 非零），那么即使 ${}^B P$ 是常量，${}^A P$ 也会变化；也就是说

$${}^A\dot{P} = {}^A\dot{R}_B\,{}^B P$$

或者用速度的记号写成：

$${}^A V_P = {}^A\dot{R}_B\,{}^B P$$

## 第 20 页

### 对角速度的另一种理解（续）（Another Understanding of Angular Velocity - Cont'd）

把 ${}^B P$ 代入，改写 ${}^A V_P = {}^A\dot{R}_B\,{}^B P$：

$${}^A V_P = {}^A\dot{R}_B\,{}^A R_B^{-1}\,{}^A P$$

最终得到：${}^A V_P = {}^A S_B\,{}^A P$

这个反对称矩阵 $S$ 称为角速度矩阵（angular velocity matrix）。

## 第 21 页

### 对角速度的另一种理解（续）（Another Understanding of Angular Velocity - Cont'd）

如果我们把反对称矩阵 $S$ 中的元素取作

$$S = \begin{bmatrix} 0 & -\Omega_x & \Omega_y \\ \Omega_x & 0 & -\Omega_x \\ -\Omega_y & \Omega_x & 0 \end{bmatrix}$$

并定义 $3 \times 1$ 列向量

$$\Omega = \begin{bmatrix} \Omega_x \\ \Omega_y \\ \Omega_z \end{bmatrix}$$

那么显然，对任意向量 $P$，都有：

$$S P = \Omega \times P$$

最后，就回到了第 16 页上的叉积形式：

$${}^A V_P = {}^A\Omega_B \times {}^A P \ldots$$

## 第 22 页

### 从速度到加速度（From Velocity to Acceleration）

在任意瞬时，线速度向量与角速度向量都有导数，它们分别称为线加速度（linear acceleration）${}^B\dot{V}_Q$ 与角加速度（angular acceleration）${}^A\dot{\Omega}_B$。

$${}^B\dot{V}_Q = \frac{{}^B d}{dt}\left({}^B V_Q\right) = \lim_{\Delta t \to 0} \frac{{}^B V_Q(t + \Delta t) - {}^B V_Q(t)}{\Delta t}$$

$${}^A\dot{\Omega}_B = \frac{{}^A d}{dt}\left({}^A\Omega_B\right) = \lim_{\Delta t \to 0} \frac{{}^A\Omega_B(t + \Delta t) - {}^A\Omega_B(t)}{\Delta t}$$

## 第 23 页

### 线加速度（Linear Acceleration）

先考虑原点重合的情形：

$${}^A V_Q = {}^A R_B\,{}^B V_Q + {}^A\Omega_B \times {}^A R_B\,{}^B Q$$

求导得到，

$${}^A\dot{V}_Q = \frac{d}{dt}\left({}^A R_B\,{}^B V_Q\right) + {}^A\dot{\Omega}_B \times {}^A R_B\,{}^B Q + {}^A\Omega_B \times \frac{d}{dt}\left({}^A R_B\,{}^B Q\right)$$

因为原点重合，我们可以把第一个式子改写为：

$${}^A V_Q = \frac{d}{dt}\left({}^A Q\right) = \frac{d}{dt}\left({}^A R_B\,{}^B Q\right) = {}^A R_B\,{}^B V_Q + {}^A\Omega_B \times {}^A R_B\,{}^B Q$$

## 第 24 页

### 线加速度（续）（Linear Acceleration - Cont'd）

把它代入上面的求导式中，得到：

$${}^A\dot{V}_Q = {}^A R_B\,{}^B\dot{V}_Q + 2\,{}^A\Omega_B \times {}^A R_B\,{}^B V_Q + {}^A\dot{\Omega}_B \times {}^A R_B\,{}^B Q + {}^A\Omega_B \times \left({}^A\Omega_B \times {}^A R_B\,{}^B Q\right)$$

一般形式：推广到原点不重合的情形，我们再增加一项，最终得到坐标系 $\{B\}$ 原点的线加速度：

$${}^A\dot{V}_Q = {}^A\dot{V}_{BORG} + {}^A R_B\,{}^B\dot{V}_Q + 2\,{}^A\Omega_B \times {}^A R_B\,{}^B V_Q + {}^A\dot{\Omega}_B \times {}^A R_B\,{}^B Q + {}^A\Omega_B \times \left({}^A\Omega_B \times {}^A R_B\,{}^B Q\right)$$

## 第 25 页

### 线加速度（续）（Linear Acceleration - Cont'd）

一个特殊情况是 ${}^B Q$ 保持不变，即

$${}^B V_Q = {}^B\dot{V}_Q = 0$$

最终形式简化为

$${}^A\dot{V}_Q = {}^A\dot{V}_{BORG} + {}^A\Omega_B \times \left({}^A\Omega_B \times {}^A R_B\,{}^B Q\right) + {}^A\dot{\Omega}_B \times {}^A R_B\,{}^B Q$$

**Remark（注记）**

- 简化形式用于计算具有转动关节（revolute joint）的机械臂的线加速度。
- 当还存在移动关节（prismatic joint）时，则要使用一般形式。

## 第 26 页

### 角加速度（Angular Acceleration）

考虑这样的情形：$\{B\}$ 相对 $\{A\}$ 以 ${}^A\Omega_B$ 转动，同时 $\{C\}$ 相对 $\{B\}$ 以 ${}^B\Omega_C$ 转动。

为计算 ${}^A\Omega_C$，我们在坐标系 $\{A\}$ 中把向量相加：

$${}^A\Omega_C = {}^A\Omega_B + {}^A R_B\,{}^B\Omega_C$$

求导得到：

$${}^A\dot{\Omega}_C = {}^A\dot{\Omega}_B + \frac{d}{dt}\left({}^A R_B\,{}^B\Omega_C\right)$$

最终形式：

$${}^A\dot{\Omega}_C = {}^A\dot{\Omega}_B + {}^A R_B\,{}^B\dot{\Omega}_C + {}^A\Omega_B \times {}^A R_B\,{}^B\Omega_C$$
