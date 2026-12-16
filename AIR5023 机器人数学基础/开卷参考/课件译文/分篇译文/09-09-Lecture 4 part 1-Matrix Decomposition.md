## 第 1 页
主讲：纪晓强（Prof. Xiaoqiang JI）

## 第 2 页
### 第 4 讲大纲（Outline of Lecture 4）

（图：本页给出第 4 讲的内容大纲；原页以图形方式呈现，具体条目未在文本中保留。）

## 第 3 页
### 为什么要做矩阵分解？（Why Matrix Decomposition?）

把一个矩阵重写成某种形式，使得：

- 用它做计算更快；
- 用它做处理更方便；
- 能暴露出它的重要性质；
- 更容易理解。

## 第 4 页
1 矩阵分解（LU Decomposition）

2 QR 分解（QR Decomposition）

3 特殊矩阵的先备知识（Prerequisites of Special Matrices）

## 第 5 页
### LU 分解（LU Decomposition）

**定理**

设 $A$ 为 $m \times m$ 的非奇异方阵。则存在两个矩阵 $L$ 与 $U$，使得

$$A = LU$$

其中 $L$ 是下三角矩阵，$U$ 是上三角矩阵。

$$L=\begin{bmatrix} l_{11} & 0 & \cdots & 0 \\ l_{21} & l_{22} & \cdots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ l_{m1} & l_{m2} & \cdots & l_{mm} \end{bmatrix}, \qquad U=\begin{bmatrix} u_{11} & u_{12} & \cdots & u_{1m} \\ 0 & u_{22} & \cdots & u_{2m} \\ \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & \cdots & u_{mm} \end{bmatrix}$$

## 第 6 页
### 用 LU 分解求解线性方程组

为求解 $Ax = b$：

由于 $A = LU$，于是求解 $LUx = b \Rightarrow L(Ux) = b$。

令 $y = Ux$，则

$$Ly = b$$

$$Ux = y$$

1 用前向替换（forward substitution）求解 $Ly = b$ 得到 $y$；

2 用回代（backward substitution）求解 $Ux = y$ 得到 $x$。

**注（Remark）**

LU 分解是高斯消元法的另一种表示。

## 第 7 页
### 例

**例**

考虑给定的方程组 $Ax = b$，其中

$$A=\begin{bmatrix} 6 & -2 & 2 \\ 12 & -8 & 6 \\ 3 & -13 & 2 \end{bmatrix}, \qquad b=\begin{bmatrix} 8 \\ 14 \\ -17 \end{bmatrix}$$

## 第 8 页
### 解

$$A = LU$$

其中

$$L=\begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ 1/2 & 3 & 1 \end{bmatrix}, \qquad U=\begin{bmatrix} 6 & -2 & 2 \\ 0 & -4 & 2 \\ 0 & 0 & -5 \end{bmatrix}$$

于是，为求解 $Ax = b$，我们先用前向替换求解 $Ly = b$：

$$\begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ 1/2 & 3 & 1 \end{bmatrix}\begin{bmatrix} y_1 \\ y_2 \\ y_3 \end{bmatrix}=\begin{bmatrix} 8 \\ 14 \\ -17 \end{bmatrix}$$

于是

$$\begin{bmatrix} y_1 \\ y_2 \\ y_3 \end{bmatrix}=\begin{bmatrix} 8 \\ -2 \\ -15 \end{bmatrix}$$

## 第 9 页
### 解（续）

接着，我们用回代求解 $Ux = y$：

$$\begin{bmatrix} 6 & -2 & 2 \\ 0 & -4 & 2 \\ 0 & 0 & -5 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}=\begin{bmatrix} 8 \\ -2 \\ -15 \end{bmatrix}$$

于是

$$\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}=\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$$

**注（Remark）**

现在问题变成：如何求出 $L$ 与 $U$？

## 第 10 页
### 求 $L$ 与 $U$

$$U = E_k \cdots E_1 A$$

$$\Rightarrow A = (E_1)^{-1} \cdots (E_k)^{-1} U$$

如果每一个这样的初等变换矩阵（elementary matrix）$E_i$ 都是下三角矩阵，则可以证明 $(E_1)^{-1}, \cdots, (E_k)^{-1}$ 都是下三角矩阵，并且 $(E_1)^{-1} \cdots (E_k)^{-1}$ 也是下三角矩阵。

