# AIR5023 Assignment 2

说明（Instructions）：

所有题目都需清晰展示推理过程与中间步骤。

可以使用教材、讲义与参考文献，但须独立完成工作。

提交单个 PDF 文件作为解答。

记号：齐次变换矩阵记为 $A$（下标表示与连杆/关节的对应关系），关节角记为 $\theta$，连杆长度记为 $a$ 或 $L$，连杆扭转角记为 $\alpha$，连杆偏距记为 $d$。

## Q1 D-H 参数存在唯一性证明 [30 分]

### 题目

在机器人应用中，选取参考坐标系时一种常用的约定是 Denavit-Hartenberg 约定，简称 D-H 约定。在该约定下，每个齐次变换 $A_i$ 都表示为四个基本变换的乘积：

$$A_i=R_{z,\theta_i}\operatorname{Trans}_{z,d_i}\operatorname{Trans}_{x,a_i}R_{x,\alpha_i}$$
$$=\begin{bmatrix}\cos\theta_i&-\sin\theta_i&0&0\\\sin\theta_i&\cos\theta_i&0&0\\0&0&1&0\\0&0&0&1\end{bmatrix}\begin{bmatrix}1&0&0&0\\0&1&0&0\\0&0&1&d_i\\0&0&0&1\end{bmatrix}\begin{bmatrix}1&0&0&a_i\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{bmatrix}\begin{bmatrix}1&0&0&0\\0&\cos\alpha_i&-\sin\alpha_i&0\\0&\sin\alpha_i&\cos\alpha_i&0\\0&0&0&1\end{bmatrix}$$
$$=\begin{bmatrix}\cos\theta_i&-\sin\theta_i\cos\alpha_i&\sin\theta_i\sin\alpha_i&a_i\cos\theta_i\\\sin\theta_i&\cos\theta_i\cos\alpha_i&-\cos\theta_i\sin\alpha_i&a_i\sin\theta_i\\0&\sin\alpha_i&\cos\alpha_i&d_i\\0&0&0&1\end{bmatrix}\qquad(1)$$

其中 $a_i$（连杆长度 link length）、$\alpha_i$（连杆扭转角 link twist）、$d_i$（连杆偏距 link offset）与 $\theta_i$（关节角 joint angle）是与连杆 $i$ 和关节 $i$ 相关联的参数。假设给定两个坐标系（坐标系 0 与坐标系 1），它们之间存在一个唯一的齐次变换矩阵 $A$，把坐标从坐标系 1 映射到坐标系 0。假设这两个坐标系满足两个条件：

(DH1) 轴 $x_1$ 垂直于轴 $z_0$。

(DH2) 轴 $x_1$ 与轴 $z_0$ 相交。

我们的目标是证明 $A=R_{z,\theta}\operatorname{Trans}_{z,d}\operatorname{Trans}_{x,a}R_{x,\alpha}$，即式 (1)。

(1) 证明四个参数 $\theta,a,d,\alpha$ 的存在性。[15 分]

(2) 证明四个参数 $\theta,a,d,\alpha$ 的唯一性。[15 分]

### 解答

(1) 存在性

令 $A=\begin{bmatrix}R&\vec p\\0&1\end{bmatrix}$ 为由坐标系 1 到坐标系 0 的齐次变换，其中 $R\in SO(3)$ 是旋转矩阵，$\vec p\in\mathbb R^3$ 是 $O_1$ 在坐标系 0 中的位置矢量。我们将通过由给定坐标系构造出这些参数、再验证相应的变换确实给出 $A$，来证明它们的存在性。

设 $x_1$ 在 $x_0y_0$ 平面上的投影为 $x_1'=\operatorname{proj}_{x_0y_0}x_1$。由条件 (DH1)，$x_1'$ 与 $x_1$ 具有相同的方向矢量，且 $x_1'\in x_0y_0$ 平面。定义 $\theta=\angle(x_0,x_1')$，则旋转矩阵
$$R_{z,\theta}=\begin{bmatrix}\cos\theta&-\sin\theta&0\\\sin\theta&\cos\theta&0\\0&0&1\end{bmatrix},$$
绕旋转轴 $z_0$ 转动坐标系 0，使 $x_0$ 与 $x_1'$ 对齐，记新坐标系为 $0'$。

