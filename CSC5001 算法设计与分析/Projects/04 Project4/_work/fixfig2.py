import io

p = r"E:\temp\5问题\bb1\CSC5001\Project4\make_figures.py"
t = io.open(p, encoding="utf-8").read()

old_head = "    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.4), gridspec_kw={'width_ratios': [1.15, 1]})"
new_head = "    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.0, 6.6), gridspec_kw={'height_ratios': [1, 1]})"
assert old_head in t
t = t.replace(old_head, new_head)

t = t.replace("fontsize=9, color=INK", "fontsize=10, color=INK")
t = t.replace("legend(frameon=False, fontsize=8)", "legend(frameon=False, fontsize=9)")
t = t.replace("legend(frameon=False, fontsize=8, loc='upper left')",
              "legend(frameon=False, fontsize=9, loc='upper left', ncol=2)")
t = t.replace("ax2.set_xticklabels(labels, fontsize=8)", "ax2.set_xticklabels(labels, fontsize=9)")
t = t.replace("fig.tight_layout()", "fig.tight_layout(h_pad=1.8)")
io.open(p, "w", encoding="utf-8").write(t)
print("ok")
