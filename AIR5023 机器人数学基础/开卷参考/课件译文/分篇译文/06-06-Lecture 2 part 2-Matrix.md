## 第 20 页
- 1 向量的表示（Representations of Vectors）、矩阵表示（Matrix Representation）
- 2 特征值与特征向量（Eigenvalues and Eigenvectors）

## 第 2 页
### 基与向量的表示（Basis and Representations of Vectors）

**定义**

设 $(X,\mathbb{F})$ 是带有基（basis）$v := \{v_1, v_2, \dots\}$ 的向量空间（vector space）……把 $x \in X$ 写成基向量的唯一线性组合（linear combination），

$$x = \alpha_1 v_1 + \cdots + \alpha_n v_n$$

$$[x]_v := \begin{bmatrix} \alpha_1 \\ \alpha_2 \\ \vdots \\ \alpha_n \end{bmatrix} \in \mathbb{F}^n$$

就是 $x$ 关于基 $v$ 的表示（representation）。

## 第 3 页
### 把向量当作 n 元组来处理（Deal with Vectors as if They were n-tuples）

**例**

取 $\mathbb{F} = \mathbb{R}$、$X = \mathbb{R}^{2 \times 2}$。用下列基计算

$$x = \begin{bmatrix} 2 & 3 \\ 5 & 8 \end{bmatrix}$$

的表示：

$$w^{(1)} = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix},\quad w^{(2)} = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix},\quad w^{(3)} = \begin{bmatrix} 0 & 1 \\ -1 & 1 \end{bmatrix},\quad w^{(4)} = \begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$$

一切事物在自己的空间里都有自己的坐标！

## 第 4 页
### 基变换（Change of Bases）

**问题：** 设 $\{u_1, \dots\}$是 $(X,\mathbb{F})$ 的基。$[x]_u$ 与 $[x]_{\bar{u}}$ 之间是什么关系？

## 第 5 页
### 基变换（Change of Bases）

**问题：** 设 $\{u_1, \dots\}$是 $(X,\mathbb{F})$ 的基。$[x]_u$ 与 $[x]_{\bar{u}}$ 之间是什么关系？

**定理**

存在一个元素属于 $\mathbb{F}$ 的可逆矩阵 $P$，使得 $\forall x \in (X,\mathbb{F})$，

$$[x]_{\bar{u}} = P[x]_u ,$$

其中 $P = [P_1\ P_2\ \cdots\ P_n]$，其第 $i$ 列由 $P_i := [u_i]_{\bar{u}} \in \mathbb{F}^n$ 给出，而 $[u_i]_{\bar{u}}$ 是 $u_i$ 关于基 $\bar{u}$ 的表示。

同样地，存在可逆矩阵 $\bar{P} = [\bar{P}_1\ \bar{P}_2\ \cdots\ \bar{P}_n]$，其中 $\bar{P}_i = [\bar{u}_i]_u$ 是 $\bar{u}_i$ 关于基 $u$ 的表示，并且

$$P \cdot \bar{P} = \bar{P} \cdot P = I .$$

## 第 6 页
### 仍回到这个例子（Still Refer to this Example）

