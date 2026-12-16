## 第 1 页
### 第 6 讲：使用逆雅可比矩阵的数值逆运动学（Lecture 6: Numerical IK using Inverse Jacobian）

Xiaoqiang JI

## 第 2 页
- 1 逆运动学（inverse kinematics, IK）——数值解
- 2 雅可比矩阵（Jacobian Matrix）
- 3 逆雅可比矩阵（Inverse Jacobian）

## 第 4 页
### 解析解与数值解（Analytical versus Numerical）

解析解（Analytical Solutions）：通过符号运算，用数学方法把逆运动学求解成为一个闭式表达式（closed-form expression）。

优点：

- 能求出全部逆运动学解，并能判定是否无解。
- 一旦把解推导出来，求解数值的速度非常快。
- 无需定义求解参数或初始猜测值。

缺点：

- 推导往往繁琐或困难。
- 对运动学结构不同的机器人，必须各自独立推导。

## 第 5 页
### 数值解（Numerical Solution）

数值解（Numerical Solutions）：具有优化性质的通用技术，能够适应任意的机器人结构。

## 第 6 页
### 数值解（Numerical Solution）

数值解（Numerical Solutions）：具有优化性质的通用技术，能够适应任意的机器人结构。

数值解都具有相同的迭代结构。

- 1 令 $f(q)$ 表示任务空间误差，而不是坐标；
- 2 给定一个初始位形 $q_0$；
- 3 迭代地改进它，得到一个序列 $q_1, q_2, \dots$，其误差值 $\|f(q_i)\|$ 逐次减小；
- 4 在下列情形下终止迭代：
- 误差降到设定阈值以下；
- 或者迭代次数超过设定的迭代上限。

## 第 7 页
### 求解逆运动学的通用数值方法（General Numerical Methods for Solving IK）

- 伪逆法（PseudoInverse Method）
- 雅可比转置法（Transpose Jacobian）
- 循环坐标下降法（Cyclic Coordinate Descent）
- 阻尼最小二乘法（Damped Least Squares Method）
- 共轭梯度法（Conjugate Gradient Method）
- 基于神经网络的方法（Neural Network-based Method）
- ……

## 第 8 页
### 逆运动学数值解的一个示例（Example of A Numerical Solution to IK）

www.youtube.com/watch?v=BHzn52bcKIo ……

## 第 9 页
- 1 逆运动学——数值解
- 2 雅可比矩阵
- 3 逆雅可比矩阵

## 第 10 页
### 雅可比（Jacobian）

著名的雅可比矩阵（Jacobian Matrix），在机器人学中简称“雅可比（Jacobian）”！

它是什么？

- 运动学的矩阵导数。
- 就是对末端执行器（end-effector）位置向量的每一个分量关于每一个关节（joint）求偏导数所构成的矩阵。

它为什么重要？

- 把关节速度与世界坐标系下的速度联系起来。
- 也把关节力矩与世界坐标系下的力/力矩联系起来。
- 在逆运动学优化中有用。

## 第 11 页
### 数学中的雅可比矩阵（Jacobian Matrix in Math）

假设我们有六个函数，其中每一个都是六个自变量的函数：

$$y_1 = f_1(x_1, x_2, x_3, x_4, x_5, x_6)$$

$$y_2 = f_2(x_1, x_2, x_3, x_4, x_5, x_6)$$

$$y_6 = f_6(x_1, x_2, x_3, x_4, x_5, x_6)$$

把它们收集成向量记号：

$$Y = F(X)$$

## 第 12 页
### 数学中的雅可比矩阵（续）

如果我们希望把 $y_i$ 的微分表示为 $x_j$ 的微分的函数，那么使用链式法则可得：

$$\begin{aligned}
\delta y_1 &= \frac{\partial f_1}{\partial x_1}\delta x_1 + \frac{\partial f_1}{\partial x_2}\delta x_2 + \cdots + \frac{\partial f_1}{\partial x_6}\delta x_6 \\
\delta y_2 &= \frac{\partial f_2}{\partial x_1}\delta x_1 + \frac{\partial f_2}{\partial x_2}\delta x_2 + \cdots + \frac{\partial f_2}{\partial x_6}\delta x_6 \\
&\ \ \vdots \\
\delta y_6 &= \frac{\partial f_6}{\partial x_1}\delta x_1 + \frac{\partial f_6}{\partial x_2}\delta x_2 + \cdots + \frac{\partial f_6}{\partial x_6}\delta x_6
\end{aligned}$$

