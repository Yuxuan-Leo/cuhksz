## 第 1 页

### 第 6 讲：逆运动学（Lecture 6: Inverse Kinematics）

Xiaoqiang JI

## 第 2 页

- 1 逆运动学（Inverse Kinematics, IK）
- 2 解析解法（Analytical Solution）

## 第 3 页

### 正运动学与逆运动学（Forward and Inverse Kinematics）

正运动学（forward kinematics）问题：

- 给定所有关节（joint）的位置，以及所有几何连杆（link）参数的值，
- 求末端执行器（end-effector）相对于基座的位姿；
- 只有唯一解。

逆运动学问题：

- 给定末端执行器相对于基座的位姿，以及所有几何连杆参数的值，
- 求各关节位置的值；
- 通常有不止一个解。

## 第 4 页

### 关节变量（Joint Variables）

旋转关节（revolute joint）与移动关节（prismatic joint）都是单自由度（degree of freedom, DOF）关节；因此它们可以用一个称为关节变量（joint variable）的数值来描述（$q_i$：关节 $i$ 的关节变量）。

- 旋转关节：$q_i = \theta_i$，即连杆 $i$ 相对于连杆 $i-1$ 的旋转角。
- 移动关节：$q_i = d_i$，即连杆 $i$ 相对于连杆 $i-1$ 的位移。

## 第 5 页

### 逆运动学问题（Inverse Kinematics Problem）

设 $P$ 是末端执行器（坐标系 $\{6\}$）上的一点，其局部坐标为 ${}^6x$（相对于末端执行器坐标系）。由正运动学可知，$P$ 相对于基座（世界坐标系）$\{0\}$ 的坐标为：

$${}^0x = {}^0T_6(q)\,{}^6x$$

注意：在正运动学中关节变量 $q_i$ 是已知量，并且隐含在变换矩阵 $T$ 之中。

逆运动学问题：

给定 $P$ 在基座/世界坐标系中的期望坐标 ${}^0d$，逆运动学问题就是要计算某些 $q_i$，使得

$${}^0T_6(q)\,{}^6x = {}^0d$$

## 第 6 页

### 笛卡尔机械臂示例（Example of Cartesian Manipulator）

我们希望所有逆运动学问题都如此容易求解！

（图：笛卡尔机械臂的结构示意图。）

## 第 7 页

### 然而，现实中……

- $y = \sin(x)$
- $y = \cos(x)$
- $y = \cos(x_1 + x_2 + x_3 + \cdots)$
- $y = \arcsin(x)$
- $y = \arccos(x)$
- $y = \arctan(x)$

（图：三角函数与反三角函数的图像，说明逆运动学中出现的函数形式。）本页列举的是正弦、余弦及其反函数这类超越函数的表达式。

## 第 8 页

### PUMA560 示例（The PUMA560 Example）

$${}^0T_6 = \begin{bmatrix} r_{11} & r_{12} & r_{13} & p_x \\ r_{21} & r_{22} & r_{23} & p_y \\ r_{31} & r_{32} & r_{33} & p_z \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

本页只给出齐次变换矩阵中各旋转元素 $r_{ij}$ 与位置元素 $p_x$、$p_y$、$p_z$ 的记号，具体表达式见下一页。

## 第 9 页

### PUMA560 示例（续）

$$\begin{aligned} r_{11} &= c_1\left[c_{23}\left(c_4c_5c_6 - s_4s_5\right) - s_{23}s_5c_5\right] + s_1\left(s_4c_5c_6 + c_4s_6\right) \\ r_{21} &= s_1\left[c_{23}\left(c_4c_5c_6 - s_4s_6\right) - s_{23}s_5c_6\right] - c_1\left(s_4c_5c_6 + c_4s_6\right) \\ r_{31} &= -s_{23}\left(c_4c_5c_6 - s_4s_6\right) - c_{23}s_5c_6 \\ r_{12} &= c_1\left[c_{23}\left(-c_4c_5s_6 - s_4c_6\right) + s_{23}s_5s_6\right] + s_1\left(c_4c_6 - s_4c_5s_6\right) \\ r_{22} &= s_1\left[c_{23}\left(-c_4c_5s_6 - s_4c_6\right) + s_{23}s_5s_6\right] - c_1\left(c_4c_6 - s_4c_5s_6\right) \\ r_{32} &= -s_{23}\left(-c_4c_5s_6 - s_4c_6\right) + c_{23}s_5s_6 \\ r_{13} &= -c_1\left(c_{23}c_4s_5 + s_{23}c_5\right) - s_1s_4s_5 \\ r_{23} &= -s_1\left(c_{23}c_4s_5 + s_{23}c_5\right) + c_1s_4s_5 \\ r_{33} &= s_{23}c_4s_5 - c_{23}c_5 \\ p_x &= c_1\left[a_2c_2 + a_3c_{23} - d_4s_{23}\right] - d_3s_1 \\ p_y &= s_1\left[a_2c_2 + a_3c_{23} - d_4s_{23}\right] + d_3c_1 \\ p_z &= -a_3s_{23} - a_2s_2 - d_4c_{23} \end{aligned}$$

