## 第 1 页
### 第 5 讲：正运动学（More Forward Kinematics）

Xiaoqiang JI

## 第 2 页
### 目录

- 1 齐次变换（Homogeneous Transformation）
- 2 Denavit-Hartenberg 参数（Denavit-Hartenberg Parameters）

## 第 3 页
### 解决旋转与平移统一表示的困境

- 考虑用一个平移向量 $d$ 去移动一个点 $p$：（注意，上一讲中我们用记号 ${}^{j}p_i$ 来表示这个平移向量）
$$p + d = \begin{bmatrix} p_x \\ p_y \\ p_z \end{bmatrix} + \begin{bmatrix} d_x \\ d_y \\ d_z \end{bmatrix} = \begin{bmatrix} p_x + d_x \\ p_y + d_y \\ p_z + d_z \end{bmatrix}$$
- 用矩阵与向量相乘是做不到这一点的
$$\begin{bmatrix} ? & ? & ? \\ ? & ? & ? \\ ? & ? & ? \end{bmatrix}\begin{bmatrix} p_x \\ p_y \\ p_z \end{bmatrix} = \begin{bmatrix} p_x + d_x \\ p_y + d_y \\ p_z + d_z \end{bmatrix}$$
- 这一句在问：能不能找到一个固定的矩阵，使得乘以点 $p$ 的坐标后恰好得到 $p+d$；由于常数项 $d$ 无法被线性地塞进一个 3×3 矩阵，答案是否定的，这正是需要引入齐次变换的原因。

## 第 4 页
### 齐次变换的另一种理解

- 考虑一个增广向量 $p_h$ 和一个增广矩阵 $D$：
$$p_h = \begin{bmatrix} p_x \\ p_y \\ p_z \\ 1 \end{bmatrix}, \qquad D = \begin{bmatrix} 1 & 0 & 0 & d_x \\ 0 & 1 & 0 & d_y \\ 0 & 0 & 1 & d_z \\ 0 & 0 & 0 & 1 \end{bmatrix}$$
- 于是我们可以改写为：
$$D p_h = \begin{bmatrix} 1 & 0 & 0 & d_x \\ 0 & 1 & 0 & d_y \\ 0 & 0 & 1 & d_z \\ 0 & 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} p_x \\ p_y \\ p_z \\ 1 \end{bmatrix} = \begin{bmatrix} p_x + d_x \\ p_y + d_y \\ p_z + d_z \\ 1 \end{bmatrix}$$

## 第 5 页
### 齐次变换的另一种理解（续）

- 3×3 旋转矩阵 $R_{3\times3}$ 的增广形式：
$$R = \begin{bmatrix} R_{3\times3} & 0 \\ 0 & 1 \end{bmatrix}$$
- 从而
$$\Rightarrow R p_h = \begin{bmatrix} R_{3\times3} & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} p_x \\ p_y \\ p_z \\ 1 \end{bmatrix} = \begin{bmatrix} R_{3\times3}\, p \\ 1 \end{bmatrix}$$
- 这一页说明：把 $R_{3\times3}$ 的右下角补上 1、其余位置补 0，得到增广矩阵，它作用在增广向量上时只旋转前三个分量、保持第四个分量（齐次坐标的 1）不变。

## 第 6 页
### 齐次变换的另一种理解（续）

$$\Rightarrow T = DR$$
$$= \begin{bmatrix} 1 & 0 & 0 & d_x \\ 0 & 1 & 0 & d_y \\ 0 & 0 & 1 & d_z \\ 0 & 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} R_{3\times3} & 0 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} R_{3\times3} & d \\ 0 & 0 & 0 & 1 \end{bmatrix}$$
- 这样就回到了第 5 讲第 1 部分第 35 页上的形式：
$${}^{j}T_i = \begin{bmatrix} {}^{j}R_i & {}^{j}p_i \\ 0 & 1 \end{bmatrix}$$
- 这一页说的是：把"先旋转、再平移"拆成两个增广矩阵 $D$ 与 $R$ 的乘积，其乘积正是带平移列 $d$ 的齐次变换矩阵。

## 第 7 页
### 增广矩阵的例子

