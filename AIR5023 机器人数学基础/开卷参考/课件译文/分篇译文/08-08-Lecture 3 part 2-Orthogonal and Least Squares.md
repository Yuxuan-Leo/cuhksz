## 第 1 页
### 第 3 讲：正交与最小二乘（Lecture 3: Orthogonal and Least Squares）

Xiaoqiang JI

## 第 2 页
### 本周大纲（Outline of The Week）

- 长度与范数（Length and Norm）
- 内积空间（Inner Product Space）
- 标准正交基（Orthonormal Bases）
- 最小二乘问题（Least Squares Problems）

## 第 3 页
- 1 标准正交基与投影（Orthonormal Bases and Projections）
- 2 Gram-Schmidt 过程（Gram-Schmidt Process）
- 3 最小二乘问题（Least Squares Problems）

## 第 4 页
### 正交投影（Orthogonal Projection）

正交投影（orthogonal projection）：对于 $\mathbb{R}^n$ 中的点积（dot product）函数，我们定义 $u$ 在 $v$ 上的正交投影为
$$\operatorname{proj}_v u = av$$
（即 $v$ 的某个标量倍数），其系数 $a$ 可推导如下：
$$a=\frac{u\cdot v}{v\cdot v}$$

对一般内积空间：设 $u$ 与 $v$ 是内积空间 $V$ 中的两个向量。若 $v\neq 0$，则 $u$ 在 $v$ 上的正交投影由下式给出
$$\operatorname{proj}_v u=\frac{\langle u,v\rangle}{\langle v,v\rangle}\,v$$

## 第 5 页
### 正交投影（Orthogonal Projection）

**例（Example）**

在 $\mathbb{R}^3$ 中使用欧几里得内积（Euclidean inner product），求 $u=(6,2,4)$ 在 $v=(1,2,0)$ 上的正交投影。

**解（Solution）**

$$\langle u,v\rangle=(6)(1)+(2)(2)+(4)(0)=10$$
$$\langle v,v\rangle=1^2+2^2+0^2=5$$
$$\therefore\ \operatorname{proj}_v u=\frac{\langle u,v\rangle}{\langle v,v\rangle}\,v=\frac{u\cdot v}{v\cdot v}\,v=\frac{10}{5}(1,2,0)=(2,4,0)$$

## 第 6 页
### 正交投影与距离（Orthogonal Projection and Distance）

设 $u$ 与 $v$ 是内积空间 $V$ 中的两个向量，若 $v\neq 0$，则
$$d\left(u,\operatorname{proj}_v u\right)<d(u,cv),\qquad c\neq\frac{\langle u,v\rangle}{\langle v,v\rangle}$$

## 第 8 页
### 正交向量与标准正交向量（Orthogonal and Orthonormal Vectors）

**定义（Definition）**

- (a) 若 $\langle x,y\rangle=0$，则称两个向量 $x$ 与 $y$ 正交。记作 $x\perp y$。
- (b) 向量集合 $S$ 是正交的（正交集合），若
$$\forall x,y\in S,\quad x\neq y\Rightarrow\langle x,y\rangle=0\quad(\text{即 } x\perp y)$$
- (c) 若此外对所有 $x\in S$ 都有 $\|x\|=1$，则 $S$ 称为标准正交集合（单位正交集合）。

**注（Remark）**

- 关于 (b)：若集合中每一对向量都正交，则 $S$ 是正交集合。
- 对 $x\neq 0$，$\dfrac{x}{\|x\|}$ 的范数为 $1$，因为
$$\left\|\frac{x}{\|x\|}\right\|=\frac{1}{\|x\|}\|x\|=1$$

## 第 9 页
### 正交向量与标准正交向量（Orthogonal and Orthonormal Vectors）

**注（Remark）**

正交集合（Orthogonal Set）：
$$S=\{v_1,v_2,\cdots,v_n\}\subseteq V$$
$$\langle v_i,v_j\rangle=0,\quad i\neq j$$

