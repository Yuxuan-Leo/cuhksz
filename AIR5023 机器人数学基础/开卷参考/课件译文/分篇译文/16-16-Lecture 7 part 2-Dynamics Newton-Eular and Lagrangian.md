## 第 1 页
### 第 7 讲：动力学——牛顿-欧拉法与拉格朗日法（Lecture 7: Dynamics Newton-Euler and Lagrangian）

Xiaoqiang JI

## 第 2 页
### 数学工具（Mathematical Tools）

建立动力学模型的数学工具（Mathematical Tools for Dynamics Formulation）：

- 牛顿-欧拉方程（Newton-Euler equations）
  - 牛顿方程（Newton equations，平动）
  - 欧拉方程（Euler equations，转动）
- 拉格朗日方程（Lagrangian equations）
  - 从能量的角度建立动力学模型

两种工具都会给出相同的结果（即动力学方程）。

## 第 3 页
### 一页总结（One-Page Summary）

**牛顿-欧拉方法**，基于刚体动力学（rigid body dynamics）的原理

1 牛顿方程

$$F = m\dot{v}_c$$

2 欧拉方程

$$\tau = {}^C I\dot{\omega} + \omega \times {}^C I\omega$$

**拉格朗日方法**，基于能量

$$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}}\right) - \frac{\partial L}{\partial q} = \tau$$

其中 $L$ 是拉格朗日函数（动能 − 势能）：

$$L(q,\dot{q}) = E_k(q,\dot{q}) - E_p(q)$$

## 第 4 页
1 质量分布（Mass Distribution）

2 牛顿-欧拉（Newton-Euler）

3 拉格朗日（Lagrangian）

## 第 5 页
### 从线量到角量（From Linear to Angular）

线量（Linear）与角量（Angular）的对应关系：

- 惯量（Inertia）：线量——质量（mass）$m$；角量——惯性张量（inertia tensor）$I$
- 速度（Velocity）：线量——线速度（linear velocity）$v$；角量——角速度（angular velocity）$\omega$
- 加速度（Acceleration）：线量——线加速度 $a$；角量——角加速度 $\alpha$
- 动量（Momentum）：线量——$mv$；角量——$I\omega$
- 驱动（Driving）：线量——外力，即力（force）$F$；角量——力矩（torque）$\tau$
- 方程（Equation）：线量——$F = ma$；角量——$\tau = I\alpha + \omega \times I\omega$

## 第 6 页
### 质量与转动惯量（Mass and Moment of Inertia）

从质量（mass）$m$ 到转动惯量（moment of inertia）$J$：

对单个质点（particle）：

$$J = mr^2$$

其中 $r$ 是到转轴（axis of rotation）的距离。

**Remark（注记）**

- 质量：标量（scalar）。
- 转动惯量：标量。

## 第 7 页
### 转动惯量（续）（Moment of Inertia - Cont'd）

对于由多个质点组成的物体：

$$J = \sum_i m_i r_i^2$$

$$J_a = mR^2 + mR^2 = 2mR^2 \qquad J_b = m(0)^2 + m(2R)^2 = 4mR^2$$

## 第 8 页
### 转动惯量（续）（Moment of Inertia - Cont'd）

用一小块无穷小质量（infinitesimally small piece of mass）来计算它对总转动惯量的贡献：

$$J = \int r^2\, dm$$

## 第 9 页
### 惯性张量（Inertia Tensor）

- 转动惯量：绕一根轴转动；
- 惯性张量：绕一个点转动。
- 物体的惯性张量描述该物体在三维空间中的质量分布（mass distribution）。
- 坐标系 $\{A\}$ 固连（attached）在该刚体上。
- 向量 ${}^A P$ 定位微分体积元（differential volume element）$dv$。

## 第 10 页
### 惯性张量（续）（Inertia Tensor - Cont'd）

相对于坐标系 $\{A\}$ 的惯性张量，写成 $3 \times 3$ 矩阵形式：

$${}^A I = \begin{bmatrix} I_{xx} & -I_{xy} & -I_{xz} \\ -I_{xy} & I_{yy} & -I_{yz} \\ -I_{xz} & -I_{yz} & I_{zz} \end{bmatrix}$$

其中各标量元素由下式给出：

$$I_{xx} = \iiint_V \left(y^2 + z^2\right)\rho\, dv \qquad I_{xy} = \iiint_V xy\rho\, dv$$