考虑一个惯用的右手笛卡尔坐标系（right-handed Cartesian coordinate system）$XYZ$。现在把坐标轴绕 $z$ 轴旋转角度 $\theta$，将其变换到新的坐标系 $X'Y'Z'$。设 $P$ 是在第一个坐标系中的一点 $(x, y, z)$。那么 $P$ 在 $X'Y'Z'$ 中的坐标 $(x', y', z')$ 是什么？

## 第 7 页
**问题** 设 $\{u_1, \cdots, u_n\}$ 与 $\{\bar{u}_1, \cdots, \bar{u}_n\}$ 是 $(X,\mathbb{F})$ 的两个基。$[x]_u$ 与 $[x]_{\bar{u}}$ 之间有关系吗？有关系，通过基变换矩阵（change of basis matrix）。

### 定理的证明（Proof of the Theorem）

**定理 2.40** 存在一个元素属于 $\mathbb{F}$ 的可逆矩阵 $P$，使得 $\forall x \in (X,\mathbb{F})$，$[x]_{\bar{u}} = P[x]_u$，其中 $P = [P_1\ P_2\ \cdots\ P_n]$，其第 $i$ 列由 $P_i := [u_i]_{\bar{u}} \in \mathbb{F}^n$ 给出，而 $[u_i]_{\bar{u}}$ 是 $u_i$ 关于基 $\bar{u}$ 的表示。

同样地，存在可逆矩阵 $\bar{P} = [\bar{P}_1\ \bar{P}_2\ \cdots\ \bar{P}_n]$，其中 $\bar{P}_i = [\bar{u}_i]_u$ 是 $\bar{u}_i$ 关于基 $u$ 的表示，并且

$$P \cdot \bar{P} = \bar{P} \cdot P = I .$$

**证明：** 我们可以用两个基分别表示 $x \in X$：

$$x = \alpha_1 u_1 + \cdots + \alpha_n u_n = \bar{\alpha}_1 \bar{u}_1 + \cdots + \bar{\alpha}_n \bar{u}_n ,$$

于是

$$\alpha := \begin{bmatrix} \alpha_1 \\ \alpha_2 \\ \vdots \\ \alpha_n \end{bmatrix} := [x]_u , \qquad \bar{\alpha} := \begin{bmatrix} \bar{\alpha}_1 \\ \bar{\alpha}_2 \\ \vdots \\ \bar{\alpha}_n \end{bmatrix} = [x]_{\bar{u}} .$$

由表示运算的线性性，

$$\bar{\alpha} := [x]_{\bar{u}} = \left[\sum_{i=1}^{n} \alpha_i u_i\right]_{\bar{u}} = \sum_{i=1}^{n} \alpha_i [u_i]_{\bar{u}} = \sum_{i=1}^{n} \alpha_i P_i = P \alpha . \tag{2.1}$$

因此 $\bar{\alpha} := P\alpha = P[x]_u$。类似地，

$$\alpha = [x]_u = \left[\sum_{i=1}^{n} \bar{\alpha}_i \bar{u}_i\right]_u = \sum_{i=1}^{n} \bar{\alpha}_i [\bar{u}_i]_u = \sum_{i=1}^{n} \bar{\alpha}_i \bar{P}_i = \bar{P}\bar{\alpha}, \tag{2.2}$$

从而 $\alpha = \bar{P}\bar{\alpha}$。把 (2.1) 与 (2.2) 结合，得到 $\alpha = \bar{P}P\alpha$ 以及 $\bar{\alpha} = P\bar{P}\bar{\alpha}$。由于这对所有 $x$ 成立，从而对所有 $\alpha$ 与 $\bar{\alpha}$ 成立，我们推出 $\bar{P}P = P\bar{P} = I$。

总之，$\bar{P}$ 是 $P$ 的逆（$\bar{P} = P^{-1}$）。$\square$

**例 2.41** 取 $\mathbb{F} = \mathbb{R}$、$X = \mathbb{R}^{2 \times 2}$，求基变换矩阵……

## 第 8 页
- 重复出现的部分推导：$\bar{\alpha} := [x]_{\bar{u}} = \sum_{i=1}^{n} \alpha_i [u_i]_{\bar{u}} = \sum_{i=1}^{n} \alpha_i P_i = P\alpha$；由 (2.1) 与 (2.2) 推得 $\bar{P}P = P\bar{P} = I$；结论是 $\bar{P}$ 是 $P$ 的逆（$\bar{P} = P^{-1}$）。

- **例 2.41**（续）：取 $\mathbb{F} = \mathbb{R}$、$X = \mathbb{R}^{2 \times 2}$，求基变换矩阵。给出的两组基为

$$u = \left\{ \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix},\ \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix},\ \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix},\ \begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix} \right\}$$