标准正交集合（Orthonormal Set）：
$$S=\{v_1,v_2,\cdots,v_n\}\subseteq V$$
$$\langle v_i,v_j\rangle=0,\quad i\neq j$$
$$\langle v_i,v_j\rangle=\langle v_i,v_i\rangle=\|v_i\|^2=1,\quad i=j$$

## 第 10 页
### 例（Example）

（图：本页只是示例页的标题页，原文除“Example”一词外没有保留任何文字、公式或数据，示例的具体内容以课堂展示的插图与板书为准。）

## 第 11 页
### 向量相对标准正交基的表示（Vector Representation Relative to an Orthonormal Basis）

**定理（Theorem）**

若 $B=\{v_1,v_2,\cdots,v_n\}$ 是内积空间 $V$ 的一组标准正交基（orthonormal basis），则向量 $w$ 关于 $B$ 的唯一坐标表示为
$$w=\langle w,v_1\rangle v_1+\langle w,v_2\rangle v_2+\cdots+\langle w,v_n\rangle v_n$$

## 第 12 页
### 向量相对标准正交基的表示（Vector Representation Relative to an Orthonormal Basis）

**定理（Theorem）**

若 $B=\{v_1,v_2,\cdots,v_n\}$ 是内积空间 $V$ 的一组标准正交基，则向量 $w$ 关于 $B$ 的唯一坐标表示为
$$w=\langle w,v_1\rangle v_1+\langle w,v_2\rangle v_2+\cdots+\langle w,v_n\rangle v_n$$

**注（Remark）**

换言之，$w$ 关于 $B$ 的坐标矩阵为
$$[w]_B=\begin{bmatrix}\langle w,v_1\rangle\\ \langle w,v_2\rangle\\ \vdots\\ \langle w,v_n\rangle\end{bmatrix}$$

## 第 13 页
### 证明（Proof）

$B=\{v_1,v_2,\cdots,v_n\}$ 是 $V$ 的一组标准正交基，
$$w=k_1v_1+k_2v_2+\cdots+k_nv_n\in V$$
由于
$$\langle v_i,v_j\rangle=\begin{cases}1,& i=j\\ 0,& i\neq j\end{cases}$$
于是
$$\langle w,v_i\rangle=\left\langle \left(k_1v_1+k_2v_2+\cdots+k_nv_n\right),v_i\right\rangle$$
$$=k_1\langle v_1,v_i\rangle+\cdots+k_i\langle v_i,v_i\rangle+\cdots+k_n\langle v_n,v_i\rangle=k_i,\quad i=1,\dots,n$$
$$\Rightarrow w=\langle w,v_1\rangle v_1+\langle w,v_2\rangle v_2+\cdots+\langle w,v_n\rangle v_n$$

## 第 15 页
### 例（Example）

求 $w=(5,-5,2)$ 关于 $\mathbb{R}^3$ 的下列标准正交基的坐标
$$B=\left\{\left(\frac{3}{5},\frac{4}{5},0\right),\ \left(-\frac{4}{5},\frac{3}{5},0\right),\ (0,0,1)\right\}$$

**解（Solution）**

$$\langle w,v_1\rangle=w\cdot v_1=(5,-5,2)\cdot\left(\frac{3}{5},\frac{4}{5},0\right)=-1$$
$$\langle w,v_2\rangle=w\cdot v_2=(5,-5,2)\cdot\left(-\frac{4}{5},\frac{3}{5},0\right)=-7$$
$$\langle w,v_3\rangle=w\cdot v_3=(5,-5,2)\cdot(0,0,1)=2$$
$$\Rightarrow [w]_B=\begin{bmatrix}-1\\ -7\\ 2\end{bmatrix}$$

## 第 16 页
### 正交补集（Orthogonal Complement）

**定义（Definition）**

设 $S$ 是内积空间 $V$ 的一个子空间。

- (a) 若 $V$ 中的向量 $v$ 与 $S$ 中每个向量都正交，即 $\langle v,w\rangle=0,\ \forall w\in S$，则称 $v$ 与 $S$ 正交。
- (b) $V$ 中所有与 $S$ 正交的向量构成的集合称为 $S$ 的正交补集
$$S^{\perp}=\{v\in V\mid \langle v,w\rangle=0,\ \forall w\in S\}$$

