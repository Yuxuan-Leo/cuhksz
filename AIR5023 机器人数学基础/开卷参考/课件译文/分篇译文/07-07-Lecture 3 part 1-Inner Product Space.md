## 第 1 页
### 第 3 讲：内积空间（Lecture 3: Inner Product Space）

Xiaoqiang JI

## 第 2 页
### 大纲（Outline）

- 长度与范数（Length and Norm）
- 内积空间（Inner Product Space）
- 标准正交基（Orthonormal Bases）
- 最小二乘问题（Least Squares Problems）

## 第 3 页
- 1 范数与赋范空间（Norm and Normed Spaces）
- 2 回到欧几里得空间（Back to Euclidean Space）
- 3 内积空间（Inner Product Spaces）

## 第 4 页
### 范数（Norm）与赋范空间（Normed Spaces）

**定义** 设 $(X, F)$ 是向量空间，其中域 $F$ 为 $\mathbb{R}$ 或 $\mathbb{C}$。函数 $\|\cdot\| : X \to \mathbb{R}$ 是一个范数，如果它满足：

- (a) $\|x\| \ge 0$，$\forall x \in X$，且 $\|x\| = 0 \iff x = 0$。
- (b) 三角不等式：$\|x + y\| \le \|x\| + \|y\|$，$\forall x, y \in X$。
- (c) $\|\alpha x\| = |\alpha| \cdot \|x\|$，$\forall x \in X$，$\alpha \in F$，其中当 $\alpha \in \mathbb{R}$ 时 $|\alpha|$ 表示绝对值，当 $\alpha \in \mathbb{C}$ 时 $|\alpha|$ 表示模。

**定义** $(X, F, \|\cdot\|)$ 称为赋范空间（normed space）。

## 第 5 页
### 例子（Examples）

**例** (a) 取 $F := \mathbb{R}$ 或 $\mathbb{C}$，$X := F^n$。

- $\|x\|_2 := \left(\sum_{i=1}^{n} |x_i|^2\right)^{1/2}$，欧几里得范数或 2-范数。
- $\|x\|_p := \left(\sum_{i=1}^{n} |x_i|^p\right)^{1/p}$，$1 \le p < \infty$，p-范数。
- $\|x\|_\infty := \max_{1 \le i \le n} |x_i|$，最大范数、上确界范数、$\infty$-范数。

**例** (b) 取 $F := \mathbb{R}$，$D \subset \mathbb{R}$，$D := [a, b]$，$a < b < \infty$，且 $X := \{f : D \to \mathbb{R} \mid f \text{ 连续}\}$。

- $\|f\|_2 := \left(\int_a^b |f(t)|^2 \, dt\right)^{1/2}$
- $\|f\|_p := \left(\int_a^b |f(t)|^p \, dt\right)^{1/p}$，$1 \le p < \infty$
- $\|f\|_\infty := \max_{a \le t \le b} |f(t)|$，它也可写作 $\|f\|_\infty := \sup_{a \le t \le b} |f(t)|$。

这里 (b) 讨论的是连续函数空间上的范数定义：先是 2-范数，再是一般的 p-范数，最后是用最大值（上确界）定义的 $\infty$-范数。

## 第 6 页
### 例：二维空间中的距离度量（Example: Measuring Distance in 2D Space）

- 欧几里得距离：$d_1\left((x_1, y_1), (x_2, y_2)\right) = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$
- 曼哈顿距离：$d_2\left((x_1, y_1), (x_2, y_2)\right) = |x_2 - x_1| + |y_2 - y_1|$

## 第 8 页
### 从欧几里得空间中的点积出发（Starting from Dot Product in Euclidean Space）

**定义** 欧几里得空间（Euclidean space）是实数域上的有限维内积空间。

**注** 当 $\mathbb{R}^n$ 配备向量加法、标量乘法、向量长度与点积的标准运算时，所得的向量空间就是欧几里得 n 维空间（Euclidean n-space）。

## 第 9 页
### $\mathbb{R}^n$ 中的长度（Length in $\mathbb{R}^n$）

长度：$\mathbb{R}^n$ 中向量 $v = (v_1, v_2, \cdots, v_n)$ 的长度由下式给出

$$\|v\| = \sqrt{v_1^2 + v_2^2 + \cdots + v_n^2} \quad (\|v\| \text{ 是一个实数})$$