再次收集成向量记号：

$$\delta Y = \frac{\partial F}{\partial X}\delta X$$

## 第 13 页
### 数学中的雅可比矩阵（续）

**定义**

偏导数所构成的矩阵也称为雅可比矩阵。

$$\delta Y = \frac{\partial F}{\partial X}\delta X \quad\Longrightarrow\quad \delta Y = J(X)\delta X$$

**Remark（注记）**

- 把等式两边同时除以微分时间元，雅可比就把 $X$ 中的速度映射为 $Y$ 中的速度：

$$\dot{Y} = J(X)\dot{X}$$

- 雅可比是随时间变化的线性变换……

## 第 14 页
### 机器人学中的雅可比

在机器人学中，雅可比一般用来把关节速度（$\dot{q}$）与末端执行器的笛卡尔速度（$v$）联系起来：

$$v = J(q)\dot{q}$$

**Remark（注记）**

- $J$ 只是一个瞬时的映射——到了下一个时刻，雅可比就会有微小的变化。
- $J$ 既可以是方阵，也可以是非方阵。

## 第 15 页
### 机器人学中的示例：平面两连杆臂（Planar 2-Link Arm）

正运动学（forward kinematics）：

$$x = L_1\cos\theta_1 + L_2\cos(\theta_1 + \theta_2)$$

$$y = L_1\sin\theta_1 + L_2\sin(\theta_1 + \theta_2)$$

微分方程：

$$dx = (-L_1\sin\theta_1 - L_2\sin(\theta_1 + \theta_2))d\theta_1 - L_2\sin(\theta_1 + \theta_2)d\theta_2$$

$$dy = (L_1\cos\theta_1 + L_2\cos(\theta_1 + \theta_2))d\theta_1 + L_2\cos(\theta_1 + \theta_2)d\theta_2$$

改写为矩阵形式：

$$\begin{bmatrix} dx \\ dy \end{bmatrix} = \begin{bmatrix} -L_1\sin\theta_1 - L_2\sin(\theta_1 + \theta_2) & -L_2\sin(\theta_1 + \theta_2) \\ L_1\cos\theta_1 + L_2\cos(\theta_1 + \theta_2) & L_2\cos(\theta_1 + \theta_2) \end{bmatrix}\begin{bmatrix} d\theta_1 \\ d\theta_2 \end{bmatrix}$$

## 第 16 页
### 机器人学中的示例：平面两连杆臂（续）

最后，我们得到：

$$\Delta r = J\Delta q$$

其中

- $\Delta r$：末端执行器位置的变化，$\Delta r = [dx \ \ dy]^T$；
- $J$：雅可比矩阵，其元素为 $\partial x/\partial\theta_1$、$\partial x/\partial\theta_2$、$\partial y/\partial\theta_1$、$\partial y/\partial\theta_2$ 构成的 $2\times 2$ 矩阵，即 $\begin{bmatrix} -L_1\sin\theta_1 - L_2\sin(\theta_1 + \theta_2) & -L_2\sin(\theta_1 + \theta_2) \\ L_1\cos\theta_1 + L_2\cos(\theta_1 + \theta_2) & L_2\cos(\theta_1 + \theta_2) \end{bmatrix}$；
- $\Delta q$：关节变量的变化，$\Delta q = [d\theta_1 \ \ d\theta_2]^T$。

## 第 18 页
### 机器人学中的示例：平面三连杆臂（续）

正运动学：

$$x = L_1\cos\theta_1 + L_2\cos(\theta_1 + \theta_2) + L_3\cos(\theta_1 + \theta_2 + \theta_3)$$

$$y = L_1\sin\theta_1 + L_2\sin(\theta_1 + \theta_2) + L_3\sin(\theta_1 + \theta_2 + \theta_3)$$

雅可比矩阵：

$$J = \begin{bmatrix} \frac{\partial x}{\partial\theta_1} & \frac{\partial x}{\partial\theta_2} & \frac{\partial x}{\partial\theta_3} \\ \frac{\partial y}{\partial\theta_1} & \frac{\partial y}{\partial\theta_2} & \frac{\partial y}{\partial\theta_3} \end{bmatrix} = \begin{bmatrix} -L_1 s_1 - L_2 s_{12} - L_3 s_{123} & -L_2 s_{12} - L_3 s_{123} & -L_3 s_{123} \\ L_1 c_1 + L_2 c_{12} + L_3 c_{123} & L_2 c_{12} + L_3 c_{123} & L_3 c_{123} \end{bmatrix}$$

