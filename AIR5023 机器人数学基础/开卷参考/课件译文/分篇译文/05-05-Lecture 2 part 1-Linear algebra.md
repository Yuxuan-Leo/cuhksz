## 第 1 页

什么是矩阵？

## 第 2 页

什么是矩阵？

**矩阵描述运动！！！**

## 第 3 页

### 二维坐标变换的热身例子（Warm-Up Example of 2D Coordinate Transformation）

考虑一个通常的右手笛卡尔坐标系 $XYZ$。现在我们通过绕 $z$ 轴把坐标轴旋转一个角度 $\theta$，将其变换到一个新的坐标系 $X'Y'Z'$。设 $P$ 是第一个坐标系中的点 $(x,y,z)$。那么 $P$ 在 $X'Y'Z'$ 中的坐标 $(x',y',z')$ 是什么？

## 第 4 页

### 现实世界中更具挑战性的情形（More Challenging Cases in Real World）

（图：本页只有标题，配图展示现实世界中更复杂的坐标变换与矩阵应用情形，原页没有再给出文字说明。）

## 第 5 页

### 线性代数与矩阵概览（第 2、3、4 讲）（Overview of Linear Algebra and Matrix (Lectures 2, 3, 4)）

- 域与向量空间（Fields and Vector Spaces）
- 子空间（Subspaces）
- 线性组合与线性无关（Linear Combinations and Linear Independence）
- 基向量与维数（Basis Vectors and Dimension）
- 基变换矩阵（Change of Basis Matrix）
- 特征值（eigenvalue）、特征向量（eigenvector）与对角化（diagonalization）
- 内积空间（Inner Product Spaces）
- 格拉姆-施密特过程（Gram Schmidt Process）
- 二次型（quadratic form）、正定矩阵（positive definite matrix）与舒尔补（Schur complement）
- QR、SVD 与 LU 分解
- 案例研究：机器人学中的坐标变换（Case study: Coordinate Transformation in Robotics）

## 第 6 页

- 1 域
- 2 线性无关
- 3 基向量与维数

## 第 7 页

- 1 域
- 2 线性无关
- 3 基向量与维数

## 第 8 页

### 2.1 域（Field）

本课程中我们大多与实数或复数打交道。然而在本章里，为了把你从熟悉的东西中拉开、让你面对比你以往见过的更多抽象，我们要定义一个一般的域，$F$。

第一次学习抽象定义时，最好在脑中保留一个"典型例子"，那个例子就是 $F=\mathbb{R}$。

**定义 2.1（Chen，第 2 版，第 8 页）**：一个域由一个集合构成，该集合记作 $F$，其元素称为标量（scalar）；另有两个运算，分别称为加法"$+$"与乘法"$\cdot$"；这两个运算定义在 $F$ 上，使得它们满足以下条件：

1. 对于 $F$ 中的每一对元素 $\alpha$ 与 $\beta$，都对应 $F$ 中的一个元素 $\alpha+\beta$，称为 $\alpha$ 与 $\beta$ 的和；同时对应 $F$ 中的一个元素 $\alpha\cdot\beta$（或简写为 $\alpha\beta$），称为 $\alpha$ 与 $\beta$ 的积。
2. 加法与乘法分别满足交换律：对 $F$ 中任意 $\alpha$ 与 $\beta$，有
$$\alpha+\beta=\beta+\alpha \qquad \alpha\cdot\beta=\beta\cdot\alpha$$
3. 加法与乘法分别满足结合律：对 $F$ 中任意 $\alpha$、$\beta$、$\gamma$，有
$$(\alpha+\beta)+\gamma=\alpha+(\beta+\gamma) \qquad (\alpha\cdot\beta)\cdot\gamma=\alpha\cdot(\beta\cdot\gamma)$$
4. 乘法对加法满足分配律：对 $F$ 中任意 $\alpha$、$\beta$、$\gamma$，有
$$\alpha\cdot(\beta+\gamma)=(\alpha\cdot\beta)+(\alpha\cdot\gamma)$$
5. $F$ 含有一个元素，记作 $0$，又含有一个元素，记作 $1$，使得对 $F$ 中每个 $\alpha$ 都有 $\alpha+0=\alpha$ 且 $1\cdot\alpha=\alpha$。
6. 对 $F$ 中每个 $\alpha$，$F$ 中存在一个元素，使得 $\alpha$ 与该元素之和为 $0$。这个元素称为加法逆元。
7. 对 $F$ 中每个不等于元素 $0$ 的 $\alpha$，$F$ 中存在一个元素，使得 $\alpha$ 与该元素之积为 $1$。这个元素称为乘法逆元。

要说明一个给定的集合是域，你必须检验全部七条公理。要说明某个对象不是域，你只需要指出其中一条公理不成立。

**例**

## 第 9 页

### 例（Examples）

这些是域吗？

- $\mathbb{R}$
- $\mathbb{C}$
- $\mathbb{Q}$
- $\mathbb{Z}$
- $A=$ $2\times 2$ 实矩阵的集合

## 第 10 页

### 例（Examples）

这些是域吗？

- $\mathbb{R}$ ✓
- $\mathbb{C}$ ✓
- $\mathbb{Q}$ ✓
- $\mathbb{Z}$ ✗，不满足公理 7
- $A=$ $2\times 2$ 实矩阵的集合 ✗，不满足公理 2

## 第 11 页

### 域的例子与非例（Examples of Fields / Non-examples）

**域的例子**

- $\mathbb{R}$
- $\mathbb{C}$
- $\mathbb{Q}$

**非例（Non-examples）**

- 无理数集合（不满足公理 1）
- $2\times 2$ 实系数矩阵（不满足公理 2）
- $2\times 2$ 实系数对角矩阵（不满足公理 7）

### 向量空间（Vector Space）

**定义 2.2（Chen 第 2 版，第 9 页）**：一个域 $F$ 上的向量空间（vector space，或线性空间 linear space），记作 $(X,F)$，由一个集合（记作 $X$，其元素称为向量 vector）、一个域 $F$，以及两个运算（分别称为向量加法与标量乘法）构成。这两个运算定义在 $X$ 与 $F$ 上，使得它们满足以下全部条件：

1. 对 $X$ 中每一对向量 $v^1$ 与 $v^2$，都对应 $X$ 中的一个向量 $v^1+v^2$，称为 $v^1$ 与 $v^2$ 的和$^1$。
2. 加法满足交换律：对 $X$ 中任意 $v^1$、$v^2$，有 $v^1+v^2=v^2+v^1$。
3. 加法满足结合律：对 $X$ 中任意 $v^1$、$v^2$、$v^3$，有 $(v^1+v^2)+v^3=v^1+(v^2+v^3)$。
4. $X$ 含有一个向量，记作 $0$，使得对 $X$ 中每个 $v$ 都有 $0+v=v$。这个向量 $0$ 称为零向量或原点。
5. 对 $X$ 中每个 $v$，$X$ 中都存在一个向量 $\bar v$，使得 $v+\bar v=0$。
6. 对 $F$ 中每个 $\alpha$ 以及 $X$ 中每个 $v$，都对应 $X$ 中的一个向量 $\alpha\cdot v$，称为 $\alpha$ 与 $v$ 的标量积。
7. 标量乘法满足结合律：对 $F$ 中任意 $\alpha$、$\beta$ 以及 $X$ 中任意 $v$，有 $\alpha\cdot(\beta\cdot v)=(\alpha\cdot\beta)\cdot v$。
8. 标量乘法对向量加法满足分配律：对 $F$ 中任意 $\alpha$ 以及 $X$ 中任意 $v^1$、$v^2$，有 $\alpha\cdot(v^1+v^2)=\alpha\cdot v^1+\alpha\cdot v^2$。
9. 标量乘法对标量加法满足分配律：对 $F$ 中任意 $\alpha$、$\beta$ 以及 $X$ 中任意 $v$，有 $(\alpha+\beta)\cdot v=\alpha\cdot v+\beta\cdot v$。
10. 对 $X$ 中任意 $v$，有 $1\cdot v=v$，其中 $1$ 是 $F$ 中的元素 $1$。

$^1$ 我们用上标 $v^1$、$v^2$、$v^3$ 表示不同的向量；上标并不表示乘幂。

**例 2.3** 设 $F$ 是一个域，$X$ 是一个向量集合。

1. 每个域都在自身上构成一个向量空间，即 $(F,F)$。例如 $(\mathbb{R},\mathbb{R})$、$(\mathbb{C},\mathbb{C})$、$(\mathbb{Q},\mathbb{Q})$。
2. $(\mathbb{C},\mathbb{R})$，即 $X=\mathbb{C}$、$F=\mathbb{R}$，……

## 第 12 页

### 例（Examples）

**例**

每个域都在自身上构成一个向量空间，即 $(F,F)$；例如 $(\mathbb{R},\mathbb{R})$、$(\mathbb{C},\mathbb{C})$、$(\mathbb{Q},\mathbb{Q})$。

## 第 13 页

设 $t\in D$，则

（a）左边：$[\alpha\cdot(f+g)](t) := \alpha\cdot[f+g](t) = \alpha\cdot[f(t)+g(t)] = \alpha\cdot f(t)+\alpha\cdot g(t)$。

（b）右边：$[\alpha\cdot f+\alpha\cdot g](t) := [\alpha\cdot f](t)+[\alpha\cdot g](t) = \alpha\cdot f(t)+\alpha\cdot g(t)$。

（c）因此，左边 $=$ 右边，证毕。

**例**

4. 设 $F$ 是一个域，并定义 $X:=F^n$，即写成列向量的 $n$ 元组的集合

$$F^n := \left\{ \begin{bmatrix} \alpha_1 \\ \vdots \\ \alpha_n \end{bmatrix} \ \middle|\ \alpha_i\in F,\ 1\le i\le n \right\}$$

那么 $(F^n,F)$ 在以下运算下是一个向量空间：

（a）向量加法：
$$\begin{bmatrix} \alpha_1 \\ \vdots \\ \alpha_n \end{bmatrix} + \begin{bmatrix} \beta_1 \\ \vdots \\ \beta_n \end{bmatrix} = \begin{bmatrix} \alpha_1+\beta_1 \\ \vdots \\ \alpha_n+\beta_n \end{bmatrix}$$

（b）标量乘法：
$$\alpha\cdot x = \begin{bmatrix} \alpha x_1 \\ \vdots \\ \alpha x_n \end{bmatrix}$$

5. 用类似的方式，可以取 $X:=F^{n\times m}=\{$系数在 $F$ 中的 $n\times m$ 矩阵$\}$，并以显然的方式定义矩阵乘法与矩阵乘向量。因此，矩阵可以被看作……

## 第 14 页

### 章节过渡页（Field / Linear Independence / Basis Vectors and Dimension）

- 域（Field）
- 线性无关（Linear Independence）
- 基向量与维数（Basis Vectors and Dimension）

## 第 15 页

### 章节过渡页（与第 14 页相同）

- 域（Field）
- 线性无关（Linear Independence）
- 基向量与维数（Basis Vectors and Dimension）

（原课件连续两页为同一组标题的过渡页。）

## 第 16 页

### 子空间（Subspaces）

**定义**

设 $(X,F)$ 是一个向量空间，$Y$ 是 $X$ 的一个子集。如果按照在 $(X,F)$ 中定义的向量加法与标量乘法，$(Y,F)$ 也是一个向量空间，那么 $Y$ 是一个子空间（subspace）。

## 第 17 页

### 子空间（Subspaces）

**定义**

设 $(X,F)$ 是一个向量空间，$Y$ 是 $X$ 的一个子集。如果按照在 $(X,F)$ 中定义的向量加法与标量乘法，$(Y,F)$ 也是一个向量空间，那么 $Y$ 是一个子空间。

**提示：**

- 检验全部 10 条公理。
- 先检验 $0\in Y$。

## 第 18 页

（c）$\forall v^1,v^2\in Y$，$\forall\alpha\in F$，有 $\alpha\cdot v^1+v^2\in Y$。

（d）$\forall v^1,v^2\in Y$，$\forall\alpha_1,\alpha_2\in F$，有 $\alpha_1\cdot v^1+\alpha_2\cdot v^2\in Y$。

因为（a）到（d）彼此等价，所以你可以用（b）到（d）中的任何一条来证明（a）成立。

**例 2.9**

**例**

- $(X,F):=(\mathbb{R}^2,\mathbb{R})$，$Y:=2\mathbb{R}\subset X$。对 $v^1,v^2\in Y$，有

$$\underbrace{\begin{bmatrix} \alpha_1 \\ 2\alpha_1 \end{bmatrix}}_{v^1} + \underbrace{\begin{bmatrix} \alpha_2 \\ 2\alpha_2 \end{bmatrix}}_{v^2} = \begin{bmatrix} \alpha_1+\alpha_2 \\ 2(\alpha_1+\alpha_2) \end{bmatrix} \in Y$$

并且对 $v\in Y$ 与 $\alpha\in\mathbb{R}$，有

$$\alpha\cdot v = \alpha\begin{bmatrix} x \\ 2x \end{bmatrix} = \begin{bmatrix} \alpha x \\ 2(\alpha x) \end{bmatrix} \in Y$$

因此，由上述命题，$Y$ 是一个子空间。

## 第 19 页

- 1 域
- 2 线性无关
- 3 基向量与维数

## 第 20 页

### 线性组合（Linear Combinations）

**定义**

设 $(X,F)$ 是一个向量空间。线性组合（linear combination）是指形如 $\alpha_1 v^1+\alpha_2 v^2+\cdots+\alpha_n v^n$ 的有限和，其中 $n\ge 1$，$\alpha_i\in F$，$v^i\in X$。

## 第 21 页

### 线性组合（Linear Combinations）

**定义**

设 $(X,F)$ 是一个向量空间。线性组合是指形如 $\alpha_1 v^1+\alpha_2 v^2+\cdots+\alpha_n v^n$ 的有限和，其中 $n\ge 1$，$\alpha_i\in F$，$v^i\in X$。

**定义**

一个有限向量集 $v^1,\dots$ ……若存在 $\alpha_1,\dots$ 使得 $\alpha_1 v^1+\alpha_2 v^2+\cdots+\alpha_n v^n=0$，则称该集合线性相关（linearly dependent）；否则，该集合线性无关（linearly independent）。

## 第 22 页

### 线性无关（Linear Independence）

对一个有限向量集 $S:=\{v^1,\dots\}$，以下各条彼此等价：

1. 集合 $S$ 线性无关。
2. $\{v^1,\dots\}$ 可以写成 $\{v^1,\dots\}$ 的线性组合。
3. $S$ 的每个（有限）子集都线性无关。

## 第 23 页

### 张成（Span）

**定义**

设 $S$ 是向量空间 $(X,F)$ 的一个子集。$S$ 的张成（span），记作 $\operatorname{span}\{S\}$，是 $S$ 中元素的所有线性组合构成的集合。即

$$\operatorname{span}\{S\} := \left\{ x\in X \ \middle|\ \exists n\ge 1,\ \alpha_1,\dots,\alpha_n\in F,\ v^1,\dots,v^n\in S,\ \text{s.t.}\ x=\alpha_1 v^1+\cdots+\alpha_n v^n \right\}$$

## 第 24 页

- 1 域
- 2 线性无关
- 3 基向量与维数

## 第 25 页

### 基向量（Basis Vectors）

**定义**

$(X,F)$ 中的一组向量 $B$ 是 $X$ 的基（basis），如果

（a）$B$ 线性无关。

（b）$\operatorname{span}\{B\}=X$。

## 第 26 页

### 基（Basis）

**定义 2.23**：$(X,F)$ 中的一组向量 $B$ 是 $X$ 的基，如果

（a）$B$ 线性无关。

（b）$\operatorname{span}\{B\}=X$。

**例 2.24** 我们给出若干基的例子。

（a）考虑 $(F^n,F)$，其中 $F$ 是 $\mathbb{C}$、$\mathbb{R}$ 或 $\mathbb{Q}$。集合 $\{e_1,e_2,\dots\}$ 中

$$e_1 := \begin{bmatrix} 1 \\ 0 \\ \vdots \\ 0 \end{bmatrix},\qquad e_2 := \begin{bmatrix} 0 \\ 1 \\ \vdots \\ 0 \end{bmatrix},\qquad \dots$$

表达式

$$\alpha_1 e_1+\alpha_2 e_2+\cdots+\alpha_n e_n = \begin{bmatrix} \alpha_1 \\ \alpha_2 \\ \vdots \\ \alpha_n \end{bmatrix}$$

立即表明 $\{e_1,e_2,\dots\}$ ……

## 第 27 页

### 基向量——例子（Basis Vectors - Examples）

（b）$\{j e_1, j e_2,\dots\}$

（c）$\{v^1, v^2,\dots\}$，其中

$$v^1 = \begin{bmatrix} 1 \\ 0 \\ \vdots \\ 0 \end{bmatrix},\qquad v^2 = \begin{bmatrix} 1 \\ 1 \\ \vdots \\ 0 \end{bmatrix},\qquad \dots$$

你可以利用关系式 $e_1=v^1$、$e_2=v^2-v^1$、……

（d）$\{e_1, e_2,\dots\}$

（e）无限集 $\{1, t,\dots\}$ ……由 $P(t)$ 的定义本身即知。

**例 2.25** 我们给出两个非基（non-examples of bases）的例子。

（a）$\{e_1, e_2,\dots\}$ ……这里的域是实数！（原文只剩片段"the field is the real numbers!"）

（b）集合 $\{e_1, e_2,\dots\}$ ………因此在 $(\mathbb{C}^n,\mathbb{C})$ 中。（原文此处仅残留"is therefore"与"$(\mathbb{C}^n,\mathbb{C})$"等片段）

## 第 28 页

### 维数（Dimensions）

**定义**

向量空间 $(X,F)$ 具有有限维数 $n>0$，如果

- 存在一个含 $n$ 个线性无关向量的集合，并且
- 任何含 $n+1$ 个或更多向量的集合都线性相关。

**定义**

如果对每个 $n>0$，$(X,F)$ 中都存在一个含 $n$ 个或更多元素的线性无关集合，那么 $(X,F)$ 是无限维的。

## 第 29 页

### 维数——例子（Dimensions - Examples）

- $\dim(F^n,F)=n$
- $\dim(\mathbb{C}^n,\mathbb{R})=2n$
- $\dim(P(t),\mathbb{R})=\infty$
- $\dim(\mathbb{R},\mathbb{Q})=\infty$

## 第 30 页

### 维数——定理（Dimensions - Theorems）

**定理**

设 $(X,F)$ 是一个 $n$ 维向量空间。那么任意 $n$ 个线性无关的向量都构成一组基。

**定理**

设 $(X,F)$ 是一个以 $\{v^1,\dots\}$ 为基的向量空间，$x\in X$。那么存在唯一的系数 $\alpha_1,\alpha_2,\dots$，使得

$$x=\alpha_1 v^1+\alpha_2 v^2+\cdots$$
