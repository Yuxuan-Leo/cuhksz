## 第 1 页
### 第 11 讲：用于随机估计的概率（Lecture 11: Probability for Stochastic Estimation）

Xiaoqiang JI

## 第 2 页
- 1 随机估计（Stochastic Estimation）
- 2 概率与随机变量（Probability and Random Variables）

## 第 3 页
### 不同系统的状态估计（State Estimation for Different Systems）

动力学系统（dynamical systems）：

- **确定性系统（deterministic system）**：系统未来状态的演化过程中不涉及随机性（已在第 10 讲中讲授）；相同的初始状态总是产生相同的结果。
- **随机系统（stochastic system）**：系统或过程的未来状态演化过程中涉及随机性（本节的重点）；噪声、不确定性等。

## 第 4 页
### 机器人学中的随机过程（Stochastic Process in Robotics）

（图：机器人学中随机过程的图示说明页，本页仅保留图题。）

## 第 5 页
### 机器人定位中的随机过程示例（Example Stochastic Process in Robot Localization）

https://clearpathrobotics.com/blog/2016/06/working-robot-localization-package/

（图：机器人定位的随机过程演示，本页仅保留来源网址。）

## 第 6 页
### 示例：估计鼠标指针的位置（Example: Estimating Location of Mouse Pointer）

https://github.com/yanfeit/Kalman-Filter

（图：用卡尔曼滤波估计鼠标指针位置的演示，本页仅保留来源网址。）

## 第 7 页
### 含噪声的状态空间模型（State-Space Model with Noise）

确定性系统／过程的状态空间模型：

$$\dot{x} = Ax + Bu$$

$$y = Cx$$

现在考虑噪声：

$$\dot{x} = Ax + Bu + w$$

$$y = Cx + v$$

其中

- $w$ 为过程噪声（process noise）；
- $v$ 为测量噪声（measurement noise）。

## 第 8 页
### 含噪声的状态空间模型（续）

离散时间形式：

$$x_k = A_k x_{k-1} + B_k u_k + w_k$$

$$y_k = C_k x_k + v_k$$

文献中常使用不同的符号，例如把输出模型（观测模型）改写为：

$$x_k = F_k x_{k-1} + B_k u_k + w_k$$

$$z_k = H_k x_k + v_k$$

其中这些符号常可互换使用：

- $A_k \Leftrightarrow F_k$
- $z_k \Leftrightarrow y_k$
- $C_k \Leftrightarrow H_k$ ……

## 第 9 页
### 卡尔曼滤波示例（The Example of Kalman Filter）

卡尔曼滤波（Kalman filter）是一种最优滤波器，对于具有高斯（Gaussian）噪声的线性系统，它使后验估计误差最小。

## 第 11 页
### 概率密度函数（Probability Density Function）

随机变量 $x$ 按照某个特定的概率密度函数（probability density function, PDF）分布。

**公理（Axiom）**

全概率公理（axiom of total probability）：设 $p(x)$ 是随机变量 $x$ 在区间 $[a, b]$ 上的概率密度函数，则 $p(x)$ 满足

$$\int_a^b p(x)\,dx = 1$$

## 第 12 页
### 2.1 概率密度函数（Probability Density Functions）

**概率（Probability）**

**2.1.1 定义（Definitions）**

我们说随机变量 $x$ 按照某个特定的 PDF 分布。

**定义**：设 $p(x)$ 是随机变量 $x$ 在区间 $[a, b]$ 上的 PDF。这是一个非负函数，且满足

$$\int_a^b p(x)\,dx = 1 \quad (2.1)$$

即它满足全概率公理。注意这是概率密度，而不是概率。

概率被定义为密度函数下方的面积。例如，$x$ 落在 $c$ 与 $d$ 之间的概率 $\Pr(c \le x \le d)$ 由下式给出

$$\Pr(c \le x \le d) = \int_c^d p(x)\,dx$$

图中可辨认的符号串为 $p(x)$、$a$、$b$、$c$、$d$、$x$ 以及若干轴标签，所讲的是密度曲线在区间上的面积即概率。

## 第 13 页
### 条件概率密度函数（Conditioned PDF）

**定义**

设 $p(x|y)$ 是 $x \in [a, b]$ 上以 $y \in [r, s]$ 为条件的 PDF，使得

$$(\forall y)\ \int_a^b p(x|y)\,dx = 1$$

## 第 14 页
### 联合概率密度（Joint Probability Density）

**定义**