令 $P$ 为由 (DH2) 得到的 $z_0$ 与 $x_1$ 的交点。定义 $d=O_0P$ 为沿 $z_0$ 从 $O_0$ 到 $P$ 的距离。于是平移矩阵
$$\operatorname{Trans}_{z,d}=\begin{bmatrix}1&0&0&0\\0&1&0&0\\0&0&1&d\\0&0&0&1\end{bmatrix},$$
把坐标系 $0'$ 沿 $z_0$ 平移 $d$，记新坐标系为 $0''$。在坐标系 $0''$ 中，轴 $x_{0''}$ 与 $x_1$ 重合。定义 $a=PO_1$ 为沿 $x_1$ 从 $P$ 到 $O_1$ 的有向距离。于是平移矩阵
$$\operatorname{Trans}_{x,a}=\begin{bmatrix}1&0&0&a\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{bmatrix},$$
把坐标系 $0''$ 沿 $x_{0''}$ 平移 $a$，记新坐标系为 $0'''$。

最后，令 $\alpha$ 为 $z_0$ 与 $z_1$ 之间以 $x_1$ 为旋转轴的夹角。于是旋转矩阵
$$R_{x,\alpha}=\begin{bmatrix}1&0&0\\0&\cos\alpha&-\sin\alpha\\0&\sin\alpha&\cos\alpha\end{bmatrix},$$
把 $z_{0'''}$ 与 $z_1$ 对齐。按顺序把这些变换相乘，得到
$$A=R_{z,\theta}\operatorname{Trans}_{z,d}\operatorname{Trans}_{x,a}R_{x,\alpha},$$
这就证明了参数的存在性。

(2) 唯一性

假设存在另一组参数 $\theta',a',d',\alpha'$ 同样满足
$$A=R_{z,\theta'}\operatorname{Trans}_{z,d'}\operatorname{Trans}_{x,a'}R_{x,\alpha'}.$$

$d$ 的唯一性：$d'=A_{34}=d$。

$\theta$ 的唯一性：$\theta'=\tan^{-1}\left(\frac{A_{21}}{A_{11}}\right)=\theta$。

$a$ 的唯一性：$a'=\frac{A_{14}}{\cos\theta'}=\frac{A_{14}}{\cos\theta}=a$。

$\alpha$ 的唯一性：$\alpha'=\tan^{-1}\left(\frac{A_{32}}{A_{33}}\right)=\alpha$。

因此所有参数都被唯一确定，该分解是唯一的。

## Q2 两连杆平面机械臂雅可比分析 [50 分]

### 题目

考虑一个简化的平面机械臂，它由两个长度分别为 $L_1$ 与 $L_2$ 的连杆组成，关节角为 $\theta_1$ 与 $\theta_2$（如图 1 所示）。末端执行器在笛卡尔坐标系中的位置可由下列方程描述：
$$x=L_1\cos(\theta_1)+L_2\cos(\theta_1+\theta_2)$$
$$y=L_1\sin(\theta_1)+L_2\sin(\theta_1+\theta_2)\qquad(2)$$

假设 $L_1=1$ m，$L_2=1$ m，且在当前时刻 $\theta_1=45^\circ$，$\theta_2=30^\circ$。

(1) 在机器人操作臂的语境下定义雅可比矩阵，即 $J(\theta_1,\theta_2)$。指出该机械臂雅可比矩阵的行数与列数，并解释其各行与各列的意义（即它们分别关联到什么）。[10 分]

(2) 推导并计算该两连杆平面机械臂的雅可比矩阵。[10 分]

