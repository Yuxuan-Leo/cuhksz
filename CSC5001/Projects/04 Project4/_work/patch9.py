import io
p=r"E:\temp\5问题\bb1\CSC5001\Project4\report.tex"
t=io.open(p,encoding="utf-8",newline="").read()
t=t.replace(r"\includegraphics[width=\textwidth]{figures/gap.png}", r"\includegraphics[width=0.86\textwidth]{figures/gap.png}")
t=t.replace("by $0.2$--$0.3$ percentage points","by $0.2$--$0.4$ percentage points")
io.open(p,"w",encoding="utf-8",newline="").write(t)
print("ok")
