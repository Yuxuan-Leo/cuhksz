import io
p=r"E:\temp\5问题\bb1\CSC5001\Project4\report.tex"
t=io.open(p,encoding="utf-8",newline="").read()
old="the program prints $10$ with the assignment $2\\,1\\,1\\,2\\,1$; the"
new="the program prints $10$ with the assignment $2\\,2\\,1\\,1\\,1$; the"
assert old in t
t=t.replace(old,new,1)
io.open(p,"w",encoding="utf-8",newline="").write(t)
print("ok")