(3) 计算 (2) 中所得雅可比矩阵的伪逆，记为 $J^\dagger$。检验该伪逆是否满足下列条件：
$$JJ^\dagger J=J,\quad J^\dagger JJ^\dagger=J^\dagger,\quad (JJ^\dagger)^{\mathsf T}=JJ^\dagger,\quad (J^\dagger J)^{\mathsf T}=J^\dagger J\qquad(3)$$
[10 分]

(4) 说明该机械臂的雅可比矩阵在什么条件下会奇异（即不可逆）。[20 分]

### 解答

末端执行器位置表示为
$$x=L_1\cos\theta_1+L_2\cos(\theta_1+\theta_2),\qquad y=L_1\sin\theta_1+L_2\sin(\theta_1+\theta_2).$$

(1) 雅可比矩阵是偏导数构成的矩阵：
$$J=\begin{bmatrix}\frac{\partial x}{\partial\theta_1}&\frac{\partial x}{\partial\theta_2}\\\frac{\partial y}{\partial\theta_1}&\frac{\partial y}{\partial\theta_2}\end{bmatrix}.$$

共有 2 行 2 列。第一行对应各驱动器对坐标 $x$ 的影响，第二行对应坐标 $y$；第一列对应 $\theta_1$ 对坐标的影响，第二列对应 $\theta_2$ 的影响。

(2) 偏导数为
$$\frac{\partial x}{\partial\theta_1}=-L_1\sin\theta_1-L_2\sin(\theta_1+\theta_2),\qquad \frac{\partial x}{\partial\theta_2}=-L_2\sin(\theta_1+\theta_2),$$
$$\frac{\partial y}{\partial\theta_1}=L_1\cos\theta_1+L_2\cos(\theta_1+\theta_2),\qquad \frac{\partial y}{\partial\theta_2}=L_2\cos(\theta_1+\theta_2).$$

代入 $L_1=L_2=1$，$\theta_1=\pi/4$，$\theta_2=\pi/6$：
$$J=\begin{bmatrix}-\sin45^\circ-\sin75^\circ&-\sin75^\circ\\\cos45^\circ+\cos75^\circ&\cos75^\circ\end{bmatrix}.$$

(3) (2) 中的雅可比矩阵非奇异，因此 Moore-Penrose 伪逆 $J^\dagger=J^{-1}$。先计算行列式 $\det(J)$：
$$\det(J)=(-\sin45^\circ-\sin75^\circ)\cos75^\circ+\sin75^\circ(\cos45^\circ+\cos75^\circ)$$
$$=-\sin45^\circ\cos75^\circ+\sin75^\circ\cos45^\circ$$
$$=\sin30^\circ,$$
故逆矩阵为
$$J^\dagger=\frac{1}{\sin30^\circ}\begin{bmatrix}\cos75^\circ&\sin75^\circ\\-\cos45^\circ-\cos75^\circ&-\sin45^\circ-\sin75^\circ\end{bmatrix}.$$

伪逆条件均平凡地成立：

$JJ^\dagger J=J(J^{-1}J)=JI=J$；

$J^\dagger JJ^\dagger=J^{-1}(JJ^{-1})=J^{-1}I=J^\dagger$；

$(JJ^\dagger)^{\mathsf T}=I^{\mathsf T}=I=JJ^\dagger$；

$(J^\dagger J)^{\mathsf T}=I^{\mathsf T}=I=J^\dagger J$。

(4) 雅可比矩阵奇异当且仅当 $\det(J)=0$。由 (3) 知 $\det(J)=L_1L_2\sin\theta_2$。因此 $\det(J)=0$ 当且仅当 $\sin\theta_2=0$，即 $\theta_2=k\pi$（$k\in\mathbb Z$），这意味着：

$\theta_2=0$：两连杆完全伸展（共线），末端执行器丧失沿垂直于臂轴线方向运动的一个自由度；

$\theta_2=\pi$：两连杆完全折叠（反向共线），末端执行器同样丧失垂直方向的运动自由度。

## Q3 单自由度平面机械臂动力学建模 [20 分]

### 题目

