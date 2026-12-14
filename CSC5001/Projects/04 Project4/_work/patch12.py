import io
p=r"E:\temp\5问题\bb1\CSC5001\Project4\report_v3.tex"
t=io.open(p,encoding="utf-8").read()
t=t.replace(r"\includegraphics[width=0.86\textwidth]{figures/gap.png}", r"\includegraphics[width=0.78\textwidth]{figures/gap.png}")
io.open(p,"w",encoding="utf-8").write(t)
print("ok")
