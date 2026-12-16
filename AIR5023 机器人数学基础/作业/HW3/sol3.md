# AIR5023 作业 3（Assignment 3）：题目与参考答案


## Q1 直流电机状态空间与极点配置 [45 分]

### 题目

直流电机（DC motor）是利用直流电产生机械力的电动机。最常见的类型依靠线圈中电流产生的磁力工作。直流电机具有较高的持续转矩，因此非常适合需要恒定力的机器人应用；此外，直流电机的转速范围很宽，因此也适合需要精确速度控制的机器人应用。一个典型的直流电机电路如图 1 所示：电源电压 $V_a$ 经电阻 $R$、电感 $L$ 与电枢串联，电枢上产生反电动势 $V_{emf}$ 与转矩 $\tau$，转子带动负载，并受到粘性摩擦 $K_f\dot\theta$ 的作用，转子的角速度为 $\dot\theta$。

现考虑一个直流电机，其转角为 $\theta$、角速度为 $\dot\theta$、电机电流为 $i$，状态可以表示为 $x = [\theta,\ \dot\theta,\ i]^\top$。表 1 给出了若干有用的参数：电阻（欧姆）$R = 3$；电感（亨利）$L = 0.4$；转矩常数 $K_m = 0.1$；粘性摩擦系数 $K_f = 0.1$；反电动势常数 $K_b = 0.2$；惯性矩（$\mathrm{kg\cdot m^2}$）$J = 0.02$。

(1) 推导该直流电机的状态空间模型，并展示建模过程。（15 分）

(2) 设计线性状态反馈，使闭环系统的极点为 $(-5-i)$、$(-5+i)$、$(-5,\ 0)$。（提示：$u = Kx + w$）（15 分）

(3) 设计输出反馈，使闭环系统的极点为 $(-10-i)$、$(-10+i)$、$(-10,\ 0)$。（提示：$u = Ky + w$，$y = Cx$，$C$ 为输出矩阵。）（15 分）

### 解答

(1) 状态空间建模

电枢回路由基尔霍夫电压定律给出

$$V_a = R i + L\frac{di}{dt} + V_{emf},\qquad V_{emf} = K_b\dot\theta$$

转子的机械方程（牛顿第二定律，含负载）为

$$J\ddot\theta = \tau - K_f\dot\theta,\qquad \tau = K_m i$$

整理成一阶形式：

$$\frac{di}{dt} = -\frac{R}{L}i - \frac{K_b}{L}\dot\theta + \frac{1}{L}V_a,\qquad \ddot\theta = -\frac{K_f}{J}\dot\theta + \frac{K_m}{J}i$$

取状态 $x = [\theta,\ \dot\theta,\ i]^\top$、输入 $u = V_a$，得状态空间模型

$$\frac{d}{dt}\begin{bmatrix}\theta\\ \dot\theta\\ i\end{bmatrix} = \begin{bmatrix} 0 & 1 & 0\\ 0 & -\dfrac{K_f}{J} & \dfrac{K_m}{J}\\ 0 & -\dfrac{K_b}{L} & -\dfrac{R}{L}\end{bmatrix}\begin{bmatrix}\theta\\ \dot\theta\\ i\end{bmatrix} + \begin{bmatrix}0\\ 0\\ \dfrac{1}{L}\end{bmatrix}V_a$$

代入表 1 的数值：$K_f/J = 5$、$K_m/J = 5$、$K_b/L = 0.5$、$R/L = 7.5$、$1/L = 2.5$，即

$$A = \begin{bmatrix}0 & 1 & 0\\ 0 & -5 & 5\\ 0 & -0.5 & -7.5\end{bmatrix},\qquad B = \begin{bmatrix}0\\ 0\\ 2.5\end{bmatrix},\qquad u = V_a$$

(2) 线性状态反馈（极点配置）

按题目提示 $u = Kx + w$ 的写法，闭环为 $\dot x = (A + BK)x + Bw$；下面的计算按闭环矩阵 $A - BK$ 展开，记 $K = [k_1,\ k_2,\ k_3]$。