考虑一个单自由度平面机械臂，它只有一根长度为 $L$、质量为 $m$ 的刚性连杆（如图 2 所示）。连杆的一端连接在固定的基座上，允许在平面内绕基座以角度 $\theta$ 转动。适用以下假设：

关节是转动关节，且无摩擦。

连杆质量均匀分布，其关于质心的转动惯量为 $I_c=\frac{1}{12}mL^2$。

重力向下作用，加速度为 $g$。

(1) 用 Newton-Euler 方程建立该臂的动力学。[10 分]

(2) 用 Lagrange 方程建立该臂的动力学。[10 分]

### 解答

(1) Newton-Euler 建模

我们对该单自由度平面臂采用 Newton-Euler 递推算法（前向运动学求加速度 + 反向运动学求力/力矩）（坐标系 0：基座坐标系，坐标系 1：末端执行器/连杆 1 坐标系，$z_0=z_1$ 垂直于该平面）。

对基座坐标系，有
$$\omega_0=\begin{bmatrix}0\\0\\0\end{bmatrix},\qquad \dot\omega_0=\begin{bmatrix}0\\0\\0\end{bmatrix},\qquad {}^0\dot v_0=\begin{bmatrix}0\\g\\0\end{bmatrix},\qquad {}^0R_1=\begin{bmatrix}\cos\theta&-\sin\theta&0\\\sin\theta&\cos\theta&0\\0&0&1\end{bmatrix}.$$

在末端执行器的坐标系中，我们先将运动学量由坐标系 0 变换到坐标系 1：
$${}^1\omega_1={}^1R_0\omega_0+\begin{bmatrix}0\\0\\\dot\theta\end{bmatrix}=\begin{bmatrix}0\\0\\\dot\theta\end{bmatrix},\qquad {}^1\dot\omega_1={}^1R_0\dot\omega_0+\begin{bmatrix}0\\0\\\ddot\theta\end{bmatrix}=\begin{bmatrix}0\\0\\\ddot\theta\end{bmatrix},$$
$${}^1\dot v_1={}^1R_0{}^0\dot v_0=\begin{bmatrix}g\sin\theta\\g\cos\theta\\0\end{bmatrix}.$$

质心 $C_1$ 的加速度为
$${}^1\dot v_{C_1}={}^1\dot v_1+{}^1\dot\omega_1\times{}^1r_{C_1}+{}^1\omega_1\times\left({}^1\omega_1\times{}^1r_{C_1}\right).$$

最后两项计算如下：
$${}^1\dot\omega_1\times{}^1r_{C_1}=\begin{bmatrix}0\\0\\\ddot\theta\end{bmatrix}\times\begin{bmatrix}L/2\\0\\0\end{bmatrix}=\begin{bmatrix}0\\(L/2)\ddot\theta\\0\end{bmatrix},$$
$${}^1\omega_1\times\left({}^1\omega_1\times{}^1r_{C_1}\right)=\begin{bmatrix}0\\0\\\ddot\theta\end{bmatrix}\times\left(\begin{bmatrix}0\\0\\\ddot\theta\end{bmatrix}\times\begin{bmatrix}L/2\\0\\0\end{bmatrix}\right)=\begin{bmatrix}-(L/2)\dot\theta^2\\0\\0\end{bmatrix}.$$

于是有
$${}^1\dot v_{C_1}=\begin{bmatrix}g\sin\theta\\g\cos\theta\\0\end{bmatrix}+\begin{bmatrix}0\\(L/2)\ddot\theta\\0\end{bmatrix}+\begin{bmatrix}-(L/2)\dot\theta^2\\0\\0\end{bmatrix}=\begin{bmatrix}g\sin\theta-\frac{L}{2}\dot\theta^2\\g\cos\theta+\frac{L}{2}\ddot\theta\\0\end{bmatrix}.$$

因此作用在连杆 1 上的惯性力为
$${}^1F_1=m\cdot{}^1\dot v_{C_1}=m\begin{bmatrix}g\sin\theta-\frac{L}{2}\dot\theta^2\\g\cos\theta+\frac{L}{2}\ddot\theta\\0\end{bmatrix}.$$

