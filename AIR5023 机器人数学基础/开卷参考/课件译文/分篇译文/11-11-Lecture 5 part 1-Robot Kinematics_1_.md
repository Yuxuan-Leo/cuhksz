## 第 1 页
### 第 5 讲：机器人运动学（Lecture 5: Robot Kinematics）

Xiaoqiang JI

## 第 2 页
- 1 背景（Background）
- 2 位置与姿态的表示（Representation of Position and Orientation）
- 3 齐次变换（Homogeneous Transformation）

## 第 3 页
### 运动学（Kinematics）与动力学（Dynamics）

**定义**

运动学（kinematics）：力学的一个分支，研究物体的运动，而不涉及引起该运动的力。

- “运动的几何”，用连杆（link）的刚体变换来描述
- 例如：末端执行器（end-effector，例如夹爪）相对于机械臂（manipulator）的基座位于何处？末端指向器指向哪个方向？

**定义**

动力学（dynamics）：力学的一个分支，研究物体在力的作用下的运动。

- 动力学的运动方程给出作用在机器人机构上的驱动力与接触力，以及由此产生的加速度与运动轨迹之间的关系……

## 第 4 页
### 正运动学与逆运动学（Forward and Inverse Kinematics）

正运动学（forward kinematics）问题：

- 给定所有关节的位置以及所有几何连杆参数的取值，
- 求末端执行器相对于基座（base）的位置（position）与姿态（orientation）。
- 只有唯一解。

逆运动学（inverse kinematics）问题：

- 给定末端执行器相对于基座的位置与姿态，以及所有几何连杆参数的取值，
- 求各关节位置的取值。
- 往往有不止一个解。

## 第 5 页
### 真实示例：机械臂与末端执行器（Real-World Examples: Manipulators and End-Effectors）

- 串联机械臂（Serial Manipulator）
- 并联机械臂（Parallel Manipulator）

（图：串联机械臂与并联机械臂的实物对照，说明两种结构形式的差异。）

## 第 6 页
### 真实示例：串联机械臂（Real-World Examples: Serial Manipulator）

（图：串联机械臂的实物示例。）

## 第 7 页
### 真实示例：并联机械臂（Real-World Examples: Parallel Manipulator）

（图：并联机械臂的实物示例。）

## 第 8 页
### 真实示例：末端执行器（Real-World Examples: End-Effectors）

（图：末端执行器的实物示例。）

## 第 9 页
### 机器人机械臂（Robot Manipulator）

- 机器人机械臂是一条运动链（kinematic chain）。即由成对的刚体构成的组合体，这些刚体之间可以通过机械约束相对运动。
- 这些刚体称为连杆。
- 这些机械约束称为关节（joint）。

## 第 10 页
### 关节的类型（Type of Joints）

大多数机械臂的关节属于一两种类型

例如：旋转关节（revolute joint）与移动关节（prismatic joint）

## 第 11 页
### 关节变量（Joint Variables）

旋转关节与移动关节都是单自由度（degree of freedom, DOF）关节；因此它们可以用一个数值来描述，这个数值称为关节变量（joint variable）（$q_i$：第 $i$ 个关节的关节变量）

- 旋转关节：$q_i = \theta_i$：连杆 $i$ 相对于连杆 $i-1$ 的旋转角度
- 移动关节：$q_i = d_i$：连杆 $i$ 相对于连杆 $i-1$ 的位移

## 第 12 页
### 机械臂构型示例：笛卡尔机械臂（Example Manipulator Configuration: Cartesian Manipulator）

（图：笛卡尔机械臂的构型示例。）

## 第 13 页
### 机械臂构型示例：关节型机械臂（Example Manipulator Configuration: Articulated Manipulator）

（图：关节型机械臂的构型示例。）

## 第 14 页
### 机械臂构型示例：球面机械臂（Example Manipulator Configuration: Spherical Manipulator）

（图：球面机械臂的构型示例。）

## 第 15 页
### 机械臂构型示例：SCARA 机械臂（Example Manipulator Configuration: SCARA Manipulator）

（图：SCARA 机械臂的构型示例。）

## 第 17 页
### 机器人位姿（Robot Pose）

**定义**

刚体在空间中的位置与姿态统称为位姿（pose）。

**注记**（Remark）

- 描述一个位姿所需的最少坐标数目是六。
- 我们在刚体内部建立一个固连的坐标系（frame），而位姿总是相对于另一个刚体来表达的；因此，一个刚体的位姿可以表示为一个坐标系相对于另一个坐标系的位姿。