注：向量的长度也称为它的范数（norm）。

长度的性质：

- $\|v\| \ge 0$
- $\|v\| = 1 \Rightarrow v$ 称为单位向量（unit vector）
- $\|v\| = 0$ 当且仅当 $v = 0$
- $\|cv\| = |c| \|v\|$

## 第 10 页
### 例（Example）

**例** (a) 在 $\mathbb{R}^5$ 中，向量 $v = (0, -2, 1, 4, -2)$ 的长度为

$$\|v\| = \sqrt{0^2 + (-2)^2 + 1^2 + 4^2 + (-2)^2} = \sqrt{25} = 5$$

**例** (b) 在 $\mathbb{R}^3$ 中，向量 $v = \left(\frac{2}{\sqrt{17}}, \frac{-2}{\sqrt{17}}, \frac{3}{\sqrt{17}}\right)$ 的长度为

$$\|v\| = \sqrt{\left(\frac{2}{\sqrt{17}}\right)^2 + \left(\frac{-2}{\sqrt{17}}\right)^2 + \left(\frac{3}{\sqrt{17}}\right)^2} = \sqrt{\frac{17}{17}} = 1$$

（若 $v$ 的长度为 1，则 $v$ 是单位向量。）

## 第 11 页
### 单位向量（Unit Vector）

$\mathbb{R}^n$ 中的标准单位向量：向量中只有一个分量为 1，其余分量均为 0（因此该向量的长度必为 1）。

- $\mathbb{R}^2$：$\{e_1, e_2\} = \{(1, 0), (0, 1)\}$
- $\mathbb{R}^3$：$\{e_1, e_2, e_3\} = \{(1, 0, 0), (0, 1, 0), (0, 0, 1)\}$
- $\mathbb{R}^n$：$\{e_1, e_2, \cdots, e_n\} = \{(1, 0, \cdots, 0), (0, 1, \cdots, 0), \cdots, (0, 0, \cdots, 1)\}$

**定理** 若 $v$ 是 $\mathbb{R}^n$ 中的非零向量，则向量 $u = \dfrac{v}{\|v\|}$ 的长度为 1，且与 $v$ 方向相同。这个向量 $u$ 称为 $v$ 方向上的单位向量。

该过程称为单位化（normalization）。

## 第 12 页
### 例（Example）

（图：本例以图示形式给出，课件文本层未包含例题的具体文字与数值。）

## 第 13 页
### 两个向量之间的距离（Distance between Two Vectors）

**定义** $\mathbb{R}^n$ 中两个向量 $u$ 与 $v$ 之间的距离为

$$d(u, v) = \|u - v\|$$

距离的性质：

- $d(u, v) \ge 0$
- $d(u, v) = 0$ 当且仅当 $u = v$
- $d(u, v) = d(v, u)$

## 第 14 页
### $\mathbb{R}^n$ 中的点积（Dot Product in $\mathbb{R}^n$）

$u = (u_1, u_2, \cdots, u_n)$ 与 $v = (v_1, v_2, \cdots, v_n)$ 的点积返回一个标量

$$u \cdot v = u_1 v_1 + u_2 v_2 + \cdots + u_n v_n$$

**注** $u \cdot v$ 是一个实数。

性质：

- $u \cdot v = v \cdot u$
- $u \cdot (v + w) = u \cdot v + u \cdot w$
- $c(u \cdot v) = (cu) \cdot v = u \cdot (cv)$
- $v \cdot v = \|v\|^2$
- $v \cdot v \ge 0$，且 $v \cdot v = 0$ 当且仅当 $v = 0$

## 第 15 页
### 例（Example）

**例** 已知 $u \cdot u = 10$，$u \cdot v = -5$，$v \cdot v = 23$。

求 $(u + 2v) \cdot (3u + v)$。

**解**：

$$(u + 2v) \cdot (3u + v) = u \cdot (3u + v) + 2v \cdot (3u + v)$$

$$= u \cdot (3u) + u \cdot v + (2v) \cdot (3u) + (2v) \cdot v$$

$$= 3(u \cdot u) + u \cdot v + 6(v \cdot u) + 2(v \cdot v)$$

$$= 3(u \cdot u) + 7(u \cdot v) + 2(v \cdot v)$$

$$= 3(10) + 7(-5) + 2(23) = 41$$