## 第 17 页
### 注（Remark）

- $(\{0\})^{\perp}=V$
- $V^{\perp}=\{0\}$
- 设 $S$ 是 $V$ 的子空间：
- 1 $S^{\perp}$ 是 $V$ 的子空间
- 2 $S\cap S^{\perp}=\{0\}$
- 3 $\left(S^{\perp}\right)^{\perp}=S$

**例（Example）**

若 $V=\mathbb{R}^2$，$S$ 为 $x$ 轴，则

- (1) $S^{\perp}$ 为 $y$ 轴，它是 $\mathbb{R}^2$ 的子空间
- (2) $S\cap S^{\perp}=\{(0,0)\}$
- (3) $\left(S^{\perp}\right)^{\perp}=S$

$\mathbb{R}^2$ 中任何向量都可唯一地写成一个来自 $S$ 的向量与一个来自 $S^{\perp}$ 的向量之和。

## 第 18 页
### 直和（Direct Sum）

**定义（Definition）**

设 $S_1$ 与 $S_2$ 是 $V$ 的两个子空间。若每个向量 $x\in V$ 都能唯一地写成一个来自 $S_1$ 的向量 $v_1$ 与一个来自 $S_2$ 的向量 $v_2$ 之和，即 $x=v_1+v_2$，则称 $V$ 是 $S_1$ 与 $S_2$ 的直和，并可写作
$$V=S_1\oplus S_2$$

## 第 19 页
### 正交子空间的性质（Properties of Orthogonal Subspaces）

**定理（Theorem）**

设 $S$ 是 $V$ 的子空间（$V$ 的维数为 $n$）。则下列性质成立：

- 1 $\dim(S)+\dim\left(S^{\perp}\right)=n$
- 2 $V=S\oplus S^{\perp}$
- 3 $\left(S^{\perp}\right)^{\perp}=S$

**注（Remark）**

- 以 $xyz$ 空间为例，取 $S$ 为 $xy$ 平面，则 $S^{\perp}$ 为 $z$ 轴。
- 该定理表明，每个内积空间 $V$ 都可表示为一个子空间 $S$ 与其对应的正交补集 $S^{\perp}$ 的直和。

## 第 21 页
### 向量到子空间 $S$ 的正交投影（Orthogonal Projection of a Vector onto a Subspace $S$）

把向量到另一向量的正交投影推广为向量到子空间 $S$ 的正交投影：

- 1 向量 $v_1$ 是 $v$ 在子空间 $S$ 上的投影，记作 $v_1=\operatorname{proj}_S v$。
- 2 $v_2=v-v_1=v-\operatorname{proj}_S v$，这意味着向量 $v_2=v-\operatorname{proj}_S v$ 与子空间 $S$ 正交，即 $v_2\in S^{\perp}$。

**例（Example）**

- $v=(1,2,3)$，$S$ 为 $xy$ 平面，$S^{\perp}$ 为 $z$ 轴。
- 从几何上看，$v_1=(1,2,0)=\operatorname{proj}_S v$，所以 $v_2=v-v_1=v-\operatorname{proj}_S v=(0,0,3)$。此外 $v_2\perp\operatorname{proj}_S v$，因为 $(0,0,3)\cdot(1,2,0)=0$。
- 由于 $V$ 中任何向量 $v$ 都可表示为 $v_1+v_2$，且 $v_1\in S$、$v_2\in S^{\perp}$，故可得 $V=S\oplus S^{\perp}$。

## 第 22 页
### 定理（Theorem）

若 $\{u_1,u_2,\cdots,u_t\}$ 是 $V$ 的子空间 $S$ 的一组标准正交基，且 $v\in V$，则
$$\operatorname{proj}_S v=\langle v,u_1\rangle u_1+\langle v,u_2\rangle u_2+\cdots+\langle v,u_t\rangle u_t$$

**证明（Proof）**