## 第 18 页
### 位置与位移（Position and Displacement）

**定义**

坐标系（coordinate reference frame）$i$ 由一个原点（记为 $O_i$）和一组正交的基向量（记为 $(\hat{x}_i, \hat{y}_i, \hat{z}_i)$）组成，它们都固连于某个特定的刚体。

**定义**

坐标系 $i$ 的原点相对于坐标系 $j$ 的位置可以记为 $3 \times 1$ 向量

$${}^j p_i = \begin{bmatrix} {}^j p_{ix} \\ {}^j p_{iy} \\ {}^j p_{iz} \end{bmatrix}$$

该式用一个列向量给出点 ${}^j p_i$ 的三个分量，即原点 $O_i$ 在坐标系 $j$ 中的三个坐标。

**注记**

要习惯这种记号。也存在不同的记号，但在任何记号中，$p_{ix}$ 都不表示 $p_i$ 的 $x$ 次幂。

## 第 19 页
### 平移的解释 - 1（Interpretation of Translation - 1）

- 平移向量 ${}^j d_i$ 可以解释为坐标系 $\{i\}$ 在坐标系 $\{j\}$ 中表达的位置

坐标系 $\{1\}$ 在 $\{0\}$ 中表达的位置：

$${}^0 d_1 = o_1 - o_0 = \begin{bmatrix} 3 \\ 0 \\ 0 \end{bmatrix} - \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix} = \begin{bmatrix} 3 \\ 0 \\ 0 \end{bmatrix}$$

该式说明平移向量等于两个原点位置向量之差，即用坐标系 $\{1\}$ 的原点位置减去坐标系 $\{0\}$ 的原点位置。

## 第 20 页
### 平移的解释 - 2（Interpretation of Translation - 2）

- 平移向量 ${}^j d_i$ 可以解释为把一个点从坐标系 $\{i\}$ 变换到坐标系 $\{j\}$ 的坐标变换

点 ${}^1 p$ 在 $\{0\}$ 中的表达：

$${}^0 p_1 = {}^0 d_1 + {}^1 p_1 = \begin{bmatrix} 3 \\ 0 \\ 0 \end{bmatrix} + \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 4 \\ 1 \\ 0 \end{bmatrix}$$

该式说明：把 ${}^1 p$ 在坐标系 $\{1\}$ 中的坐标加上平移向量，就得到同一个点在坐标系 $\{0\}$ 中的坐标。

## 第 21 页
### 平移的解释 - 3（Interpretation of Translation - 3）

- 平移向量 ${}^j d_i$ 可以解释为一个算子，它取一个点并把该点移动到同一坐标系中的新点

点 ${}^0 q$ 在 $\{0\}$ 中的表达：

$${}^0 q = {}^0 d + {}^0 p = \begin{bmatrix} 3 \\ 0 \\ 0 \end{bmatrix} + \begin{bmatrix} -1 \\ 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 2 \\ 1 \\ 0 \end{bmatrix}$$

该式说明：在同一坐标系内，把平移向量加到原有点上，就得到被移动后的新点。

## 第 22 页
### 姿态与旋转（Orientation and Rotation）

表示姿态与旋转的方式：

- 旋转矩阵（rotation matrix）
- 欧拉角（Euler angles）
- 固定角（fixed angles）
- 轴角（angle-axis）
- 四元数（quaternions）

一种表示可以转换为另一种表示。

## 第 23 页
### 旋转矩阵（Rotation Matrix）

**定义**

坐标系 $i$ 相对于坐标系 $j$ 的姿态，可以通过把基向量 $[\hat{x}_i\ \hat{y}_i\ \hat{z}_i]$ 用基向量 $[\hat{x}_j\ \hat{y}_j\ \hat{z}_j]$ 表示来记出。这样得到 ${}^j\hat{x}_i$、${}^j\hat{y}_i$、${}^j\hat{z}_i$，把它们合写成一个 $3 \times 3$ 矩阵，就称为旋转矩阵。

${}^j R_i$ 的各分量是两个坐标系基向量的内积（dot product）。