## 第 16 页
### 柯西-施瓦茨不等式（Cauchy-Schwarz Inequality）

**定理** 若 $u$ 与 $v$ 是 $\mathbb{R}^n$ 中的向量，则

$$|u \cdot v| \le \|u\| \|v\|$$

其中 $|u \cdot v|$ 表示 $u \cdot v$ 的绝对值。

## 第 17 页
### 点积与两个向量之间的夹角（Dot Product and the Angle Between Two Vectors）

**注** $\theta$ 的取值范围：$0 \le \theta \le \pi$。

（图：该页以图示说明点积与两向量夹角 $\theta$ 的关系，图中标注了夹角 $\theta$ 的取值范围。）

## 第 18 页
### $\mathbb{R}^n$ 中两个非零向量之间的夹角（The Angle between Two Nonzero Vectors in $\mathbb{R}^n$）

**注** 零向量与另一个向量之间的夹角没有定义。

（图：该页以图示说明 $\mathbb{R}^n$ 中两个非零向量之间的夹角。）

## 第 19 页
### 正交向量（Orthogonal Vector）

**定义** $\mathbb{R}^n$ 中的两个向量 $u$ 与 $v$ 是正交（垂直）的，如果

$$u \cdot v = 0$$

**注** 零向量 $0$ 与任意向量都正交。

## 第 20 页
### 三角不等式（The Triangle Inequality）

**定理** 若 $u$ 与 $v$ 是 $\mathbb{R}^n$ 中的向量，则 $\|u + v\| \le \|u\| + \|v\|$。

（图：该页以三角形图示说明三角不等式。）

## 第 21 页
### 三角不等式（The Triangle Inequality）

**定理** 若 $u$ 与 $v$ 是 $\mathbb{R}^n$ 中的向量，则 $\|u + v\| \le \|u\| + \|v\|$。

**证明**：

$$\|u + v\|^2 = (u + v) \cdot (u + v)$$

$$= u \cdot (u + v) + v \cdot (u + v) = u \cdot u + 2(u \cdot v) + v \cdot v$$

$$= \|u\|^2 + 2(u \cdot v) + \|v\|^2 \le \|u\|^2 + 2|u \cdot v| + \|v\|^2$$

$$\le \|u\|^2 + 2\|u\| \|v\| + \|v\|^2 \quad \text{(柯西-施瓦茨不等式)}$$

$$= (\|u\| + \|v\|)^2$$

$$\therefore \|u + v\| \le \|u\| + \|v\|$$

## 第 22 页
### 勾股定理（The Pythagorean Theorem）

**定理** 若 $u$ 与 $v$ 是 $\mathbb{R}^n$ 中的向量，则 $u$ 与 $v$ 正交当且仅当

$$\|u + v\|^2 = \|u\|^2 + \|v\|^2$$

## 第 23 页
是时候回到范数（norm）的定义上去了！！！

## 第 25 页
### 内积（Inner Product）

**定义** 设 $(X, \mathbb{C})$ 是向量空间。函数 $\langle \cdot, \cdot \rangle : X \times X \to \mathbb{C}$ 是一个内积，如果：

- (a) $\langle a, b \rangle = \langle b, a \rangle$。
- (b) $\langle \alpha_1 x_1 + \alpha_2 x_2, y \rangle = \alpha_1 \langle x_1, y \rangle + \alpha_2 \langle x_2, y \rangle$，
- (c) 对任意 $x \in X$ 有 $\langle x, x \rangle \ge 0$，且 $\langle x, x \rangle = 0 \iff x = 0$。

## 第 27 页
### 点积与内积（Dot Product and Inner Product）

- $u \cdot v$ = 点积（$\mathbb{R}^n$ 上的欧几里得内积）。
- $\langle u, v \rangle$ = 向量空间 $X$ 上的一般内积。
- 与点积类似，$\langle x, x \rangle$ 是一个实数。

**定义** 带有内积的向量空间称为内积空间（inner product space）。

**注** 向量空间：$(V, +, \cdot)$；内积空间：$(V, +, \cdot, \langle \cdot, \cdot \rangle)$。

## 第 28 页
### 例子（Examples）

**例** 证明下列函数在 $\mathbb{R}^2$ 上定义了一个内积。给定 $u = (u_1, u_2)$ 与 $v = (v_1, v_2)$，

