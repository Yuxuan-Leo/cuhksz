import pymupdf, glob, sys
f = [p for p in glob.glob(r"E:\temp\5问题\bb1\CSC5001\course_content\**\*.pdf", recursive=True) if "Project 4" in p][0]
d = pymupdf.open(f)
t = "".join(p.get_text() for p in d).replace("\xa0", " ")
i = t.find("Submission")
sys.stdout.write(t[i:i + 2000])
