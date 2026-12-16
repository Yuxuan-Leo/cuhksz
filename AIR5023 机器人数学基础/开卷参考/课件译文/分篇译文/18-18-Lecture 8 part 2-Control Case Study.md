## 第 1 页
### 第 8 讲：PID 与机械臂案例研究（Lecture 8: Case Study of PID and Manipulator）

Xiaoqiang JI

## 第 2 页
### 微分方程（Differential Equations）

本页是一张“微分方程速查表”（Differential Equations Cheatsheet），内容涉及一阶与二阶方程、常系数方程、欧拉-柯西方程、恰当方程、伯努利方程、待定系数法与常数变易法等；下面按主题列出要点。

**术语（Jargon）**
- 通解（General Solution）：一族函数，带有参数。
- 特解（Particular Solution）：不含任意参数。
- 奇解（Singular Solution）：无法由通解得到。

**线性方程（Linear Equations）**
$$y^{(n)}(x) + a_{n-1}(x)y^{(n-1)}(x) + \cdots + a_1(x)y'(x) + a_0(x)y(x) = f(x)$$

**一阶方程（1st-order）**
$F(y', y, x) = 0$，即 $y' + a(x)y = f(x)$；积分因子 $I.F. = e^{\int a(x)dx}$；解为 $y = C e^{\int a(x)dx}$。

**变量可分离（Variable Separable）**
$\dfrac{dy}{dx} = f(x, y)$，等价地 $A(x)dx + B(y)dy = 0$；解法：两边分别积分。

**零次齐次（Homogeneous of degree 0）**
$f(tx, ty) = t^0 f(x, y) = f(x, y)$；判别式：$f(x, y)f_{xy}(x, y) = f_x(x, y)f_y(x, y)$；作代换 $y = xv$，得 $\dfrac{dy}{dx} = v + x\dfrac{dv}{dx}$，从而化为变量可分离方程。

**恰当方程（Exact）**
$M(x, y)dx + N(x, y)dy = 0$ 可写成 $= dg(x, y)$，当且仅当 $\dfrac{\partial M}{\partial y} = \dfrac{\partial N}{\partial x}$；解法：分别求 $\int M\,dx$ 与 $\int N\,dy$，比较后定出 $g(x, y)$。

**伯努利方程（Bernoulli）**
$y' + p(x)y = q(x)y^n$；解法：作变量代换 $z = y^{1-n}$ 并除以 $y^n$。

**二阶齐次（2nd-order Homogeneous）**
$F(y'', y', y, x) = 0$，即 $y'' + a(x)y' + b(x)y = 0$；解：$y_h = c_1 y_1(x) + c_2 y_2(x)$。

**常系数（Constant Coefficients）**
特征方程（A.E.）$\lambda^2 + a\lambda + b = 0$。

- A. 实根：$y(x) = C_1 e^{\lambda_1 x} + C_2 e^{\lambda_2 x}$
- B. 单根：$y(x) = C_1 e^{\lambda x} + C_2 x e^{\lambda x}$
- C. 复根：$y(x) = e^{\alpha x}(C_1 \cos \beta x + C_2 \sin \beta x)$，其中 $\alpha = -\dfrac{a}{2}$，$\beta = \dfrac{\sqrt{4b-a^2}}{2}$

**降阶法（Reduction of Order - Method）**
若已知 $y_1$，令 $y_2 = v y_1$，按 $v''$、$v'$、$v$ 展开，并令 $z = v'$，求解降阶后的方程。

**朗斯基行列式（Wronskian，线性无关）**
$y_1(x)$ 与 $y_2(x)$ 线性无关，当且仅当
$$W(y_1, y_2)(x) = \begin{vmatrix} y_1 & y_2 \\ y_1' & y_2' \end{vmatrix} \neq 0$$

**欧拉-柯西方程（Euler-Cauchy Equation）**
$x^2 y'' + a x y' + b y = 0$，其中 $x \neq 0$；特征方程（A.E.）$\lambda(\lambda - 1) + a\lambda + b = 0$；解取 $y(x) = x^\lambda$ 的形式。

- A. 实根：$y(x) = C_1 x^{\lambda_1} + C_2 x^{\lambda_2}$，$x \neq 0$
- B. 单根：$y(x) = x^\lambda (C_1 + C_2 \ln|x|)$
- C. 复根（$\lambda_{1,2} = \alpha \pm i\beta$）：$y(x) = x^{\alpha}[C_1 \cos(\beta \ln|x|) + C_2 \sin(\beta \ln|x|)]$

**化为常系数（Reduction to Constant Coefficients）**
用 $x = e^t$、$t = \ln x$，并借助链式法则把方程改写为关于 $t$ 的形式。

**二阶非齐次（2nd-order Non-Homogeneous）**
$F(y'', y', y, x) = 0$，即 $y'' + a(x)y' + b(x)y = f(x)$；解：$y = y_h + y_p = C_1 y_1(x) + C_2 y_2(x) + y_p(x)$。

**平移化简（Reduction by Translation）**
$y' = \dfrac{Ax + By + C}{Dx + Ey + F}$。

- 情形 I：两直线相交——令 $x = X + h$、$y = Y + k$，求出 $h$ 与 $k$，化为变量可分离方程求解后再平移回去。
- 情形 II：两直线平行（$A = B$，$D = E$）——令 $u = Ax + By$，$y' = \dfrac{u' - A}{B}$，解出后回代。

**情形 III（Case III）**
若 $M = y f(xy)$ 且 $N = x g(xy)$，则 $I(x, y) = \dfrac{1}{xM - yN}$。

**用积分因子化为恰当方程（Reduction to Exact via Integrating Factor）**
$I(x, y)[M(x, y)dx + N(x, y)dy] = 0$；若 $\dfrac{M_y - N_x}{M} \equiv h(y)$，则 $I(x, y) = e^{\int h(y)dx}$；若 $\dfrac{N_x - M_y}{N} \equiv g(x)$，则 $I(x, y) = e^{\int g(x)dx}$。

**待定系数法（Method of Undetermined Coefficients / “Guesswork”）**
设 $y(x)$ 与 $f(x)$ 取相同形式，系数待定。可用形式：

- $P_n(x)$
- $P_n(x)e^{ax}$
- $e^{ax}(P_n(x)\cos bx + Q_n(x)\sin bx)$

失效情形：若 $f(x)$ 的任何一项是 $y_h$ 的解，则把 $y_p$ 乘以 $x$ 并重复，直到可行。

**常数变易法（参数变易法，Variation of Parameters / Lagrange Method）**
更一般，但需要先知道 $y_h$：
$$y_p = v_1 y_1 + v_2 y_2 + \cdots + v_n y_n$$
$$v_1' y_1 + \cdots + v_n' y_n = 0$$
$$v_1' y_1' + \cdots + v_n' y_n' = 0$$
$$\cdots + \cdots + \cdots = 0$$
$$v_1' y_1^{(n-1)} + \cdots + v_n' y_n^{(n-1)} = \varphi(x)$$
解出所有 $v_i'$ 并积分。

**叠加原理（Principle of Superposition）**
若 $y'' + ay' + by = f_1(x)$ 的解为 $y_1(x)$，$y'' + ay' + by = f_2(x)$ 的解为 $y_2(x)$，则 $y'' + ay' + by = f(x) = f_1(x) + f_2(x)$ 的解为 $y(x) = y_1(x) + y_2(x)$。

## 第 3 页
- 1 案例研究：PID 控制（Case Study: PID Control）
- 2 案例研究：机械臂控制（Case Study: Manipulator Control）
- 3 系统稳定性（System Stability）

## 第 4 页
### PID 控制器（PID Controller）

**控制器设计（Controller Design）**

著名的 PID（比例-积分-微分，Proportional-Integral-Derivative）控制器：
$$u = k_p e + k_i \int e\,dt + k_d \dot e$$

其中

- $k_p$：比例增益（proportional gain，对应当前）
- $k_i$：积分增益（integral gain，对应过去）
- $k_d$：微分增益（derivative gain，对应未来）

## 第 5 页
### 二阶系统的典型例子（Typical Example of a Second-Order System）

已知量：

- $m$：物块的质量
- $k$：弹簧的刚度（stiffness）
- $b$：摩擦系数（coefficient of friction）

因此，系统动力学模型（System Dynamics Model）：
$$m\ddot x + b\dot x + kx = 0$$

## 第 6 页
### 对控制律的进一步理解（Further Understanding of the Control Law）

**控制器设计（Controller Design）**

提出一种控制律，它根据位置传感器的反馈（feedback）计算输出力：
$$f = -k_p x - k_d \dot x$$

于是闭环系统的动力学为：
$$m\ddot x + b\dot x + kx = -k_p x - k_d \dot x$$

或写成
$$m\ddot x + (b + k_d)\dot x + (k + k_p)x = 0$$

对闭环系统而言：

- $k_p \uparrow$：相当于增大弹簧的刚度
- $k_d \uparrow$：相当于增大摩擦系数
- $k_i$：进一步引入以减小稳态误差（steady-state error）。

## 第 7 页
### 更多 PID 控制教程 —— 工程应用（More Tutorials on PID Control - Engineering Application）

一个平衡机器人（balancing robot）的例子：
https://www.youtube.com/watch?v=Gpm-TI21x9s

## 第 8 页
### 更多 PID 控制教程 —— 参数整定（More Tutorials on PID Control - Parameter Tuning）

每个参数整定的效果：
https://www.bilibili.com/video/BV15G4y157MC

## 第 9 页
### 更多 PID 控制教程 —— 理解各个参数（More Tutorials on PID Control - Understanding Each Parameter）

一个更详细的教程：
https://www.bilibili.com/video/BV1zM4y157pk

## 第 11 页
### 二连杆机械臂示例（The Two-Link Manipulator Example）

已知量：$l_1$、$l_2$、$m_1$、$m_2$、$\theta_1$、$\theta_2$、$\dot\theta_1$、$\ddot\theta_1$、$\dot\theta_2$、$\ddot\theta_2$。求动力学（dynamics）方程，即把 $\tau_1$、$\tau_2$ 表示为关节（joint）位置、速度与加速度的函数。

为简单起见，假设所有质量都集中于每个连杆（link）的远端，视为质点。

（图：两连杆平面机械臂的几何示意，标出连杆长度 $l_1$、$l_2$ 与关节角 $\theta_1$、$\theta_2$。）

## 第 12 页
### 用拉格朗日方程建立动力学（Dynamics Formulation by Lagrangian Equation）

拉格朗日方程（Lagrangian Equations）：
$$\tau_1 = \frac{d}{dt}\frac{\partial L}{\partial \dot\theta_1} - \frac{\partial L}{\partial \theta_1}$$
$$\tau_2 = \frac{d}{dt}\frac{\partial L}{\partial \dot\theta_2} - \frac{\partial L}{\partial \theta_2}$$

动力学：
$$ \tau_1 = m_2 l_2^2\left(\ddot\theta_1 + \ddot\theta_2\right) + m_2 l_1 l_2 c_2\left(2\ddot\theta_1 + \ddot\theta_2\right) + (m_1 + m_2) l_1^2 \ddot\theta_1 $$
$$ \qquad - m_2 l_1 l_2 s_2 \dot\theta_2^2 - 2 m_2 l_1 l_2 s_2 \dot\theta_1 \dot\theta_2 + m_2 l_2 g c_{12} + (m_1 + m_2) l_1 g c_1 $$
$$ \tau_2 = m_2 l_1 l_2 c_2 \ddot\theta_1 + m_2 l_1 l_2 s_2 \dot\theta_1^2 + m_2 l_2 g c_{12} + m_2 l_2^2\left(\ddot\theta_1 + \ddot\theta_2\right) $$

## 第 13 页
### 动力学方程（Dynamics Equations）

把动力学方程整理成矩阵形式：
$$\tau = M(q)\ddot q + V(q, \dot q) + G(q)$$

其中

- $M(q)$：机械臂的 $n \times n$ 质量矩阵（mass matrix）
- $V(q, \dot q)$：$n \times 1$ 的离心力与科氏力项向量
- $G(q)$：$n \times n$ 的重力项向量
- 本例中 $n = 2$。

一个统一的方程——便于分析。

它显示了动力学的结构，但隐藏了细节。

## 第 14 页
### 动力学方程（续，Dynamics Equations - Cont’d）

隐藏的细节：
$$ M(q) = \begin{bmatrix} l_2^2 m_2 + 2 l_1 l_2 m_2 c_2 + l_1^2 (m_1 + m_2) & l_2^2 m_2 + l_1 l_2 m_2 c_2 \\ l_2^2 m_2 + l_1 l_2 m_2 c_2 & l_2^2 m_2 \end{bmatrix} $$
$$ V(q, \dot q) = \begin{bmatrix} -m_2 l_1 l_2 s_2 \dot\theta_2^2 - 2 m_2 l_1 l_2 s_2 \dot\theta_1 \dot\theta_2 \\ m_2 l_1 l_2 s_2 \dot\theta_1^2 \end{bmatrix} $$
$$ G(q) = \begin{bmatrix} m_2 l_2 g c_{12} + (m_1 + m_2) l_1 g c_1 \\ m_2 l_2 g c_{12} \end{bmatrix} $$

注：任何机械臂的质量矩阵都是对称且正定（positive definite）的，因此总是可逆的。

## 第 15 页
### 动力学方程（续，Dynamics Equations - Cont’d）

考虑更一般的形式，其中还包含摩擦力（更接近真实情况）：
$$\tau_{\text{friction}} = F(\theta, \dot\theta)$$

因此，运动方程（equation of motion）变为：
$$\tau = M(\theta)\ddot\theta + V(\theta, \dot\theta) + G(\theta) + F(\theta, \dot\theta)$$

仍然考虑分块控制器方案（partitioned controller scheme）：
$$\tau = \alpha \tau' + \beta$$

如下选择将得到单位质量模型（unit mass model）：
$$\alpha = M(\theta)$$
$$\beta = V(\theta, \dot\theta) + G(\theta) + F(\theta, \dot\theta)$$

## 第 16 页
### 控制框图（Control Diagram）

一个基于模型的机械臂控制系统。

（图：基于模型的机械臂控制框图，由参考输入、前馈/反馈控制律与被控机械臂组成，通过计算力矩或逆动力学思路进行控制。）

## 第 17 页
### 机械臂的控制（Control of a Manipulator）

**控制器设计（Controller Design）**
$$\tau' = \ddot q_d + K_v \dot E + K_p E$$

其中 $E = q_d - q$ 为误差矩阵（error matrix）。

于是闭环系统由误差方程刻画：
$$\ddot E + K_v \dot E + K_p E = 0$$

注意 $K_v$、$K_p$ 都是对角矩阵（本例中为 $2 \times 2$）。对每个关节（joint）：
$$\ddot e_1 + k_{v1}\dot e + k_{k1}e = 0$$
$$\ddot e_2 + k_{v2}\dot e + k_{k2}e = 0$$

## 第 19 页
### 系统稳定性的初步考察（An Initial Look at System Stability）

开环动力学（open-loop dynamics）：
$$m\ddot x + b\dot x + kx = 0$$

系统的总能量：
$$E = \frac{1}{2} m \dot x^2 + \frac{1}{2} k x^2$$

## 第 20 页
### 系统稳定性的初步考察（续，An Initial Look at System Stability - Cont’d）

系统的总能量 $E \geq 0$（当然）
$$E = \frac{1}{2} m \dot x^2 + \frac{1}{2} k x^2$$

总能量的变化率：
$$\dot E = m\dot x \ddot x + k x \dot x$$

代入 $m\ddot x = -b\dot x - kx$ 得：
$$\dot E = -b\dot x^2$$

$b$ 总是大于 0，因此：
$$\dot E \leq 0$$

## 第 22 页
### 系统稳定性的初步考察（续，An Initial Look at System Stability - Cont’d）

- 总能量 $E \geq 0$
- 总能量对时间的导数 $\dot E \leq 0$

除非 $\dot x = 0$，能量总是在离开系统。

然而无论初始位置如何，以任意初始位置或能量出发，系统都会不断损失能量，直到静止下来。

静止位置：（稳态：$\ddot x = 0$，$\dot x = 0$）

因此 $kx = 0 \Rightarrow x = 0$。

这就是著名的李雅普诺夫稳定性判据（Lyapunov stability criterion）！（李雅普诺夫第二方法）