令 $L = (E_1)^{-1} \cdots (E_k)^{-1}$。

## 第 11 页
### 求 $L$ 与 $U$（续）

## 第 12 页
### 求 $L$ 与 $U$（续）

## 第 13 页
### 备忘（Memos）

**注（Remark）**

- 对每一个 $L$，与它对应的 $U$ 是唯一的。
- 对给定的矩阵 $A$，这样的 LU 分解可以不止一个。
- 如果我们改变 $L$，那么 $U$ 也会随之改变。
- 我们主要介绍的是方阵 $A$，但 LU 分解也可以推广到非方阵。

**例：**

$$A=\begin{bmatrix} 6 & -2 & 2 \\ 12 & -8 & 6 \\ 3 & -13 & 2 \end{bmatrix}=\begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ 1/2 & 3 & 1 \end{bmatrix}\begin{bmatrix} 6 & -2 & 2 \\ 0 & -4 & 2 \\ 0 & 0 & -5 \end{bmatrix}=LU$$

$$A=\begin{bmatrix} 6 & -2 & 2 \\ 12 & -8 & 6 \\ 3 & -13 & 2 \end{bmatrix}=\begin{bmatrix} 6 & 0 & 0 \\ 12 & 1 & 0 \\ 3 & 3 & 1 \end{bmatrix}\begin{bmatrix} 1 & -2/6 & 2/6 \\ 0 & -4 & 2 \\ 0 & 0 & -5 \end{bmatrix}=LU$$

## 第 15 页
### QR 分解（QR Decomposition）

**定理**

（QR 分解或 QR 因式分解）设 $A$ 为列线性无关的实 $n \times m$ 矩阵。则存在列标准正交（orthonormal）的 $n \times m$ 矩阵 $Q$ 与 $m \times m$ 上三角矩阵 $R$，使得

$$A = QR$$

**注（Remark）**

- $Q^{\top}Q = I_{m\times m}$

- $R=\begin{bmatrix} r_{11} & r_{12} & \cdots & r_{1(m-1)} & r_{1m} \\ 0 & r_{22} & \cdots & r_{2(m-1)} & r_{2m} \\ 0 & 0 & r_{33} & \cdots & r_{3m} \\ \vdots & & \ddots & \ddots & \vdots \\ 0 & \cdots & \cdots & 0 & r_{mm} \end{bmatrix}$

- $A$ 的列线性无关 $\iff$ $R$ 可逆。

## 第 16 页
### QR 分解是 Gram-Schmidt 正交化过程的推广

**定理的证明：**

设 $A = [\,u_1 \,|\, u_2 \,|\, \cdots \,|\, u_m\,]$。

对 $\{u_1, u_2, \cdots\}$ 施行 Gram-Schmidt 过程，得到向量 $v_1, v_2, \cdots$：

$$v_i = u_i - \frac{\langle u_i, v_1 \rangle}{\lVert v_1 \rVert^{2}}v_1 - \frac{\langle u_i, v_2 \rangle}{\lVert v_2 \rVert^{2}}v_2 - \cdots - \frac{\langle u_i, v_{i-1} \rangle}{\lVert v_{i-1} \rVert^{2}}v_{i-1}$$

令 $q_i = \dfrac{v_i}{\lVert v_i \rVert}$，$i = 1, 2, \cdots$。

于是 $q_1, q_2, \cdots$ 构成 $A$ 的列空间的标准正交基。

## 第 17 页
### 证明（续）

于是

$$u_i = v_i + \frac{\langle u_i, v_1 \rangle}{\lVert v_1 \rVert^{2}}v_1 + \frac{\langle u_i, v_2 \rangle}{\lVert v_2 \rVert^{2}}v_2 + \cdots + \frac{\langle u_i, v_{i-1} \rangle}{\lVert v_{i-1} \rVert^{2}}v_{i-1}$$

$$\Rightarrow u_i = \lVert v_i \rVert q_i + \langle u_i, q_1 \rangle q_1 + \langle u_i, q_2 \rangle q_2 + \cdots + \langle u_i, q_{i-1} \rangle q_{i-1}$$

即

$$u_i \in \operatorname{span}\{v_1, v_2, \cdots, v_i\} = \operatorname{span}\{q_1, q_2, \cdots, q_i\}$$