设 $v\in V$，$v=v_1+v_2$，其中 $v_1\in S$，$v_2\in S^{\perp}$。$\because\{u_1,u_2,\cdots,u_t\}$ 是 $S$ 的标准正交基，$\therefore$ 可设
$$v_1=c_1u_1+\cdots+c_tu_t$$
从而
$$v=v_1+v_2=c_1u_1+\cdots+c_tu_t+v_2$$
$$\langle v,u_i\rangle=\left\langle \left(c_1u_1+\cdots+c_tu_t+v_2\right),u_i\right\rangle=c_i\langle u_i,u_i\rangle=c_i,\quad i=1,\dots,t$$
$$\Rightarrow \operatorname{proj}_S v=v_1=c_1u_1+\cdots+c_tu_t=\langle v,u_1\rangle u_1+\langle v,u_2\rangle u_2+\cdots+\langle v,$$

## 第 23 页
### 推论（Corollary）

若 $\{w_1,w_2,\cdots,w_t\}$ 是 $V$ 的子空间 $S$ 的一组正交基，且 $v\in V$，则
$$\operatorname{proj}_S v=\frac{\langle v,w_1\rangle}{\langle w_1,w_1\rangle}w_1+\frac{\langle v,w_2\rangle}{\langle w_2,w_2\rangle}w_2+\cdots+\frac{\langle v,w_t\rangle}{\langle w_t,w_t\rangle}w_t$$

**证明（Proof）**

若取
$$u_1=\frac{w_1}{\|w_1\|},\quad u_2=\frac{w_2}{\|w_2\|},\quad \cdots,\quad u_t=\frac{w_t}{\|w_t\|}$$
则可得到
$$\operatorname{proj}_S v=\langle v,u_1\rangle u_1+\langle v,u_2\rangle u_2+\cdots+\langle v,u_t\rangle u_t$$
用 $\dfrac{w_i}{\|w_i\|}$ 替换 $u_i$，有
$$\langle v,u_i\rangle u_i=\left\langle v,\frac{w_i}{\|w_i\|}\right\rangle\frac{w_i}{\|w_i\|}=\frac{\langle v,w_i\rangle}{\|w_i\|^2}w_i=\frac{\langle v,w_i\rangle}{\langle w_i,w_i\rangle}w_i$$
$$\Rightarrow \operatorname{proj}_S v=\frac{\langle v,w_1\rangle}{\langle w_1,w_1\rangle}w_1+\frac{\langle v,w_2\rangle}{\langle w_2,w_2\rangle}w_2+\cdots+\frac{\langle v,w_t\rangle}{\langle w_t,w_t\rangle}w_t$$

## 第 24 页
### 到子空间上的投影（Projection onto a Subspace）

**例（Example）**

$w_1=(0,3,1)$，$w_2=(2,0,0)$，$v=(1,1,3)$。求 $v$ 在子空间 $W=\operatorname{span}(\{w_1,w_2\})$ 上的投影。

**解（Solution）**

$\{w_1,w_2\}$ 是 $W$ 的一组正交基，
$$\{u_1,u_2\}=\left\{\frac{w_1}{\|w_1\|},\frac{w_2}{\|w_2\|}\right\}=\left\{\left(0,\frac{3}{\sqrt{10}},\frac{1}{\sqrt{10}}\right),(1,0,0)\right\}$$
是 $W$ 的一组标准正交基，于是
$$\operatorname{proj}_W v=\langle v,u_1\rangle u_1+\langle v,u_2\rangle u_2$$
$$=\frac{6}{\sqrt{10}}\left(0,\frac{3}{\sqrt{10}},\frac{1}{\sqrt{10}}\right)+(1,0,0)=\left(1,\frac{9}{5},\frac{3}{5}\right)$$

## 第 25 页
### 正交投影与距离（Orthogonal Projection and Distance）

**注（Remark）**

- 左图：在 $u$ 的所有标量倍数 $cu$ 中，$v$ 在 $u$ 上的正交投影是与 $v$ 最接近的那一个。
- 右图：在子空间 $S$ 的所有向量中，向量 $\operatorname{proj}_S v$ 是与 $v$ 最接近的向量。

（图：左右两幅示意图分别对应“投影到向量”和“投影到子空间”两种情形。）

