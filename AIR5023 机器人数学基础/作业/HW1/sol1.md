# AIR5023 Assignment 1

记号：对向量 $\boldsymbol{x}$ 与有序基 $B$，$[\boldsymbol{x}]_B$ 表示 $\boldsymbol{x}$ 在基 $B$ 下的坐标列。

## Q1 线性映射与基变换（Linear maps and change of basis）[10 分]

### 题目

(1) 设 $E=(\boldsymbol{u}_1,\boldsymbol{u}_2,\boldsymbol{u}_3)$ 是 $\mathbb{R}^3$ 中的有序组，$F=(\boldsymbol{v}_1,\boldsymbol{v}_2)$ 是 $\mathbb{R}^2$ 中的有序组，其中
$$\boldsymbol{u}_1=\begin{bmatrix}-2\\0\\1\end{bmatrix},\quad \boldsymbol{u}_2=\begin{bmatrix}1\\1\\2\end{bmatrix},\quad \boldsymbol{u}_3=\begin{bmatrix}1\\-1\\1\end{bmatrix},\qquad \boldsymbol{v}_1=\begin{bmatrix}1\\1\end{bmatrix},\quad \boldsymbol{v}_2=\begin{bmatrix}2\\-1\end{bmatrix}.$$

考虑线性映射 $L:\mathbb{R}^3\to\mathbb{R}^2$，其矩阵为
$$\boldsymbol{B}=\begin{bmatrix}1&1&0\\0&1&-1\end{bmatrix}\quad\text{即}\quad L(\boldsymbol{x})=\boldsymbol{B}\boldsymbol{x}.$$

对 $E$ 使用线性变换 $L(\boldsymbol{x})$ 生成一组新的基 $G$。[5 分]

(2) 求 $G$ 关于 $F$ 的矩阵表示。[5 分]

### 解答

(1) 计算各像：
$$\boldsymbol{g}_1:=L(\boldsymbol{u}_1)=\begin{bmatrix}1&1&0\\0&1&-1\end{bmatrix}\begin{bmatrix}-2\\0\\1\end{bmatrix}=\begin{bmatrix}-2\\-1\end{bmatrix},$$
$$\boldsymbol{g}_2:=L(\boldsymbol{u}_2)=\begin{bmatrix}1&1&0\\0&1&-1\end{bmatrix}\begin{bmatrix}1\\1\\2\end{bmatrix}=\begin{bmatrix}2\\-1\end{bmatrix},$$
$$\boldsymbol{g}_3:=L(\boldsymbol{u}_3)=\begin{bmatrix}1&1&0\\0&1&-1\end{bmatrix}\begin{bmatrix}1\\-1\\1\end{bmatrix}=\begin{bmatrix}0\\-2\end{bmatrix}.$$

任意两个线性无关的像都构成 $\mathbb{R}^2$ 的一组基。例如取
$$G=(\boldsymbol{g}_1,\boldsymbol{g}_2)=\left(\begin{bmatrix}-2\\-1\end{bmatrix},\begin{bmatrix}2\\-1\end{bmatrix}\right),$$
并验证其线性无关性：$\det\big([\boldsymbol{g}_1\ \boldsymbol{g}_2]\big)=(-2)(-1)-(2)(-1)=4\neq 0$。注意 $\boldsymbol{g}_3=\boldsymbol{g}_1+\boldsymbol{g}_2$，因此它不增加维数。

(2) 令 $V=[\boldsymbol{v}_1\ \boldsymbol{v}_2]=\begin{bmatrix}1&2\\1&-1\end{bmatrix}$。$\boldsymbol{g}_j$ 在基 $F$ 下的坐标为 $[\boldsymbol{g}_j]_F=V^{-1}\boldsymbol{g}_j$，其中
$$V^{-1}=\frac{1}{-3}\begin{bmatrix}-1&-2\\-1&1\end{bmatrix}=\begin{bmatrix}\tfrac{1}{3}&\tfrac{2}{3}\\\tfrac{1}{3}&-\tfrac{1}{3}\end{bmatrix}.$$

于是
$$[\boldsymbol{g}_1]_F=V^{-1}\begin{bmatrix}-2\\-1\end{bmatrix}=\begin{bmatrix}-\tfrac{4}{3}\\-\tfrac{1}{3}\end{bmatrix},\qquad [\boldsymbol{g}_2]_F=V^{-1}\begin{bmatrix}2\\-1\end{bmatrix}=\begin{bmatrix}0\\1\end{bmatrix},$$
$$[\boldsymbol{g}_3]_F=V^{-1}\begin{bmatrix}0\\-2\end{bmatrix}=\begin{bmatrix}-\tfrac{4}{3}\\\tfrac{2}{3}\end{bmatrix}=[\boldsymbol{g}_1]_F+[\boldsymbol{g}_2]_F.$$