$$\bar{u} = \left\{ \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix},\ \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix},\ \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix},\ \begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix} \right\}$$

**解：** 我们有如下关系：

$$\bar{\alpha} = P\alpha,\quad P_i = [u_i]_{\bar{u}} ; \qquad \alpha = \bar{P}\bar{\alpha},\quad \bar{P}_i = [\bar{u}_i]_u$$

$$\bar{P} = P^{-1},\quad P = \bar{P}^{-1}$$

通常先算出 $P$ 与 $\bar{P}$ 中较容易的那一个，再用矩阵求逆算出另一个。例如先算 $\bar{P}$，因为所需的表示可以直接观察得到。

## 第 9 页
### 线性算子（Linear Operators）

**定义**

设 $(X,\mathbb{F})$ 与 $(Y,\mathbb{F})$ 是向量空间。若对所有的 $x, z \in X$、$\alpha, \beta \in \mathbb{F}$，

$$L(\alpha x + \beta z) = \alpha L(x) + \beta L(z),$$

则 $L : X \to Y$ 是线性算子（linear operator）。

- $L(x + z) = L(x) + L(z)$
- $L(\alpha x) = \alpha L(x)$

## 第 11 页
### 线性算子的例子（Examples for Linear Operators）

**例**

（a）设 $A$ 是元素属于 $\mathbb{F}$ 的 $n \times m$ 矩阵。证明由 $L(x) = Ax$ 定义的 $L : \mathbb{F}^m \to \mathbb{F}^n$ 是线性算子。

（b）设 $X = \{$ 次数不超过 3 的多项式 $\}$、$\mathbb{F} = \mathbb{R}$、$Y = X$。证明由 $p \in X$、$L(p) := \dfrac{d}{dt}p(t)$ 定义的 $L : X \to Y$ 是线性算子。

**解答：**

（a）$L(\alpha x + \beta z) := A(\alpha x + \beta z) = \alpha Ax + \beta Az =: \alpha L(x) + \beta L(z)$。

（b）由微积分可知 $\dfrac{d}{dt}\left(\alpha p(t) + \beta q(t)\right) = \alpha \dfrac{d}{dt}p(t) + \beta \dfrac{d}{dt}q(t)$，由此即得结论。

## 第 13 页
### 矩阵表示（Matrix Representation）

**定义**

设 $(X,\mathbb{F})$ 与 $(Y,\mathbb{F})$ 是有限维向量空间，$L : X \to Y$ 是线性算子。$L$ 关于 $X$ 的基 $u := \{u_1, \dots, u_m\}$ 与 $Y$ 的基 $v := \{v_1, \dots, v_n\}$ 的矩阵表示是元素属于 $\mathbb{F}$ 的 $n \times m$ 矩阵 $A$，使得

$$\forall x \in X,\quad [L(x)]_v = A[x]_u .$$

**定理**

设 $(X,\mathbb{F})$ 与 $(Y,\mathbb{F})$ 是有限维向量空间，$L : X \to Y$ 是线性算子，$u := \{u_1, \dots, u_m\}$ 是 $X$ 的基，$v := \{v_1, \dots, v_n\}$ 是 $Y$ 的基，则 $L$ 有矩阵表示

$$A = \begin{bmatrix} A_1 & \cdots & A_m \end{bmatrix},$$

其中 $A$ 的第 $i$ 列由

$$A_i := [L(u_i)]_v ,\qquad 1 \le i \le m$$

给出。

## 第 14 页
### 证明（Proof）

**证明：** 对 $x \in X$，我们写成 $x = \alpha_1 u_1 + \cdots + \alpha_m u_m$，于是它的表示是

$$[x]_u = \begin{bmatrix} \alpha_1 \\ \alpha_2 \\ \vdots \\ \alpha_m \end{bmatrix} \in \mathbb{F}^m .$$

如定理中那样，我们定义