## 第 26 页
### 正交投影与距离（Orthogonal Projection and Distance）

**定理（Theorem）**

设 $S$ 是内积空间 $V$ 的子空间，$v\in V$。则对所有满足 $u\neq\operatorname{proj}_S v$ 的 $u\in S$，有
$$\left\|v-\operatorname{proj}_S v\right\|<\|v-u\|$$
或写成
$$\left\|v-\operatorname{proj}_S v\right\|=\min_u\|v-u\|$$

## 第 28 页
### 求标准正交基的几何直观（Geometric Intuition to Find an Orthonormal Basis）

$$\Rightarrow\ \left\{\frac{w_1}{\|w_1\|},\frac{w_2}{\|w_2\|}\right\}\ \text{是}\ \mathbb{R}^2\ \text{的一组标准正交基}$$

（图：本页用示意图说明如何由正交基 $\{w_1,w_2\}$ 通过单位化得到标准正交基。）

## 第 29 页
### Gram-Schmidt 标准正交化过程（Gram-Schmidt Orthonormalization Process）

设 $B=\{v_1,v_2,\cdots,v_n\}$ 是内积空间 $V$ 的一组基。令
$$w_1=v_1$$
$$w_2=v_2-\operatorname{proj}_{S_1}v_2=v_2-\frac{\langle v_2,w_1\rangle}{\langle w_1,w_1\rangle}w_1$$
$$w_3=v_3-\operatorname{proj}_{S_2}v_3=v_3-\frac{\langle v_3,w_1\rangle}{\langle w_1,w_1\rangle}w_1-\frac{\langle v_3,w_2\rangle}{\langle w_2,w_2\rangle}w_2$$
$$\vdots$$
$$w_n=v_n-\operatorname{proj}_{S_{n-1}}v_n=v_n-\sum_{i=1}^{n-1}\frac{\langle v_n,w_i\rangle}{\langle w_i,w_i\rangle}w_i$$
其中
$$S_1=\operatorname{span}(\{w_1\}),\quad S_2=\operatorname{span}(\{w_1,w_2\}),\ \cdots$$
$$\Rightarrow B'=\{w_1,w_2,\cdots,w_n\}\ \text{是正交基}$$
$$\Rightarrow B''=\left\{\frac{w_1}{\|w_1\|},\frac{w_2}{\|w_2\|},\cdots,\frac{w_n}{\|w_n\|}\right\}\ \text{是标准正交基}$$

## 第 30 页
### 注（Remark）

到子空间上的正交投影，实际上就是到该子空间的一组正交基中各向量的正交投影之和。

## 第 31 页
### 例（Example）

对 $\mathbb{R}^3$ 的下列基 $B$（$v_1,v_2,v_3$）应用 Gram-Schmidt 过程
$$B=\{(1,1,0),(1,2,0),(0,1,2)\}$$

## 第 32 页
### 解（Solution）

$$w_1=v_1=(1,1,0)$$
$$w_2=v_2-\frac{v_2\cdot w_1}{w_1\cdot w_1}w_1=(1,2,0)-\frac{3}{2}(1,1,0)=\left(-\frac{1}{2},\frac{1}{2},0\right)$$
$$w_3=v_3-\frac{v_3\cdot w_1}{w_1\cdot w_1}w_1-\frac{v_3\cdot w_2}{w_2\cdot w_2}w_2$$
$$=(0,1,2)-\frac{1}{2}(1,1,0)-\frac{1/2}{1/2}\left(-\frac{1}{2},\frac{1}{2},0\right)=(0,0,2)$$

正交基
$$\Rightarrow B'=\{w_1,w_2,w_3\}=\left\{(1,1,0),\left(-\frac{1}{2},\frac{1}{2},0\right),(0,0,2)\right\}$$

标准正交基
$$\Rightarrow B''=\left\{\frac{w_1}{\|w_1\|},\frac{w_2}{\|w_2\|},\frac{w_3}{\|w_3\|}\right\}=\left\{\left(\frac{1}{\sqrt{2}},\frac{1}{\sqrt{2}},0\right),\left(-\frac{1}{\sqrt{2}},\frac{1}{\sqrt{2}},0\right),(0,0,1)\right\}$$

