## 第 1 页
### 观测器（Observers）

## 第 2 页
### 目录（Outline）

- 可观性（Observability）
- 观测器（Observers）
- 龙伯格观测器（Luenberger observer）
- 分离原理（Separation principle）

参考教材（D&P）

Dullerud and Paganini, A Course in Robust Control Theory: A Convex Approach. Springer.

## 第 3 页
### 自治系统（Autonomous systems）

我们希望研究的最一般的线性动力系统形式是：

$$ \dot{x}(t) = A x(t) + B u(t), \quad x(0) = x_0, $$

$$ y(t) = C x(t) + D u(t). $$

它把输入信号 $u$ 映射为输出信号 $y$。

### 分析：自治系统

形如 $(A, 0, I, 0)$ 的系统：

$$ \dot{x}(t) = A x(t), \quad x(0) = x_0, $$

把一个初始条件 $x_0$ 映射为信号 $x$。

- 关注的特性：内部稳定性（internal stability）
- 分析手段：特征值、Lyapunov 方程、Lyapunov 函数、LMI

## 第 4 页
### 含输入的系统（Systems with inputs）

分析：操纵 $u$ 能使我们做什么？

$$ \dot{x}(t) = A x(t) + B u(t), \quad x(0) = 0, $$

把信号 $u$ 映射到 $x(T) = x_d$。

- 关注的特性：可达性、可控性（controllability）、可镇定性
- 分析手段：秩检验、可控性格拉姆（Gramian）矩阵、LMI

## 第 5 页
### 综合（Synthesis）

- 状态反馈控制：设计控制律 $u(t) = K x(t)$，使 $\dot{x}(t) = (A + BK) x(t)$ 内部稳定。
- 最小范数控制：设计控制律 $u(t)$，求解
$$ \min \|u\|_{L_2(-\infty, 0]} \quad \text{subject to } \Psi_c u = x_0 $$
- 线性二次型调节器：设计控制律 $u_0, u_1, \dots$，求解
$$ \min_{u_0, u_1, \dots, u_{T-1}} \sum_{k=0}^{T-1} \left( x_k^T Q x_k + u_k^T R u_k \right) + x_T^T Q_f x_T $$
$$ \text{s.t. } x_{k+1} = A x_k + B u_k, \quad k = 1, \dots $$

## 第 6 页
### 状态反馈（State feedback）

- 给定 $m$ 个输入，我们能否使闭环系统稳定？
- 控制器是一个静态增益 $F$，它作用在状态上。

$$ \dot{x} = A x + B u $$

复习（recap）

（图：状态反馈回路示意，输入 $u$ 经静态增益 $F$ 作用于状态 $x$。）

## 第 7 页
### 动机（Motivation）

如果无法测量状态，我们如何设计控制器？

如果我们测量 $y$，能否估计 $x$？

## 第 8 页
### 输出反馈控制（Output feedback control）

基于观测器的控制器结构。

- 我们如何设计这样一个控制器？
- 它能否使系统稳定？

（图：基于观测器的输出反馈控制器结构框图，由观测器给出状态估计、再以估计状态做反馈。）

## 第 9 页
### 可观性（Observability）

可观性可以看作可控性的对偶问题。

考虑一个无输入的系统：

$$ \dot{x}(t) = A x(t), \quad x(0) = x_0, $$

$$ y(t) = C x(t). $$

它的解只依赖于初始条件 $x_0$：

$$ y(t) = C e^{At} x_0, \quad t \ge 0. $$

**定义**

若通过观测某个时间区间上的 $y$ 能够确定 $x_0$，则称 $(C, A)$ 是可观的。

## 第 10 页
### 典型例子（Canonical example）

考虑一个 2 状态、单输出的系统 $(A, C)$：

$$ \begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = \begin{bmatrix} a_1 & 0 \\ a_2 & a_3 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}, \quad y = \begin{bmatrix} c & 0 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}. $$

## 第 11 页
### 典型例子（Canonical example）

考虑一个 2 状态、单输出的系统 $(A, C)$：

$$ \begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = \begin{bmatrix} a_1 & 0 \\ a_2 & a_3 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}, \quad y = \begin{bmatrix} c & 0 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}. $$

- $x_1(t) = e^{a_1 t} x_1(0)$，因此 $y(t) = c\, e^{a_1 t} x_1(0)$
- $x_2(0)$ 无法由 $y$ 推断出来 $\iff$ $(C, A)$ 不可观