$${}^j R_i = \begin{bmatrix} \hat{x}_i \cdot \hat{x}_j & \hat{y}_i \cdot \hat{x}_j & \hat{z}_i \cdot \hat{x}_j \\ \hat{x}_i \cdot \hat{y}_j & \hat{y}_i \cdot \hat{y}_j & \hat{z}_i \cdot \hat{y}_j \\ \hat{x}_i \cdot \hat{z}_j & \hat{y}_i \cdot \hat{z}_j & \hat{z}_i \cdot \hat{z}_j \end{bmatrix}$$

## 第 24 页
### 旋转矩阵（Rotation Matrix）

- 坐标系 $i$ 绕 $\hat{z}_j$ 轴旋转角度 $\theta$ 的基本旋转为

$$R_Z(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}$$

- 坐标系 $i$ 绕 $\hat{y}_j$ 轴旋转角度 $\theta$ 的基本旋转为

$$R_Y(\theta) = \begin{bmatrix} \cos\theta & 0 & \sin\theta \\ 0 & 1 & 0 \\ -\sin\theta & 0 & \cos\theta \end{bmatrix}$$

- 坐标系 $i$ 绕 $\hat{x}_j$ 轴旋转角度 $\theta$ 的基本旋转为

$$R_X(\theta) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{bmatrix}$$

## 第 25 页
### 旋转矩阵的解释 - 1（Interpretation of Rotation Matrix - 1）

- 旋转矩阵 ${}^j R_i$ 可以解释为坐标系 $\{i\}$ 在坐标系 $\{j\}$ 中表达的姿态

坐标系 $\{1\}$ 在 $\{0\}$ 中表达的姿态：

$${}^0 R_1 = \begin{bmatrix} x_1 \cdot x_0 & y_1 \cdot x_0 \\ x_1 \cdot y_0 & y_1 \cdot y_0 \end{bmatrix}$$

该式用两坐标系基向量的内积给出旋转矩阵的元素。

## 第 26 页
### 旋转矩阵的解释 - 2（Interpretation of Rotation Matrix - 2）

- 旋转矩阵 ${}^j R_i$ 可以解释为把一个点从坐标系 $\{i\}$ 变换到坐标系 $\{j\}$ 的坐标变换

点 ${}^1 p$ 在 $\{0\}$ 中的表达：

$${}^0 p_1 = {}^0 R_1 {}^1 p_1 = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \begin{bmatrix} 1 \\ 1 \end{bmatrix}$$

该式说明：用旋转矩阵左乘点在坐标系 $\{1\}$ 中的坐标，就得到同一个点在坐标系 $\{0\}$ 中的坐标。

## 第 27 页
### 旋转矩阵的解释 - 3（Interpretation of Rotation Matrix - 3）

- 旋转矩阵 ${}^j R_i$ 可以解释为一个算子，它取一个点并把该点旋转到同一坐标系中的新点

点 ${}^0 q$ 在 $\{0\}$ 中的表达：

$${}^0 q = {}^0 R {}^0 p = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \begin{bmatrix} 1 \\ 1 \end{bmatrix}$$

该式说明：在同一坐标系内，用旋转矩阵作用于原有点，就得到旋转后的新点。

## 第 28 页
### 旋转矩阵的性质（Properties of Rotation Matrices）

- $R^T = R^{-1}$
- $R$ 的各列正交（orthogonal）
- $R$ 的每一列都是单位向量（unit vector）
- $\det R = 1$

## 第 29 页
### 旋转矩阵的组合（Combining Rotation Matrices）

旋转矩阵通过简单的矩阵乘法组合，于是坐标系 $i$ 相对于坐标系 $k$ 的姿态可以表示为

$${}^k R_i = {}^k R_j {}^j R_i$$

## 第 30 页
### 用欧拉角表示姿态（Representation of Orientation by Euler Angles）

**定义**

作为最小表示，坐标系 $i$ 相对于坐标系 $j$ 的姿态可以记为三个角构成的向量 $[\alpha, \beta, \gamma]$。当每个角都表示绕一个运动坐标系的某根轴的旋转时，这三个角称为欧拉角。

**注记**

顺序很重要！

- 用 $[\alpha, \beta, \gamma]$ 表示 Z-Y-X 欧拉角，并取运动坐标系 $i$ 与固定坐标系 $j$ 初始时重合
- $\alpha$ 是绕坐标系 $i$ 的 $\hat{z}$ 轴的旋转
- $\beta$ 是绕坐标系 $i$ 已旋转后的 $\hat{y}$ 轴的旋转
- $\gamma$ 是绕坐标系 $i$ 两次旋转后的 $\hat{x}$ 轴的旋转