$$BK = \begin{bmatrix}0\\0\\2.5\end{bmatrix}\begin{bmatrix}k_1 & k_2 & k_3\end{bmatrix} = \begin{bmatrix}0&0&0\\0&0&0\\2.5k_1&2.5k_2&2.5k_3\end{bmatrix}$$

$$A - BK = \begin{bmatrix}0&1&0\\0&-5&5\\-2.5k_1&-0.5-2.5k_2&-7.5-2.5k_3\end{bmatrix}$$

$$sI - (A-BK) = \begin{bmatrix}s&-1&0\\0&s+5&-5\\2.5k_1&0.5+2.5k_2&s+7.5+2.5k_3\end{bmatrix}$$

① 取实极点 $s = -5$，代入特征方程 $|sI - (A-BK)| = 0$：

$$\begin{vmatrix}-5&-1&0\\0&0&-5\\2.5k_1&0.5+2.5k_2&2.5(1+k_3)\end{vmatrix} = 0\ \Longrightarrow\ -25(0.5+2.5k_2) + 12.5k_1 = 0\ \Longrightarrow\ k_1 - 1 - 5k_2 = 0$$

② 取复极点 $s = -5+i$，代入得

$$\begin{vmatrix}-5+i&-1&0\\0&i&-5\\2.5k_1&0.5+2.5k_2&2.5(1+k_3)+i\end{vmatrix} = 0$$

按第一行展开：

$$i(i-5)\big(2.5(1+k_3)+i\big) + 12.5k_1 + 5(0.5+2.5k_2)(i-5) = 0$$

分离实部与虚部：

$$5i(k_2-k_3-1) - 1 - k_3 + 5k_1 - 25k_2 = 0$$

令虚部为零、实部为零，分别得到

$$\begin{cases} k_2 - k_3 - 1 = 0\\ 5k_1 - 25k_2 - k_3 - 1 = 0\end{cases}$$

由 ① 得 $k_1 = 5k_2 + 1$，代入实部方程：

$$25k_2 + 5 - 25k_2 - k_3 - 1 = 0\ \Longrightarrow\ k_3 = 4$$

进而

$$k_2 = k_3 + 1 = 5,\qquad k_1 = 5k_2 + 1 = 26$$

由此得 $K = [26,\ 5,\ 4]$（$u = -Kx + w$ 的符号约定下；若改用 $u = Kx + w$，增益整体取负）。

〔核对〕直接展开 $|sI-(A-BK)|$ 得 $c(s)=s^3+(2.5k_3+12.5)s^2+(12.5k_2+12.5k_3+40)s+12.5k_1$，与目标 $s^3+15s^2+76s+130$ 逐项比对应为 $k=[10.4,\ 1.88,\ 1]$；原卷的 $[26,\ 5,\ 4]$ 代回得 $s^3+22.5s^2+152.5s+325$，不满足所要求的极点。。

(3) 输出反馈

输出反馈与状态反馈的唯一区别是 $u = -Ky = -KCx$，需令 $|sI - (A - BKC)| = 0$。设标量增益为 $k$，输出矩阵取行向量 $C = [c_1,\ c_2,\ c_3]$，则

$$BKC = \begin{bmatrix}0\\0\\2.5\end{bmatrix}k\begin{bmatrix}c_1&c_2&c_3\end{bmatrix} = \begin{bmatrix}0&0&0\\0&0&0\\2.5kc_1&2.5kc_2&2.5kc_3\end{bmatrix}$$

$$A - BKC = \begin{bmatrix}0&1&0\\0&-5&5\\-2.5kc_1&-0.5-2.5kc_2&-7.5-2.5kc_3\end{bmatrix}$$

$$|sI - (A-BKC)| = s^3 + (12.5 + 2.5kc_3)s^2 + (40 + 12.5kc_2 + 12.5kc_3)s + 12.5kc_1$$

目标特征多项式为

$$(s+10)\big((s+10)^2+1\big) = s^3 + 30s^2 + 301s + 1010$$