$$I_{yy} = \iiint_V \left(x^2 + z^2\right)\rho\, dv \qquad I_{xz} = \iiint_V xz\rho\, dv$$

$$I_{zz} = \iiint_V \left(x^2 + y^2\right)\rho\, dv \qquad I_{yz} = \iiint_V yz\rho\, dv$$

- 转动惯量（moments of inertia）
- 惯性积（products of inertia）

## 第 11 页
### 惯性张量：示例（Inertia Tensor: Example）

求密度（density）均匀为 $\rho$ 的长方体（rectangular body）相对于坐标系 $\{A\}$ 的惯性张量。

（图：一个长方体与坐标系 $\{A\}$ 的示意图，图中标出三个方向的尺寸。）

## 第 12 页
### 惯性张量：示例（续）（Inertia Tensor: Example Cont'd）

$$\begin{aligned} I_{xx} &= \int_0^h\int_0^l\int_0^w \left(y^2 + z^2\right)\rho\, dx\, dy\, dz \\ &= \int_0^h\int_0^l \left(y^2 + z^2\right) w\rho\, dy\, dz \\ &= \int_0^h \left(\frac{l^3}{3} + z^2 l\right) w\rho\, dz \\ &= \left(\frac{h l^3 w}{3} + \frac{h^3 l w}{3}\right)\rho \\ &= \frac{m}{3}\left(l^2 + h^2\right) \end{aligned}$$

其中 $m = \rho l w h$ 是总质量。类似地，

$$I_{yy} = \frac{m}{3}\left(w^2 + h^2\right)$$

$$I_{zz} = \frac{m}{3}\left(l^2 + w^2\right)$$

## 第 13 页
### 惯性张量：示例（续）（Inertia Tensor: Example Cont'd）

对惯性积：

$$\begin{aligned} I_{xy} &= \int_0^h\int_0^l\int_0^w xy\rho\, dx\, dy\, dz \\ &= \int_0^h\int_0^l \frac{w^2}{2} y\rho\, dy\, dz \\ &= \int_0^h \frac{w^2 l^2}{4}\rho\, dz \\ &= \frac{m}{4} wl \end{aligned}$$

类似地，我们得到 $I_{xz} = \frac{m}{4}hw$ 与 $I_{yz} = \frac{m}{4}hl$。因此，

$${}^A I = \begin{bmatrix} \frac{m}{3}\left(l^2 + h^2\right) & -\frac{m}{4}wl & -\frac{m}{4}hw \\ -\frac{m}{4}wl & \frac{m}{3}\left(w^2 + h^2\right) & -\frac{m}{4}hl \\ -\frac{m}{4}hw & -\frac{m}{4}hl & \frac{m}{3}\left(l^2 + w^2\right) \end{bmatrix}$$

## 第 14 页
### 惯性张量：示例（续）（Inertia Tensor: Example Cont'd）

惯性张量是参考坐标系（reference frame）的位置与姿态的函数。

如果把 ${}^A I$ 改在另一个坐标系中描述，例如原点位于物体质心（center of mass）的坐标系，那么就很容易求出

$${}^C I_{zz} = \frac{m}{12}\left(w^2 + l^2\right)$$

$${}^C I_{xy} = 0$$

其他元素由对称性（symmetry）得到。写在质心处坐标系中的惯性张量为

$${}^C I = \begin{bmatrix} \frac{m}{12}\left(h^2 + l^2\right) & 0 & 0 \\ 0 & \frac{m}{12}\left(w^2 + h^2\right) & 0 \\ 0 & 0 & \frac{m}{12}\left(l^2 + w^2\right) \end{bmatrix}$$

## 第 15 页
### 惯性张量：补充要点（Inertia Tensor: Additional Memos）

**Remark（注记）**

- 如果参考坐标系的两根轴构成该物体质量分布的对称面（plane of symmetry），那么以垂直于该对称面的那个坐标作为下标的惯性积将为零。
- 转动惯量必须始终为正；惯性积可正可负。
- 三个转动惯量之和在参考坐标系姿态改变时保持不变。
- 惯性张量的特征值（eigenvalue）就是物体的主转动惯量（principal moments），相应的特征向量（eigenvector）就是主轴（principal axes）。

## 第 16 页
1 质量分布（Mass Distribution）