## 第 33 页
### Gram-Schmidt 过程的另一种形式（An Alternative Form of Gram-Schmidt Process）

设 $B=\{v_1,v_2,\cdots,v_n\}$ 是内积空间 $V$ 的一组基。
$$u_1=\frac{w_1}{\|w_1\|}=\frac{v_1}{\|v_1\|}$$
$$u_2=\frac{w_2}{\|w_2\|},\quad \text{其中 } w_2=v_2-\langle v_2,u_1\rangle u_1$$
$$u_3=\frac{w_3}{\|w_3\|},\quad \text{其中 } w_3=v_3-\langle v_3,u_1\rangle u_1-\langle v_3,u_2\rangle u_2$$
$$\vdots$$
$$u_n=\frac{w_n}{\|w_n\|},\quad \text{其中 } w_n=v_n-\sum_{i=1}^{n-1}\langle v_n,u_i\rangle u_i$$
$$\Rightarrow \{u_1,u_2,\cdots,u_n\}\ \text{是 } V \text{ 的一组标准正交基}$$

## 第 35 页
### 最小二乘问题（Least Squares Problems）

$$Ax=b\quad(\text{一个线性方程组})$$
$$m\times n\qquad n\times 1\qquad m\times 1$$

- 当方程组相容（consistent）时，可以解出 $x$；
- 当方程组不相容时，只能求方程组的“最佳可能”解，即求一个 $x$，使得 $Ax$ 与 $b$ 之间的差（或称误差）最小。

**注（Remark）**

线性方程组 $Ax=b$ 相容，当且仅当 $b$ 属于 $A$ 的列空间（column space）。

## 第 36 页
### 基本子空间（Fundamental Subspaces）

- 列空间（Column Space），$CS(A)$
- 行空间（Row Space），$CS(A^T)$
- 零空间（Null Space），$NS(A)$
- 左零空间（Left Null Space），$NS(A^T)$

**定理（Theorem）**

若 $A$ 是 $m\times n$ 矩阵，则

- 1 $CS(A)\perp NS\left(A^T\right)$（或写作 $CS(A)^{\perp}=NS\left(A^T\right)$）
- 2 $CS(A)\oplus NS\left(A^T\right)=\mathbb{R}^m$（因为 $CS(A)\oplus CS(A)^{\perp}=\mathbb{R}^m$）
- 3 $CS\left(A^T\right)\perp NS(A)$（或写作 $CS\left(A^T\right)^{\perp}=NS(A)$）
- 4 $CS\left(A^T\right)\oplus NS(A)=\mathbb{R}^n$（因为 $CS\left(A^T\right)\oplus CS\left(A^T\right)^{\perp}=\mathbb{R}^n$）

务必查看！必读！非常有帮助！

https://github.com/kenjihiranabe/The-Art-of-Linear-Algebra

## 第 37 页
### 最小二乘解（Least Squares Solution）

给定含 $n$ 个未知量的 $m$ 个线性方程构成的方程组 $Ax=b$，最小二乘问题（least squares problem）是求 $\mathbb{R}^n$ 中的一个向量 $x$，使 $Ax$ 与 $b$ 之间的距离 $\|Ax-b\|$（相对于 $\mathbb{R}^n$ 中的欧几里得内积）最小。这样的向量称为 $Ax=b$ 的最小二乘解。

**注（Remark）**

“最小二乘”一词来源于：极小化 $\|Ax-b\|$ 等价于极小化
$$\|Ax-b\|^2=(Ax-b)^T(Ax-b)$$
而它是一个误差平方和。

## 第 38 页
### 章节过渡页（Orthonormal Bases and Projections / Gram-Schmidt Process / Least Squares Problems）

- 标准正交基与投影（Orthonormal Bases and Projections）
- Gram–Schmidt 正交化过程（Gram-Schmidt Process）
- 最小二乘问题（Least Squares Problems）

## 第 39 页
### 注（Remark）