以上是 PUMA560 的 ${}^0T_6$ 矩阵中九个旋转元素 $r_{ij}$ 与三个位置元素 $p_x$、$p_y$、$p_z$ 的具体表达式，其中记号 $c_i = \cos\theta_i$、$s_i = \sin\theta_i$，$c_{23} = \cos(\theta_2 + \theta_3)$、$s_{23} = \sin(\theta_2 + \theta_3)$，其余同理。

## 第 10 页

### 关于解的几点备忘（Memos on Solutions）

- 解到底存在吗？
- 处理超越函数（transcendental function）时，往往会得到多个解。
- 求解逆运动学问题有哪些方法？

## 第 11 页

### 解的存在性——工作空间（Existence of Solutions - Workspace）

一般而言，工作空间（workspace）指机械臂的末端执行器所能到达的空间体积。

**定义**

可达工作空间（reachable workspace）：机械臂至少以一种姿态能够到达的空间体积。

**定义**

灵活工作空间（dextrous workspace）：机器人末端执行器以所有姿态都能到达的空间体积。

也就是说，在灵活工作空间中的任意一点，末端执行器都可以取任意姿态。

## 第 12 页

### 示例——工作空间（Examples - Workspace）

考虑：

- $L_1 = L_2$ 的情形？
- $L_1 \neq L_2$ 的情形
- $\theta_1$、$\theta_2$ 能否各自旋转 $360^\circ$？

（图：不同连杆长度下平面两连杆机械臂工作空间的对比。）

## 第 13 页

### 多解（Multiple Solutions）

（图：逆运动学存在多组解的示意图。）

## 第 14 页

### 多解（续）

一个具有三个旋转关节的平面臂。

（图：三旋转关节平面臂的多解情形。）

## 第 15 页

### 多解（续）

按以下原则从多个解中选定一个：

- 选择最近的解，这样机器人不必移动太多。
- 物理约束，例如每个关节的运动范围。
- 避障。

## 第 16 页

### 求解逆运动学问题的方法（Methods for Solving the Inverse Kinematics Problems）

- 解析方法（analytical methods）
- 数值方法（numerical methods）
- 数据驱动方法（data-driven methods）
- 混合方法（hybrid methods）
- ……

## 第 17 页

- 1 逆运动学（Inverse Kinematics, IK）
- 2 解析解法（Analytical Solution）

## 第 18 页

### 示例：逆运动学问题（Example: Inverse Kinematics Problem）

（图：待求解的逆运动学问题示例。）

## 第 19 页

### 代数解法（Algebraic Solution）

考虑腕部坐标系（wrist frame）相对于基座坐标系的关系，有

$${}^{Base}T_{Wrist} = {}^0T_3 = \begin{bmatrix} c_{123} & -s_{123} & 0 & l_1c_1 + l_2c_{12} \\ s_{123} & c_{123} & 0 & l_1s_1 + l_2s_{12} \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

假设 $\theta_1 + \theta_2 + \theta_3 = \phi$（即变换是在腕部坐标系中完成的），则有：

$${}^{Base}T_{Wrist} = \begin{bmatrix} c_\phi & -s_\phi & 0 & x \\ s_\phi & c_\phi & 0 & y \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

## 第 20 页

### 代数解法（续）

现在我们有了一组四个非线性方程，必须对 $\theta_1$、$\theta_2$、$\theta_3$ 求解：

$$\begin{aligned} c_\phi &= c_{123} \\ s_\phi &= s_{123} \\ x &= l_1c_1 + l_2c_{12} \\ y &= l_1s_1 + l_2s_{12} \end{aligned}$$

将 $x$ 与 $y$ 分别平方，得

$$x^2 + y^2 = l_1^2 + l_2^2 + 2l_1l_2c_2$$

解出 $c_2$，得

$$c_2 = \frac{x^2 + y^2 - l_1^2 - l_2^2}{2l_1l_2}$$

## 第 21 页

### 代数解法（续）

**注记（Remark）**

针对下式检查可达工作空间（解的存在性）：

$$c_2 = \frac{x^2 + y^2 - l_1^2 - l_2^2}{2l_1l_2}$$

**注记**

记住 $-1 \le \cos\theta \le 1$。

## 第 22 页

### 代数解法（续）

已知 $c_2$，就可以写出 $s_2$：

$$s_2 = \pm\sqrt{1 - c_2^2}$$

然后用双参数反正切（two-argument arctangent）程序计算 $\theta_2$：

$$\theta_2 = \mathrm{Atan2}(s_2, c_2)$$

**注记**

- 这里就已经出现多解。
- 用 $\theta_2 = \cos^{-1}\left(\dfrac{x^2 + y^2 - l_1^2 - l_2^2}{2l_1l_2}\right)$ 求解会得到同样的多组解。
- 每一个 $\theta_2$ 都对应一组 $\theta_1$、$\theta_3$。