因此 $u_i$ 与 $q_j$ 正交（对 $j > i$）；

$$u_1 = \lVert v_1 \rVert q_1$$

$$u_2 = \lVert v_2 \rVert q_2 + \langle u_2, q_1 \rangle q_1$$

$$u_3 = \lVert v_3 \rVert q_3 + \langle u_3, q_1 \rangle q_1 + \langle u_3, q_2 \rangle q_2$$

$$u_m = \lVert v_m \rVert q_m + \langle u_m, q_1 \rangle q_1 + \langle u_m, q_2 \rangle q_2 + \cdots + \langle u_m, q_{m-1} \rangle q_{m-1}$$

## 第 18 页
### 证明（续）

令 $Q = [\,q_1 \;\; q_2 \;\; \cdots \;\; q_m\,]$，其各列构成 $A$ 的列空间的标准正交基。

$$A = [\,u_1 \;\; u_2 \;\; \cdots \;\; u_m\,]$$

$$=\begin{bmatrix} q_1 & q_2 & \cdots & q_m \end{bmatrix}\begin{bmatrix} \lVert v_1 \rVert & \langle u_2, q_1 \rangle & \langle u_3, q_1 \rangle & \cdots & \langle u_m, q_1 \rangle \\ 0 & \lVert v_2 \rVert & \langle u_3, q_2 \rangle & \cdots & \langle u_m, q_2 \rangle \\ 0 & 0 & \lVert v_3 \rVert & \cdots & \langle u_m, q_3 \rangle \\ \vdots & \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & 0 & 0 & \lVert v_m \rVert \end{bmatrix}$$

即 $A = QR$。

## 第 19 页
### 例

**例**

求

$$A=\begin{bmatrix} 1 & -1 & -1 \\ 1 & 0 & 0 \\ 1 & -1 & 0 \\ 0 & 0 & -1 \end{bmatrix}$$

的 QR 分解。

## 第 20 页
### 解

应用计算 QR 分解的 Gram-Schmidt 过程：

第 1 步：

$$r_{11} = \lVert a_1 \rVert = \sqrt{3}, \qquad q_1 = \frac{1}{\lVert a_1 \rVert}a_1 = \begin{bmatrix} 1/\sqrt{3} \\ 1/\sqrt{3} \\ 1/\sqrt{3} \\ 0 \end{bmatrix}$$

第 2 步：$r_{12} = q_1^{\top}a_2 = -2/\sqrt{3}$

第 3 步：

$$\hat{q}_2 = a_2 - q_1 q_1^{\top}a_2 = a_2 - q_1 r_{12} = \begin{bmatrix} -1 \\ 0 \\ -1 \\ 0 \end{bmatrix} - \left(-2/\sqrt{3}\right)\begin{bmatrix} 1/\sqrt{3} \\ 1/\sqrt{3} \\ 1/\sqrt{3} \\ 0 \end{bmatrix} = \begin{bmatrix} -1/3 \\ 2/3 \\ -1/3 \\ 0 \end{bmatrix}$$

$$r_{22} = \lVert \hat{q}_2 \rVert = \sqrt{2/3}$$

$$q_2 = \frac{1}{\lVert \hat{q}_2 \rVert}\hat{q}_2 = \begin{bmatrix} -1/\sqrt{6} \\ 2/\sqrt{6} \\ -1/\sqrt{6} \\ 0 \end{bmatrix}$$

## 第 21 页
### 解（续）

第 4 步：$r_{13} = q_1^{\top}a_3 = -1/\sqrt{3}$

第 5 步：$r_{23} = q_2^{\top}a_3 = 1/\sqrt{6}$

第 6 步：

$$\hat{q}_3 = a_3 - q_1 q_1^{\top}a_3 - q_2 q_2^{\top}a_3 = a_3 - r_{13}q_1 - r_{23}q_2 = \begin{bmatrix} -1/2 \\ 0 \\ 1/2 \\ -1 \end{bmatrix}$$

$$r_{33} = \lVert \hat{q}_3 \rVert = \sqrt{6}/2$$

$$q_3 = \frac{1}{\lVert \hat{q}_3 \rVert}\hat{q}_3 = \begin{bmatrix} -1/\sqrt{6} \\ 0 \\ 1/\sqrt{6} \\ -2/\sqrt{6} \end{bmatrix}$$