## 第 31 页
### 旋转矩阵与欧拉角（Rotation Matrix and Euler Angles）

Z-Y-X 欧拉角 $[\alpha, \beta, \gamma]$：

$${}^j R_i = \begin{bmatrix} \cos\alpha & -\sin\alpha & 0 \\ \sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} \cos\beta & 0 & \sin\beta \\ 0 & 1 & 0 \\ -\sin\beta & 0 & \cos\beta \end{bmatrix} \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\gamma & -\sin\gamma \\ 0 & \sin\gamma & \cos\gamma \end{bmatrix}$$

$$= \begin{bmatrix} \cos\alpha\cos\beta & -\sin\alpha & \cos\alpha\sin\beta \\ \sin\alpha\cos\beta & \cos\alpha & \sin\alpha\sin\beta \\ -\sin\beta & 0 & \cos\beta \end{bmatrix} \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\gamma & -\sin\gamma \\ 0 & \sin\gamma & \cos\gamma \end{bmatrix}$$

$$= \begin{bmatrix} c_\alpha c_\beta & c_\alpha s_\beta s_\gamma - s_\alpha c_\gamma & c_\alpha s_\beta c_\gamma + s_\alpha s_\gamma \\ s_\alpha c_\beta & s_\alpha s_\beta s_\gamma + c_\alpha c_\gamma & s_\alpha s_\beta c_\gamma - c_\alpha s_\gamma \\ -s_\beta & c_\beta s_\gamma & c_\beta c_\gamma \end{bmatrix}$$

该式把 Z-Y-X 欧拉角对应的旋转矩阵依次写成三个基本旋转的乘积，并逐步合并为最终的三行三列形式。

缩写：$c_x = \cos x$，$s_x = \sin x$

## 第 33 页
### 平移与旋转之间的两难（Dilemma for Translation and Rotation）

- 平移用向量表示
  - 向量加法
- 旋转用矩阵表示
  - 矩阵与矩阵相乘、矩阵与向量相乘
- 希望平移与旋转有一种统一的表示
  - 显然向量加法对旋转不适用
  - 能否用矩阵乘法来表示平移？

## 第 34 页
### 齐次变换（Homogeneous Transformation）

**目的**：用齐次变换把位置向量与旋转矩阵组合成一种紧凑的记号。

- 相对于 $i$ 坐标系表达的任意向量 ${}^i r$，只要已知 $i$ 坐标系相对于 $j$ 坐标系的位置与姿态，就可以相对于 $j$ 坐标系表达。
- 坐标系 $i$ 的原点相对于坐标系 $j$ 的位置可以记为向量 ${}^j p_i = ({}^j p_{ix}, {}^j p_{iy}, {}^j p_{iz})^T$，而坐标系 $i$ 相对于坐标系 $j$ 的姿态可以记为旋转矩阵 ${}^j R_i$。
- 因此，

$${}^j r = {}^j R_i {}^i r + {}^j p_i$$

## 第 35 页
### 齐次变换矩阵（Homogeneous Transformation Matrix）

重写上述方程，可得：

$$\begin{bmatrix} {}^j r \\ 1 \end{bmatrix} = \begin{bmatrix} {}^j R_i & {}^j p_i \\ 0^T & 1 \end{bmatrix} \begin{bmatrix} {}^i r \\ 1 \end{bmatrix}$$

其中

$${}^j T_i = \begin{bmatrix} {}^j R_i & {}^j p_i \\ 0^T & 1 \end{bmatrix}$$

是 $4 \times 4$ 的齐次变换矩阵；而

$$\begin{bmatrix} {}^i r \\ 1 \end{bmatrix}, \quad \begin{bmatrix} {}^j r \\ 1 \end{bmatrix}$$

称为位置向量 ${}^i r$ 与 ${}^j r$ 的齐次表示。

## 第 36 页
### 用齐次变换求解正运动学（Solving Forward Kinematics via Homogeneous Transformation）

最后，我们就可以像使用 $3 \times 3$ 旋转矩阵那样，用简单的矩阵乘法来完成坐标系的变换！

$${}^k T_i = {}^k T_j {}^j T_i$$

正运动学由下式求解：

$${}^0 T_6 = {}^0 T_1 {}^1 T_2 {}^2 T_3 {}^3 T_4 {}^4 T_5 {}^5 T_6$$
