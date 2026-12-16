## 第 1 页
1 发音（Pronunciation）
2 词汇（Vocabulary）
3 数学中的证明技巧（Proof Techniques in Math）

## 第 2 页
### 文献中的示例（Examples from Literature）

**文章一**

- 期刊：《国际机器人学研究期刊》（The International Journal of Robotics Research），2023 年，第 42 卷第 9 期，第 655–688 页。
- 版权：© 作者，2023 年。文章重用指南：sagepub.com/journals-permissions。
- DOI：10.1177/02783649231186165；网址：journals.sagepub.com/home/ijr。
- 标题：《基于收缩理论的鲁棒反馈运动规划》（Robust feedback motion planning via contraction theory）。
- 作者：Sumeet Singh、Benoit Landry、Anirudha Majumdar、Jean-Jacques Slotine、Marco Pavone。
- 摘要：我们提出了一个框架，用于为具有非线性动力学的机器人在线生成鲁棒运动规划，其中存在有界扰动、控制约束以及障碍物等在线状态约束。在离线阶段，先计算出反馈控制器的结构，该控制器可以在线高效实现，以跟踪任意可行的名义轨迹。该离线阶段利用收缩理论（contraction theory），具体地说是控制收缩度量（Control Contraction Metrics），以及凸优化，来刻画一个固定尺寸的"管道"（tube），保证状态在跟踪名义轨迹（表示管道的中心）时始终留在该管道内。在在线阶段，当机器人遇到障碍物时，运动规划器把这样的管道用作碰撞检测的鲁棒性裕度，从而给出可以安全执行的名义轨迹，即在扰动下被跟踪而不发生碰撞。与近期使用漏斗库（funnel libraries）进行鲁棒在线规划的工作相比，我们的方法不局限于离线计算出的固定动作库，因而特别适合于诸如在密集杂乱环境中飞行的无人机（UAV）这类可能需要复杂动作才能到达目标的应用。我们通过平面与三维四旋翼的数值仿真，以及四旋翼平台在受气动扰动情况下穿越复杂障碍环境的硬件结果，验证了该方法。结果表明，该方法能够为敏捷机器人系统同时兼顾运动的安全性与效率。

**文章二**

- 期刊：《IEEE 机器人学汇刊》（IEEE TRANSACTIONS ON ROBOTICS），第 39 卷，第 4 期，2023 年 8 月。
- 标题：《面向带滚动接触的协作操作的分布式、事件触发、自适应控制器》（A Distributed, Event-Triggered, Adaptive Controller for Cooperative Manipulation With Rolling Contacts）。
- 作者：Wenceslao Shaw Cortez、Christos K. Verginis（Member, IEEE）、Dimos V. Dimarogonas（Fellow, IEEE）。
- 摘要：我们提出了一个分布式、事件触发且自适应的控制算法，用于在动力学参数未知的情况下进行带滚动接触的协作物体操作。传统的协作操作方法要求刚性接触机构，而我们的方法利用滚动效应与被动控制，并且不需要力/力矩传感。去除刚性使得抓取更加模块化、可以应用到更多类型的物体，并且可以在线调整抓取。所提出的控制算法具有以下性质：1）它是分布式的，即每个智能体自行计算控制信号，并且采用事件触发通信方案，从而相对于连续通信方案降低了智能体之间的通信需求；2）它使用在线自适应机制来容纳物体与智能体中未知的动力学参数；3）它可以与现有的无法保证始终保持（即无滑移）内力的控制力控制器结合。

**文章三**

- 标题：《离线时间无关的多智能体路径规划》（Offline Time-Independent Multiagent Path Planning）。
- 作者：Keisuke Okumura（Graduate Student Member, IEEE）、François Bonnet、Yasumasa Tamura（Member, IEEE）、Xavier Défago。
- 单位：School of Science and Engineering（科学与工程学院）。
- 摘要：尽管在运动规划领域取得了显著进展，对于具有非线性与欠驱动动力学、且受到不确定性的机器人进行安全的实时规划，仍然是一个突出的难题。一个关键困难在于，多智能体路径规划（Multi-Agent Path Finding，MAPF）问题研究的是在离散化的工作空间中为多个不能共享资源的智能体寻找无碰撞路径，即寻找一个规划……