## 第 22 页
### 解（续）

因此 $A = QR$。

$$\begin{bmatrix} 1 & -1 & -1 \\ 1 & 0 & 0 \\ 1 & -1 & 0 \\ 0 & 0 & -1 \end{bmatrix} = \begin{bmatrix} 1/\sqrt{3} & -1/\sqrt{6} & -1/\sqrt{6} \\ 1/\sqrt{3} & 2/\sqrt{6} & 0 \\ 1/\sqrt{3} & -1/\sqrt{6} & 1/\sqrt{6} \\ 0 & 0 & -2/\sqrt{6} \end{bmatrix}\begin{bmatrix} \sqrt{3} & -2/\sqrt{3} & -1/\sqrt{3} \\ 0 & 2/\sqrt{6} & 1/\sqrt{6} \\ 0 & 0 & \sqrt{6}/2 \end{bmatrix}$$

**注（Remark）**

应用：求矩阵的特征值（eigenvalue）、求解线性方程组，以及求最小二乘（least squares）近似。

## 第 23 页
### 用 QR 分解求解最小二乘

设 $Ax = b$ 是超定方程组，且 $A$ 的列线性无关。把 $A$ 写成 $A = QR$ 并考虑

$$\begin{bmatrix} r_{11} & r_{12} & r_{13} \\ 0 & r_{22} & r_{23} \\ 0 & 0 & r_{33} \end{bmatrix}\hat{x} = Q^{\top}b$$

因此，利用 $R$ 的三角性质，我们可以用回代求出 $\hat{x}$。例如，当 $n = 3$ 时，上式中右端项 $Q^{\top}b$ 位于最下方一行的分量为 $r_{33}$ 与 $\hat{x}_3$，于是 $\hat{x}$ 的各分量可以很容易地得到，而不必计算矩阵的逆。

## 第 25 页
### 对称矩阵（Symmetric Matrix）

**定义**

若 $A^{\top} = A$，则称矩阵 $A$ 为对称矩阵（symmetric matrix）。

**注（Remark）**

## 第 26 页
### 对称矩阵的性质

**命题**

实对称矩阵 $A$ 的特征值全是实数。

**证明：**

要证 $\lambda = \bar{\lambda}$，我们取 $x = y = v$ 代入 $\langle Ax, y \rangle = \langle x, Ay \rangle$，其中 $v \neq 0$ 满足 $Av = \lambda v$。

$$\langle Av, v \rangle = \langle v, Av \rangle$$

$$\Downarrow$$

$$\langle \lambda v, v \rangle = \langle v, \lambda v \rangle$$

$$\Downarrow$$

$$\lambda\langle v, v \rangle = \bar{\lambda}\langle v, v \rangle$$

$$\Downarrow$$

$$\lambda \lVert v \rVert^{2} = \bar{\lambda}\lVert v \rVert^{2}$$

$$\Downarrow$$

$$\lambda = \bar{\lambda} \Rightarrow \lambda \text{ 为实数}$$

## 第 27 页
### 对称矩阵的性质

**命题**

设 $A$ 为 $n \times n$ 实对称矩阵，$\lambda_1$ 与 $\lambda_2$ 是两个互不相同的（实）特征值。则它们对应的（实）特征向量相互正交。

**证明：**

要证 $\langle v_1, v_2 \rangle = 0$，我们取 $x = v_1$、$y = v_2$ 代入 $\langle Ax, y \rangle = \langle x, Ay \rangle$。

$$\langle Av_1, v_2 \rangle = \langle v_1, Av_2 \rangle$$

$$\Uparrow$$

$$\langle \lambda_1 v_1, v_2 \rangle = \langle v_1, \lambda_2 v_2 \rangle$$

$$\Uparrow$$

$$\lambda_1 \langle v_1, v_2 \rangle = \lambda_2 \langle v_1, v_2 \rangle$$

$$\Uparrow$$

$$0 = (\lambda_1 - \lambda_2)\langle v_1, v_2 \rangle$$

但 $\lambda_1$ 与 $\lambda_2$ 互不相同，故 $(\lambda_1 - \lambda_2) \neq 0$，于是

$$\langle v_1, v_2 \rangle = 0$$