2 牛顿-欧拉（Newton-Euler）

3 拉格朗日（Lagrangian）

## 第 17 页
### 第 1 部分：牛顿方程（Part 1: Newton's Equations）

### 牛顿方程（Newton's Equation）

若某刚体的质心（center of mass）以加速度 $\dot{v}_C$ 加速，则作用在质心上、并引起该加速度的力 $F$ 由牛顿方程给出

$$F = m\dot{v}_C$$

其中 $m$ 是该物体的总质量。

## 第 18 页
### 第 2 部分：欧拉方程（Part 2: Euler's Equations）

### 欧拉方程（Euler's Equation）

若刚体以角速度 $\omega$ 转动、且角加速度为 $\dot{\omega}$，则为引起该运动必须作用在该刚体上的力矩 $\tau$ 由欧拉方程给出

$$\tau = {}^C I\dot{\omega} + \omega \times {}^C I\omega$$

其中 ${}^C I$ 是该刚体的惯性张量，写在一个原点位于其质心的坐标系 $\{C\}$ 中。

## 第 19 页
### 对这两个方程的理解（Understanding of Both Equations）

- 力是动量（momentum）对时间的导数：$F = m\dot{v}$
- 力矩是角动量（angular momentum）对时间的导数：

$$\begin{aligned} \tau &= \frac{d}{dt}\left(I\omega\right) \\ &= I\frac{d\omega}{dt} + \frac{dI}{dt}\omega \\ &= I\frac{d\omega}{dt} + \left(\omega \times I\right)\omega \\ &= I\dot{\omega} + \omega \times I\omega \end{aligned}$$

关于 $\frac{dI}{dt} = \omega \times I$，请参考第 7.1 讲（Lecture 7.1）的第 16 页幻灯片。

## 第 20 页
### 例 1：用牛顿-欧拉方程求解（Example 1, by Newton-Euler's Equations）

（图：一个质量为 $m$ 的物体连在刚度为 $k$ 的弹簧上，外力 $F$ 作用在该物体上。）

$$F - kx = ma \qquad \Rightarrow \qquad F = ma + kx$$

## 第 21 页
### 例 2：用牛顿-欧拉方程求解（Example 2, by Newton-Euler's Equations）

已知量：$l_1, l_2, m_1, m_2, \theta_1, \theta_2, \dot{\theta}_1, \ddot{\theta}_1, \dot{\theta}_2, \ddot{\theta}_2$。求动力学方程，即 $\tau_1, \tau_2$ 作为关节位置、速度与加速度的函数。

为简单起见，我们假设全部质量都以质点（point mass）的形式存在，位于各连杆的远端（distal end）。

（图：两连杆平面机械臂的示意图，图中标出连杆长度 $l_1$、$l_2$ 与关节角 $\theta_1$、$\theta_2$。）

## 第 22 页
### 例 2：用牛顿-欧拉方程求解（续）（Example 2, by Newton-Euler's Equations - Cont'd）

定位各连杆质心的向量为

$$P_{C1} = \frac{1}{2} l_1 \hat{X}_1$$

$$P_{C2} = l_2 \hat{X}_2$$

由于质点假设，惯性张量也是零矩阵：

$${}^{C_1}I_1 = 0 \qquad {}^{C_2}I_2 = 0$$

末端执行器（end-effector）上没有力作用，所以

$$f_3 = 0 \qquad n_3 = 0$$

机器人的基座（base）不转动，所以

$$\omega_0 = 0 \qquad \dot{\omega}_0 = 0$$

## 第 23 页
### 例 2：用牛顿-欧拉方程求解（续）（Example 2, by Newton-Euler's Equations - Cont'd）

为了把重力（gravity）力包含进来：

$${}^0\dot{v}_0 = g\hat{Y}_0$$

相邻连杆坐标系之间的旋转：

$${}^i R_{i+1} = \begin{bmatrix} c_{i+1} & -s_{i+1} & 0 \\ s_{i+1} & c_{i+1} & 0 \\ 0 & 0 & 1 \end{bmatrix} \qquad {}^{i+1}R_i = \begin{bmatrix} c_{i+1} & s_{i+1} & 0 \\ -s_{i+1} & c_{i+1} & 0 \\ 0 & 0 & 1 \end{bmatrix}$$