$$A_i = \left[L(u_i)\right]_v ,\qquad 1 \le i \le m .$$

利用线性性，

$$L(x) = L(\alpha_1 u_1 + \cdots + \alpha_m u_m) = \alpha_1 L(u_1) + \cdots + \alpha_m L(u_m) .$$

于是计算表示，得到

$$[L(x)]_v = \left[\alpha_1 L(u_1) + \cdots + \alpha_m L(u_m)\right]_v = \alpha_1 \left[L(u_1)\right]_v + \cdots + \alpha_m \left[L(u_m)\right]_v$$

$$= \alpha_1 A_1 + \cdots + \alpha_m A_m = \begin{bmatrix} A_1 & A_2 & \cdots & A_m \end{bmatrix} \begin{bmatrix} \alpha_1 \\ \alpha_2 \\ \vdots \\ \alpha_m \end{bmatrix} = A[x]_u .$$

## 第 15 页
### 矩阵表示的示例（Example of Matrix Representation）

**例**

设 $(X,\mathbb{F}) = \left(\mathbb{R}^2, \mathbb{R}\right)$，并由下式定义 $L : \mathbb{R}^2 \to \mathbb{R}^2$：

$$L(e_1) = 3e_1 + 4e_2 ,\qquad L(e_2) = -e_1 + 6e_2 ,$$

其中 $e_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ 与 $e_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$ 是标准基元素（canonical basis elements）。

（a）$L$ 关于 $\{e_1, e_2\}$ 的矩阵表示是什么？

（b）$L$ 关于 $\{v_1, v_2\}$ 的矩阵表示是什么？其中 $v_1 = e_1 + e_2$，$v_2 = 3e_1 - 4e_2$。

## 第 16 页
### 解答（Solution）

（a）设 $A$ 是 $L$ 的矩阵表示。那么 $A$ 的第 $i$ 列 $= [L(e_i)]_{\{e_1, e_2\}}$。因此，

$$\left[L(e_1)\right]_{\{e_1, e_2\}} = \begin{bmatrix} 3 \\ 4 \end{bmatrix}$$

$$\left[L(e_2)\right]_{\{e_1, e_2\}} = \begin{bmatrix} -1 \\ 6 \end{bmatrix}$$

$$\Longrightarrow \quad A = \begin{bmatrix} 3 & -1 \\ 4 & 6 \end{bmatrix} .$$

## 第 17 页
### 解答（Solution）

（b）

$$L(v_1) = L(e_1 + e_2) = 2e_1 + 10e_2$$

$$L(v_2) = L(3e_1 - 4e_2) = 13e_1 - 12e_2$$

要求 $\left[L(v_1)\right]_{\{v_1, v_2\}} = ?$ 写出来即

$$\begin{bmatrix} 2 \\ 10 \end{bmatrix} = \bar{a}_{11}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + \bar{a}_{12}\begin{bmatrix} 3 \\ -4 \end{bmatrix} = \underbrace{\begin{bmatrix} 1 & 3 \\ 1 & -4 \end{bmatrix}}_{\begin{bmatrix} v_1 & v_2 \end{bmatrix}} \begin{bmatrix} \bar{a}_{11} \\ \bar{a}_{12} \end{bmatrix}$$

$$\Longrightarrow \quad \begin{bmatrix} \bar{a}_{11} \\ \bar{a}_{12} \end{bmatrix} = \frac{1}{7}\begin{bmatrix} 38 \\ -8 \end{bmatrix}$$

类似地，

$$\begin{bmatrix} 13 \\ -12 \end{bmatrix} = \bar{a}_{21}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + \bar{a}_{22}\begin{bmatrix} 3 \\ -4 \end{bmatrix}$$

$$\Longrightarrow \quad \begin{bmatrix} \bar{a}_{21} \\ \bar{a}_{22} \end{bmatrix} = \frac{1}{7}\begin{bmatrix} 16 \\ 25 \end{bmatrix}$$

于是