$$\langle u, v \rangle = u_1 v_1 + 2u_2 v_2$$

## 第 29 页
### 例子（Examples）

**证明**：(1) $\langle u, v \rangle = u_1 v_1 + 2u_2 v_2 = v_1 u_1 + 2v_2 u_2 = \langle v, u \rangle$

(2) 令 $w = (w_1, w_2)$，则

$$\Rightarrow \langle u, v + w \rangle = u_1 (v_1 + w_1) + 2u_2 (v_2 + w_2)$$

$$= u_1 v_1 + u_1 w_1 + 2u_2 v_2 + 2u_2 w_2$$

$$= (u_1 v_1 + 2u_2 v_2) + (u_1 w_1 + 2u_2 w_2)$$

$$= \langle u, v \rangle + \langle u, w \rangle$$

(3) $c\langle u, v \rangle = c(u_1 v_1 + 2u_2 v_2) = (cu_1)v_1 + 2(cu_2)v_2 = \langle cu, v \rangle$

(4) $\langle v, v \rangle = v_1^2 + 2v_2^2 \ge 0$；$\langle v, v \rangle = 0 \Rightarrow v_1^2 + 2v_2^2 = 0 \Rightarrow v_1 = v_2 = 0$（即 $v = 0$）。

## 第 32 页
### 例子（Examples）

上述结论可以推广为

$$\langle u, v \rangle = c_1 u_1 v_1 + c_2 u_2 v_2 + \cdots + c_n u_n v_n, \quad c_i > 0$$

它可以成为 $\mathbb{R}^n$ 上的一个内积。

**例** 证明下列函数不是 $\mathbb{R}^3$ 上的内积：

$$\langle u, v \rangle = u_1 v_1 - 2u_2 v_2 + u_3 v_3$$

令 $v = (1, 2, 1)$。

则 $\langle v, v \rangle = (1)(1) - 2(2)(2) + (1)(1) = -6 < 0$。

## 第 34 页
### 重新审视柯西-施瓦茨不等式（Cauchy-Schwarz Inequality - a Revisit）

**定理** 设 $(X, F, \langle \cdot, \cdot \rangle)$ 是内积空间，其中 $F$ 为 $\mathbb{R}$ 或 $\mathbb{C}$。则对所有 $x, y \in X$，

$$|\langle x, y \rangle| \le \langle x, x \rangle^{1/2} \langle y, y \rangle^{1/2}$$

**推论** 设 $(X, F, \langle \cdot, \cdot \rangle)$ 是内积空间，其中 $F$ 为 $\mathbb{R}$ 或 $\mathbb{C}$。则

$$\|x\| := \langle x, x \rangle^{1/2} = \sqrt{\langle x, x \rangle}$$

是一个范数。

## 第 35 页
### 重新审视正交向量与标准正交向量（Orthogonal and Orthonormal Vectors - A Revisit）

**定义** (a) 两个向量 $x$ 与 $y$ 正交，如果 $\langle x, y \rangle = 0$。记作 $x \perp y$。

(b) 一个向量集合 $S$ 是正交的，如果

$$\forall x, y \in S,\; x \neq y \Rightarrow \langle x, y \rangle = 0 \quad (\text{即 } x \perp y)$$

(c) 若此外对所有 $x \in S$ 都有 $\|x\| = 1$，则 $S$ 是标准正交集合（orthonormal set）。

## 第 36 页
### 欧几里得空间与内积空间之间的联系（Connections between Euclidean Space and Inner Product Space）

（图：该页以图示说明欧几里得空间与内积空间之间的联系，课件文本层未包含图中的具体文字。）

## 第 37 页
### 欧几里得空间与内积空间之间的联系（Connections between Euclidean Space and Inner Product Space）

（图：承接上一页，继续以图示说明欧几里得空间与内积空间之间的联系，课件文本层未包含图中的具体文字。）

## 第 38 页
### 欧几里得空间与内积空间之间的联系（Connections between Euclidean Space and Inner Product Space）

（图：承接上一页，继续以图示说明欧几里得空间与内积空间之间的联系，课件文本层未包含图中的具体文字。）

## 第 39 页
### 欧几里得空间与内积空间之间的联系（Connections between Euclidean Space and Inner Product Space）

（图：承接上一页，继续以图示说明欧几里得空间与内积空间之间的联系，课件文本层未包含图中的具体文字。）