附注：请检查雅可比矩阵的维数。

## 第 20 页
### 机器人学中的雅可比（续）

在机器人学中，雅可比一般用来把关节速度（$\dot{q}$）与末端执行器的笛卡尔速度（$v$）联系起来：

在 $\Delta r = J\Delta q$ 的两边同除以 $dt$，得到：

$$v = J(q)\dot{q}$$

**示例**

对于六关节机器人的一般情形：

- $q$ 是 $6\times 1$ 的（毫无疑问）；
- $v$ 是 $6\times 1$ 的，其中包括一个 $3\times 1$ 的线速度向量和一个 $3\times 1$ 的角速度向量；
- 雅可比矩阵 $J$ 是 $6\times 6$ 的。

## 第 21 页
### 雅可比矩阵的维数

以三维情形（x-y-z）为例：

**Remark（注记）**

- 雅可比矩阵：$3\times n$
- 行：每个坐标对应一行，此处有 3 个坐标
- 列：每个关节对应一列，$n$ 为关节数目……

## 第 22 页
### 雅可比矩阵的维数（续）

以三维情形（x-y-z）为例：

**Remark（注记）**

那么六维情形（$x-y-z-\alpha-\beta-\gamma$）又如何呢？

- 雅可比矩阵：$6\times n$
- 行：每个坐标对应一行，此处有 6 个坐标
- 列：每个关节对应一列，$n$ 为关节数目

## 第 23 页
### 雅可比矩阵的维数（续）

雅可比矩阵也常按列来表示：

$$J = \begin{bmatrix} J_1 & J_2 & \cdots & J_n \end{bmatrix}$$

其中

$$J_i = \begin{bmatrix} \partial P_x/\partial q_i \\ \partial P_y/\partial q_i \\ \partial P_z/\partial q_i \\ \partial O_x/\partial q_i \\ \partial O_y/\partial q_i \\ \partial O_z/\partial q_i \end{bmatrix}$$

$P$：位置（position）

$O$：姿态（orientation）

## 第 24 页
### 雅可比矩阵的几何直观

雅可比矩阵的本质就是线性近似！

## 第 25 页
### 雅可比矩阵的计算

计算每个关节对应的 $J_i$（雅可比矩阵的列）

旋转关节（revolute joint）：

$$J_i = \begin{bmatrix} [\omega_i \times r_i]^T \\ [\omega_i]^T \end{bmatrix}$$

移动关节（prismatic joint）：

$$J_i = \begin{bmatrix} [\mathrm{axis}_i]^T \\ 0 \\ 0 \\ 0 \end{bmatrix}$$

$\omega_i$：旋转轴的单位向量。

## 第 26 页
### 回顾叉积（Recall Cross Product）

**Remark（注记）**

两个向量的叉积（cross product）结果仍是一个向量：

- 长度：$|a\times b| = |a||b|\sin\theta$
- 方向：右手定则，四指从 $a$ 转向 $b$，拇指所指即为结果方向……

## 第 27 页
### 回顾叉积（续）

在数值计算中：

$$a\times b = \begin{bmatrix} a_1 \\ a_2 \\ a_3 \end{bmatrix}\times\begin{bmatrix} b_1 \\ b_2 \\ b_3 \end{bmatrix} = [a]_\times b = \begin{bmatrix} 0 & -a_3 & a_2 \\ a_3 & 0 & -a_1 \\ -a_2 & a_1 & 0 \end{bmatrix}\begin{bmatrix} b_1 \\ b_2 \\ b_3 \end{bmatrix} = \begin{bmatrix} a_2 b_3 - a_3 b_2 \\ a_3 b_1 - a_1 b_3 \\ a_1 b_2 - a_2 b_1 \end{bmatrix}$$

$$a\times b = (a_1 b_2 - a_2 b_1)\vec{k} + (a_2 b_3 - a_3 b_2)\vec{i} + (a_3 b_1 - a_1 b_3)\vec{j}$$