因此，从 $G$ 坐标到 $F$ 坐标的基变换矩阵为
$$[I]_{F\leftarrow G}=\big[[\boldsymbol{g}_1]_F\ [\boldsymbol{g}_2]_F\big]=\begin{bmatrix}-\tfrac{4}{3}&0\\-\tfrac{1}{3}&1\end{bmatrix}.$$

其逆矩阵给出基变换 $F\to G$。

## Q2 正交性与投影（Orthogonality and projections）[15 分]

### 题目

(1) 设
$$\boldsymbol{u}=\begin{bmatrix}a\\3\\-b\end{bmatrix},\qquad \boldsymbol{v}=\begin{bmatrix}a\\1\\b\end{bmatrix}.$$
求标量 $a,b$，使得 $\boldsymbol{u}$ 与 $\boldsymbol{v}$ 正交，且 $a=b+1$。[5 分]

(2) 当 $a=3,\ b=1$ 时，计算 $\boldsymbol{u}$ 在 $\boldsymbol{v}$ 上的正交投影。[5 分]

(3) 当 $a=2,\ b=1$ 时，求沿 $\boldsymbol{u}$ 与 $\boldsymbol{v}$ 方向的单位向量。[5 分]

### 解答

(1) $\boldsymbol{u}=\begin{bmatrix}a\\3\\-b\end{bmatrix}$，$\boldsymbol{v}=\begin{bmatrix}a\\1\\b\end{bmatrix}$。正交条件：$\boldsymbol{u}\cdot\boldsymbol{v}=a^2+3-b^2=0$，且 $a=b+1$。代入得 $(b+1)^2+3-b^2=2b+4=0\Rightarrow b=-2$，于是 $a=b+1=-1$。

(2) 当 $a=3,\ b=1$ 时：$\boldsymbol{u}=\begin{bmatrix}3\\3\\-1\end{bmatrix}$，$\boldsymbol{v}=\begin{bmatrix}3\\1\\1\end{bmatrix}$。
$$\operatorname{proj}_{\boldsymbol{v}}(\boldsymbol{u})=\frac{\boldsymbol{u}\cdot\boldsymbol{v}}{\boldsymbol{v}\cdot\boldsymbol{v}}\boldsymbol{v}=\frac{11}{11}\boldsymbol{v}=\begin{bmatrix}3\\1\\1\end{bmatrix}.$$

(3) 当 $a=2,\ b=1$ 时：$\boldsymbol{u}=\begin{bmatrix}2\\3\\-1\end{bmatrix}$，$\boldsymbol{v}=\begin{bmatrix}2\\1\\1\end{bmatrix}$。
$$\|\boldsymbol{u}\|=\sqrt{4+9+1}=\sqrt{14},\qquad \|\boldsymbol{v}\|=\sqrt{4+1+1}=\sqrt{6}.$$

单位向量：
$$\hat{\boldsymbol{u}}=\frac{1}{\sqrt{14}}\begin{bmatrix}2\\3\\-1\end{bmatrix},\qquad \hat{\boldsymbol{v}}=\frac{1}{\sqrt{6}}\begin{bmatrix}2\\1\\1\end{bmatrix}.$$

## Q3 标准正交基与正交矩阵（Orthonormal basis and orthogonal matrices）[15 分]

### 题目

(1) 设
$$\boldsymbol{u}_1=\begin{bmatrix}\tfrac{2}{3}\\\tfrac{1}{3}\\\tfrac{2}{3}\end{bmatrix},\qquad \boldsymbol{u}_2=\begin{bmatrix}\tfrac{1}{\sqrt{2}}\\0\\-\tfrac{1}{\sqrt{2}}\end{bmatrix},\qquad \boldsymbol{u}_3=\begin{bmatrix}\tfrac{1}{3\sqrt{2}}\\-\tfrac{4}{3\sqrt{2}}\\\tfrac{1}{3\sqrt{2}}\end{bmatrix}.$$

证明 $\{\boldsymbol{u}_1,\boldsymbol{u}_2,\boldsymbol{u}_3\}$ 是 $\mathbb{R}^3$ 的一组标准正交基。

(2) 设
$$\boldsymbol{x}=\begin{bmatrix}1\\2\\3\end{bmatrix}.$$
把 $\boldsymbol{x}$ 表示为 $\{\boldsymbol{u}_1,\boldsymbol{u}_2,\boldsymbol{u}_3\}$ 的线性组合，并计算其欧几里得范数 $\|\boldsymbol{x}\|$。[5 分]