对反向过程，我们先在坐标系 1 中定义惯性张量
$${}^1I_1=\begin{bmatrix}0&0&0\\0&0&0\\0&0&I_c\end{bmatrix}=\begin{bmatrix}0&0&0\\0&0&0\\0&0&\frac{1}{12}mL^2\end{bmatrix}.$$

由 ${}^1f_1={}^1F_1$，关于坐标系 1 原点的惯性力矩为
$${}^1n_1={}^1I_1{}^1\dot\omega_1+{}^1\omega_1\times\left({}^1I_1{}^1\omega_1\right)+{}^1r_{C_1}\times{}^1F_1,$$
其中各项计算如下：
$${}^1I_1{}^1\dot\omega_1=\begin{bmatrix}0&0&0\\0&0&0\\0&0&\frac{1}{12}mL^2\end{bmatrix}\begin{bmatrix}0\\0\\\ddot\theta\end{bmatrix}=\begin{bmatrix}0\\0\\\frac{1}{12}mL^2\ddot\theta\end{bmatrix},$$
$${}^1\omega_1\times\left({}^1I_1{}^1\omega_1\right)=\begin{bmatrix}0\\0\\\dot\theta\end{bmatrix}\times\begin{bmatrix}0\\0\\\frac{1}{12}mL^2\dot\theta\end{bmatrix}=\begin{bmatrix}0\\0\\0\end{bmatrix},$$
$${}^1r_{C_1}\times{}^1F_1=\begin{bmatrix}L/2\\0\\0\end{bmatrix}\times m\begin{bmatrix}g\sin\theta-\frac{L}{2}\dot\theta^2\\g\cos\theta+\frac{L}{2}\ddot\theta\\0\end{bmatrix}=\begin{bmatrix}0\\0\\m\cdot\frac{L}{2}\left(g\cos\theta+\frac{L}{2}\ddot\theta\right)\end{bmatrix}.$$

因此，将各项求和得到
$${}^1n_1=\begin{bmatrix}0\\0\\\frac{1}{12}mL^2\ddot\theta\end{bmatrix}+\begin{bmatrix}0\\0\\0\end{bmatrix}+\begin{bmatrix}0\\0\\\frac{mgL}{2}\cos\theta+\frac{mL^2}{4}\ddot\theta\end{bmatrix}=\begin{bmatrix}0\\0\\\frac{mgL}{2}\cos\theta+\frac{1}{3}mL^2\ddot\theta\end{bmatrix}.$$

最终得到关节力矩：
$$\tau_1={}^1n_{1z}=\frac{1}{3}mL^2\ddot\theta+mg\frac{L}{2}\cos\theta.$$

(2) Lagrange 建模

质心速度为 $v_c=\frac{L}{2}\dot\theta$，故动能为
$$T=\frac{1}{2}mv_c^2+\frac{1}{2}I_c\dot\theta^2=\frac{1}{2}m\left(\frac{L}{2}\dot\theta\right)^2+\frac{1}{2}\cdot\frac{1}{12}mL^2\dot\theta^2=\frac{1}{6}mL^2\dot\theta^2.$$

令 $V=0$ 取在 $\theta=\pi/2$ 处，则质心高度 $h=\frac{L}{2}\sin\theta$，于是势能为
$$V=mg\frac{L}{2}\sin\theta.$$

于是有 $L=T-V$（此处 $L$ 为 Lagrange 量）。由 Lagrange 方程 $\frac{d}{dt}\left(\frac{\partial L}{\partial\dot\theta}\right)-\frac{\partial L}{\partial\theta}=\tau$，有
$$\frac{d}{dt}\left(\frac{1}{3}mL^2\dot\theta\right)-\left(-mg\frac{L}{2}\cos\theta\right)=\tau,$$
化简为
$$\tau=\frac{1}{3}mL^2\ddot\theta+mg\frac{L}{2}\cos\theta.$$
