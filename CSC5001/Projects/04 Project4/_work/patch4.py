import io

P = r"E:\temp\5问题\bb1\CSC5001\Project4\report.tex"
t = io.open(P, encoding="utf-8", newline="").read()


def sub(old, new):
    global t
    assert old in t, old[:70]
    t = t.replace(old, new, 1)


sub("Own test & \\texttt{my-test.in} & 5 & 2 & 5 & $11/10$ & $1.100$ \\\\",
    "Own test & \\texttt{my-test.in} & 5 & 2 & 5 & $10/10$ & $1.000$ \\\\")

sub(
    "\\emph{Actual.} LPT sorts to $5,5,4,4,2$: courier 1 takes $5$, courier 2 takes $5$, then $4$ goes to courier 1\n"
    "($9$), $4$ to courier 2 ($9$), and $2$ to courier 1 ($11$). The program prints $11$ and the assignment\n"
    "$1\\,2\\,1\\,2\\,1$, ratio $1.1$, accepted by the checker with \\texttt{--opt 10}. The refinement pass\n"
    "leaves this one at $11$: every single move or swap either breaks the $10$ bound or fails to lower the\n"
    "maximum, so the pass is a heuristic that repairs the common pathology, not an exact method.",
    "\\emph{Actual.} LPT sorts to $5,5,4,4,2$ and loads $5\\mid5$, then $5+4=9$, then $9+4$ is rejected for the\n"
    "lighter courier and $9+4$ on the second, then $2$ on the first: loads $11\\mid9$, so plain LPT prints $11$.\n"
    "The refinement then swaps the weight-$5$ building of the critical courier for a weight-$4$ building of the\n"
    "other, which leaves $10$ and $10$, and the program prints $10$ with the assignment $2\\,1\\,1\\,2\\,1$; the\n"
    "checker accepts it with \\texttt{--opt 10} and ratio $1.000$.\n"
    "\n"
    "That is a swap the pass happened to find, not a guarantee: a local move can stall when every candidate\n"
    "change either raises the maximum or leaves it unchanged, and Section~6 measures how often that happens.",
)

io.open(P, "w", encoding="utf-8", newline="").write(t)
print("ok")