(3) 设
$$Q=[\boldsymbol{u}_1\ \boldsymbol{u}_2\ \boldsymbol{u}_3].$$
证明 $Q$ 是正交矩阵，从而 $Q^{-1}=Q^{\mathsf T}$。[5 分]

### 解答

(1) 先验证各向量为单位长度：
$$\|\boldsymbol{u}_1\|^2=\frac{4}{9}+\frac{1}{9}+\frac{4}{9}=1,\qquad \|\boldsymbol{u}_2\|^2=\frac{1}{2}+0+\frac{1}{2}=1,\qquad \|\boldsymbol{u}_3\|^2=\frac{1}{18}+\frac{16}{18}+\frac{1}{18}=1,$$
再验证两两正交：
$$\boldsymbol{u}_1^{\mathsf T}\boldsymbol{u}_2=\frac{2}{3}\cdot\frac{1}{\sqrt{2}}+0+\frac{2}{3}\left(-\frac{1}{\sqrt{2}}\right)=0,$$
$$\boldsymbol{u}_1^{\mathsf T}\boldsymbol{u}_3=\frac{2-4+2}{9\sqrt{2}}=0,\qquad \boldsymbol{u}_2^{\mathsf T}\boldsymbol{u}_3=\frac{1}{\sqrt{2}}\cdot\frac{1}{3\sqrt{2}}+0+\left(-\frac{1}{\sqrt{2}}\right)\frac{1}{3\sqrt{2}}=0.$$

因此 $\{\boldsymbol{u}_1,\boldsymbol{u}_2,\boldsymbol{u}_3\}$ 是 $\mathbb{R}^3$ 的一组标准正交基。

(2) 对 $\boldsymbol{x}=\begin{bmatrix}1\\2\\3\end{bmatrix}$，由于基是标准正交的，其系数为 $\alpha_i=\boldsymbol{u}_i^{\mathsf T}\boldsymbol{x}$：
$$\alpha_1=\frac{10}{3},\qquad \alpha_2=-\sqrt{2},\qquad \alpha_3=-\frac{4}{3\sqrt{2}}.$$

于是
$$\boldsymbol{x}=\frac{10}{3}\boldsymbol{u}_1-\sqrt{2}\,\boldsymbol{u}_2-\frac{4}{3\sqrt{2}}\boldsymbol{u}_3.$$

由于基标准正交，$\|\boldsymbol{x}\|^2=\alpha_1^2+\alpha_2^2+\alpha_3^2=14$，故 $\|\boldsymbol{x}\|=\sqrt{14}$。

(3) 令 $Q=[\boldsymbol{u}_1\ \boldsymbol{u}_2\ \boldsymbol{u}_3]$。由于各列标准正交，$Q^{\mathsf T}Q=I_3$；因此 $Q$ 是正交矩阵，且 $Q^{-1}=Q^{\mathsf T}$。

## Q4 坐标变换与最小二乘（Coordinate transforms and least squares）[20 分]

### 题目

背景（原题图 1）：安装在移动机器人上的传感器（如 LiDAR、相机）可以扫描环境，并依据采集到的数据构建环境地图。这些数据包含环境信息，例如障碍物的位置。数据记录在机器人自身的参考系 $(X_R,Y_R)$ 中。然而对用户而言，在世界参考系 $(X_W,Y_W)$ 中理解环境信息更有用。此时需要知道 $(X_W,Y_W)$ 与 $(X_R,Y_R)$ 之间的关系。

(1) 移动机器人相对世界系旋转了角度 $\theta$。设 $(X_W,Y_W)$ 表示世界系，$(X_R,Y_R)$ 表示机器人系。求基变换矩阵 $P$，使得
$$[\boldsymbol{x}]_W=P[\boldsymbol{x}]_R,\qquad \boldsymbol{x}\in\mathbb{R}^2.$$
用 $\theta$ 显式写出 $P$。[10 分]

(2) 假设 $\theta$ 不精确；改为从数据中估计一个最佳拟合的线性映射。给定三组对应关系 $(X_W,Y_W)\mapsto(X_R,Y_R)$：第一组为 $(2,3)\mapsto(2,2)$，第二组为 $(4,5)\mapsto(3,5)$，第三组为 $(3,2)\mapsto(3,1)$。

假设一个二维线性变换
$$\begin{bmatrix}X_R\\Y_R\end{bmatrix}=\underbrace{\begin{bmatrix}a&b\\c&d\end{bmatrix}}_{P}\begin{bmatrix}X_W\\Y_W\end{bmatrix}.$$

