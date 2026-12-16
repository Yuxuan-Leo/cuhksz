## 第 1 页

### 第 10 讲：状态观测器（State Observer）

Xiaoqiang JI

## 第 2 页

- 1 机器人状态（Robot States）
- 2 状态观测器（State Observer）

## 第 3 页

### 状态估计（State Estimation）

状态是机器人学的核心！

- 位姿（pose）
- 操作（manipulation）
- 控制（control）
- 规划（planning）
- 导航（navigation）
- ……

## 第 4 页

### 状态估计（State Estimation）

状态是机器人学的核心！

- 位姿
- 操作
- 控制
- 规划
- 导航
- ……

如何获得状态：

- 由传感器直接测量（有噪声、涉及多传感器融合……）。
- 若状态不可直接测量 ⇒ 采用状态观测器（state observer）。

## 第 5 页

### 示例（Example）

（图：本页为一幅示例示意图，原文该页仅有图题 "Example"，无其他文字说明。）

## 第 6 页

### 不同系统的状态估计（State Estimation for Different Systems）

动力学系统（dynamical system）：

- 确定性系统（deterministic system）：系统未来状态的演化过程不涉及随机性（本次课重点）。相同的初始状态总会产生相同的结果。
- 随机系统（stochastic system）：系统未来状态的演化过程涉及随机性（后续课程介绍）。

## 第 7 页

- 1 机器人状态（Robot States）
- 2 状态观测器（State Observer）

## 第 8 页

### 线性系统状态反馈示例（Example of State Feedback for Linear Systems）

图中标注：控制输入 $u$、控制输出 $y$、被控对象（plant）、状态 $x$、状态反馈（state feedback）、控制律（control law）。

（图：线性系统的状态反馈框图，状态 $x$ 经状态反馈与控制律构成闭环。）

当状态可测量时。（原文注：物理上可测量）

## 第 9 页

### 线性系统状态反馈示例（续，Cont’d）

图中标注：控制输入 $u$、控制输出 $y$、被控对象（plant）、状态 $x$、状态观测器（state observer）、估计状态 $\hat{x}$、控制律（control law）、带估计状态的反馈（feedback with estimated state）。

（图：用状态观测器重构状态后再做状态反馈的框图，观测器由输入 $u$ 与输出 $y$ 产生估计状态 $\hat{x}$。）

当状态不可测量、但状态可观时。（原文注：物理上不可测量，但状态可观……）

## 第 10 页

### 状态观测器（State Observer）

**定义**

状态观测器是一个动态系统，它利用另一个系统的输入与测量输出，来估计该系统的状态。

符号说明：

- $x$：原系统的状态
- $\hat{x}$：估计状态（estimated state），也称为重构状态（reconstructed state）
- $e(t) = x(t) - \hat{x}(t)$：观测误差（observation error）
- 观测误差应当满足：

$$ \lim_{t\to\infty} e(t) = \lim_{t\to\infty}\left[x(t) - \hat{x}(t)\right] = 0 $$

## 第 11 页

### 全维状态观测器（Full-Order State Observer）

考虑一个 $n$ 阶线性时不变系统：

$$ \dot{x} = Ax + Bu,\qquad x(0) = x_0,\qquad t \ge 0 $$

$$ y = Cx $$

并作如下假设：

- 系统状态完全可观（fully observable）；
- $u$、$y$ 可直接测量。

若状态观测器与原系统同阶（$n$ 阶），则称之为全维状态观测器。

## 第 12 页

### 全维状态观测器（结论）

**结论：**

线性系统（过程）的全维观测器为：

$$ \dot{\hat{x}} = A\hat{x} + Bu + K(y - C\hat{x}) = (A - KC)\hat{x} + Bu + Ky $$

观测器设计中的根本问题是确定观测器增益矩阵（observer gain matrix）$K$，使得：

- 闭环观测器矩阵 $A - KC$ 的特征值具有负实部；
- 从而进一步保证：

$$ \lim_{t\to\infty} e(t) = \lim_{t\to\infty}\left[x(t) - \hat{x}(t)\right] = 0 $$

## 第 13 页

### 全维状态观测器的推导

全维状态观测器的一般形式为：

$$ \dot{\hat{x}} = \hat{A}\hat{x} + Ky + Hu $$

必须选择矩阵 $\hat{A}$、$K$、$H$，使观测器状态 $\hat{x}$ 收敛到过程状态 $x$。

