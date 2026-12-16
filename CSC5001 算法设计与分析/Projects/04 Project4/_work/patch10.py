import io
p=r"E:\temp\5问题\bb1\CSC5001\Project4\report.tex"
t=io.open(p,encoding="utf-8",newline="").read()
old=("\\caption{Left: survival curves of the gap to the exact optimum on $400$ random instances with $k=10$, $m=3$;\n"
     "a point $(x,y)$ means that a share $y$ of instances is more than $x\\%$ above the optimum. Right: share of\n"
     "instances solved exactly, by instance family, for LPT and for LPT with the refinement pass.}")
new=("\\caption{Top: survival curves of the gap to the exact optimum on $400$ random instances with $k=10$, $m=3$;\n"
     "a point $(x,y)$ means that a share $y$ of instances is more than $x\\%$ above the optimum. Bottom: share of\n"
     "instances solved exactly, by instance family, for LPT and for LPT with the refinement pass.}")
assert old in t
t=t.replace(old,new,1)
io.open(p,"w",encoding="utf-8",newline="").write(t)
print("ok")