构造并求解最小二乘问题，得到使三组数据上残差平方和最小的 $P$。[10 分]

### 解答

(1) 若机器人系 $(X_R,Y_R)$ 由世界系 $(X_W,Y_W)$ 逆时针旋转角度 $\theta$ 得到，那么要用机器人坐标表示同一几何向量的世界坐标，需再旋转 $\theta$：
$$[\boldsymbol{x}]_W=P[\boldsymbol{x}]_R,\qquad P=\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}.$$

这就是标准的二维旋转矩阵。

(2) 给定对应关系 $(X_W,Y_W)\mapsto(X_R,Y_R)$ 与线性模型 $\begin{bmatrix}X_R\\Y_R\end{bmatrix}=\begin{bmatrix}a&b\\c&d\end{bmatrix}\begin{bmatrix}X_W\\Y_W\end{bmatrix}$，用最小二乘估计 $P=\begin{bmatrix}a&b\\c&d\end{bmatrix}$。

令
$$W=\begin{bmatrix}2&3\\4&5\\3&2\end{bmatrix},\qquad \boldsymbol{r}_x=\begin{bmatrix}2\\3\\3\end{bmatrix},\qquad \boldsymbol{r}_y=\begin{bmatrix}2\\5\\1\end{bmatrix}.$$

则 $[a\ b]^{\mathsf T}=\arg\min_{\boldsymbol{z}}\|W\boldsymbol{z}-\boldsymbol{r}_x\|^2$，$[c\ d]^{\mathsf T}=\arg\min_{\boldsymbol{z}}\|W\boldsymbol{z}-\boldsymbol{r}_y\|^2$。正规方程：
$$W^{\mathsf T}W=\begin{bmatrix}29&32\\32&38\end{bmatrix},\qquad (W^{\mathsf T}W)^{-1}=\frac{1}{78}\begin{bmatrix}38&-32\\-32&29\end{bmatrix}.$$

右端项：$W^{\mathsf T}\boldsymbol{r}_x=\begin{bmatrix}25\\27\end{bmatrix}$，$W^{\mathsf T}\boldsymbol{r}_y=\begin{bmatrix}27\\33\end{bmatrix}$。解为
$$\begin{bmatrix}a\\b\end{bmatrix}=(W^{\mathsf T}W)^{-1}W^{\mathsf T}\boldsymbol{r}_x=\frac{1}{78}\begin{bmatrix}38&-32\\-32&29\end{bmatrix}\begin{bmatrix}25\\27\end{bmatrix}=\begin{bmatrix}\tfrac{86}{78}\\-\tfrac{17}{78}\end{bmatrix}=\begin{bmatrix}\tfrac{43}{39}\\-\tfrac{17}{78}\end{bmatrix},$$
$$\begin{bmatrix}c\\d\end{bmatrix}=(W^{\mathsf T}W)^{-1}W^{\mathsf T}\boldsymbol{r}_y=\frac{1}{78}\begin{bmatrix}38&-32\\-32&29\end{bmatrix}\begin{bmatrix}27\\33\end{bmatrix}=\begin{bmatrix}-\tfrac{30}{78}\\\tfrac{93}{78}\end{bmatrix}=\begin{bmatrix}-\tfrac{5}{13}\\\tfrac{31}{26}\end{bmatrix}.$$

因此最小二乘估计为
$$\hat{P}=\begin{bmatrix}\tfrac{43}{39}&-\tfrac{17}{78}\\-\tfrac{5}{13}&\tfrac{31}{26}\end{bmatrix}.$$

## Q5 奇异值分解、谱分解与应用（SVD, spectral decomposition, and applications）[40 分]

### 题目

(1) 给定
$$A=\begin{bmatrix}2&0\\0&2\\1&1\end{bmatrix},$$
计算 $A^{\mathsf T}A$ 与 $AA^{\mathsf T}$ 的特征值与特征向量。[10 分]

(2) 计算 $A$ 的奇异值。[2 分]

(3) 用两种形式写出 $A$ 的 SVD：
矩阵形式 $A=U\Sigma V^{\mathsf T}$；
秩一矩阵之和 $A=\sum_i\sigma_i\boldsymbol{u}_i\boldsymbol{v}_i^{\mathsf T}$。[8 分]

(4) 判断 $A^{\mathsf T}A$ 是否正定。给出其谱分解，并简要说明谱分解与 SVD 的相似之处与不同之处。[8 分]

(5) 给出 SVD 在机器人或人工智能中的至少三个应用（每个简要描述）。[12 分]

### 解答

