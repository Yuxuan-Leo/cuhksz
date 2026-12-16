import io
p=r"E:\temp\5问题\bb1\CSC5001\Project4\report.tex"
t=io.open(p,encoding="utf-8",newline="").read()
old=("bounded candidate list, so it costs $O(m + s\\log s)$ with $s\\le 48\\cdot 4$ independent of $k$: at most\n"
     "$O(6m + \\text{const})$ on top of the sort, and in practice a fraction of it, since most instances stop after\n"
     "one round.")
new=("bounded candidate list, so a round is $O(m)$ plus a constant-size scan, independent of $k$. Six rounds are\n"
     "therefore $O(m)$ in total, which is below the sort; in practice most instances stop after the first round.")
assert old in t
t=t.replace(old,new,1)
t=t.replace(r"\begin{table}[h]", r"\begin{table}[htb]", 1)
io.open(p,"w",encoding="utf-8",newline="").write(t)
print("ok")
