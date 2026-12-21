# CSC5001 · 算法设计与分析（L01）

香港中文大学（深圳）2026 秋 · CSC5001 Design and Analysis of Computer Algorithms_L01。
个人学习整理，版权归课程组与学校所有，仅限校内交流，禁止商用/转载（见根目录 `LICENSE`）。

## 目录

```
Content/
  Lecture/          课程讲义（含动态规划、图算法、最大流等）
  Tutorial/         每周 Tutorial
  Literature/       参考书（含 CLRS）
  Exam_Practice/    期中复习题（10_MidtermReview）
  CSC5001_Schedule_update.pdf / CSC5001_Syllabus_update.pdf
Projects/           四次作业的题目与提交版本（01 Project 1 … 04 Project4）
exam回忆/           期中真题、期中考试回忆、期末回忆（PDF、LaTeX 源文件与插图）
Final Review/       期末复习课资料（2026-12-14 第一次复习课，含划定考试范围）
```

- 归档来源：Blackboard（`_18483_1`），2026-12-12 抓取；重复文件（同名 `(1)` 副本、Android 同步目录等）已去重清理。
- 选修体验见根目录 README「选课攻略」。

## 期末复习课（第一次课，2026-12-14）

`Final Review/` 下的三份材料：

- `CSC5001 Final Review 中文版.pdf` — 期末复习中文版完整整理
- `复习课1 算法理论与动态规划.docx` — 复习课第一次课课堂转写（含**考试范围**）
- `复习课1 上课笔记.docx` — 同次课的手写/整理笔记（考点速记）

### 考试范围（据第一次复习课整理）

- **图算法总要求**：能从给定图独立推导执行过程，不只是背伪代码；考试会要求**实际计算并解释过程**（填表、画残差图、写遍历顺序）。
- **最短路径**：Dijkstra、Floyd-Warshall、Bellman-Ford，理解三者应用场景（稠密/稀疏图）；**Floyd 三重循环 k 必须在外层**；Bellman-Ford 要会判负权环。
- **BFS / DFS**：队列与栈/递归实现、遍历顺序；DFS 用于拓扑排序、环检测（back edge）、SCC。
- **拓扑排序**：仅 DAG；按 DFS 后序编号降序；有回边则说明有环。
- **强连通分量 SCC**：两次 DFS（逆图按后序排序 → 原图按序 DFS，每次新 DFS 即一个 SCC），流程必须完整复现；理解 metagraph。
- **最小生成树 MST**：Kruskal（边排序 + 并查集，O(m log n)）与 Prim 两个算法都要掌握；解不唯一。
- **最大流 / 最小割**：容量约束 + 流量守恒；熟练 Ford-Fulkerson / Edmonds-Karp，逐步找增广路径、画残差图、更新流量直至无增广路径；**最大流 = 最小割**。
- **NP 完全性**：P / NP 定义；证明 NP 完全三步（属于 NP → 选已知 NP 完全问题 → 多项式归约）；逻辑等价性。

## 考试回忆

`exam回忆/` 下的文件：

- `CSC5001_算法期中真题.pdf` — 2026-10-31 期中考试真题（4 页）
- `CSC5001_算法期中真题_参考答案.pdf` — 期中真题讲评与参考答案（9 页）
- `期中考试回忆.pdf` — 期中考试回忆
- `CSC5001_算法期末回忆.pdf` — 期末考试回忆整理（部分）
- `CSC5001_算法期末回忆.tex` — 期末回忆的 LaTeX 源文件
- `branch_bound_tsp.png` — LaTeX 源文件引用的插图