- 绕某根轴做简单旋转的齐次变换也记作 Rot，例如绕轴 $\hat{z}$ 旋转 $\theta$：
$$Rot(\hat{z},\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 & 0 \\ \sin\theta & \cos\theta & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$
- 类似地，沿某根轴做简单平移的齐次变换也记作 Trans，例如沿轴 $\hat{x}$ 平移 $d$：
$$Trans(\hat{x},d) = \begin{bmatrix} 1 & 0 & 0 & d \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$
- ……

## 第 8 页
### 逆变换

- 矩阵 ${}^{j}T_i$ 把向量从坐标系 $i$ 变换到坐标系 $j$。
- 它的逆 ${}^{j}T_i^{-1}$ 把向量从坐标系 $j$ 变换到坐标系 $i$。
- 也就是说，它"撤销"了原来的变换。
$${}^{j}T_i^{-1} = {}^{i}T_j = \begin{bmatrix} {}^{j}R_i^{T} & -{}^{j}R_i^{T}\,{}^{j}p_i \\ 0 & 1 \end{bmatrix}$$

## 第 9 页
### 逆变换

**Remark（注记）**

- 为了更好理解，先看一个简化形式：
$$T = \begin{bmatrix} R & d \\ 0 & 0 & 0 & 1 \end{bmatrix}$$
- 上三角矩阵的逆：
$$U = \begin{bmatrix} A & C \\ 0 & B \end{bmatrix} \Rightarrow U^{-1} = \begin{bmatrix} A^{-1} & -A^{-1} C B^{-1} \\ 0 & B^{-1} \end{bmatrix}$$
- $R$ 是正交矩阵（$R^{-1} = R^{T}$）
- 于是
$$T^{-1} = \begin{bmatrix} R^{T} & -R^{T} d \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

## 第 10 页
### 借助齐次变换求解正运动学

- 最后，正如 3×3 旋转矩阵的情形一样，我们可以仅通过简单的矩阵乘法来变换坐标系！
$${}^{k}T_i = {}^{k}T_j\,{}^{j}T_i$$
- 正运动学（forward kinematics）由此求解：
$${}^{0}T_6 = {}^{0}T_1\,{}^{1}T_2\,{}^{2}T_3\,{}^{3}T_4\,{}^{4}T_5\,{}^{5}T_6$$

## 第 11 页
### 齐次变换的解释

**Example（例）**

- 假设坐标系 $\{1\}$ 相对坐标系 $\{0\}$ 发生了旋转和平移。那么 $\{1\}$ 在 $\{0\}$ 中表达的位姿是什么？
$${}^{0}T_1 = ?$$

## 第 12 页
### 左乘与固定坐标系解释

- 固定坐标系解释（对变换矩阵左乘，绕固定坐标系 → 左乘）：
- 不改变任何坐标系，而是在最初的那个固定坐标系中表达所有位姿，这类似于第 5.1 讲第 21 页和第 27 页上的"解释 3"
- 第 1 步：在 $\{0\}$ 中旋转，得到 $\{0'\}$ ⇒ $R$
- 第 2 步：然后在 $\{0\}$ 中平移 $\{0'\}$，得到 $\{1\}$ ⇒ $DR$

## 第 13 页
### 右乘与运动坐标系解释

- 运动坐标系解释（对变换矩阵右乘，绕运动坐标系 → 右乘）：
- 先改变一个坐标系以建立一个新的坐标系，然后在该新坐标系（运动坐标系）之内／相对它来表达位姿，这类似于第 5.1 讲第 20 页和第 26 页上的"解释 2"
- 第 1 步：在 $\{0\}$ 中平移，得到 $\{0'\}$ ⇒ ${}^{0}D_{0'}$
- 第 2 步：然后在 $\{0'\}$ 中旋转 $\{0'\}$，得到 $\{1\}$ ⇒ ${}^{0}D_{0'}\,{}^{0'}R_1$

## 第 15 页
### 连杆与关节

- $n$ 个关节（joint），$n+1$ 个连杆（link）
- 连杆 0 是固定的（即基座）
- 关节 $i$ 把连杆 $i-1$ 与连杆 $i$ 连接起来，也就是说，当关节 $i$ 被驱动时，连杆 $i$ 随之运动。

## 第 16 页
### 建立坐标系

（图：为串联运动链的各连杆建立附体坐标系的示意图，该页仅有图题"建立坐标系"，图中具体细节未在文本中给出。）

## 第 17 页
### DH 参数

**Problem（问题）**

- 我们应该如何把坐标系固连到各串联连杆上？
- 随意放吗？
- 最好让它方便，而且参数不要太多（少于 6 个）

## 第 18 页
### DH 参数

**Problem（问题）**

- 我们应该如何把坐标系固连到各串联连杆上？
- 随意放吗？
- 最好让它方便，而且参数不要太多（少于 6 个）

**Solution（解答）**

- Denavit J and Hartenberg RS, "A kinematic notation for lower-pair mechanisms based on matrices." Trans ASME J. Appl. Mech, 23:215–221, 1955
- 该文描述了一种约定，用于标准化地在串联连杆机构的各连杆上固连坐标系。
- 这是把参考坐标系固连到串联机械臂（serial manipulator）各连杆上、并计算坐标系之间变换的常用约定。

## 第 19 页
### DH 原始论文

（图：Denavit 与 Hartenberg 1955 年原始论文的页面截图，该页仅有图题"The Original DH Paper"，图中具体内容未在文本中给出。）

## 第 20 页
### DH 原始论文

（图：Denavit 与 Hartenberg 原始论文的另一页截图，该页仅有图题"The Original DH Paper"，图中具体内容未在文本中给出。）

## 第 21 页
### 视频演示

- 视频资源：https://www.youtube.com/watch?v=rA9tm0gTln8

## 第 22 页
### Denavit-Hartenberg 坐标系

- 两条 DH 假设（约束）：
- (DH1) 轴 $x_1$ 垂直于轴 $z_0$
- (DH2) 轴 $x_1$ 与轴 $z_0$ 相交 ……

## 第 23 页
### DH 参数

**Theorem（定理）**

- 两条 DH 假设（约束）：
- (DH1) 轴 $x_1$ 垂直于轴 $z_0$
- (DH2) 轴 $x_1$ 与轴 $z_0$ 相交
- 若 DH1 与 DH2 成立，则存在唯一的数 $a$、$d$、$\theta$、$\alpha$，使得
$$T = R_{z,\theta}\, Trans_{z,d}\, Trans_{x,a}\, R_{x,\alpha}$$
- 其中：
- $a$：连杆长度（link length）（也用符号 $r$ 表示，以免与 $\alpha$ 混淆）
- $\alpha$：连杆扭转角（link twist）
- $d$：连杆偏距（link offset）
- $\theta$：关节角（joint angle）
- 证明见 https://users.cs.duke.edu/%7Ebrd/Teaching/Bio/asmb/current/Papers/chap3-forward-kinematics.pdf

## 第 24 页
### DH 坐标与参数

- $a$：（连杆长度）公垂线的长度。假定是旋转关节（revolute joint），它就是绕前一个 $z$ 轴的半径。
- $\alpha$：（连杆扭转角）绕公垂线的角度，从旧的 $z$ 轴到新的 $z$ 轴。
- $d$：（连杆偏距）沿前一个 $z$ 轴、到公垂线处的偏移量。
- $\theta$：（关节角）绕前一个 $z$ 轴的角度，从旧的 $x$ 轴到新的 $x$ 轴。

## 第 25 页
### DH 坐标系下的齐次变换矩阵

$${}^{i-1}T_i = Rot(z,\theta_i)\, Trans(z,d_i)\, Trans(x,a_i)\, R(x,\alpha_i)$$
$$= \begin{bmatrix} c\theta_i & -s\theta_i & 0 & 0 \\ s\theta_i & c\theta_i & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & d_i \\ 0 & 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 & a_i \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & c\alpha_i & -s\alpha_i & 0 \\ 0 & s\alpha_i & c\alpha_i & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$
$$= \begin{bmatrix} c\theta_i & -s\theta_i c\alpha_i & s\theta_i s\alpha_i & a_i c\theta_i \\ s\theta_i & c\theta_i c\alpha_i & -c\theta_i s\alpha_i & a_i s\theta_i \\ 0 & s\alpha_i & c\alpha_i & d_i \\ 0 & 0 & 0 & 1 \end{bmatrix}$$
- ……
- 这一页把四个基本变换（绕 $z$ 轴转 $\theta_i$、沿 $z$ 轴移 $d_i$、沿 $x$ 轴移 $a_i$、绕 $x$ 轴转 $\alpha_i$）依次相乘，合并成一个 4×4 矩阵。

## 第 26 页
### 热身例 1：平面肘形机械臂

- 所有 $z$ 轴都指向页面外。
（图：平面两连杆肘形机械臂的示意图，图中仅给出上述一句说明，其余细节未在文本中给出。）

## 第 27 页
### 热身例 1（续）

- 连杆参数：（$\ast$ 表示连杆变量）
$${}^{0}T_1 = A_1 = \begin{bmatrix} c_1 & -s_1 & 0 & a_1 c_1 \\ s_1 & c_1 & 0 & a_1 s_1 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \qquad {}^{1}T_2 = A_2 = \begin{bmatrix} c_2 & -s_2 & 0 & a_2 c_2 \\ s_2 & c_2 & 0 & a_2 s_2 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$
$${}^{0}T_2 = {}^{0}T_1\,{}^{1}T_2 = \begin{bmatrix} c_{12} & -s_{12} & 0 & a_1 c_1 + a_2 c_{12} \\ s_{12} & c_{12} & 0 & a_1 s_1 + a_2 s_{12} \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

## 第 28 页
### 例 2：三连杆圆柱机械臂

- 我们应该怎样放置坐标系呢？！

## 第 29 页
### 第 1 步：为每个坐标系选定 z 轴

- $\hat{z}_i$：关节 $i+1$ 的驱动轴

## 第 30 页
### 第 1 步：为每个坐标系选定 z 轴

- 我们此时还不知道各坐标系的原点在哪里；到这一步为止，我们所知道的只是每个 $z_i$ 都沿着某根关节轴指向。
（图：三连杆圆柱机械臂上各 $z$ 轴标注的示意图，图中仅作此说明，其余细节未在文本中给出。）

## 第 31 页
### 第 2 步：建立坐标系 {0}

- 1 把原点 $O_0$ 放在 $z_0$ 上的任意位置；（位置的选择通常很明显）
- 2 选择 $x_0$ 与 $y_0$，使 $\{0\}$ 构成右手系；（同样，方向的选择通常很明显）

## 第 32 页
### 第 3 步：迭代构造坐标系 {1}、{2}、…、{n−1}

（图：逐步构造坐标系 $\{1\}$、$\{2\}$、…、$\{n-1\}$ 的过程图示之一，该页只有图示，图中具体细节未在文本中给出。）

## 第 33 页
### 第 3 步：迭代构造坐标系 {1}、{2}、…、{n−1}

（图：迭代构造过程图示的继续，该页只有图示，图中具体细节未在文本中给出。）

## 第 34 页
### 第 3 步：迭代构造坐标系 {1}、{2}、…、{n−1}

（图：迭代构造过程图示的继续，该页只有图示，图中具体细节未在文本中给出。）

## 第 35 页
### 第 3 步：迭代构造坐标系 {1}、{2}、…、{n−1}

（图：迭代构造过程图示的继续，该页只有图示，图中具体细节未在文本中给出。）

## 第 36 页
### 第 3 步：迭代构造坐标系 {1}、{2}、…、{n−1}

（图：迭代构造过程图示的继续，该页只有图示，图中具体细节未在文本中给出。）

## 第 37 页
### 第 3 步：迭代构造坐标系 {1}、{2}、…、{n−1}

（图：迭代构造过程图示的最后一页，该页只有图示，图中具体细节未在文本中给出。）

## 第 38 页
### 第 4 步：放置末端执行器坐标系

（图：在机械臂末端放置末端执行器（end-effector）坐标系的示意图，该页仅有图题，图中具体细节未在文本中给出。）

## 第 39 页
### 第 5 步：求 DH 参数

（图：在已建立的坐标系上标出 DH 参数 $a$、$d$、$\theta$、$\alpha$ 的示意图，该页仅有图题，图中具体数值未在文本中给出。）

## 第 40 页
### 第 6 步：计算变换

- 一旦 DH 参数已知，构造总的变换就很容易了
$${}^{0}T_1 = R_{z,\theta_1} T_{z,d_1} T_{x,a_1} R_{x,\alpha_1} = \begin{bmatrix} c_1 & -s_1 & 0 & 0 \\ s_1 & c_1 & 0 & 0 \\ 0 & 0 & 1 & d_1 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

## 第 41 页
### 第 6 步：计算变换

$${}^{1}T_2 = R_{z,\theta_2} T_{z,d_2} T_{x,a_2} R_{x,\alpha_2} = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & -1 & 0 & d_2 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

## 第 42 页
### 第 6 步：计算变换

$${}^{2}T_3 = R_{z,\theta_3} T_{z,d_3} T_{x,a_3} R_{x,\alpha_3} = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & d_3 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

## 第 43 页
### 第 6 步：计算变换

- 最后，
$${}^{0}T_3 = {}^{0}T_1\,{}^{1}T_2\,{}^{2}T_3 = \begin{bmatrix} c_1 & 0 & -s_1 & -s_1 d_3 \\ s_1 & 0 & c_1 & c_1 d_3 \\ 0 & -1 & 0 & d_1 + d_2 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$
