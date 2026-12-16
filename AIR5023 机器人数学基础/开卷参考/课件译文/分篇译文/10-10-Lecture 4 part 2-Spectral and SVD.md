## 第 1 页
### 第 4 讲：谱分解与 SVD（Lecture 4: Spectral and SVD）

Xiaoqiang JI 教授

## 第 2 页
### 第 4 讲大纲（Outline of Lecture 4）

## 第 3 页
- 1 LU 分解（LU Decomposition）与 Cholesky 分解（Cholesky Decomposition）
- 2 谱分解（Spectral Decomposition）
- 3 奇异值分解（Singular Value Decomposition）

## 第 4 页
### 回顾 LU 分解（Recall LU Decomposition）

**定理（Theorem）**

设 $A$ 为 $m \times m$ 的非奇异方阵（nonsingular square matrix）。则存在两个矩阵 $L$ 与 $U$，使得

$$A = LU$$

其中 $L$ 是下三角矩阵（lower triangular matrix），$U$ 是上三角矩阵（upper triangular matrix）。

$$L = \begin{bmatrix} l_{11} & 0 & \cdots & 0 \\ l_{21} & l_{22} & \cdots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ l_{m1} & l_{m2} & \cdots & l_{mm} \end{bmatrix}$$

以及

$$U = \begin{bmatrix} u_{11} & u_{12} & \cdots & u_{1m} \\ 0 & u_{22} & \cdots & u_{2m} \\ \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & \cdots & u_{mm} \end{bmatrix}$$

## 第 5 页
### Cholesky 分解作为特殊的 LU 分解（Cholesky as a Special LU Decomposition）

**定理**

实正定（positive definite）（对称）矩阵 $A$ 总存在唯一的分解

$$A = LL^\top$$

其中 $L$ 是对角元均为正的下三角矩阵。

**注（Remark）**

正定矩阵 $A$ 的定义本身已经规定 $A$ 是对称的。

## 第 6 页
### 对称与反对称（Symmetric and Skew Symmetric）

**定义（Definition）**

若 $n \times n$ 实矩阵 $W$ 满足 $W^\top = -W$，则称 $W$ 是反对称的（skew symmetric）。即：

$$W_{ij} = -W_{ji}$$

## 第 7 页
### 关于反对称的注（Remarks on Skew Symmetric）

**注**

- 若 $W$ 反对称，则对一切 $x \in \mathbb{R}^n$ 有 $x^\top W x = 0$（证明用到 $x^\top W x = x^\top W^\top x = -x^\top W x$）。
- 任何实矩阵 $M$ 都可以写成

$$M = \underbrace{\frac{M + M^\top}{2}}_{\text{symmetric}} + \underbrace{\frac{M - M^\top}{2}}_{\text{skew symmetric}}$$

  即拆分为对称部分与反对称部分之和。
- $(M + M^\top)/2$ 称为 $M$ 的对称部分（symmetric part）。
- 对任意实方阵 $M$，有 $x^\top M x = x^\top \left(\frac{M + M^\top}{2}\right) x$。
- 因此，在处理二次型（quadratic form）时，总假设 $M$ 是对称的。

## 第 8 页
### Cholesky 分解：例子（Cholesky Decomposition: Example）

设

