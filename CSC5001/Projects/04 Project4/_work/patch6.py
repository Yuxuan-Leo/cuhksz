import io
p=r"E:\temp\5问题\bb1\CSC5001\Project4\report.tex"
t=io.open(p,encoding="utf-8",newline="").read()
old=("\\emph{Actual.} LPT sorts to $5,5,4,4,2$ and loads $5\\mid5$, then $5+4=9$, then $9+4$ is rejected for the\n"
     "lighter courier and $9+4$ on the second, then $2$ on the first: loads $11\\mid9$, so plain LPT prints $11$.\n"
     "The refinement then swaps")
new=("\\emph{Actual.} LPT sorts to $5,5,4,4,2$ and alternates between the two couriers: $5$ and $5$ give\n"
     "$5\\mid5$, the first $4$ goes to the lighter courier ($9\\mid5$), the second to the other ($9\\mid9$), and the\n"
     "$2$ lands on the first again, so plain LPT prints $11$ with loads $11\\mid9$. The refinement then swaps")
assert old in t
t=t.replace(old,new,1)
io.open(p,"w",encoding="utf-8",newline="").write(t)
print("ok")