我们的目标是给出一个判据，用来判定何时 $(C, A)$ 是可观的。

## 第 12 页
### 不可观测点（Unobservable points）

我们可以把这一想法扩展应用到状态空间中的点。

**定义**

若 $x(0) = x_0 \implies y(t) = 0$ 对所有 $t$ 成立，则称点 $x_0$ 是不可观测点。

- 如果状态空间中不包含不可观测点，那么该系统是可观的。

## 第 13 页
### 例子（Example）

考虑两个完全相同的水箱，在 $t = 0$ 时盛有等体积的水。

$$ y(t) = x_2(t) - x_1(t) = 0 \quad \text{对所有 } t. $$

任何形如 $x_0 = \begin{bmatrix} c \\ c \end{bmatrix}$ 的点都是不可观测点。

不可观测点已被找出 $\Rightarrow$ 该系统是不可观的。

## 第 14 页
### 可观性理论（Observability theory）

**定理**

以下命题等价：

- （1）系统 $(A, C)$ 是可观的。
- （2）系统 $(A^T, C^T)$ 是可控制的。

## 第 15 页
### 可观性理论（Observability theory）

**定理**

以下命题等价：

- （1）系统 $(A, C)$ 是可观的。
- （2）系统 $(A^T, C^T)$ 是可控制的。

**证明**　当

$$ Z = \begin{bmatrix} C^T & A^T C^T & \cdots & (A^T)^{n-1} C^T \end{bmatrix} $$

满秩时条件 2 成立，而这当且仅当 $Z^T$ 满秩。显然 $Z^T$ 就是可观性矩阵。$\square$

**推论（Consequences）**

- 我们不需要发展任何新的理论。
- 可控性的工具与判据可以直接改造使用。

## 第 16 页
### 可观性算子（Observability operator）

考虑自治系统

$$ \dot{x}(t) = A x(t), \quad y(t) = C x(t), \quad x(0) = x_0 \in \mathbb{C}^n. $$

假设 $A$ 是 Hurwitz 的。定义可观性算子

$$ \Psi_o : \mathbb{C}^n \longrightarrow L_2[0, \infty) $$

为

$$ x_0 \longmapsto \Psi_o x_0 = \begin{cases} C e^{At} x_0, & t \ge 0, \\ 0, & \text{otherwise}. \end{cases} $$

- 它定义了一个映射：$y = \Psi_o x_0$
- 可观性 $\iff$ $\mathrm{null}(\Psi_o) = 0$（与稳定性无关）
- $A$ 为 Hurwitz 保证 $y \in L_2[0, \infty)$；此时 $\Psi_o$ 是有界线性算子。
- 其伴随（adjoint）算子 $\Psi_o^* : L_2[0, \infty) \to \mathbb{C}^n$ 对每个 $z \in L_2[0, \infty)$ 为：
$$ \Psi_o^* z = \int_0^\infty e^{A^T \tau} C^T z(\tau) \, d\tau. $$

## 第 17 页
### 可观测性判据（Tests for observability）

定义可观性矩阵

$$ C_{CA} := \begin{bmatrix} C \\ CA \\ CA^2 \\ \vdots \\ CA^{n-1} \end{bmatrix}. $$

与可控性类似，以下等价条件判定 $(C, A)$ 是否可观：

- $\mathrm{rank}(C_{CA}) = n \iff \mathrm{range}(C_{CA}) = \mathbb{R}^n$
- $\mathrm{null}(\Psi_o) = 0$
- $\mathrm{range}(Y) = \mathbb{R}^n$，其中
$$ Y = \int_0^\infty \underbrace{e^{\tau A^T} C^T C e^{\tau A}}_{\Psi_o^* \Psi_o} \, d\tau. $$

## 第 18 页
### 一些直观（Some intuition）

- 与可控性的情形不同，我们并不真正去推导这一事实：
$$ \mathrm{null}(\Psi_o) = \mathrm{null}(C) \cap \mathrm{null}(CA) \cap \cdots \cap \mathrm{null}(CA^{n-1}) = \mathrm{null} \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{n-1} \end{bmatrix}. $$
- 它证明起来并不困难，但并不真正提供任何直观。
- 取而代之，我们考虑离散系统
$$ x_{k+1} = A x_k + B u_k, \quad y_k = C x_k + D u_k, $$
从 $k = 0$ 到 $k = t_f$。