观测误差：

$$ e = x - \hat{x} $$

于是误差的导数为：

$$ \dot{e} = Ax + Bu - \hat{A}(x - e) - KCx - Hu = \hat{A}e + (-\hat{A} + A - KC)x + (B - H)u $$

## 第 14 页

### 全维状态观测器的推导（续）

为使误差与 $x$、$u$ 无关地收敛到零，必须有：

$$ \hat{A} = A - KC $$

$$ H = B $$

此时估计误差由下式支配：

$$ \dot{e} = \hat{A}e = (A - KC)e $$

而全维状态观测器为：

$$ \dot{\hat{x}} = A\hat{x} + Bu + K(y - C\hat{x}) = (A - KC)\hat{x} + Bu + Ky $$

## 第 15 页

### 数值示例 1（Numerical Example - 1）

**例**

给定线性时不变系统（过程）：

$$ \dot{x} = [\,1,\ 3;\ 2,\ -2\,]\,x + [\,1;\ 2\,]\,u,\qquad y = [\,1,\ -1\,]\,x $$

该式给出的是一个二维系统：$A$ 的第一行为 $[1,\ 3]$、第二行为 $[2,\ -2]$，$B = [1;\ 2]$ 为列向量，$C = [1,\ -1]$ 为行向量。

设计一个全维状态观测器，使其极点为 $-10$、$-12$。

## 第 16 页

### 解（Solution）

首先验证系统（过程）的可观性：

$$ C = [\,1,\ -1\,],\qquad A = [\,1,\ 3;\ 2,\ -2\,] $$

$$ Q_o = [\,C;\ CA\,] = [\,1,\ -1;\ -1,\ 5\,] $$

$$ \operatorname{rank} Q_o = 2 \Rightarrow \text{完全可观} $$

## 第 17 页

### 解（续）

设计观测器增益矩阵：$K = [\,k_1;\ k_2\,]$，则观测器矩阵为：

$$ A - KC = [\,1,\ 3;\ 2,\ -2\,] - [\,k_1;\ k_2\,][\,1,\ -1\,] = [\,1 - k_1,\ 3 + k_1;\ 2 - k_2,\ -2 + k_2\,] $$

其特征多项式为：

$$ \det\left[\lambda I - (A - KC)\right] = \det[\,\lambda + k_1 - 1,\ -k_1 - 3;\ k_2 - 2,\ \lambda - k_2 + 2\,] $$

$$ = \lambda^2 + (k_1 - k_2 + 1)\lambda + 4k_2 - 8 $$

## 第 18 页

### 解（续）

观测器的期望特征多项式为：

$$ (\lambda + 10)(\lambda + 12) = \lambda^2 + 22\lambda + 120 $$

由此得 $k_1 = 53$，$k_2 = 32$。

全维状态观测器为：

$$ \dot{\hat{x}} = (A - KC)\hat{x} + Bu + Ky $$

$$ \dot{\hat{x}} = [\,-52,\ 56;\ -30,\ 30\,]\,\hat{x} + [\,1;\ 2\,]\,u + [\,53;\ 32\,]\,y $$

## 第 19 页

### 观测器设计——示例 2（Observer Design - Example 2）

考虑汽轮机高压汽缸金属壁温调节系统。

图中标注：$x_1$（高压汽缸）、横断面图、$u$、$T_i$、法兰螺栓（两处）、$x_2$、实际测温点 $x_3 = y$。

（图：汽轮机高压汽缸横断面示意图，标出法兰螺栓、实际测温点以及状态变量与输入的位置。）

## 第 20 页

### 观测器设计——示例 2（续）

可观性矩阵：

$$ Q_o = [\,C;\ CA;\ CA^2\,] $$

其中可辨识的各行为：$C = [\,0,\ 0,\ 1\,]$，$CA = [\,0,\ -K_3/\tau_3,\ 1/\tau_3\,]$，$CA^2$ 一行的可辨识片段为 $0,\ -K_3/\tau_2,\ -K_3/(\tau\,\tau_3),\ \ldots,\ 1/(\tau_3\tau_3^2)$。

$$ \operatorname{rank} Q_o = 2 $$

- 秩不满，因此系统不是完全可观的。
- 实测温度 $y$ 并不反映第一个状态变量，即内部顶部温度 $x_1$。
- 因此无法设计状态观测器。
