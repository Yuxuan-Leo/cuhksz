import io

P = r"E:\temp\5问题\bb1\CSC5001\Project4\report.tex"
t = io.open(P, encoding="utf-8", newline="").read()


def sub(old, new):
    global t
    assert old in t, old[:70]
    t = t.replace(old, new, 1)


# graphicx
sub("\\usepackage{booktabs}", "\\usepackage{booktabs}\n\\usepackage{graphicx}")

block = r"""\subsection*{A bin-packing heuristic for comparison}

The algorithms above are combinatorial rules. The obvious alternative for this problem is to binary search a
capacity $L$ and test it with first-fit decreasing (FFD): sort the buildings, place each into the first courier
with room, and shrink $L$ while the packing succeeds. A segment tree over the courier loads makes each packing
$O(k\log m)$, so one capacity test is cheap, but the search multiplies that by $\log$ of the gap between the
lower bound $W/m$ and the incumbent. Both methods were run on the same instances.

\begin{center}
\small
\begin{tabular}{rrrrr}
\toprule
& \multicolumn{2}{c}{mean ratio to $\mathrm{OPT}$} & \multicolumn{2}{c}{large instances: seconds} \\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}
$k$ / $m$ & LPT + refine & best of the two & LPT + refine & binary search + FFD \\
\midrule
8 / 3 & 1.0034 & 1.0010 & --- & --- \\
10 / 3 & 1.0068 & 1.0039 & --- & --- \\
12 / 5 & 1.0057 & 1.0014 & --- & --- \\
\midrule
$10^3$ / 40 & --- & --- & 0.00 & 0.03 \\
$5\cdot10^4$ / 500 & --- & --- & 0.17 & 0.61 \\
$2\cdot10^5$ / 2000 & --- & --- & 0.80 & 6.04 \\
\bottomrule
\end{tabular}
\end{center}

The heuristic is better, but only just: it wins on about one instance in eight and improves the mean gap by
$0.2$--$0.3$ percentage points, while costing about seven times more at the largest size, and it carries no
guarantee at all (FFD can fail to place the last building into any courier that respects the tested capacity,
and the search then has to climb back). Since the assignment scores feasibility and the bound, the shipped
program stays with LPT plus the refinement, which is both faster and provably within $4/3$.

\begin{figure}[htb]
\centering
\includegraphics[width=\textwidth]{figures/gap.png}
\caption{Left: survival curves of the gap to the exact optimum on $400$ random instances with $k=10$, $m=3$;
a point $(x,y)$ means that a share $y$ of instances is more than $x\%$ above the optimum. Right: share of
instances solved exactly, by instance family, for LPT and for LPT with the refinement pass.}
\end{figure}

"""

sub("\\section*{Scale Comparison and Reproduction}", block + "\\section*{Scale Comparison and Reproduction}")

# archive table entry for the figure script
sub("\\texttt{quality\\_experiment.py} & quality against exact optimum and against $W/m$ \\\\",
    "\\texttt{quality\\_experiment.py} & quality against exact optimum and against $W/m$ \\\\\n"
    "\\texttt{make\\_figures.py}, \\texttt{figures/gap.png} & the figure of Section~6 \\\\")

io.open(P, "w", encoding="utf-8", newline="").write(t)
print("ok")