**关键词**

航空机器人（aerial robotics）、认知控制架构（cognitive control architectures）、接触机器人（contact robotics）、野外与服务机器人（field and service robotics）、机构（mechanisms）、设计（design）、机器人末端执行器（robot end-effectors）、被动控制的效果（effects of passive control）、运动控制（motion control）、欠驱动（underactuated）。

## 第 3 页
1 发音（Pronunciation）
2 词汇（Vocabulary）
3 数学中的证明技巧（Proof Techniques in Math）

## 第 4 页
### 数学符号的读音（Pronunciation of Math Symbols）

一些参考文献：

- http://www.uefap.com/speaking/symbols/symbols.htm
- https://www.rpi.edu/dept/math/ms_graduate/resources/SayingMath.pdf
- https://par.cse.nsysu.edu.tw/link/math-pronunciation.pdf

## 第 5 页
### 集合与实数的读法（Pronunciation of Sets / Real Numbers）

- $A\setminus B$：A 减去 B／A 与 B 的差（A minus B / the difference between A and B）
- $A\times B$：A 叉乘 B／A 与 B 的笛卡尔积（A cross B / the cartesian product of A and B）

**3. 实数（Real numbers）**

- $x+1$：x 加一（x plus one）
- $x-1$：x 减一（x minus one）
- $x\pm 1$：x 加一或减一（x plus or minus one）
- $xy$：xy／x 乘以 y（xy / x multiplied by y）
- $(x-y)(x+y)$：x 减 y，x 加 y（x minus y, x plus y）
- $\frac{x}{y}$：x 除以 y（x over y）
- $=$：等号（the equals sign）
- $x=5$：x 等于 5（x equals 5 / x is equal to 5）
- $x\neq 5$：x 不等于 5（x is not equal to 5）

## 第 6 页
### 实数的读法（续）（Pronunciation of Real Number - cont'd）

- $x\equiv y$：x 等价于（或恒等于）y（x is equivalent to (or identical with) y）
- $x\not\equiv y$：x 不等价于（或恒不等于）y（x is not equivalent to (or identical with) y）
- $x>y$：x 大于 y（x is greater than y）
- $x\geq y$：x 大于或等于 y（x is greater than or equal to y）
- $x<y$：x 小于 y（x is less than y）
- $x\leq y$：x 小于或等于 y（x is less than or equal to y）
- $0<x<1$：零小于 x 小于 1（zero is less than x is less than 1）
- $0\leq x\leq 1$：零小于或等于 x 小于或等于 1（zero is less than or equal to x is less than or equal to 1）
- $|x|$：x 的模（mod x / modulus x）
- $x^2$：x 的平方／x 的 2 次方（x squared / x raised to the power 2）
- $x^3$：x 的立方（x cubed）
- $x^4$：x 的四次方／x 的 4 次幂（x to the fourth / x to the power four）
- $x^n$：x 的 n 次方（x to the nth / x to the power n）
- $x^{-n}$：x 的负 n 次方（x to the power minus n）
- $\sqrt{x}$：x 的（平方）根／x 的平方根（square root x / the square root of x）

，第 7/28 页）

## 第 7 页
### 实数的读法（续）（Pronunciation of Real Number - cont'd）

- $x^3$：x 的立方（x cubed）
- $x^4$：x 的四次方／x 的 4 次幂（x to the fourth / x to the power four）
- $x^n$：x 的 n 次方（x to the nth / x to the power n）
- $x^{-n}$：x 的负 n 次方（x to the power minus n）
- $\sqrt{x}$：（平方）根 x／x 的平方根（(square) root x / the square root of x）
- $\sqrt[3]{x}$：x 的立方根（cube root of x）
- $\sqrt[4]{x}$：x 的四次方根（fourth root of x）
- $\sqrt[n]{x}$：x 的 n 次方根（nth root of x）
- $(x+y)^2$：x 加 y 的平方（x plus y all squared）
- $\left(\frac{x}{y}\right)^2$：x 除以 y 的平方（x over y all squared）
- $n!$：n 的阶乘（n factorial）
- $\hat{x}$：x 帽子（x hat）
- $\bar{x}$：x 横杠（x bar）
- $\tilde{x}$：x 波浪号（x tilde）
- $x_i$：x i／x 的下标 i（xi / x subscript i / x sub i）
- $\sum_{i=1}^{n} a_i$：从 i 等于 1 到 n 对 $a_i$ 求和（the sum from i equals one to n of $a_i$ / the sum as i runs from 1 to n）

