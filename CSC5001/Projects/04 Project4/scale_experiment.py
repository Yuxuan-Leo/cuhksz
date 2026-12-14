import subprocess
import time
import statistics
import sys

PY = sys.executable


def run(name, repeats=5):
    times = []
    for _ in range(repeats):
        t = time.perf_counter()
        with open("data/%s.in" % name, "rb") as fi, open("_work/%s.actual" % name, "wb") as fo:
            subprocess.run([PY, "A.py"], stdin=fi, stdout=fo, check=True)
        times.append(time.perf_counter() - t)
    makespan = open("_work/%s.actual" % name).readline().strip()
    print("%-12s median %.4f s  min %.4f  max %.4f  makespan %s"
          % (name, statistics.median(times), min(times), max(times), makespan))


run("A-practice")
run("A-scale")