逐项比对得

$$kc_3 = 7,\qquad kc_2 = \frac{347}{25} = 13.88,\qquad kc_1 = \frac{404}{5} = 80.8$$

即有效增益 $kC = \left[\dfrac{404}{5},\ \dfrac{347}{25},\ 7\right] = [80.8,\ 13.88,\ 7]$。若三个状态都可测（$C = I$，此时输出反馈等价于状态反馈），取 $k = 1$ 即可，$K = [80.8,\ 13.88,\ 7]$；若只测转角 $y = \theta$（$C = [1,\ 0,\ 0]$），二次项系数恒为 $12.5$ 而与 $k$ 无关，但目标为 $30$，因此这种静态输出反馈无法实现所要求的极点配置。

## Q2 多输入多输出系统的可控性与可观性 [15 分]

### 题目

课程中我们介绍了单输入单输出线性时不变系统。现在考虑一个多输入多输出线性时不变系统：

$$\dot x = \begin{bmatrix}-3&1\\1&-3\end{bmatrix}x + \begin{bmatrix}1&1\\1&1\end{bmatrix}u,\qquad y = \begin{bmatrix}1&1\\1&-1\end{bmatrix}x$$

(1) $x$、$u$、$y$ 的维数分别是多少？（5 分）

(2) 系统是否完全可控？（5 分）

(3) 系统是否完全可观？（5 分）

### 解答

记

$$A = \begin{bmatrix}-3&1\\1&-3\end{bmatrix},\qquad B = \begin{bmatrix}1&1\\1&1\end{bmatrix},\qquad C = \begin{bmatrix}1&1\\1&-1\end{bmatrix}$$

(1) 维数

$$x\in\mathbb{R}^{2\times 1},\qquad u\in\mathbb{R}^{2\times 1},\qquad y\in\mathbb{R}^{2\times 1}$$

即状态是 2 维列向量，输入是 2 维列向量（两个输入），输出也是 2 维列向量（两个输出）；相应地 $A\in\mathbb{R}^{2\times 2}$、$B\in\mathbb{R}^{2\times 2}$、$C\in\mathbb{R}^{2\times 2}$。

(2) 完全可控性

$$AB = \begin{bmatrix}-3&1\\1&-3\end{bmatrix}\begin{bmatrix}1&1\\1&1\end{bmatrix} = \begin{bmatrix}-2&-2\\-2&-2\end{bmatrix}$$

按 Kalman 秩判据，可控性矩阵为

$$M = \begin{bmatrix}B & AB\end{bmatrix} = \begin{bmatrix}1&1&-2&-2\\1&1&-2&-2\end{bmatrix},\qquad \mathrm{rank}\,M = 1 < 2$$

秩小于状态维数，故系统不是完全可控的（不可控）。

(3) 完全可观性

$$CA = \begin{bmatrix}1&1\\1&-1\end{bmatrix}\begin{bmatrix}-3&1\\1&-3\end{bmatrix} = \begin{bmatrix}-2&-2\\-4&4\end{bmatrix}$$

按秩判据，可观性矩阵为

$$N = \begin{bmatrix}C\\CA\end{bmatrix} = \begin{bmatrix}1&1\\1&-1\\-2&-2\\-4&4\end{bmatrix},\qquad \mathrm{rank}\,N = 2$$

秩等于状态维数，故系统是完全可观的。

## Q3 二次型的定性判定 [10 分]

### 题目

判断下列二次型函数的定性（符号）。

(1) $q_1(x) = -x_1^2 - 3x_2^2 - 11x_3^2 + 2x_1x_2 - x_2x_3 - 2x_1x_3$。（5 分）

(2) $q_2(x) = x_1^2 + 4x_2^2 + x_3^2 - 2x_1x_2 - 6x_2x_3 - 2x_1x_3$。$q_2(x)$ 是否正定？（5 分）

### 解答

(1) 把二次型写成 $q_1(x) = x^\top Q x$，其中 $Q$ 取对称矩阵（交叉项系数各取一半）：