## 第 8 页
### 集合的读法（Pronunciation of Sets）

- $\forall$：对所有（for all）
- $p\Rightarrow q$：p 蕴含 q／若 p，则 q（p implies q / if p, then q）
- $p\Leftrightarrow q$：p 当且仅当 q／p 与 q 等价（p if and only if q / p and q are equivalent）

**2. 集合（Sets）**

- $x\in A$：x 属于 A／x 是 A 的元素（或成员）（x belongs to A / x is an element (or a member) of A）
- $x\notin A$：x 不属于 A／x 不是 A 的元素（或成员）（x does not belong to A / x is not an element (or a member) of A）
- $A\subset B$：A 包含于 B／A 是 B 的子集（A is contained in B / A is a subset of B）
- $A\supset B$：A 包含 B／B 是 A 的子集（A contains B / B is a subset of A）
- $A\cap B$：A 交 B／A 与 B 的交集（A cap B / A meet B / A intersection B）
- $A\cup B$：A 并 B／A 与 B 的并集（A cup B / A join B / A union B）
- $A\setminus B$：A 减去 B／A 与 B 的差（A minus B / the difference between A and B）
- $A\times B$：A 叉乘 B／A 与 B 的笛卡尔积（A cross B / the cartesian product of A and B）

**3. 实数（Real numbers）**

- $x+1$：x 加一（x plus one）
- $x-1$：x 减一（x minus one）
- $x\pm 1$：x 加一或减一（x plus or minus one）
- $xy$：xy／x 乘以 y（xy / x multiplied by y）

## 第 9 页
### 线性代数的读法（Pronunciation of Linear Algebra）

- $x_i$：x i／x 的下标 i（xi / x subscript i / x sub i）
- $\sum_{i=1}^{n} a_i$：从 i 等于 1 到 n 对 $a_i$ 求和（the sum from i equals one to n of $a_i$ / the sum as i runs from 1 to n）

**4. 线性代数（Linear algebra）**

- $\|x\|$：x 的范数（或模）（the norm (or modulus) of x）
- $\overrightarrow{OA}$：向量 OA（OA / vector OA）
- $\overline{OA}$：线段 OA 的长度（OA / the length of the segment OA）
- $A^\top$：A 转置／A 的转置（A transpose / the transpose of A）
- $A^{-1}$：A 的逆／A 的逆矩阵（A inverse / the inverse of A）

## 第 10 页
### 逻辑的读法（Pronunciation of Logic）

- $\exists$：存在（there exists）
- $\forall$：对所有（for all）
- $\sim$：逻辑非（logically not）
- $p\Rightarrow q$：p 蕴含 q／若 p，则 q（p implies q / if p, then q）
- $p\Leftrightarrow q$：p 当且仅当 q／p 与 q 等价（p if and only if q / p and q are equivalent）
- $q\Rightarrow p$：$p\Rightarrow q$ 的逆命题（converse of $p\Rightarrow q$）

## 第 11 页
### 函数的读法（Pronunciation of Functions）

**5. 函数（Functions）**

