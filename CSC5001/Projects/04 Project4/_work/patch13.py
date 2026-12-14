import io
p=r"E:\temp\5问题\bb1\CSC5001\Project4\report_v3.tex"
t=io.open(p,encoding="utf-8").read()
old_start=t.find("\\subsection*{Archive contents}")
old_end=t.find("\\end{document}")
block=t[old_start:old_end]
new=block.replace("\\subsection*{Archive contents}\n\n","")
new=new.replace("\\begin{center}\n\\small\n\\begin{tabular}{ll}","\\begin{table}[htb]\n\\centering\n\\small\n\\begin{tabular}{ll}")
new=new.replace("\\end{tabular}\n\\end{center}","\\end{tabular}\n\\caption{Contents of the archive.}\n\\end{table}")
t=t[:old_start]+new+t[old_end:]
io.open(p,"w",encoding="utf-8").write(t)
print(new[:200])
