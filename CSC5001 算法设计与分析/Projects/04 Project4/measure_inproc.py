import statistics
import sys
import time

import A

FILES = ['data/A-practice.in', 'data/A-scale.in']


def solve_only(path):
    with open(path, 'rb') as fh:
        data = fh.read().split()
    times = []
    for _ in range(5):
        t0 = time.perf_counter()
        m, k, w = A.parse(data)
        plan, loads = A.assign(w, m, k)
        plan, loads = A.improve(w, m, k, plan, loads)
        times.append(time.perf_counter() - t0)
    return statistics.median(times), min(times), max(times)


if __name__ == '__main__':
    for f in FILES:
        med, lo, hi = solve_only(f)
        print('%-22s median %.5f s  min %.5f  max %.5f' % (f.split('/')[-1], med, lo, hi))