求 $Ax=b$ 的最小二乘解这一问题，等价于求相应的正规方程组（normal system）
$$A^TA\hat x=A^Tb$$
的精确解。

关于最小二乘解的定理：

**定理（Theorem）**

对任意线性方程组 $Ax=b$，相应的正规方程组
$$A^TA\hat x=A^Tb$$
总是相容的，且该正规方程组的所有解都是 $Ax=b$ 的最小二乘解。换言之，若 $W$ 是 $A$ 的列空间，$\hat x$ 是 $Ax=b$ 的最小二乘解，则 $b$ 在 $W$ 上的正交投影就是 $A\hat x$，即
$$\operatorname{proj}_W b=A\hat x$$

## 第 40 页
### 正规方程的定理（Theorem for the Normal Equation）

**定理（Theorem）**

若 $A$ 是 $m\times n$ 矩阵，且其列向量线性无关，则对每个 $m\times 1$ 向量 $b$，线性方程组 $Ax=b$ 都有唯一的最小二乘解。该解由
$$\hat x=\left(A^TA\right)^{-1}A^Tb$$
给出。同时，若 $W$ 表示 $A$ 的列空间，则 $b$ 在 $W$ 上的正交投影为
$$\operatorname{proj}_W b=A\hat x=A\left(A^TA\right)^{-1}A^Tb$$

## 第 41 页
### 求解正规方程组（Solving the Normal Equations）

**例（Example）**

求下列方程组 $Ax=b$ 的最小二乘解
$$\begin{bmatrix}1&1\\ 1&2\\ 1&3\end{bmatrix}\begin{bmatrix}c_0\\ c_1\end{bmatrix}=\begin{bmatrix}0\\ 1\\ 3\end{bmatrix}$$
并求 $b$ 在 $A$ 的列空间上的正交投影。

## 第 42 页
### 解（Solution）

$$A^TA=\begin{bmatrix}1&1&1\\ 1&2&3\end{bmatrix}\begin{bmatrix}1&1\\ 1&2\\ 1&3\end{bmatrix}=\begin{bmatrix}3&6\\ 6&14\end{bmatrix}$$
$$A^Tb=\begin{bmatrix}1&1&1\\ 1&2&3\end{bmatrix}\begin{bmatrix}0\\ 1\\ 3\end{bmatrix}=\begin{bmatrix}4\\ 11\end{bmatrix}$$
相应的正规方程组
$$A^TA\hat x=A^Tb,\qquad \begin{bmatrix}3&6\\ 6&14\end{bmatrix}\begin{bmatrix}\hat c_0\\ \hat c_1\end{bmatrix}=\begin{bmatrix}4\\ 11\end{bmatrix}$$
$Ax=b$ 的最小二乘解
$$\hat x=\begin{bmatrix}\hat c_0\\ \hat c_1\end{bmatrix}=\begin{bmatrix}-\frac{5}{3}\\ \frac{3}{2}\end{bmatrix}$$

## 第 43 页
### 解（续）（Solution - Cont'd）

$b$ 在 $A$ 的列空间上的正交投影
$$\operatorname{proj}_{CS(A)}b=A\hat x=\begin{bmatrix}1&1\\ 1&2\\ 1&3\end{bmatrix}\begin{bmatrix}-\frac{5}{3}\\ \frac{3}{2}\end{bmatrix}=\begin{bmatrix}-\frac{1}{6}\\ \frac{8}{6}\\ \frac{17}{6}\end{bmatrix}$$

**注（Remark）**

先对 $CS(A)$ 作 Gram-Schmidt 过程求出一组正交基，再直接计算 $\operatorname{proj}_{CS(A)}b$，会得到相同的结果。

## 第 44 页
### 重要说明（Important Remarks）

（图：本页为“重要说明”的标题页，原文标题之外未保留正文文字，具体内容为正课中对最小二乘部分要点的汇总。）

## 第 45 页
### 重要说明（续）（Important Remarks - Cont'd）

（图：本页为“重要说明”的续页标题，原文标题之外未保留正文文字，具体内容为对上一页要点的继续汇总。）