## 第 19 页
### 离散时间输出方程（Discrete-time output equations）

写出 $y$ 的递推解：

$$ y_0 = C x_0 + D u_0, $$

$$ y_1 = CA x_0 + CB u_0 + D u_1, $$

$$ y_2 = CA^2 x_0 + CAB u_0 + CB u_1 + D u_2, $$

$$ y(t_f) = CA^{t_f} x_0 + CA^{t_f-1} B u_0 + \cdots + CB u_{t_f-1} + D u_{t_f}. $$

唯一的未知量是 $x_0$，因此可以组成方程组

$$ \begin{bmatrix} C \\ CA \\ CA^2 \\ \vdots \\ CA^{t_f} \end{bmatrix} x_0 = \begin{bmatrix} y_0 - D u_0 \\ y_1 - CB u_0 - D u_1 \\ y_2 - CAB u_0 - CB u_1 - D u_2 \\ \vdots \\ y_{t_f} - CA^{t_f-1} B u_0 - \cdots - CB u_{t_f-1} - D u_{t_f} \end{bmatrix}. $$

## 第 20 页
### 恢复初始状态（Recovering the initial state）

存在唯一的解 $x_0$，当且仅当系数矩阵

$$ \begin{bmatrix} C \\ CA \\ CA^2 \\ \vdots \\ CA^{t_f} \end{bmatrix} =: O_{t_f} $$

满秩。

Cayley–Hamilton 定理告诉我们：当 $t_f \ge n$ 时，$O_{t_f}$ 满秩当且仅当

$$ \begin{bmatrix} C \\ CA \\ CA^2 \\ \vdots \\ CA^{n-1} \end{bmatrix} =: C_{CA} $$

满秩。

为方便起见，把 $C_{CA}$ 重记为 $O$：若 $O x_0 = 0$，则 $x_0$ 是不可观测的。

## 第 21 页
### 可观性椭球集（Observability ellipsoid set）

产生输出 $y$ 且满足 $\|y\|_{L_2[0, \infty)} \le 1$ 的初始状态集合，由下式刻画：

$$ \mathcal{E}_o = \{ x \in \mathbb{C}^n \mid \|\Psi_o x\|_{L_2[0, \infty)}^2 \le 1 \} $$

$$ \Updownarrow $$

$$ \{ x \in \mathbb{C}^n \mid x^* Y x \le 1 \}. $$

- $\lambda_i$ 是 $Y$ 的特征值。
- 若对某个 $i$ 有 $\lambda_i = 0$，则 $(A, C)$ 不可观。

（图：可观性椭球集示意；图片取自 Sanjay Lall, Stanford）

## 第 22 页
### 可观性小结（Observability wrap up）

对任意系统，都存在可逆变换 $T$，使得

$$ T A T^{-1} = \begin{bmatrix} \tilde{A}_{11} & 0 \\ \tilde{A}_{21} & \tilde{A}_{22} \end{bmatrix}, \quad C T^{-1} = \begin{bmatrix} \tilde{C}_1 & 0 \end{bmatrix}, $$

其中 $(\tilde{A}_{11}, \tilde{C}_1)$ 是可观的。

**定理**

以下命题等价：

- （1）$(A, C)$ 是可观的。
- （2）通过适当选取 $L$，可以任意配置 $A + LC$ 的特征值。
- （3）$(A^*, C^*)$ 是可控制的。
- （4）矩阵 $\tilde{A}_{22}$ 是 Hurwitz 的，当且仅当
$$ \mathrm{rank} \begin{bmatrix} A - \lambda I \\ C \end{bmatrix} = n \quad \text{对所有 } \lambda \in \mathbb{C}^+. $$

## 第 23 页
### 观测器（Observers）

观测器（又称状态估计器，state estimators）。

一种带有输出的动力系统，其输出被设计用来跟踪 $x(t)$。

### 为什么需要观测器？

我们可以设计形如 $u(t) = K x(t)$ 的控制器，但我们只能测量 $y(t)$。

## 第 24 页
### 问题描述（Problem formulation）

给定系统

$$ \dot{x}(t) = A x(t) + B u(t), \quad x(0) = x_0, $$

$$ y(t) = C x(t) + D u(t), $$

在完全不掌握 $x_0$ 的情况下，利用 $u$ 和 $y$ 构造 $x$ 的渐近逼近。