## 第 28 页
### 正交矩阵（Orthogonal Matrix）

**命题**

$n \times n$ 实对称矩阵的特征向量总可以选成 $\mathbb{R}^n$ 的一组标准正交基（orthonormal basis）。

**定义**

若 $Q^{\top}Q = I$，则称 $n \times n$ 实矩阵 $Q$ 为正交矩阵（orthogonal matrix）。若把 $Q$ 按列分解为 $Q = [\,Q_1 \;\; Q_2 \;\; \cdots \;\; Q_n\,]$，则由矩阵乘法规则，

$$\langle Q_i, Q_j \rangle = Q_i^{\top}Q_j = \left[Q^{\top}Q\right]_{ij} = \left[I\right]_{ij} = \begin{cases} 1, & i = j \\ 0, & i \neq j \end{cases}$$

因此，当 $Q$ 的各列构成 $\mathbb{R}^n$ 的标准正交基时，$Q$ 是正交矩阵。

**注（Remark）**

$Q$ 为方阵且 $Q^{\top}Q = I \implies Q^{-1} = Q^{\top}$。

## 第 29 页
### 借助正交矩阵的分解

**命题**

设 $A$ 为 $n \times n$ 实对称矩阵。则存在正交矩阵 $Q$，使得

$$Q^{\top}AQ = \Lambda = \operatorname{diag}(\lambda_1, \cdots, \lambda_n)$$

**证明：**

存在 $\mathbb{R}^n$ 的一组标准正交基，使得

$$Av_i = \lambda_i v_i, \qquad 1 \leq i \leq n$$

我们定义

$$Q := [\,Q_1 \;\; Q_2 \;\; \cdots \;\; Q_n\,] = [\,v_1 \;\; v_2 \;\; \cdots \;\; v_n\,]$$

于是 $Q^{\top}Q = I$ 且 $AQ = Q\Lambda$。

因此 $\Lambda = Q^{-1}AQ = Q^{\top}AQ$。

## 第 30 页
### 注（Remark）

- 设 $A$ 为 $m \times n$ 实矩阵。则 $A^{\top}A$ 与 $AA^{\top}$ 都是对称矩阵，因而它们的特征值都是实数。
- $A^{\top}A$ 与 $AA^{\top}$ 的特征值都是非负的（实数）。

**证明：**

我们只对 $A^{\top}A$ 证明。设 $A^{\top}Av = \lambda v$，其中 $v \in \mathbb{R}^n$，$v \neq 0$，$\lambda \in \mathbb{R}$。要证：$\lambda \geq 0$。在 $A^{\top}Av = \lambda v$ 两边左乘 $v^{\top}$，得到

$$v^{\top}A^{\top}Av = v^{\top}\lambda v$$

$$\Updownarrow$$

$$\langle Av, Av \rangle = \lambda \langle v, v \rangle$$

$$\Updownarrow$$

$$\lVert Av \rVert^{2} = \lambda \lVert v \rVert^{2}$$

由于 $\lVert v \rVert^{2} > 0$ 且 $\lVert Av \rVert^{2} \geq 0$，可得 $\lambda \geq 0$。

## 第 31 页
### 二次型（Quadratic Forms）

**定义**

设 $M$ 为 $n \times n$ 实矩阵，$x \in \mathbb{R}^n$。则称 $x^{\top}Mx$ 为一个二次型（quadratic form）。

**注（Remark）**

非零二次型最简单的例子是

$$Q(x) = x^{\top}Ix = \lVert x \rVert^{2}$$

## 第 32 页
### 例

**例**

设 $x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$。对下列矩阵计算 $x^{\top}Ax$：

1) $A = \begin{bmatrix} 4 & 0 \\ 0 & 3 \end{bmatrix}$　　2) $A = \begin{bmatrix} 3 & -2 \\ -2 & 7 \end{bmatrix}$

## 第 33 页
### 例

**例**

设 $x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$。对下列矩阵计算 $x^{\top}Ax$：

1) $A = \begin{bmatrix} 4 & 0 \\ 0 & 3 \end{bmatrix}$　　2) $A = \begin{bmatrix} 3 & -2 \\ -2 & 7 \end{bmatrix}$

**解：**

1)