$$\bar{A} = \frac{1}{7}\begin{bmatrix} 38 & 16 \\ -8 & 25 \end{bmatrix} . \ \dots$$

## 第 18 页
### 命题（Proposition）

设 $(X,\mathbb{F})$ 是有限维向量空间，具有基 $u := \{u_1, \dots, u_n\}$ 与 $v := \{v_1, \dots, v_n\}$，并设 $L$ 是恒等算子（identity operator），即 $\forall x \in X$，$L(x) := \mathrm{Id}(x) := x$。那么 $L$ 的矩阵表示就是基变换矩阵。

## 第 19 页
### 命题（Proposition）

设 $(X,\mathbb{F})$ 是有限维向量空间，具有基 $u := \{u_1, \dots, u_n\}$ 与 $v := \{v_1, \dots, v_n\}$，并设 $L$ 是恒等算子（identity operator），即 $\forall x \in X$，$L(x) := \mathrm{Id}(x) := x$。那么 $L$ 的矩阵表示就是基变换矩阵。

也就是说，本质上这是同一个向量空间内部的基变换。

**证明：** $[L(x)]_v = A[x]_u \iff [\mathrm{Id}(x)]_v = A[x]_u \iff [x]_v = A[x]_u \iff A = P$，即基变换矩阵。

## 第 22 页
### 定义（Definitions）

**定义**

设 $A$ 是元素为复数的 $n \times n$ 矩阵。若存在非零向量 $v \in \mathbb{C}^n$ 使得 $Av = \lambda v$，则标量 $\lambda \in \mathbb{C}$ 称为 $A$ 的特征值（eigenvalue，简记 e-value）。任何这样的向量 $v$ 称为与 $\lambda$ 相关联的特征向量（eigenvector，简记 e-vector）。

计算特征值：

$$\exists v \neq 0 \text{ 使得 } Av = \lambda v \iff \exists v \neq 0 \text{ 使得 } (\lambda I - A)v = 0 \iff \det(\lambda I - A) = 0$$

计算特征向量：

特征向量不唯一（$\alpha v$ 也是特征向量）。

## 第 23 页
### 例（Example）

**例**

求 $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ 的特征值与特征向量。

## 第 24 页
### 例（Example）

**例**

求 $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ 的特征值与特征向量。

**解答：** $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix} \Longrightarrow \det(\lambda I - A) = \lambda^2 + 1 = 0$。因此特征值为 $\lambda_1 = j$，$\lambda_2 = -j$。

为求特征向量，需要解 $(A - \lambda_i I)v_i = 0$。特征向量为

$$v_1 = \begin{bmatrix} 1 \\ j \end{bmatrix},\qquad v_2 = \begin{bmatrix} 1 \\ -j \end{bmatrix} .$$

注意特征值与特征向量都成共轭复数对。

## 第 25 页
### 理解特征值与特征向量（Understanding Eigenvalues and Eigenvectors）

## 第 26 页
### 理解特征值与特征向量（Understanding Eigenvalues and Eigenvectors）

## 第 27 页
### 理解特征值与特征向量（Understanding Eigenvalues and Eigenvectors）

## 第 28 页
### 理解特征值与特征向量（Understanding Eigenvalues and Eigenvectors）

## 第 29 页
### 理解特征值与特征向量（Understanding Eigenvalues and Eigenvectors）

## 第 30 页
### 应用（Applications）

- 主成分分析（Principle Component Analysis, PCA）
- 图像处理与计算机视觉（Image Processing and Computer Vision）
- 机器人控制！（Robot Control!）
- ……

## 第 31 页
### 特征多项式（Characteristic Polynomial）

**定义**

$\Delta(\lambda) := \det(\lambda I - A)$ 称为特征多项式（characteristic polynomial）。$\Delta(\lambda) = 0$ 称为特征方程（characteristic equation）。由代数基本定理（Fundamental Theorem of Algebra），$\Delta(\lambda)$ 可分解为

