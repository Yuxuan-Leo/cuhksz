import io
p=r"E:\temp\5问题\bb1\CSC5001\Project4\report_v3.tex"
t=io.open(p,encoding="utf-8").read()
s=t.find("\\begin{table}[htb]\n\\centering\n\\small\n\\begin{tabular}{ll}\n\\toprule\nFile & Role")
e=t.find("\\end{table}", s)+len("\\end{table}")
assert s>0 and e>s
t=t[:s]+t[e:]
sent=("\nThe archive holds \\texttt{report.pdf}, \\texttt{A.py}, the four supplied inputs under "
      "\\texttt{data/} with the outputs produced on them, the shipped checker, and the four scripts "
      "named above; \\texttt{README.md} maps each file to its role and repeats the commands.\n")
i=t.find("\\end{document}")
t=t[:i]+sent+t[i:]
io.open(p,"w",encoding="utf-8").write(t)
print("ok")