观测器是一个动力系统，它具有：

- 输入：$u(t), y(t)$
- 输出：$\hat{x}(t)$

使得对所有 $x(0)$、$w(0)$ 和 $u$ 都有 $\hat{x}(t) - x(t) \to 0$（当 $t \to \infty$）。

定义误差为 $e(t) = x(t) - \hat{x}(t)$，则误差动态为：

$$ \dot{e}(t) = \dot{x}(t) - \dot{\hat{x}}(t). $$

## 第 26 页
### 存在性（Existence）

对任意系统，都存在坐标变换使得

$$ T A T^{-1} = \begin{bmatrix} \tilde{A}_{11} & 0 \\ \tilde{A}_{21} & \tilde{A}_{22} \end{bmatrix}, \quad C T^{-1} = \begin{bmatrix} \tilde{C}_1 & 0 \end{bmatrix}. $$

**定义**

当 $\tilde{A}_{22}$ 是 Hurwitz 的，称 $(A, C)$ 是可检测的（detectable）。

**定理**

系统

$$ \begin{bmatrix} A & B \\ C & D \end{bmatrix} $$

存在观测器，当且仅当 $(A, C)$ 是可检测的。

## 第 27 页
### 观测器结构：一般形式（Observer structure: General form）

观测器是一个带有自身状态 $w$ 的动力系统：

$$ \dot{w}(t) = M w(t) + N y(t) + P u(t), \quad w(0) = w_0, $$

$$ \hat{x}(t) = Q w(t) + R y(t) + S u(t). $$

- 我们要求误差
$$ \hat{x}(t) - x(t) \xrightarrow{t \to \infty} 0 $$
对所有初始条件 $x(0)$、$w(0)$ 和输入 $u$ 都成立。
- 观测器应当是内部稳定的。
- 假设观测器的状态维数与系统相同。

## 第 28 页
### 观测器设计（Observer design）

选取 $(M, N, P, Q, R, S)$，使误差动态收敛到零：

$$ \dot{x}(t) - \dot{\hat{x}}(t) = A x(t) + B u(t) - Q \left( \dot{w}(t) + R \dot{y}(t) + S \dot{u}(t) \right). $$

经过一番繁琐的代数运算后：

$$ \dot{x}(t) - \dot{\hat{x}}(t) = \mathbf{A} e(t) + \mathbf{B} w(t) + \mathbf{C} R y(t) + \mathbf{D} u(t) + \mathbf{E} \dot{u}(t), $$

其中

$$ \mathbf{A} = A + RCA - QNC, $$

$$ \mathbf{B} = AQ + RCAQ - QNCQ - QM, $$

$$ \mathbf{C} = A + RCA - QNC, $$

$$ \mathbf{D} = B + RCB - QP - QND, \qquad \mathbf{E} = -(S + RD). $$

### 思路（Idea）

选取 $(M, N, P, Q, R, S)$ 使 $\mathbf{B}$、$\mathbf{C}$、$\mathbf{D}$、$\mathbf{E}$ 为零，并使 $\dot{e}(t) = \mathbf{A} e(t)$ 为 Hurwitz。

## 第 29 页
### 龙伯格观测器（The Luenberger observer）

回顾观测器的结构：

$$ \dot{w}(t) = M w(t) + N y(t) + P u(t), \quad w(0) = w_0, $$

$$ \hat{x}(t) = Q w(t) + R y(t) + S u(t). $$

- 取 $Q = I$、$R = 0$、$S = 0$。观测器简化为
$$ \dot{\hat{x}}(t) = M w(t) + N y(t) + P u(t). $$
- 误差动态矩阵简化为
$$ \mathbf{A} = A - NC, \quad \mathbf{B} = A - NC - M, $$
$$ \mathbf{C} = A - NC, \quad \mathbf{D} = B - P - ND. $$

## 第 30 页
### 龙伯格观测器（The Luenberger observer）

取

$$ N = -L, \quad M = A + LC, \quad P = B + LD, $$

误差动态简化为

$$ \dot{e}(t) = \mathbf{A} e(t) = (A + LC) e(t). $$

观测器变为

$$ \dot{\hat{x}}(t) = (A + LC) \hat{x}(t) - L y(t) + (B + LD) u(t). $$

## 第 31 页
### 龙伯格观测器（The Luenberger observer）

取

$$ N = -L, \quad M = A + LC, \quad P = B + LD, $$