$$q_1(x) = \begin{bmatrix}-x_1+x_2-x_3 & x_1-3x_2-\tfrac{1}{2}x_3 & -x_1-\tfrac{1}{2}x_2-11x_3\end{bmatrix}\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}$$

$$Q = \begin{bmatrix}-1&1&-1\\1&-3&-\tfrac{1}{2}\\-1&-\tfrac{1}{2}&-11\end{bmatrix}$$

计算顺序主子式：

$$\Delta_1 = -1 < 0,\qquad \Delta_2 = \begin{vmatrix}-1&1\\1&-3\end{vmatrix} = 2 > 0,\qquad \Delta_3 = \begin{vmatrix}-1&1&-1\\1&-3&-\tfrac{1}{2}\\-1&-\tfrac{1}{2}&-11\end{vmatrix} = -\frac{71}{4} < 0$$

奇数阶主子式为负、偶数阶主子式为正，故 $q_1(x)$ 是负定的。

(2) 同样地（交叉项系数各取一半）：

$$q_2(x) = \begin{bmatrix}x_1-x_2-x_3 & -x_1+4x_2-3x_3 & -x_1-3x_2+x_3\end{bmatrix}\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}$$

$$Q = \begin{bmatrix}1&-1&-1\\-1&4&-3\\-1&-3&1\end{bmatrix}$$

$$\Delta_1 = 1 > 0,\qquad \Delta_2 = \begin{vmatrix}1&-1\\-1&4\end{vmatrix} = 3 > 0,\qquad \Delta_3 = \begin{vmatrix}1&-1&-1\\-1&4&-3\\-1&-3&1\end{vmatrix} = -16 < 0$$

因此 $q_2(x)$ 不是正定的：$\Delta_3 < 0$ 说明 $Q$ 的特征值异号（迹为 $6 > 0$、行列式为 $-16 < 0$，即两个正特征值与一个负特征值），该二次型是不定的。

## Q4 李雅普诺夫稳定性 [15 分]

### 题目

给定系统模型

$$\dot x = \begin{bmatrix}0&2\\-2&-1\end{bmatrix}x,\qquad x = \begin{bmatrix}x_1\\x_2\end{bmatrix}$$

(1) 用李雅普诺夫间接法（第一法）验证系统稳定性。（5 分）

(2) 定义李雅普诺夫候选函数 $V(x) = x_1^2 + x_2^2$，用直接法（第二法）验证系统稳定性（提示：还应检查关于 $x_1$ 的条件）。（5 分）

(3) 再找出另一个李雅普诺夫函数 $W(x)$，用直接法验证系统稳定性。（5 分）

### 解答

(1) 间接法（第一法）

$$\det(\lambda I - A) = \begin{vmatrix}\lambda&-2\\2&\lambda+1\end{vmatrix} = \lambda^2 + \lambda + 4 = 0$$

$$\lambda = \frac{-1\pm\sqrt{1-16}}{2} = \frac{-1\pm\sqrt{15}\,i}{2}$$

即

$$\lambda_1 = \frac{-1-\sqrt{15}\,i}{2},\qquad \lambda_2 = \frac{-1+\sqrt{15}\,i}{2}$$

两个特征值都位于虚轴左侧（实部为 $-\tfrac{1}{2} < 0$），故系统的平衡点是渐近稳定的。

(2) 直接法（第二法）

$V(x) = x_1^2 + x_2^2$ 是正定函数。沿轨迹求导：

$$\dot V(x) = \frac{\partial V}{\partial x_1}\frac{dx_1}{dt} + \frac{\partial V}{\partial x_2}\frac{dx_2}{dt} = 2x_1\dot x_1 + 2x_2\dot x_2$$

代入 $\dot x_1 = 2x_2$、$\dot x_2 = -2x_1 - x_2$：

$$\dot V(x) = 2x_1(2x_2) + 2x_2(-2x_1 - x_2) = 4x_1x_2 - 4x_1x_2 - 2x_2^2 = -2x_2^2 \le 0$$

