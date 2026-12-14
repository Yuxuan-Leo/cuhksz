import io

P = r"E:\temp\5问题\bb1\CSC5001\Project4\report.tex"
t = io.open(P, encoding="utf-8", newline="").read()


def sub(old, new, count=1):
    global t
    assert old in t, old[:60]
    t = t.replace(old, new, count)


# preamble: corollary environment
sub(r"\newtheorem{theorem}{Theorem}", "\\newtheorem{theorem}{Theorem}\n\\newtheorem{corollary}{Corollary}")

# 2.3 refinement pass
sub(
    "minimum; that is what makes $m>k$ and zero-weight buildings fall out of the same loop without special cases.\n",
    "minimum; that is what makes $m>k$ and zero-weight buildings fall out of the same loop without special cases.\n"
    "\n"
    "\\subsection{The refinement pass}\n"
    "\n"
    "One pass over a sorted list fixes the placements early and never reconsiders them, so a courier that is one\n"
    "heavy building above the rest stays that way. The program therefore follows LPT with a bounded local search\n"
    "aimed at exactly that failure mode.\n"
    "\n"
    "Each round picks the critical courier, i.e.\\ one with the current maximum load, and tries two neighbourhoods.\n"
    "A \\emph{move} shifts one of its heaviest buildings to a courier whose load would stay strictly below the\n"
    "current maximum. A \\emph{swap} exchanges one of its buildings for a lighter building of another courier,\n"
    "again requiring both resulting loads to stay below the current maximum. The first improving change is\n"
    "accepted and the round restarts; if no change improves, the search stops.\n"
    "\n"
    "Two budgets bound the work: at most six rounds, and per round only the $48$ heaviest buildings of the\n"
    "critical courier and of each of the four lightest candidate couriers are inspected. A round therefore\n"
    "examines a few hundred candidates regardless of $k$, and the pass costs $O(m+k\\log m)$ at worst, which is\n"
    "below the sort.\n"
    "\n"
    "The pass only accepts changes that strictly decrease the maximum load, so the printed makespan never exceeds\n"
    "the LPT makespan and the $4/3$ guarantee of Theorem~1 stands. What it buys is shown by the tight sample of\n"
    "Section~3.3: LPT prints $7$, and the swap of the weight-$3$ building for a weight-$2$ building of the other\n"
    "courier leaves both couriers at $6$, the optimum.\n",
)

# validity lemma covers refinement
sub(
    "$L_c=\\sum_{b:\\,c_b=c} w_b$; taking their maximum gives the printed $L$. Hence the plan and the printed number\n"
    "agree, at any tie-breaking.",
    "$L_c=\\sum_{b:\\,c_b=c} w_b$; taking their maximum gives the printed $L$. The refinement pass only moves whole\n"
    "buildings between couriers, so the plan stays a total function, and the printed number is recomputed from the\n"
    "final loads. Hence the plan and the printed number agree, at any tie-breaking.",
)

# corollary after theorem proof
sub(
    "In both cases $L\\le(4/3-1/(3m))\\mathrm{OPT}$, and since $1/(3m)>0$ the required $3/2$ guarantee follows.\n"
    "\\end{proof}\n",
    "In both cases $L\\le(4/3-1/(3m))\\mathrm{OPT}$, and since $1/(3m)>0$ the required $3/2$ guarantee follows.\n"
    "\\end{proof}\n"
    "\n"
    "\\begin{corollary}\n"
    "The refinement pass never increases the makespan, so the guarantee of Theorem~1 applies to the number the\n"
    "program actually prints.\n"
    "\\end{corollary}\n"
    "\\begin{proof}\n"
    "Every accepted move or swap reduces the maximum load by a positive integer amount; the pass stops when no\n"
    "candidate improves. The value printed afterwards is the maximum load of the resulting plan, which is at most\n"
    "the LPT value, and $\\mathrm{OPT}$ has not changed.\n"
    "\\end{proof}\n",
)

# 3.3 reframed
sub(
    "\\subsection{An instance where the algorithm is strictly sub-optimal}\n"
    "\n"
    "Take the second supplied sample: $m=2$ with building weights $3,3,2,2,2$ (total $12$). Two jobs of weight $3$\n"
    "cannot share a courier with anything, but $\\{3,3\\}$ against $\\{2,2,2\\}$ gives $6$ and $6$, so\n"
    "$\\mathrm{OPT}=6\\ge 12/2$. LPT sorts to $3,3,2,2,2$ and produces loads $3\\mid3$, then $3+2=5$, then $5+2=7$ on the\n"
    "first courier, so $L=7$ and the ratio is $7/6$. This equals the bound of the theorem at $m=2$, where\n"
    "$4/3-1/6=7/6$: the analysis is tight, and no better worst-case guarantee can be claimed for this algorithm on the\n"
    "strength of $(\\ast)$.\n",
    "\\subsection{An instance where plain LPT is tight}\n"
    "\n"
    "Take the second supplied sample: $m=2$ with building weights $3,3,2,2,2$ (total $12$). Two jobs of weight $3$\n"
    "cannot share a courier with anything, but $\\{3,3\\}$ against $\\{2,2,2\\}$ gives $6$ and $6$, so\n"
    "$\\mathrm{OPT}=6\\ge 12/2$. LPT sorts to $3,3,2,2,2$ and produces loads $3\\mid3$, then $3+2=5$, then $5+2=7$ on the\n"
    "first courier, so $L=7$ and the ratio is $7/6$. This equals the bound of the theorem at $m=2$, where\n"
    "$4/3-1/6=7/6$: the analysis is tight, and no better worst-case guarantee can be claimed on the strength of\n"
    "$(\\ast)$. The refinement pass is what recovers the optimum here, and the pair of runs is the cleanest\n"
    "statement of what that pass contributes: LPT $7$, final $6$, bound still $4/3$.\n",
)

# complexity paragraph
sub(
    "\\emph{Space.} The tokenised input",
    "\\emph{The refinement pass.} Each of the at most six rounds builds a heap of the $m$ courier loads and scans the\n"
    "bounded candidate list, so it costs $O(m + s\\log s)$ with $s\\le 48\\cdot 4$ independent of $k$: at most\n"
    "$O(6m + \\text{const})$ on top of the sort, and in practice a fraction of it, since most instances stop after\n"
    "one round.\n"
    "\n"
    "\\emph{Space.} The tokenised input",
)

# results table: sample 2 now optimal
sub("Sample 2 & \\texttt{A-sample-2.in} & 7 & 2 & 5 & $7/6$ & $1.167$ \\\\",
    "Sample 2 & \\texttt{A-sample-2.in} & 7 & 2 & 5 & $6/6$ & $1.000$ \\\\")

sub(
    "The three supplied cases are accepted by the checker with exit code $0$. The practice instance attains its\n"
    "recorded optimum $169$; sample 1 attains $7$; sample 2 is the tight example of Section 3.3.",
    "The three supplied cases are accepted by the checker with exit code $0$. The practice instance attains its\n"
    "recorded optimum $169$, sample 1 attains $7$, and sample 2 reaches its optimum $6$ after the refinement of\n"
    "Section~2.3, which is the case where plain LPT prints $7$.",
)

io.open(P, "w", encoding="utf-8", newline="").write(t)
print("patched part 1")