误差动态简化为

$$ \dot{e}(t) = \mathbf{A} e(t) = (A + LC) e(t). $$

观测器变为

$$ \dot{\hat{x}}(t) = (A + LC) \hat{x}(t) - L y(t) + (B + LD) u(t). $$

我们可以通过重新整理各项来理解它：

$$ \dot{\hat{x}}(t) = \underbrace{A \hat{x}(t) + B u(t)}_{\text{propagate estimate}} + L \Big( \underbrace{C \hat{x}(t) + D u(t)}_{\text{output prediction}} - y(t) \Big). $$

""输出预测（output prediction）""修正（correction）"。）

**挑战**：如何选取 $L$，使 $A + LC$ 是 Hurwitz 的？

## 第 32 页
### 基于观测器的控制器（Observer based controllers）

状态反馈：设计 $K$ 使 $A + BK$ 稳定。

$$ P \succ 0, \quad AP + PA^T + BZ + Z^T B \prec 0, \quad K = ZP^{-1}. $$

## 第 34 页
### 基于观测器的控制器（Observer based controllers）

状态反馈：设计 $K$ 使 $A + BK$ 稳定。

$$ P \succ 0, \quad AP + PA^T + BZ + Z^T B \prec 0, \quad K = ZP^{-1}. $$

观测器设计：设计 $L$ 使 $A + LC$ 稳定。

$$ W \succ 0, \quad A^T W + WA + C^T V + V^T C \prec 0, \quad L = W^{-1} Z^T. $$

这两个问题本质上是同一个问题：注意 $(A + LC)^T$ 的特征值与 $A^T + C^T L^T$ 的特征值相同。

**问题**：我们可以设计全状态控制器，以及一个收敛到状态的观测器。但组合起来的系统是否稳定？

## 第 35 页
### 分离原理（Separation Principle）

**定理**

给定开环系统

$$ \dot{x}(t) = A x(t) + B u(t), \quad x(0) = x_0, $$

$$ y(t) = C x(t) + D u(t), $$

控制器

$$ \dot{\hat{x}}(t) = (A + LC + BF + LDF) \hat{x}(t) - L y(t), \quad u(t) = F \hat{x}(t), $$

使得闭环系统的特征值恰好就是 $A + BF$ 与 $A + LC$ 的特征值。

注：对于 $u = F \hat{x}$ 这一取法，有

$$ \dot{\hat{x}}(t) = (A + LC) \hat{x}(t) - L y(t) + (B + LD) u(t), $$

这正是龙伯格观测器！

## 第 36 页
### 分离原理：控制器结构（Separation Principle: Controller architecture）

（图：分离原理下基于观测器的控制器结构框图，由观测器与状态反馈增益组合成完整控制器。）

## 第 37 页
### 分离原理：证明（Separation Principle: Proof）

- 开环状态方程为 $\dot{x}(t) = A x(t) + B u(t)$，而控制器为 $u(t) = F \hat{x}$：
$$ \dot{x}(t) = A x(t) + B F \hat{x}. $$
- 龙伯格观测器的状态方程为
$$ \dot{\hat{x}}(t) = (A + LC) \hat{x}(t) - L y(t) + (B + LD) u(t). $$
- 代入 $y = Cx + Du$ 与 $u = F \hat{x}$，得到
$$ \dot{\hat{x}}(t) = (A + LC) \hat{x}(t) - L \left( C x(t) + D u(t) \right) + (B + LD) u(t). $$
- 合并为一个系统：
$$ \begin{bmatrix} \dot{x}(t) \\ \dot{\hat{x}}(t) \end{bmatrix} = \begin{bmatrix} A & BF \\ -LC & A + LC + BF \end{bmatrix} \begin{bmatrix} x(t) \\ \hat{x}(t) \end{bmatrix}. $$

## 第 38 页
### 分离原理：证明（续）（Separation Principle: Proof (continued)）

- 由上一页可得
$$ \begin{bmatrix} A & BF \\ -LC & A + LC + BF \end{bmatrix} $$
- 定义变换
$$ T = \begin{bmatrix} I & -I \\ 0 & I \end{bmatrix}. $$
于是
$$ T \begin{bmatrix} A & BF \\ -LC & A + LC + BF \end{bmatrix} T^{-1} = \begin{bmatrix} A + LC & 0 \\ -LC & A + BF \end{bmatrix}, $$
它具有所需的特征值结构。