$\dot V(x)$ 是半负定的。按题目提示，还需检查 $\dot V = 0$ 时关于 $x_1$ 的条件：$\dot V = 0$ 当且仅当 $x_2 = 0$；若轨迹始终停留在集合 $\{x_2 = 0\}$ 内，则 $x_2 \equiv 0$，由 $\dot x_1 = 2x_2 = 0$ 知 $x_1$ 为常数，再由 $\dot x_2 = -2x_1 - x_2 = -2x_1 \equiv 0$ 得 $x_1 \equiv 0$，即只有原点 $x = 0$ 能一直停留在 $\dot V = 0$ 的集合中。由 LaSalle 不变性原理，系统的平衡点是渐近稳定的。

(3) 另一个李雅普诺夫函数

此小问为开放题，一种标准构造是取二次型函数 $W(x) = x^\top P x$，其中 $P$ 由李雅普诺夫方程

$$A^\top P + PA = -Q,\qquad Q = I$$

确定。设 $P = \begin{bmatrix}p_{11}&p_{12}\\p_{12}&p_{22}\end{bmatrix}$，把 $A^\top P + PA = -I$ 逐元素展开：

$$-4p_{12} = -1,\qquad 2p_{11} - p_{12} - 2p_{22} = 0,\qquad 4p_{12} - 2p_{22} = -1$$

解得 $p_{12} = \dfrac{1}{4}$、$p_{22} = 1$、$p_{11} = \dfrac{9}{8}$，即

$$P = \begin{bmatrix}\dfrac{9}{8}&\dfrac{1}{4}\\\dfrac{1}{4}&1\end{bmatrix}$$

$P$ 正定（$\Delta_1 = \tfrac{9}{8} > 0$，$\Delta_2 = \tfrac{17}{16} > 0$），于是

$$W(x) = \frac{9}{8}x_1^2 + \frac{1}{2}x_1x_2 + x_2^2$$

是正定函数，且沿轨迹

$$\dot W(x) = \dot x^\top P x + x^\top P \dot x = x^\top (A^\top P + PA)\,x = -(x_1^2 + x_2^2) < 0,\qquad x \ne 0$$

即 $\dot W$ 负定，故系统的平衡点是渐近稳定的（用了与 (2) 不同的李雅普诺夫函数，得到同一结论）。

## Q5 高斯分布的期望与协方差 [15 分]

### 题目

高斯分布又称正态分布，在机器人中常用来建模传感器测量噪声与初始机器人位置估计。它为表示传感器数据与机器人定位中的不确定性提供了数学框架。通过假定传感器测量噪声和初始估计服从高斯分布，机器人算法可以有效地刻画并处理环境中的不确定性。对于高斯随机变量 $x \sim \mathcal{N}(\mu, \Sigma)$，证明

$$\mathbb{E}[xx^\top] = \Sigma + \mu\mu^\top$$

（15 分）

### 解答

由协方差的定义

$$\Sigma = \mathbb{E}\big[(x-\mu)(x-\mu)^\top\big] = \mathbb{E}\big[xx^\top - x\mu^\top - \mu x^\top + \mu\mu^\top\big] = \mathbb{E}[xx^\top] - \mathbb{E}\big[x\mu^\top + \mu x^\top\big] + \mu\mu^\top$$

利用期望的线性性与 $\mathbb{E}[x] = \mu$（$\mu$ 为常向量，转置可取到期望之外）：

$$\mathbb{E}[x\mu^\top] = \mathbb{E}[x]\,\mu^\top = \mu\mu^\top,\qquad \mathbb{E}[\mu x^\top] = \mu\,\mathbb{E}[x]^\top = \mu\mu^\top$$

于是

$$\Sigma = \mathbb{E}[xx^\top] - \mu\mu^\top - \mu\mu^\top + \mu\mu^\top = \mathbb{E}[xx^\top] - \mu\mu^\top$$

移项即得

$$\mathbb{E}[xx^\top] = \Sigma + \mu\mu^\top$$

证毕。