## 第 24 页
### 例 2：用牛顿-欧拉方程求解（续）（Example 2, by Newton-Euler's Equations - Cont'd）

有了这些值，我们现在对每个关节迭代计算：

- 前向传播（forward propagation）：求速度与加速度
- 后向传播（backward propagation）：求力与力矩

对连杆 1：

$${}^1\omega_1 = \dot{\theta}_1\,{}^1\hat{Z}_1 = \begin{bmatrix} 0 \\ 0 \\ \dot{\theta}_1 \end{bmatrix}$$

$${}^1\dot{\omega}_1 = \ddot{\theta}_1\,{}^1\hat{Z}_1 = \begin{bmatrix} 0 \\ 0 \\ \ddot{\theta}_1 \end{bmatrix}$$

$${}^1\dot{v}_1 = \begin{bmatrix} c_1 & s_1 & 0 \\ -s_1 & c_1 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 0 \\ g \\ 0 \end{bmatrix} = \begin{bmatrix} g s_1 \\ g c_1 \\ 0 \end{bmatrix}$$

## 第 25 页
### 例 2：用牛顿-欧拉方程求解（续）（Example 2, by Newton-Euler's Equations - Cont'd）

$${}^1\dot{v}_{C1} = \begin{bmatrix} 0 \\ l_1\ddot{\theta}_1 \\ 0 \end{bmatrix} + \begin{bmatrix} -l_1\dot{\theta}_1^2 \\ 0 \\ 0 \end{bmatrix} + \begin{bmatrix} g s_1 \\ g c_1 \\ 0 \end{bmatrix} = \begin{bmatrix} -l_1\dot{\theta}_1^2 + g s_1 \\ l_1\ddot{\theta}_1 + g c_1 \\ 0 \end{bmatrix}$$

$${}^1 F_1 = \begin{bmatrix} -m_1 l_1\dot{\theta}_1^2 + m_1 g s_1 \\ m_1 l_1\ddot{\theta}_1 + m_1 g c_1 \\ 0 \end{bmatrix}$$

对连杆 2：

$${}^2\omega_2 = \begin{bmatrix} 0 \\ 0 \\ \dot{\theta}_1 + \dot{\theta}_2 \end{bmatrix}$$

$${}^2\dot{\omega}_2 = \begin{bmatrix} 0 \\ 0 \\ \ddot{\theta}_1 + \ddot{\theta}_2 \end{bmatrix}$$

## 第 26 页
### 例 2：用牛顿-欧拉方程求解（续）（Example 2, by Newton-Euler's Equations - Cont'd）

$${}^2\dot{v}_2 = \begin{bmatrix} c_2 & s_2 & 0 \\ -s_2 & c_2 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} -l_1\dot{\theta}_1^2 + g s_1 \\ l_1\ddot{\theta}_1 + g c_1 \\ 0 \end{bmatrix} = \begin{bmatrix} l_1\ddot{\theta}_1 s_2 - l_1\dot{\theta}_1^2 c_2 + g s_{12} \\ l_1\ddot{\theta}_1 c_2 + l_1\dot{\theta}_1^2 s_2 + g c_{12} \\ 0 \end{bmatrix}$$

$${}^2\dot{v}_{C2} = \begin{bmatrix} 0 \\ l_2\left(\ddot{\theta}_1 + \ddot{\theta}_2\right) \\ 0 \end{bmatrix} + \begin{bmatrix} -l_2\left(\dot{\theta}_1 + \dot{\theta}_2\right)^2 \\ 0 \\ 0 \end{bmatrix} + \begin{bmatrix} l_1\ddot{\theta}_1 s_2 - l_1\dot{\theta}_1^2 c_2 + g s_{12} \\ l_1\ddot{\theta}_1 c_2 + l_1\dot{\theta}_1^2 s_2 + g c_{12} \\ 0 \end{bmatrix}$$

$${}^2 F_2 = \begin{bmatrix} m_2 l_1\ddot{\theta}_1 s_2 - m_2 l_1\dot{\theta}_1^2 c_2 + m_2 g s_{12} - m_2 l_2\left(\dot{\theta}_1 + \dot{\theta}_2\right)^2 \\ m_2 l_1\ddot{\theta}_1 c_2 + m_2 l_1\dot{\theta}_1^2 s_2 + m_2 g c_{12} + m_2 l_2\left(\ddot{\theta}_1 + \ddot{\theta}_2\right) \\ 0 \end{bmatrix}$$