对于 $N$ 维连续变量 $x = (x_1, x_2, \dots, x_N)$，其中 $x_i \in [a_i, b_i]$，联合概率记为

$$p(x_1, x_2, \dots, x_N)$$

于是全概率公理变为：

$$\int_a^b p(x)\,dx = \int_{a_1}^{b_1}\int_{a_2}^{b_2}\cdots\int_{a_N}^{b_N} p(x_1, x_2, \dots, x_N)\,dx_1 dx_2 \cdots dx_N$$

## 第 15 页
### 贝叶斯法则（Bayes' Rule）

- 我们可以把 $x$ 与 $y$ 的联合概率密度分解为一个条件因子和一个非条件因子：

$$p(x, y) = p(x|y)p(y) = p(y|x)p(x)$$

- 若 $x$ 与 $y$ 统计独立（statistically independent），则

$$p(x, y) = p(x)p(y)$$

**定理（Theorem）**

贝叶斯法则：

$$p(x|y) = \frac{p(y|x)p(x)}{p(y)}$$

## 第 16 页
### 贝叶斯推断（Bayesian Inference）

贝叶斯推断是贝叶斯法则的一个重要应用。

$$p(x|y) = \frac{p(y|x)p(x)}{p(y)}$$

在机器人状态估计中，它有一个典型的物理含义：

- $p(x|y)$：在特定测量或观测 $y$ 之下状态 $x$ 的 PDF，包含后验信息
- $p(x)$：机器人状态的先验 PDF，封装了先验信息
- $p(y|x)$：传感器模型，即在不同状态 $x$ 下观测 $y$ 的 PDF
- $p(y)$：传感器测量或观测 $y$ 的 PDF

## 第 17 页
### 先验与后验（A Priori and A Posteriori）

取自 Merriam-Webster 词典：

**a priori：先验的**，形容词

- 与由自明的命题推理而得的内容有关，或由此推导而出的

**a posteriori：后验的**，形容词

- 与由观察到的事实推理而得的内容有关，或由此推导而出的

## 第 18 页
### 概率矩（Probability Moments）

- 零阶概率矩：1，由全概率公理得到

$$\int_a^b p(x)\,dx = 1$$

- 一阶概率矩：均值（mean）$\mu$

$$\mu = E[x] = \int x p(x)\,dx$$

- 二阶概率矩：协方差矩阵（covariance matrix）$\Sigma$

$$\Sigma = E\left[(x - \mu)(x - \mu)^T\right]$$

## 第 19 页
### 一维高斯 PDF（Gaussian PDF）

一维高斯 PDF：

$$x \sim N(\mu, \sigma)$$

$$p(x) = \frac{1}{\sqrt{2\pi\sigma^2}}\exp\left(-\frac{(x - \mu)^2}{2\sigma^2}\right)$$

其中

- $\mu$：均值（mean）
- $\sigma^2$：方差（variance）
- $\sigma$：标准差（standard deviation）

我们也可以采用如下记号来表示 $x$ 服从正态（又称高斯）分布：

$$x \sim N(\mu, \Sigma)$$

## 第 20 页
### 多元高斯 PDF（Multivariate Gaussian PDF）

随机变量 $x \in \mathbb{R}^N$ 上的多元高斯 PDF $p(x|\mu, \Sigma)$ 可表示为

$$p(x|\mu, \Sigma) = \frac{1}{\sqrt{(2\pi)^N \det \Sigma}}\exp\left(-\frac{1}{2}(x - \mu)^T \Sigma^{-1}(x - \mu)\right)$$

其中

- $\mu \in \mathbb{R}^N$ 为均值
- $\Sigma \in \mathbb{R}^{N \times N}$ 为协方差矩阵（对称、正定）

## 第 21 页
### 多元高斯 PDF（续）

对于多元高斯 PDF，有

$$\mu = E[x] = \int_{-\infty}^{\infty} x\,\frac{1}{\sqrt{(2\pi)^N \det \Sigma}}\exp\left(-\frac{1}{2}(x - \mu)^T \Sigma^{-1}(x - \mu)\right) dx$$

以及

$$\Sigma = E\left[(x - \mu)(x - \mu)^T\right] = \int_{-\infty}^{\infty} (x - \mu)(x - \mu)^T \frac{1}{\sqrt{(2\pi)^N \det \Sigma}} \exp\left(-\frac{1}{2}(x - \mu)^T \Sigma^{-1}(x - \mu)\right) dx$$
