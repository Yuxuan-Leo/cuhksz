import io,re
p=r"E:\temp\5问题\bb1\CSC5001\Project4\make_figures.py"
t=io.open(p,encoding="utf-8").read()
t=t.replace("ax1.set_xlabel('gap to the exact optimum exceeding x (%)')","ax1.set_xlabel('gap to the optimum, x (%)')")
t=t.replace("ax1.set_ylabel('share of instances')","ax1.set_ylabel('share with gap > x')")
io.open(p,"w",encoding="utf-8").write(t)
print("ok")
