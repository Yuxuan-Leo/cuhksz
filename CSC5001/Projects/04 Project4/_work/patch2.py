import io

P = r"E:\temp\5问题\bb1\CSC5001\Project4\report.tex"
t = io.open(P, encoding="utf-8", newline="").read()


def sub(old, new):
    global t
    assert old in t, old[:70]
    t = t.replace(old, new, 1)


# my-test: note that refinement does not help there
sub(
    "$1\\,2\\,1\\,2\\,1$, ratio $1.1$, accepted by the checker with \\texttt{--opt 10}.",
    "$1\\,2\\,1\\,2\\,1$, ratio $1.1$, accepted by the checker with \\texttt{--opt 10}. The refinement pass\n"
    "leaves this one at $11$: every single move or swap either breaks the $10$ bound or fails to lower the\n"
    "maximum, so the pass is a heuristic that repairs the common pathology, not an exact method.",
)

# new section before scale comparison
new_section = r"""\section{How Close to Optimal}

The worst-case analysis says nothing about typical inputs, and the assignment only asks for a bound, but the
quality of the printed plan is easy to measure. Two experiments were run; both scripts are in the archive.

\subsection*{Against the exact optimum}

For $k\le 12$ the optimum was computed exactly by a dynamic program over subsets, $O(3^k)$ per instance with
$m$ machines, and three algorithms were compared on the same instances: plain list scheduling in input order,
LPT, and LPT followed by the refinement pass. Weights are uniform on $1,\dots,100$.

\begin{center}
\small
\begin{tabular}{rrrrrrr}
\toprule
$k$ & $m$ & instances & list & LPT & LPT + refine & optimal (list / LPT / refine) \\
\midrule
8 & 2 & 200 & 1.0796 & 1.0173 & 1.0041 & 7\% / 29\% / 57\% \\
8 & 3 & 200 & 1.1539 & 1.0242 & 1.0037 & 2\% / 41\% / 84\% \\
10 & 2 & 200 & 1.0638 & 1.0127 & 1.0034 & 4\% / 16\% / 49\% \\
10 & 3 & 200 & 1.1362 & 1.0257 & 1.0075 & 0\% / 17\% / 52\% \\
10 & 5 & 200 & 1.2031 & 1.0024 & 1.0011 & 4\% / 94\% / 95\% \\
12 & 3 & 60 & 1.1133 & 1.0249 & 1.0061 & 0\% / 12\% / 40\% \\
12 & 5 & 60 & 1.2293 & 1.0282 & 1.0076 & 0\% / 52\% / 72\% \\
\bottomrule
\end{tabular}
\end{center}

Entries are mean ratios to the exact optimum; the last column is the share of instances solved optimally. The
ordering is the one the worst-case analysis suggests: unsorted list scheduling is between $6\%$ and $23\%$
above the optimum on average and almost never optimal, LPT is within $0.2$--$2.8\%$, and the refinement halves
or removes what remains, reaching the exact optimum on $40$--$95\%$ of instances. The hardest family is small
$m$ with small $k$, which is also where the tight example of Section~3.3 lives: with five jobs split over two
couriers there is little freedom left for a local move, while with $m=5$ the refinement reaches the optimum on
$95\%$ of instances.

\subsection*{Against the averaging lower bound}

Beyond $k=12$ the exact optimum is out of reach, so the runs below are compared with $W/m$, which is a lower
bound on $\mathrm{OPT}$ and therefore an upper bound on the true gap.

\begin{center}
\small
\begin{tabular}{rrrrrr}
\toprule
$k$ & $m$ & list & LPT & LPT + refine & seconds (LPT / refine) \\
\midrule
$1\,000$ & 5 & 1.0005 & 1.0000 & 1.0000 & 0.001 / 0.001 \\
$1\,000$ & 40 & 1.0489 & 1.0002 & 1.0002 & 0.002 / 0.002 \\
$10\,000$ & 20 & 1.0017 & 1.0000 & 1.0000 & 0.021 / 0.046 \\
$50\,000$ & 500 & 1.0129 & 1.0001 & 1.0001 & 0.144 / 0.032 \\
\bottomrule
\end{tabular}
\end{center}

At these sizes every LPT plan is already within $0.02\%$ of the lower bound, so neither algorithm has room to
improve: the ratios differ only because the bound itself is loose. The timings are the useful part of the
table: the whole assignment still takes milliseconds at $k=5\cdot10^4$, and the refinement adds at most $0.05$\,s
because it stops after its first round on instances this balanced.

"""

sub("\\section*{Scale Comparison and Reproduction}", new_section + "\\section*{Scale Comparison and Reproduction}")

# timings table
sub("\\texttt{A-practice.in} & 40 & 6 & 12 & $0.0970$\\,s & $0.00001$\\,s \\\\",
    "\\texttt{A-practice.in} & 40 & 6 & 12 & $0.0987$\\,s & $0.00007$\\,s \\\\")
sub("\\texttt{A-scale.in} & 200000 & 2000 & 50000 & $0.4854$\\,s & $0.1179$\\,s \\\\",
    "\\texttt{A-scale.in} & 200000 & 2000 & 50000 & $0.4815$\\,s & $0.3301$\\,s \\\\")

sub(
    "times more parcels than the practice one, and its solve-only time is $0.1179$\\,s against $0.00001$\\,s: the",
    "times more parcels than the practice one, and its solve-only time is $0.3301$\\,s against $0.00007$\\,s: the",
)
sub(
    "Per building the sort and heap loop costs about $2.4\\,\\mu$s at $k=5\\cdot10^4$",
    "Per building the sort, the heap loop and the refinement cost about $6.6\\,\\mu$s at $k=5\\cdot10^4$",
)
sub(
    "The end-to-end numbers differ far less (factor $5.0$) than the solve-only\n"
    "numbers (factor $\\approx10^4$)",
    "The end-to-end numbers differ far less (factor $4.9$) than the solve-only\n"
    "numbers (factor $\\approx5\\cdot10^3$)",
)

# reproduction listing and archive table
sub("python scale_experiment.py\npython measure_inproc.py",
    "python scale_experiment.py\npython measure_inproc.py\npython quality_experiment.py")
sub("\\texttt{measure\\_inproc.py} & solve-only timings inside one process \\\\",
    "\\texttt{measure\\_inproc.py} & solve-only timings inside one process \\\\\n"
    "\\texttt{quality\\_experiment.py} & quality against exact optimum and against $W/m$ \\\\")

io.open(P, "w", encoding="utf-8", newline="").write(t)
print("patched part 2")