$$A = \begin{bmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \vdots & \vdots & \ddots & \vdots \\ a_{n1} & a_{n2} & \cdots & a_{nn} \end{bmatrix}$$

我们需要求解方程：

$$A = \underbrace{\begin{bmatrix} l_{11} & 0 & \cdots & 0 \\ l_{21} & l_{22} & \cdots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ l_{n1} & l_{n2} & \cdots & l_{nn} \end{bmatrix}}_{L} \underbrace{\begin{bmatrix} l_{11} & l_{21} & \cdots & l_{n1} \\ 0 & l_{22} & \cdots & l_{n2} \\ \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & \cdots & l_{nn} \end{bmatrix}}_{L^\top}$$

## 第 9 页
### Cholesky 分解示例（续）（Cholesky Decomposition Example Cont'd）

## 第 10 页
### Cholesky 分解的证明（Proof of Cholesky Decomposition）

**证明：**

- 1 由于 $A$ 是 $n \times n$ 实正定矩阵，所以它有 LU 分解，$A = LU$。
- 2 再令下三角矩阵 $L$ 是单位下三角矩阵（unit lower triangular matrix）（即把其主对角线上的元素全部取为 1）。
- 3 于是此时 LU 分解是唯一的。
- 4 设 $D = \mathrm{diag}(u_{11}, u_{22}, \cdots\cdots, u_{nn})$。注意 $M^\top = D^{-1}U$ 是单位上三角矩阵（unit upper triangular matrix）。
- 5 于是 $A = LDM^\top$。由于 $A$ 对称，故 $A = A^\top$，即 $LDM^\top = MDL^\top$。
- 6 由唯一性得 $L = M$。所以 $A = LDL^\top$。
- 7 由于 $A$ 正定，所以 $D$ 的所有对角元素都是正的。
- 8 令 $G = L\,\mathrm{diag}\left(\sqrt{d_{11}}, \sqrt{d_{22}}, \cdots\cdots, \sqrt{d_{nn}}\right)$，则可写成 $A = GG^\top$。

## 第 11 页
### Cholesky 分解与 LDLT 分解等价（Cholesky Decomposition and LDLT are Equivalent）

**定理**

实正定（对称）矩阵 $A$ 总存在唯一的分解

$$A = LL^\top$$

以及

$$A = L_1 D L_1^\top$$

其中：

- $L$ 是对角元均为正的下三角矩阵；
- $L_1$ 是单位下三角矩阵（uni-lower triangular）；
- $D$ 是对角元为正的对角矩阵（diagonal matrix）。

$$L = \begin{bmatrix} l_{11} & 0 & \cdots & 0 \\ l_{21} & l_{22} & \cdots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ l_{n1} & l_{n2} & \cdots & l_{nn} \end{bmatrix}$$

$$L_1 = \begin{bmatrix} 1 & 0 & \cdots & 0 \\ l_{21} & 1 & \cdots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ l_{n1} & l_{n2} & \cdots & 1 \end{bmatrix}$$

$$D = \begin{bmatrix} d_1 & 0 & \cdots & 0 \\ 0 & d_2 & \cdots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & \cdots & d_n \end{bmatrix}$$

## 第 12 页
### Cholesky 与 LDLT（续）（Cholesky and LDLT Cont'd）

**注**

令 $L = L_1 \sqrt{D}$，则

$$LL^\top = L_1 \left(\sqrt{D}\right)\left(\sqrt{D}\right)^\top L_1^\top = L_1 D L_1^\top = A$$

所以 $LL^\top$ 就是 $A$ 的 Cholesky 分解。

**注**

- 反过来，给定 Cholesky 分解 $A = LL^\top$，我们可以写成 $L = L_1 D'$，其中 $D'$ 是取 $L$ 的对角元作为对角元素的对角矩阵；
- 于是 $L_1 = L D'^{-1}$ 就是把 $L$ 的每一列除以其对角元后得到的单位下三角矩阵；
- 再令 $D = D'^2$，就有

$$A = (L_1 D')(L_1 D')^\top = L_1 D'^2 L_1^\top = L_1 D L_1^\top$$

这正是 $A$ 的 $L_1 D L_1^\top$ 分解。

## 第 13 页
### 例子（续）（Example Cont'd）

## 第 15 页
### 谱分解（针对对称矩阵）（Spectral Decomposition (for Symmetric Matrix)）

**定理**

若 $S \in \mathbb{R}^{m \times m}$ 是对称矩阵，则存在唯一的分解

$$S = Q\Lambda Q^\top$$

其中 $Q$ 是正交矩阵（orthogonal matrix）。

**注**

- $Q^{-1} = Q^\top$
- $Q$ 的各列是归一化特征向量（normalized eigenvector）
- 各列之间相互正交（orthogonal）

## 第 16 页
### 谱分解（续）（Spectral Decomposition Cont'd）

## 第 17 页
### 相似对角化（针对非对称矩阵）（Similar Diagnonalization (for Asymmetric Matrix)）

**定理**

设 $S \in \mathbb{R}^{n \times n}$ 是含有 $n$ 个线性无关（linearly independent）特征向量（eigenvector）的方阵，则存在特征分解（eigen decomposition）

$$S = U \Lambda U^{-1}$$

其中

- $U$ 的各列是 $S$ 的特征向量
- $\Lambda$ 的对角元是 $S$ 的特征值（eigenvalue）

## 第 18 页
### 相似对角化（Similar Diagnonalization）

设 $U$ 以特征向量为各列：

$$U = \begin{bmatrix} v_1 & \cdots & v_n \end{bmatrix}$$

于是 $SU$ 可以写成

$$SU = S\begin{bmatrix} v_1 & \cdots & v_n \end{bmatrix} = \begin{bmatrix} \lambda_1 v_1 & \cdots & \lambda_n v_n \end{bmatrix} = \begin{bmatrix} v_1 & \cdots & v_n \end{bmatrix}\begin{bmatrix} \lambda_1 & & \\ & \ddots & \\ & & \lambda_n \end{bmatrix}$$

因此 $SU = U\Lambda$，或 $U^{-1}SU = \Lambda \Rightarrow S = U\Lambda U^{-1}$。

## 第 19 页
### 相似对角化的条件（Conditions for Similar Diagnonalization）

**定理**

$n \times n$ 矩阵 $A$ 相似于（similar to）对角矩阵 $\iff$ 它有 $n$ 个线性无关的特征向量。（回忆第 2 讲第 2 部分第 26–30 页）

**注**

实际中我们通常按如下顺序检查：

- 1 实对称矩阵一定可以相似对角化。
- 2 矩阵 $A$ 有 $n$ 个互不相同的特征值（即第 2 讲第 2 部分第 27 页，这是充分条件，不是必要条件）。
- 3 若 $A$ 有 $k$ 重根，则检查这 $k$ 重根是否对应 $k$ 个线性无关的特征向量。

## 第 20 页
### 例（Example）

$$A = \begin{bmatrix} 1 & 2 & -3 \\ -1 & 4 & -3 \\ 1 & -2 & 5 \end{bmatrix}$$

$A$ 是否可对角化（diagonalizable）？若是，求一个可逆矩阵 $P$，使得 $P^{-1}AP = D$ 为对角矩阵。

**解：**

$$\det(\lambda I - A) = \begin{vmatrix} \lambda - 1 & -2 & 3 \\ 1 & \lambda - 4 & 3 \\ -1 & 2 & \lambda - 5 \end{vmatrix} = (\lambda - 2)^2(\lambda - 6)$$

$$\Rightarrow \lambda_1 = \lambda_2 = 2,\ \lambda_3 = 6$$

由 $|2I - A|x = 0 \Rightarrow x_1 - 2x_2 + 3x_3 = 0$，令 $x_2 = 0$，得 $x = (-3, 0, 1)^\top$；令 $x_3 = 0$，得 $x = (2, 1, 0)^\top$。

由 $|6I - A|x = 0 \Rightarrow x = (1, 1, -1)^\top$。

$$P = \begin{bmatrix} -3 & 2 & 1 \\ 0 & 1 & 1 \\ 1 & 0 & -1 \end{bmatrix} \quad D = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 6 \end{bmatrix}$$

## 第 21 页
### 几何直观（Geometrical Intuition）

https://www.bilibili.com/video/BV1mm4y1i7ex

（从 6:23 开始）

## 第 23 页
### 矩形对角矩阵（Rectangular Diagnoal Matrix）

**定义**

若 $n \times m$ 矩阵 $\Sigma$ 满足对 $i \ne j$ 有 $\Sigma_{ij} = 0$，则称 $\Sigma$ 为矩形对角矩阵。

**注**

- $\Sigma$ 的对角线是全体 $\Sigma_{ii}$ 的集合，$1 \le i \le \min(n, m)$。
- 矩形对角矩阵还有一种等价的定义方式：

(a)（高矩阵 $n > m$）$\Sigma = \begin{bmatrix} \Sigma_d \\ 0 \end{bmatrix}$，其中 $\Sigma_d$ 是 $m \times m$ 对角矩阵。

(b)（宽矩阵 $n < m$）$\Sigma = \begin{bmatrix} \Sigma_d & 0 \end{bmatrix}$，其中 $\Sigma_d$ 是 $n \times n$ 对角矩阵。

$\Sigma$ 的对角线等于 $\Sigma_d$ 的对角线。

## 第 24 页
### 奇异值分解（SVD）

**定理**

任何 $m \times n$ 矩阵 $A$ 都可以分解为

$$A = U \Sigma V^\top$$

其中：

- $U$：$m \times m$，正交，各列是 $AA^\top$ 的特征向量
- $V$：$n \times n$，正交，各列是 $A^\top A$ 的特征向量
- $\Sigma$：$m \times n$，对角，$r$ 个奇异值（singular value）是 $AA^\top$ 与 $A^\top A$ 的特征值的平方根

**注**

- $UU^\top = VV^\top = I$
- $\Sigma$ 的对角元：正常数（也称为奇异值），按降序排列。

## 第 25 页
### SVD 的维数（Dimensions of SVD）

（图：奇异值分解中 $A$、$U$、$\Sigma$、$V^\top$ 各矩阵的维数关系。）

## 第 26 页
### SVD（续）（SVD Cont'd）

**注**

- 若 $A$ 是对称且正定的，则 SVD = 谱分解，并且谱分解中的 $\lambda_i$ 与 SVD 中的 $\sigma_i$ 满足 $\lambda_i = \sigma_i^2$。
- 任何矩阵都有 SVD 分解，但只有对称正定矩阵才有谱分解。

## 第 27 页
### SVD（续）（SVD Cont'd）

**注**

若 $A$ 的秩（rank）为 $r$，则存在：

- $r$ 个正常数 $\sigma_1, \sigma_2, \cdots, \sigma_r$
- $r$ 个正交的 $m \times 1$ 单位向量 $u_1, u_2, \cdots, u_r$
- $r$ 个正交的 $n \times 1$ 单位向量 $v_1, v_2, \cdots, v_r$

使得

$$A = \sum_{i=1}^{r} \sigma_i u_i v_i^\top$$

**注**

低秩近似（low rank approximation）！请在作业 1 中检验。

## 第 28 页
### SVD：数值例子（SVD: Numerical Example）

设 $A = \begin{bmatrix} 2 & 0 \\ 0 & -3 \\ 0 & 0 \end{bmatrix}$，则它的 SVD 为：

$$A = \begin{bmatrix} 2 & 0 \\ 0 & -3 \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 2 & 0 \\ 0 & 3 \\ 0 & 0 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$$

附注：需要重新排序为降序。

## 第 29 页
### SVD：图像压缩的例子（SVD: Example of Image Compression）

- 秩 = 2
- 秩 = 7
- 秩 = 14
- 秩 = 72
- 秩 = 288
- 秩 = 720（满秩，full rank）

（图：用不同秩的截断 SVD 重建同一幅图像，展示图像压缩的效果。）

## 第 30 页
### 几何直观（Geometrical Intuition）

https://www.bilibili.com/video/BV15k4y1p72z

（从 6:00 开始）