(1) 对 $A=\begin{bmatrix}2&0\\0&2\\1&1\end{bmatrix}$，
$$A^{\mathsf T}A=\begin{bmatrix}5&1\\1&5\end{bmatrix},\qquad AA^{\mathsf T}=\begin{bmatrix}4&0&2\\0&4&2\\2&2&2\end{bmatrix}.$$

特征对：

$A^{\mathsf T}A$：特征值 $\lambda_1=6$ 对应 $\boldsymbol{v}_1=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\end{bmatrix}$，特征值 $\lambda_2=4$ 对应 $\boldsymbol{v}_2=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\-1\end{bmatrix}$。

$AA^{\mathsf T}$：特征值 $6,4,0$ 对应标准正交特征向量 $\boldsymbol{u}_1=\frac{1}{\sqrt{3}}\begin{bmatrix}1\\1\\1\end{bmatrix}$（对应 $6$），$\boldsymbol{u}_2=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\-1\\0\end{bmatrix}$（对应 $4$），$\boldsymbol{u}_3=\frac{1}{\sqrt{6}}\begin{bmatrix}1\\1\\-2\end{bmatrix}$（对应 $0$）。

(2) 奇异值为 $\sigma_i=\sqrt{\lambda_i(A^{\mathsf T}A)}$：$\sigma_1=\sqrt{6},\ \sigma_2=2$。

(3) SVD 形式：

矩阵形式，其中
$$U=\begin{bmatrix}\tfrac{1}{\sqrt{3}}&\tfrac{1}{\sqrt{2}}&\tfrac{1}{\sqrt{6}}\\\tfrac{1}{\sqrt{3}}&-\tfrac{1}{\sqrt{2}}&\tfrac{1}{\sqrt{6}}\\\tfrac{1}{\sqrt{3}}&0&-\tfrac{2}{\sqrt{6}}\end{bmatrix},\qquad \Sigma=\begin{bmatrix}\sqrt{6}&0\\0&2\\0&0\end{bmatrix},\qquad V=\begin{bmatrix}\tfrac{1}{\sqrt{2}}&\tfrac{1}{\sqrt{2}}\\\tfrac{1}{\sqrt{2}}&-\tfrac{1}{\sqrt{2}}\end{bmatrix},$$
使得 $A=U\Sigma V^{\mathsf T}$。

秩一和：
$$A=\sigma_1\boldsymbol{u}_1\boldsymbol{v}_1^{\mathsf T}+\sigma_2\boldsymbol{u}_2\boldsymbol{v}_2^{\mathsf T}=\begin{bmatrix}1\\1\\1\end{bmatrix}\begin{bmatrix}1&1\end{bmatrix}+\begin{bmatrix}1\\-1\\0\end{bmatrix}\begin{bmatrix}1&-1\end{bmatrix}=\begin{bmatrix}2&0\\0&2\\1&1\end{bmatrix},$$
其中第二项为 $\begin{bmatrix}1&-1\\-1&1\\0&0\end{bmatrix}$。

(4) $A^{\mathsf T}A=\begin{bmatrix}5&1\\1&5\end{bmatrix}$ 是对称矩阵，且特征值 $6,4$ 均为正，故 $A^{\mathsf T}A$ 正定。谱分解：
$$A^{\mathsf T}A=6\,\boldsymbol{v}_1\boldsymbol{v}_1^{\mathsf T}+4\,\boldsymbol{v}_2\boldsymbol{v}_2^{\mathsf T}=V\begin{bmatrix}6&0\\0&4\end{bmatrix}V^{\mathsf T},$$
其中 $V=[\boldsymbol{v}_1\ \boldsymbol{v}_2]$。简要比较：

谱分解适用于对称矩阵：$S=Q\Lambda Q^{\mathsf T}$，只含一个正交因子 $Q$。

SVD 适用于任意矩阵：$A=U\Sigma V^{\mathsf T}$，含有两个正交因子 $U,V$，奇异值 $\sigma_i\ge 0$。

对于对称半正定矩阵 $S$，SVD 与谱分解在符号意义下一致：$\Sigma=\sqrt{\Lambda},\ U=V=Q$。

(5) SVD 在机器人/AI 中的应用：

主成分分析（PCA）：通过保留前若干个奇异向量，对高维传感器数据（LiDAR、图像）降维。

最小二乘与伪逆：在标定、位姿估计和运动学中稳健地求解超定/欠定系统。

低秩近似/去噪：压缩地图或图像，并滤除 SLAM 与感知流程中的噪声。

本质矩阵/基础矩阵估计：在立体视觉与对极几何中，通过 SVD 施加秩 2 约束。

可操作度分析与阻尼最小二乘逆运动学：用雅可比矩阵的 SVD 评估灵巧度，并在接近奇异时进行正则化。
