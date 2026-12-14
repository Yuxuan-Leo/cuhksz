import io
p=r"E:\temp\5问题\bb1\CSC5001\Project4\report_v3.tex"
t=io.open(p,encoding="utf-8").read()
old=("LPT sorts to $5,5,4,4,2$ and alternates between the two couriers: $5$ and $5$ give $5\\mid5$, the\n"
     "first $4$ goes to the lighter courier ($9\\mid5$), the second to the other ($9\\mid9$) and the $2$\n"
     "returns to the first, so plain LPT prints $11$ with loads $11\\mid9$.")
new=("LPT sorts to $5,5,4,4,2$ and alternates between the two couriers. The first two buildings give\n"
     "$5\\mid5$; the first $4$ goes to the lighter courier, which makes $9\\mid5$; the second $4$ goes to the\n"
     "other, making $9\\mid9$; and the $2$ lands on the first courier again, so plain LPT prints $11$ with\n"
     "loads $11\\mid9$.")
assert old in t
t=t.replace(old,new,1)
io.open(p,"w",encoding="utf-8").write(t)
print("ok")