$$x^{\top}Ax = \begin{bmatrix} x_1 & x_2 \end{bmatrix}\begin{bmatrix} 4 & 0 \\ 0 & 3 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} x_1 & x_2 \end{bmatrix}\begin{bmatrix} 4x_1 \\ 3x_2 \end{bmatrix} = 4x_1^{2} + 3x_2^{2}$$

## 第 34 页
### 解（续）

2) $A$ 中有两个 $-2$ 元素。请注意它们是如何进入计算的。

$$x^{\top}Ax = \begin{bmatrix} x_1 & x_2 \end{bmatrix}\begin{bmatrix} 3 & -2 \\ -2 & 7 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} x_1 & x_2 \end{bmatrix}\begin{bmatrix} 3x_1 - 2x_2 \\ -2x_1 + 7x_2 \end{bmatrix}$$

$$= x_1(3x_1 - 2x_2) + x_2(-2x_1 + 7x_2)$$

$$= 3x_1^{2} - 2x_1x_2 - 2x_2x_1 + 7x_2^{2}$$

$$= 3x_1^{2} - 4x_1x_2 + 7x_2^{2}$$

二次型中出现 $-4x_1x_2$ 这一项，正是由于矩阵 $A$ 对角线之外的两个 $-2$ 元素。

## 第 35 页
### 例（续）

**例**

对 $\mathbb{R}^3$ 中的 $x$，设 $Q(x) = 5x_1^{2} + 3x_2^{2} + 2x_3^{2} - x_1x_2 + 8x_2x_3$。把这个二次型写成 $x^{\top}Ax$ 的形式。

## 第 36 页
### 例（续）

**例**

对 $\mathbb{R}^3$ 中的 $x$，设 $Q(x) = 5x_1^{2} + 3x_2^{2} + 2x_3^{2} - x_1x_2 + 8x_2x_3$。把这个二次型写成 $x^{\top}Ax$ 的形式。

**解：**

$x_1^{2}$、$x_2^{2}$、$x_3^{2}$ 的系数放在 $A$ 的对角线上。

为使 $A$ 对称，$i \neq j$ 时 $x_ix_j$ 的系数必须在 $A$ 的 $(i,j)$ 位置与 $(j,i)$ 位置上平均分配。容易验证

$$Q(x) = x^{\top}Ax = \begin{bmatrix} x_1 & x_2 & x_3 \end{bmatrix}\begin{bmatrix} 5 & -1/2 & 0 \\ -1/2 & 3 & 4 \\ 0 & 4 & 2 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}$$

## 第 37 页
### 正定矩阵（Positive Definite）

**定义**

实对称矩阵 $P$ 称为正定矩阵（positive definite），如果

$$(\forall x \in \mathbb{R}^n,\; x \neq 0) \Longrightarrow x^{\top}Px > 0$$

**注（Remark）**

它记作 $P > 0$，但并不意味着 $P$ 的所有元素都是正的。

**定理**

对称实矩阵 $P$ 是正定的，当且仅当它的所有特征值都严格大于零。

## 第 38 页
### 半正定矩阵（Positive Semidefinite）

**定义**

若对一切 $x \in \mathbb{R}^n$ 都有 $x^{\top}Px \geq 0$，则称 $P = P^{\top}$ 为半正定矩阵（positive semidefinite）。

**定理**

$P$ 是半正定的，当且仅当它的所有特征值都非负。

## 第 39 页
### 平方根（Square Roots）

**定义**

若 $N^{\top}N = P$，则称 $N$ 是实对称矩阵 $P$ 的一个平方根（square root）。

我们注意到

$$\left(N^{\top}N\right)^{\top} = N^{\top}N$$

$$\Longrightarrow N^{\top}N \text{ 总是对称的}$$

**定理**

$P \geq 0$ 当且仅当存在 $N$ 使得 $N^{\top}N = P$。

**证明：** $x^{\top}Px = x^{\top}N^{\top}Nx = (Nx)^{\top}(Nx) = \lVert Nx \rVert^{2} \geq 0$。

## 第 40 页
### 为下一讲做准备 —— 奇异值分解（SVD）

https://www.bilibili.com/video/BV1sX4y1t7b8

https://www.bilibili.com/video/BV1Vh4y1R7qe

https://www.bilibili.com/video/BV1mm4y1i7ex

https://www.bilibili.com/video/BV15k4y1p72z