## 第 27 页
### 例 2：用牛顿-欧拉方程求解（续）（Example 2, by Newton-Euler's Equations - Cont'd）

然后我们向后传播以求出力矩。

从连杆 2 开始：

$${}^2 f_2 = {}^2 F_2$$

$${}^2 n_2 = \begin{bmatrix} 0 \\ 0 \\ m_2 l_1 l_2 c_2\ddot{\theta}_1 + m_2 l_1 l_2 s_2\dot{\theta}_1^2 + m_2 l_2 g c_{12} + m_2 l_2^2\left(\ddot{\theta}_1 + \ddot{\theta}_2\right) \end{bmatrix}$$

然后对连杆 1：

$${}^1 f_1 = \begin{bmatrix} c_2 & -s_2 & 0 \\ s_2 & c_2 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} m_2 l_1\ddot{\theta}_1 s_2 - m_2 l_1\dot{\theta}_1^2 c_2 + m_2 g s_{12} - m_2 l_2\left(\dot{\theta}_1 + \dot{\theta}_2\right)^2 \\ m_2 l_1\ddot{\theta}_1 c_2 + m_2 l_1\dot{\theta}_1^2 s_2 + m_2 g c_{12} + m_2 l_2\left(\ddot{\theta}_1 + \ddot{\theta}_2\right) \\ 0 \end{bmatrix} + \begin{bmatrix} -m_1 l_1\dot{\theta}_1^2 + m_1 g s_1 \\ m_1 l_1\ddot{\theta}_1 + m_1 g c_1 \\ 0 \end{bmatrix}$$

## 第 28 页
### 例 2：用牛顿-欧拉方程求解（续）（Example 2, by Newton-Euler's Equations - Cont'd）

$${}^1 n_1 = \begin{bmatrix} 0 \\ m_2 l_1 l_2 c_2\ddot{\theta}_1 + m_2 l_1 l_2 s_2\dot{\theta}_1^2 + m_2 l_2 g c_{12} + m_2 l_2^2\left(\ddot{\theta}_1 + \ddot{\theta}_2\right) \\ 0 \end{bmatrix} + \begin{bmatrix} 0 \\ 0 \\ m_1 l_1\ddot{\theta}_1 + m_1 l_1 g c_1 \end{bmatrix} + \begin{bmatrix} 0 \\ m_2 l_1^2\ddot{\theta}_1 - m_2 l_1 l_2 s_2\left(\dot{\theta}_1 + \dot{\theta}_2\right)^2 + m_2 l_1 g s_2 s_{12} \\ m_2 l_1 l_2 c_2\left(\ddot{\theta}_1 + \ddot{\theta}_2\right) + m_2 l_1 g c_2 c_{12} \end{bmatrix}$$

## 第 29 页
### 例 2：用牛顿-欧拉方程求解（续）（Example 2, by Newton-Euler's Equations - Cont'd）

最后，关节力矩由取出 ${}^i n_i$ 的 $\hat{Z}$ 分量得到：

$$\tau_1 = m_2 l_2^2\left(\ddot{\theta}_1 + \ddot{\theta}_2\right) + m_2 l_1 l_2 c_2\left(2\ddot{\theta}_1 + \ddot{\theta}_2\right) + (m_1 + m_2)l_1^2\ddot{\theta}_1 - m_2 l_1 l_2 s_2\dot{\theta}_2^2 - 2m_2 l_1 l_2 s_2\dot{\theta}_1\dot{\theta}_2 + m_2 l_2 g c_{12} + (m_1 + m_2)l_1 g c_1$$

$$\tau_2 = m_2 l_1 l_2 c_2\ddot{\theta}_1 + m_2 l_1 l_2 s_2\dot{\theta}_1^2 + m_2 l_2 g c_{12} + m_2 l_2^2\left(\ddot{\theta}_1 + \ddot{\theta}_2\right)$$

## 第 30 页
1 质量分布（Mass Distribution）

2 牛顿-欧拉（Newton-Euler）

3 拉格朗日（Lagrangian）

## 第 31 页
### 拉格朗日函数与拉格朗日方程（Lagrangian and Lagrangian Equation）

**定义**

拉格朗日函数（Lagrangian）是一个标量函数，定义为机械系统（mechanical system）的动能与势能之差。

