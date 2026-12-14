import io
p=r"E:\temp\5问题\bb1\CSC5001\Project4\report_v3.tex"
t=io.open(p,encoding="utf-8").read()

t=t.replace("\\usepackage[a4paper,margin=2.6cm]{geometry}","\\usepackage[a4paper,margin=2.5cm]{geometry}")
t=t.replace("\\linespread{1.05}","\\linespread{1.04}")
t=t.replace("\\setlength{\\parskip}{0.55em plus 0.12em minus 0.06em}","\\setlength{\\parskip}{0.45em plus 0.1em minus 0.05em}")

# 把表 5 移到 6.3 第一段之后
start=t.find("\\begin{table}[htb]\n\\centering\n\\small\n\\begin{tabular}{rrrrr}\n\\toprule\n& \\multicolumn{2}{c}{mean ratio")
end=t.find("\\end{table}", start)+len("\\end{table}")
assert start>0
block=t[start:end]
t=t[:start]+t[end:]
anchor="gap between the lower bound $W/m$ and the incumbent. Both methods were run on the same\ninstances.\n"
assert anchor in t
t=t.replace(anchor, anchor+"\n"+block+"\n",1)
io.open(p,"w",encoding="utf-8").write(t)
print("ok")
