import io

P = r"E:\temp\5问题\bb1\CSC5001\Project4\report.tex"
t = io.open(P, encoding="utf-8", newline="").read()


def sub(old, new):
    global t
    assert old in t, old[:70]
    t = t.replace(old, new, 1)


sub(
    "\\emph{solve-only} figure was measured inside one process with \\texttt{time.perf\\_counter()} around the sort and\n"
    "the heap loop, which removes the roughly $0.07$\\,s of interpreter start-up.",
    "\\emph{solve-only} figure was measured inside one process with \\texttt{time.perf\\_counter()} around the parse,\n"
    "the sort, the heap loop and the refinement, which removes the roughly $0.07$\\,s of interpreter start-up.",
)

sub(
    "test, the shipped checker, and two scripts: \\texttt{scale\\_experiment.py} (end-to-end timings) and\n"
    "\\texttt{measure\\_inproc.py} (solve-only timings). From the directory that contains \\texttt{data/}:",
    "test, the shipped checker, and three scripts: \\texttt{scale\\_experiment.py} (end-to-end timings),\n"
    "\\texttt{measure\\_inproc.py} (solve-only timings) and \\texttt{quality\\_experiment.py} (the two tables of\n"
    "Section~6). From the directory that contains \\texttt{data/}:",
)

io.open(P, "w", encoding="utf-8", newline="").write(t)
print("ok")