- $f(x)$：f x／f 在 x 处／x 的函数 f（f x / f of x / the function f of x）
- $f:S\to T$：从 S 到 T 的函数 f（a function f from S to T）
- $x\mapsto y$：x 映射到 y（x maps to y / x is sent (or mapped) to y）
- $f'(x)$：f 撇 x／f 对 x 的（一阶）导数（f prime x / f dash x / the (first) derivative of f with respect to x）
- $f''(x)$：f 双撇 x／f 对 x 的二阶导数（f double-prime x / f double-dash x / the second derivative of f with respect to x）
- $f'''(x)$：f 三撇 x／f 对 x 的三阶导数（f triple-prime x / f triple-dash x / the third derivative of f with respect to x）
- $f^{(4)}(x)$：f 四 x／f 对 x 的四阶导数（f four x / the fourth derivative of f with respect to x）
- $\frac{\partial f}{\partial x_1}$：f 对 $x_1$ 的偏导数（the partial (derivative) of f with respect to $x_1$）
- $\frac{\partial^2 f}{\partial x_1^2}$：f 对 $x_1$ 的二阶偏导数（the second partial (derivative) of f with respect to $x_1$）
- $\int_{0}^{1}$：从零到一的积分（the integral from zero to one）
- $\lim_{x\to 0}$：x 趋于零时的极限（the limit as x approaches zero）
- $\lim_{x\to +0}$：x 从右侧趋于零时的极限（the limit as x approaches zero from above）
- $\lim_{x\to -0}$：x 从左侧趋于零时的极限（the limit as x approaches zero from below）

## 第 12 页
### 函数的读法（续）（Pronunciation of Functions - cont'd）

- $\frac{\partial^2 f}{\partial x_1^2}$：f 对 $x_1$ 的二阶偏导数（the second partial (derivative) of f with respect to $x_1$）
- $f^{-1}(x)$：f 逆 x（f inverse x）
- $f(z)=(7+z)^{1/z}$：f 在 z 处的值等于量 7 加 z 的 z 分之一次幂（f of z equals the quantity seven plus z raised to the one over z power）
- $f'(x)$：f 撇，或 f 的导数，或 f 的一阶导数（f prime, or the derivative of f, or the first derivative of f）
- $\int_{0}^{\infty}$：从零到无穷的积分（the integral from zero to infinity）
- $f'(x)$：f 撇 x，或 f 对 x 的导数，或 f 对 x 的一阶导数（f prime of x, or the derivative of f with respect to x, or the first derivative of f with respect to x）
- $\sum_{i=1}^{\infty} x_i$：从 i 等于 1 到无穷对 $x_i$ 求和（the sum from i equals one to infinity of the quantity x to the i）
- $\lim_{x\to 0}$：x 趋于零时的极限（the limit as x approaches zero）
- $f''(x)$：f 对 x 的二阶导数（the second derivative of f with respect to x）
- $\lim_{x\to +0}$：x 从右侧趋于零时的极限（the limit as x approaches zero from above）
- $\frac{df}{dx}$：F D X，或 f 对 x 的导数，或 f 对 x 的一阶导数（F D X / the derivative of f with respect to x, or the first derivative of f with respect to x）
- $\lim_{x\to -0}$：x 从左侧趋于零时的极限（the limit as x approaches zero from below）
- $\frac{d^2 f}{dx^2}$："D" 的平方 "F D X" 的平方，或 f 对 x 的二阶导数（"D" squared "F D X" squared, or the second derivative of f with respect to x）
- $\sum_{i=1}^{\infty} x_i$：量 x 的 i 次方对 i 从 1 到无穷的和（the sum of the quantity x to the i, for i equals one to infinity）
- $\log_e y$：以 e 为底 y 的对数／y 的自然对数（log y to the base e / natural log (of) y）
- $\ln y$：以 e 为底 y 的对数／y 的自然对数（log y to the base e / natural log (of) y）
- $y=(x-2)^{x+1}$：y 等于量 x 减二（停顿）整体取量 x 加一次幂（y equals the quantity x minus two (pause) all raised to the quantity x plus one）
- $\lim_{x\to\infty}\frac{x}{\sin x}$：x 趋于无穷时 x 除以 sin x 的极限（the limit as x goes to infinity of x over sine x）
- $\lim_{x\to\infty}\frac{f(x)}{\sin x}$：x 趋于无穷时 f(x) 除以 sin x 的极限（the limit as x tends to infinity of f of x divided by sine x）
- $\frac{1}{X}\sum_{i=1}^{n} x_i$：量 x 的 i 次方之和除以 X（页面原排版为分数与求和的组合，读法与所指对象对应"以 X 分之一乘求和"）
- $\sum_{i=1}^{\infty} 2^i$：2 的 i 次方对 i 从 1 到无穷求和（the sum from i equals one to infinity of two to the i）
- $\lim_{n\to\infty}\sum_{i=1}^{n}\frac{2i}{n}\cdot\frac{p}{n}$：n 趋于无穷时，从 i 等于 1 到 n 的求和，即量 n 分之二 i 乘 n 分之 p 的和的极限（the limit as n goes to infinity of the sum from i equals 1 to n of two i over n times p over n）
- $(x+y)+z$ 与 $x+(y+z)$：量 x 加 y 整体再加 z，与量 x 加量 y 加 z（the sum of (x + y) + z, and the sum of x + (y + z)）
- $a^{x+b}$ 与 $a^x+b$：a 的 x 加 b 次幂，与 a 的 x 次幂加 b（ax + b and ax + b）

**Individual mathematicians**：数学家个体常常有自己读数学表达式的方式，许多情况下并不存在普遍公认的"正确"读法。

**写作中的区分在口语中常常并不明确**；因此声音 f x 可以被理解为 $f\cdot x$、$f(x)$、$f_x$、$F X$、$F$ 除以 $X$、$F$ 乘 $X$ 中的任何一种。这一差别通常由上下文弄清；只有在可能出现混淆，或说话者希望强调某一点时，数学家才会使用较长的读法：f 乘以 x、函数 f 在 x 处、f 下标 x、直线 F X、线段 F X 的长度、向量 F X。

**类似地**，数学家不太会在口语中做出区分（除了有时通过语调或停顿长短的差别），例如下面成对的表达：

## 第 13 页
1 发音（Pronunciation）
2 词汇（Vocabulary）
3 数学中的证明技巧（Proof Techniques in Math）

## 第 14 页
### 词汇（Vocabulary）

- 定义（Definition 定义）：一个词在数学含义上的解释。
- 定理（Theorem 定理）：一个已被证明为真的陈述。
- 证明（Proof 证明）：解释一个陈述为什么为真。
- 命题（Proposition 命题）：一个不那么重要但仍然有趣的为真的陈述。
- 引理（Lemma 引理）：在证明其他为真的陈述时使用的为真的陈述（即，一个不那么重要的定理，有助于证明其他结果）。
- 推论（Corollary 推论）：由定理或命题简单推导出的为真的陈述。
- 猜想（Conjecture 猜想）：一个被认为为真、但我们还没有证明的陈述。
- 公理（Axiom 公理）：关于某个数学情境的基本假设（一个我们假定为真的陈述）。

## 第 15 页
### 示例（Examples）

**定义（Definition 定义）**

一个陈述（statement）是一个句子，它要么为真、要么为假，但不会同时为真又为假。

## 第 17 页
### 示例（Examples）

**定义（Definition 定义）**

一个陈述（statement）是一个句子，它要么为真、要么为假，但不会同时为真又为假。

**定理（Theorem 定理）**

$\mathbb{N}$ 作为 $\mathbb{R}$ 的子集，不是有上界的。

**推论（Corollary 推论）**

$\mathbb{Z}$ 不是有上界的。

## 第 18 页
### 示例（续）（Examples - cont'd）

**命题（Proposition 命题）**

对每个 $\varepsilon>0$，存在 $n\in\mathbb{N}$ 使得 $\frac{1}{n}<\varepsilon$。

## 第 19 页
### 示例（续）（Examples - cont'd）

**命题（Proposition 命题）**

对每个 $\varepsilon>0$，存在 $n\in\mathbb{N}$ 使得 $\frac{1}{n}<\varepsilon$。

**引理（Lemma 引理）**

引理被认为不如命题重要。但各类别之间的区分相当模糊。引理、命题与定理之间没有形式上的区别。

## 第 20 页
### 示例（续）（Examples - cont'd）

**公理（Axiom 公理）**

在平面内，给定一条直线和直线外一点，经过该点至多可以作一条与已知直线平行的直线。

## 第 22 页
### 示例（续）（Examples - cont'd）

**公理（Axiom 公理）**

在平面内，给定一条直线和直线外一点，经过该点至多可以作一条与已知直线平行的直线。

**公理（Axiom 公理）**

对于符号 $+$，它具有 $a+b=b+a$ 的性质。

**猜想（Conjecture 猜想）**

哥德巴赫猜想（Goldbach Conjecture）：至少看起来，每个大于 2 的数都是三个素数之和。

## 第 23 页
1 发音（Pronunciation）
2 词汇（Vocabulary）
3 数学中的证明技巧（Proof Techniques in Math）

## 第 24 页
### 概览（Overview）

1 直接证明（Direct Proof）
2 穷举法证明（Proof by Exhaustion）
3 通过逆否命题证明（Proof by Contrapositive）
4 数学归纳法（Proof by Induction）
5 反证法（Proof by Contradiction）

## 第 25 页
### 直接证明（Direct Proof 直接证明）

原理：运用逻辑，以及给定的假设、定义、公理和已知定理来进行证明。

**例子（Example）**

证明两个奇数之和是偶数。

## 第 26 页
### 直接证明（Direct Proof 直接证明）

原理：运用逻辑，以及给定的假设、定义、公理和已知定理来进行证明。

**例子（Example）**

证明两个奇数之和是偶数。

**证明（Proof）**

设 $n_1$ 与 $n_2$ 为奇数。则由奇数的定义，存在整数 $k_1$ 与 $k_2$ 使得

$$n_1=2k_1+1$$

$$n_2=2k_2+1$$

于是 $n_1+n_2=2(k_1+k_2+1)$ 是偶数。

## 第 28 页
### 穷举法证明，或称分情形证明（Proof by Exhaustion, or Proof by Cases 穷举法）

原理：先证明情形集合是穷尽的（包含有限个情形），然后分别证明每一个情形。

**例子（Example）**

证明：如果一个整数是完全立方数，那么它必定要么是 9 的倍数，要么比 9 的某个倍数多 1，要么比 9 的某个倍数少 1。

**证明（Proof）**

- 情形 1：$n=3p$，则 $n^3=27p^3$，是 9 的倍数。
- 情形 2：$n=3p+1$，则 $n^3=27p^3+27p^2+9p+1$，比 9 的某个倍数多 1。
- 情形 3：$n=3p-1$，则 $n^3=27p^3-27p^2+9p-1$，比 9 的某个倍数少 1。

## 第 29 页
### 穷举法证明，或称分情形证明（Proof by Exhaustion, or Proof by Cases 穷举法）

一个攀登玩具的例子：一共有多少种颜色？

（图：一个攀登玩具的示意，用来演示按情形逐一枚举的思维方法）

## 第 30 页
### 穷举法证明，或称分情形证明（Proof by Exhaustion, or Proof by Cases 穷举法）

**例子（Example）**

著名的四色定理（four color theorem）：给定把平面分割成若干相邻区域的任意一种方式（称为"地图"），这些区域可以用至多四种颜色着色，使得任意两个相邻区域都不同色。

参见：https://en.wikipedia.org/wiki/Four_color_theorem

由计算机完成的证明：把问题归约为 1482 种地图构型，然后对每一种构型逐一检验并证明。

## 第 32 页
### 通过逆否命题证明（Proof by Contrapositive 通过逆否命题证明）

原理：要证明 $p\Rightarrow q$，我们证明它的逆否命题 $\sim q\Rightarrow \sim p$ 为真。

**例子（Example）**

设 $n$ 为整数。证明：若 $n^2$ 是偶数，则 $n$ 是偶数。

**证明（Proof）**

设 $n$ 是奇数，则

$$n^2=(2k+1)^2=4k^2+4k+1=2(2k^2+2k)+1\quad (k\in\mathbb{Z})$$

是奇数。因此，若 $n$ 是奇数，则 $n^2$ 是奇数。故若 $n^2$ 是偶数，则 $n$ 是偶数。

## 第 33 页
### 数学归纳法（Proof by Induction 数学归纳法）

**原理：**

设 $P(n)$ 表示关于自然数的一个陈述，并具有以下性质：

- (a) 基础情形（Base case）：$P(1)$ 为真
- (b) 归纳假设（Induction hypothesis）：若 $P(k)$ 为真，则 $P(k+1)$ 为真。

那么 $P(n)$ 对所有 $n\geq 1$ 都为真。

**例子（Example）**

证明：对所有 $n\geq 1$，都有 $1+3+5+\cdots+(2n-1)=n^2$。

## 第 34 页
### 反证法（Proof by Contradiction 反证法）

**原理：**要证明 $p$ 是一个真的陈述：

1 假设 $p$ 为假，
2 然后推导出一个陈述 $R$，使得 $R$ 与 $\sim R$ 同时为真（矛盾），
3 这个矛盾说明我们的假设是错的，于是 $p$ 必定为真。

**例子（Example）**

证明 $\sqrt{2}$ 是无理数。