$$= \begin{vmatrix} a_2 & a_3 \\ b_2 & b_3 \end{vmatrix}\vec{i} - \begin{vmatrix} a_1 & a_3 \\ b_1 & b_3 \end{vmatrix}\vec{j} + \begin{vmatrix} a_1 & a_2 \\ b_1 & b_2 \end{vmatrix}\vec{k}$$

$$= \begin{vmatrix} \vec{i} & \vec{j} & \vec{k} \\ a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \end{vmatrix}$$

……

## 第 28 页
### 回顾叉积（续）

**性质**

- $a\times(b + c) = a\times b + a\times c$
- $a\times kc = k(a\times c)$
- $a\times b = -b\times a$
- $a\times b = 0 \iff a$ 与 $b$ 平行

对于标准正交基 $\vec{i}, \vec{j}, \vec{k}$：

$$\vec{i}\times\vec{i} = \vec{j}\times\vec{j} = \vec{k}\times\vec{k} = 0$$

$$\vec{i}\times\vec{j} = \vec{k}, \quad \vec{j}\times\vec{i} = -\vec{k}$$

$$\vec{j}\times\vec{k} = \vec{i}, \quad \vec{k}\times\vec{j} = -\vec{i}$$

$$\vec{k}\times\vec{i} = \vec{j}, \quad \vec{i}\times\vec{k} = -\vec{j}$$

## 第 29 页
### 雅可比矩阵计算示例（Example of Jacobian Computation）

（图：雅可比矩阵计算示例）

## 第 30 页
- 1 逆运动学——数值解
- 2 雅可比矩阵
- 3 逆雅可比矩阵

## 第 31 页
### 逆雅可比矩阵（Inverse Jacobian）

由雅可比矩阵我们有

$$\Delta r = J\Delta q$$

于是逆运动学可以通过下式求解：

$$\Delta q = J^{-1}\Delta r$$

## 第 32 页
### 逆雅可比矩阵（Inverse Jacobian）

由雅可比矩阵我们有

$$\Delta r = J\Delta q$$

于是逆运动学可以通过下式求解：

$$\Delta q = J^{-1}\Delta r$$

然而，$J$ 一定可逆吗？

## 第 33 页
### Moore-Penrose 伪逆（The Moore-Penrose Pseudoinverse）

**定理**

设 $A \in \mathbb{R}^{m\times n}$。那么 $G = A^+$ 是 $A$ 的伪逆（pseudoinverse）当且仅当

- 1 $AGA = A$
- 2 $GAG = G$
- 3 $(AG)^T = AG$
- 4 $(GA)^T = GA$

此外，$A^+$ 总是存在并且唯一。

## 第 34 页
### 伪逆的示例（Examples of Pseudoinverse）

- 对任意标量 $\alpha$，

$$\alpha^+ = \begin{cases} \alpha^{-1}, & \alpha \neq 0 \\ 0, & \alpha = 0 \end{cases}$$

- 若 $A$ 的列线性无关（$A$ 左可逆）：$A^+ = (A^T A)^{-1}A^T$
- 若 $A$ 的行线性无关（$A$ 右可逆）：$A^+ = A^T(AA^T)^{-1}$

## 第 35 页
### 雅可比矩阵的伪逆（Pseudoinverse of Jacobian）

设我们的 $J$ 是一个 $m\times n$ 矩阵且满秩，那么 $J^+$ 可计算为：

$$J^+ = \begin{cases} J^T(JJ^T)^{-1}, & m < n \\ J^{-1}, & m = n \\ (J^T J)^{-1}J^T, & m > n \end{cases}$$

**Remark（注记）**

- 伪逆对每一个矩阵都有定义，这意味着每一个雅可比矩阵都有它的伪逆。
- 上述公式只能在 $J$ 满秩时使用。

## 第 36 页
### 由 SVD 求伪逆（Pseudoinverse From SVD）

雅可比矩阵的奇异值分解（singular value decomposition, SVD）为

$$J = UDV^T$$

或写成如下形式

$$J = \sum_{i=1}^{m}\sigma_i u_i v_i^T = \sum_{i=1}^{r}\sigma_i u_i v_i^T$$

那么 $J$ 的伪逆为：

$$J^+ = VD^+ U^T$$

或写成秩一逼近的形式：

$$J^+ = \sum_{i=1}^{r}\sigma_i^{-1}v_i u_i^T$$