$$\Delta(\lambda) = (\lambda - \lambda_1)^{m_1}(\lambda - \lambda_2)^{m_2} \cdots (\lambda - \lambda_p)^{m_p}$$

其中 $\lambda_1, \cdots, \lambda_p$ 是互不相同的特征值（根），$m_i$ 是 $\lambda_i$ 的代数重数（algebraic multiplicity），且 $m_1 + m_2 + \cdots + m_p = n$。$\lambda_i$ 的几何重数（geometric multiplicity）定义为

$$\eta_i := \dim \mathrm{null}\left(A - \lambda_i I\right) .$$

## 第 32 页
### 再进一步（One Step Further）

**定理**

设 $A$ 是元素属于 $\mathbb{R}$ 或 $\mathbb{C}$ 的 $n \times n$ 矩阵。若特征值 $\{\lambda_1, \cdots, \lambda_n\}$ 互不相同，即对 $1 \le i \neq j \le n$ 有 $\lambda_i \neq \lambda_j$，则特征向量 $v_1, \cdots, v_n$ 在 $(\mathbb{C}^n, \mathbb{C})$ 中线性无关（linearly independent）。

定理的另一种表述：

若特征值 $\{\lambda_1, \cdots, \lambda_n\}$ 互不相同，则对应的特征向量 $\{v_1, \cdots, v_n\}$ 构成 $(\mathbb{C}^n, \mathbb{C})$ 的一组基（basis）。

## 第 33 页
### 相似矩阵（Similar Matrices）

**定义**

两个 $n \times n$ 矩阵 $A$ 与 $B$ 称为相似的（similar），若存在可逆的 $n \times n$ 矩阵 $P$ 使得

$$B = P \cdot A \cdot P^{-1} .$$

$P$ 称为相似矩阵（similarity matrix）。

**定义**

$n \times n$ 矩阵 $A$ 称为具有完整的一组特征向量（a full set of e-vectors），若存在一组基 $\{v_1, v_2, \cdots, v_n\}$ 使得

$$A v_i = \lambda_i v_i ,\qquad 1 \le i \le n .$$

**定理**

$n \times n$ 矩阵 $A$ 具有完整的一组特征向量，当且仅当它与一个对角矩阵（diagonal matrix）相似。此时，该对角矩阵对角线上的元素就是 $A$ 的特征值。……

## 第 34 页
### 相似矩阵（Similar Matrices）

**引理（Lemma）**

设 $A$ 是实的 $n \times m$ 矩阵。那么，

- 若 $\lambda$ 是 $A^{\top}A$ 的非零特征值，$v$ 是对应的特征向量，则 $\lambda$ 也是 $AA^{\top}$ 的特征值，对应的特征向量为 $Av$。
- 若 $\lambda$ 是 $AA^{\top}$ 的非零特征值，$v$ 是对应的特征向量，则 $\lambda$ 也是 $A^{\top}A$ 的特征值，对应的特征向量为 $A^{\top}v$。

**证明：**

$$AA^{\top}(Av) = A\left(A^{\top}A\right)v = A(\lambda v) = \lambda(Av),$$

因此 $\lambda$ 是 $AA^{\top}$ 的特征值，对应的特征向量为 $Av$。

## 第 35 页
### 秩（Rank）

**定义**

设 $A$ 是元素属于 $\mathbb{R}$ 或 $\mathbb{C}$ 的 $n \times m$ 矩阵。$A$ 的秩（rank）等于其线性无关的列数。

- 若 $M$ 是方阵，则 $\mathrm{rank}(M)$ 等于其非零特征值的个数。
- 对 $n \times m$ 实矩阵 $A$，

$$\mathrm{rank}(A) = \mathrm{rank}\left(A^{\top}A\right) = \mathrm{rank}\left(AA^{\top}\right) = \mathrm{rank}\left(A^{\top}\right) .$$

因此，$A^{\top}A$ 与 $AA^{\top}$ 具有相同个数的非零特征值。