## 第 23 页

### 代数解法（续）

为求解 $\theta_1$，把方程改写为：

$$x = k_1c_1 - k_2s_1, \qquad y = k_1s_1 + k_2c_1$$

其中

$$k_1 = l_1 + l_2c_2, \qquad k_2 = l_2s_2$$

若 $r = +\sqrt{k_1^2 + k_2^2}$，$\gamma = \mathrm{Atan2}(k_2, k_1)$，则

$$k_1 = r\cos\gamma, \qquad k_2 = r\sin\gamma$$

进一步改写这些方程：

$$\frac{x}{r} = \cos\gamma\cos\theta_1 - \sin\gamma\sin\theta_1$$

$$\frac{y}{r} = \cos\gamma\sin\theta_1 + \sin\gamma\cos\theta_1$$

## 第 24 页

### 代数解法（续）

于是：

$$\cos(\gamma + \theta_1) = \frac{x}{r}, \qquad \sin(\gamma + \theta_1) = \frac{y}{r}$$

使用双参数反正切，得：

$$\gamma + \theta_1 = \mathrm{Atan2}\left(\frac{y}{r}, \frac{x}{r}\right) = \mathrm{Atan2}(y, x)$$

最终，

$$\theta_1 = \mathrm{Atan2}(y, x) - \mathrm{Atan2}(k_2, k_1)$$

**注记**

对于有两个或更多连杆在同一平面内运动的机械臂，在求解过程中出现关节角之和的表达式是很典型的。

## 第 25 页

### 几何解法（Geometric Solution）

尝试把机械臂的空间几何分解为若干个平面几何问题。当 $\alpha_i = 0^\circ$ 或 $\pm 90^\circ$ 时尤其容易。

## 第 26 页

### 几何解法（续）

由几何关系：

$$x^2 + y^2 = l_1^2 + l_2^2 + 2l_1l_2\cos\theta_2$$

于是

$$\theta_2 = \cos^{-1}\left(\frac{x^2 + y^2 - l_1^2 - l_2^2}{2l_1l_2}\right)$$

即可求解。

## 第 27 页

### 几何解法（续）

对于 $\theta_1$：同样由几何关系：

$$\tan\alpha = \frac{y}{x}, \qquad \tan\beta = \frac{l_2\sin\theta_2}{l_2\cos\theta_2 + l_1}$$

又 $\theta_1 = \alpha - \beta$，于是 $\theta_1$ 可解：

$$\tan\theta_1 = \frac{\dfrac{y}{x} - \dfrac{l_2\sin\theta_2}{l_2\cos\theta_2 + l_1}}{1 + \dfrac{y}{x}\cdot\dfrac{l_2\sin\theta_2}{l_2\cos\theta_2 + l_1}} = \frac{y\left(l_2\cos\theta_2 + l_1\right) - xl_2\sin\theta_2}{x\left(l_2\cos\theta_2 + l_1\right) + yl_2\sin\theta_2}$$

## 第 28 页

### 把超越式化为多项式的有用技巧（Useful Tricks to Convert Transcendental into Polynomial）

下列代换可把表达式化为只含单个变量 $u$ 的形式：

$$u = \tan\frac{\theta}{2}, \qquad \cos\theta = \frac{1 - u^2}{1 + u^2}, \qquad \sin\theta = \frac{2u}{1 + u^2}$$

**例（Example）**

$$a\cos\theta + b\sin\theta = c$$

$$\Longrightarrow a\left(1 - u^2\right) + 2bu = c\left(1 + u^2\right)$$

$$\Longrightarrow u = \tan\frac{\theta}{2} = \frac{b \pm \sqrt{b^2 + a^2 - c^2}}{a + c}$$

## 第 29 页

### 解析解的 Pieper 判据/定理/解法（Pieper’s Criterion/Theorem/Solution for Analytical Solutions）

**定理**

对于六自由度的机械臂，如果三个连续的轴交于一点，则存在解析解（闭式解）。

**注记**

- 给出的是一个充分条件。
- 指导着现代工业机械臂的设计。

## 第 30 页

### 解析解的 Pieper 判据/定理/解法（Pieper’s Criterion/Theorem/Solution for Analytical Solutions）

**定理**

对于六自由度的机械臂，如果三个连续的轴交于一点，则存在解析解（闭式解）。

**注记**

- 给出的是一个充分条件。
- 指导着现代工业机械臂的设计。
- 检查第 7 页与第 8 页例子中的腕部坐标系 $\{4\}$、$\{5\}$、$\{6\}$！
- 坐标系 $\{4\}$、$\{5\}$、$\{6\}$ 的原点都位于该交点处。
- 把逆运动学解耦为两个子问题（平移与旋转）。
- 求解平移 ${}^0P_{4ORG} = {}^0T_1\,{}^1T_2\,{}^2T_3\,{}^3P_{4ORG} = [x, y, z, 1]^T$
- 求解旋转（例如使用欧拉角）。