$$L(q,\dot{q}) = E_k(q,\dot{q}) - E_p(q)$$

其中 $E_k$ 是动能（kinetic energy），$E_p$ 是势能（potential energy）。

**定理**

利用拉格朗日函数，机械系统的动力学即可用拉格朗日方程建模：

$$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}}\right) - \frac{\partial L}{\partial q} = \tau$$

## 第 32 页
### 拉格朗日函数与拉格朗日方程（续）（Lagrangian and Lagrangian Equation - Cont'd）

动能（kinetic energy）：

- 对质点：$k = \frac{1}{2}mv^2$
- 对刚体：$k = \frac{1}{2}mv^T v + \frac{1}{2}\omega^T I\omega$
- 对整个机器人：$E_k = \sum_{i=1}^n k_i$

势能（potential energy）：

- 通常是重力势能（gravitational potential energy）$u$
- 对整个机器人：$E_p = \sum_{i=1}^n u_i$

## 第 33 页
### 用拉格朗日方程建模的整体流程（Overall Flow for Modelling with Lagrangian Equation）

1 根据各关节安装坐标系，并选择关节变量（joint variable）；

2 计算机器人每个部件的动能与势能；

3 构造整个机器人的拉格朗日函数；

4 使用拉格朗日方程得到动力学方程。

## 第 34 页
### 例 1：用拉格朗日方程求解（Example 1, by Lagrangian Equation）

（图：与前面相同的质量-弹簧系统，弹簧刚度为 $k$，外力 $F$ 作用在该物体上。）

$$E_k = \frac{1}{2}mv^2 = \frac{1}{2}m\dot{x}^2$$

$$E_p = \frac{1}{2}kx^2$$

## 第 35 页
### 例 1：用拉格朗日方程求解（续）（Example 1, by Lagrangian Equation - Cont'd）

构造整个系统的拉格朗日函数：

$$L = E_k - E_p = \frac{1}{2}m\dot{x}^2 - \frac{1}{2}kx^2$$

求导：

$$\frac{\partial L}{\partial \dot{x}} = m\dot{x}$$

$$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{x}}\right) = m\ddot{x}$$

$$\frac{\partial L}{\partial x} = -kx$$

代入拉格朗日方程：

$$F = m\ddot{x} + kx$$

## 第 36 页

### 例 2：用拉格朗日方程求解（Example 2, by Lagrangian Equation）

已知量与机械臂示意图同上一小节的例 2（两连杆平面机械臂，全部质量以质点形式作用于连杆末端），下面改用拉格朗日方程推导。

## 第 37 页
### 例 2：用拉格朗日方程求解（续）（Example 2, by Lagrangian Equation - Cont'd）

由于质点假设，惯性张量也是零矩阵：

$${}^{C_1}I_1 = 0 \qquad {}^{C_2}I_2 = 0$$

动能：

$$k_1 = \frac{1}{2}m_1 v_1^2 + \frac{1}{2}I_1\omega_1^2 = \frac{1}{2}m_1 l_1^2\dot{\theta}_1^2$$

$$k_2 = \frac{1}{2}m_2 v_2^2 + \frac{1}{2}I_2\omega_2^2 = \frac{1}{2}m_2 v_2^2$$

由几何关系（geometry）我们有：$v_2^2 = \dot{x}_2^2 + \dot{y}_2^2$，并且

$$x_2 = l_1 c_1 + l_2 c_{12}$$

$$y_2 = l_1 s_1 + l_2 s_{12}$$

## 第 38 页
### 例 2：用拉格朗日方程求解（续）（Example 2, by Lagrangian Equation - Cont'd）

求导：

$$\dot{x}_2 = -l_1 s_1\dot{\theta}_1 - l_2 s_{12}\left(\dot{\theta}_1 + \dot{\theta}_2\right)$$

$$\dot{y}_2 = l_1 c_1\dot{\theta}_1 + l_2 c_{12}\left(\dot{\theta}_1 + \dot{\theta}_2\right)$$

于是 $v_2^2$ 为：

$$v_2^2 = \dot{x}_2^2 + \dot{y}_2^2 = \left(l_1^2 + 2l_1 l_2 c_2 + l_2^2\right)\dot{\theta}_1^2 + \left(2l_1 l_2 c_2 + 2l_2^2\right)\dot{\theta}_1\dot{\theta}_2 + l_2^2\dot{\theta}_2^2$$

动能：

$$E_k = k_1 + k_2$$

$$= \frac{1}{2}m_1 l_1^2\dot{\theta}_1^2 + \frac{1}{2}m_2\left[\left(l_1^2 + 2l_1 l_2 c_2 + l_2^2\right)\dot{\theta}_1^2 + \left(2l_1 l_2 c_2 + 2l_2^2\right)\dot{\theta}_1\dot{\theta}_2 + l_2^2\dot{\theta}_2^2\right]$$

## 第 39 页
### 例 2：用拉格朗日方程求解（续）（Example 2, by Lagrangian Equation - Cont'd）

势能：

取平衡位置（balancing position）$\theta_1 = \theta_2 = 0$ 作为重力势能的零参考点：

$$u_1 = m_1 g l_1 s_1$$

$$u_2 = m_2 g\left(l_1 s_1 + l_2 s_{12}\right)$$

$$E_p = (m_1 + m_2)gl_1 s_1 + m_2 g l_2 s_{12}$$

注意，势能各项不含 $\dot{\theta}$ 或 $\ddot{\theta}$。

求导以构造拉格朗日方程：

$$\frac{\partial E_p}{\partial \theta_1} = (m_1 + m_2)gl_1 c_1 + m_2 g l_2 c_{12}$$

$$\frac{\partial E_p}{\partial \theta_2} = m_2 g l_2 c_{12}$$

## 第 40 页
### 例 2：用拉格朗日方程求解（续）（Example 2, by Lagrangian Equation - Cont'd）

$$\frac{\partial E_k}{\partial \theta_1} = 0$$

$$\frac{\partial E_k}{\partial \theta_2} = -m_2 l_1 l_2 s_2\dot{\theta}_1^2 - m_2 l_1 l_2 s_2\dot{\theta}_1\dot{\theta}_2$$

为计算 $\frac{d}{dt}\frac{\partial L}{\partial \dot{q}}$ 这一项：

$$\frac{d}{dt}\frac{\partial L}{\partial \dot{\theta}_1} = m_1 l_1^2\ddot{\theta}_1 + m_2\left[-2l_1 l_2 s_2\dot{\theta}_2\dot{\theta}_1 + \left(l_1^2 + 2l_1 l_2 c_2 + l_2^2\right)\ddot{\theta}_1 - l_1 l_2 s_2\dot{\theta}_2^2 + \left(l_1 l_2 c_2 + l_2^2\right)\ddot{\theta}_2\right]$$

$$\frac{d}{dt}\frac{\partial L}{\partial \dot{\theta}_2} = m_2\left[-l_1 l_2 s_2\dot{\theta}_2\dot{\theta}_1 + \left(l_1 l_2 c_2 + l_2^2\right)\ddot{\theta}_1 + l_2^2\ddot{\theta}_2\right]$$

## 第 41 页
### 例 2：用拉格朗日方程求解（续）（Example 2, by Lagrangian Equation - Cont'd）

拉格朗日方程：

$$\tau_1 = \frac{d}{dt}\frac{\partial L}{\partial \dot{\theta}_1} - \frac{\partial L}{\partial \theta_1}$$

$$\tau_2 = \frac{d}{dt}\frac{\partial L}{\partial \dot{\theta}_2} - \frac{\partial L}{\partial \theta_2}$$

最终，

$$\tau_1 = m_2 l_2^2\left(\ddot{\theta}_1 + \ddot{\theta}_2\right) + m_2 l_1 l_2 c_2\left(2\ddot{\theta}_1 + \ddot{\theta}_2\right) + (m_1 + m_2)l_1^2\ddot{\theta}_1 - m_2 l_1 l_2 s_2\dot{\theta}_2^2 - 2m_2 l_1 l_2 s_2\dot{\theta}_1\dot{\theta}_2 + m_2 l_2 g c_{12} + (m_1 + m_2)l_1 g c_1$$

$$\tau_2 = m_2 l_1 l_2 c_2\ddot{\theta}_1 + m_2 l_1 l_2 s_2\dot{\theta}_1^2 + m_2 l_2 g c_{12} + m_2 l_2^2\left(\ddot{\theta}_1 + \ddot{\theta}_2\right)$$

与牛顿-欧拉方程得到的结果相同！
