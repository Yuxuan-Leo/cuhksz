import random
import sys
import time

sys.path.insert(0, r'E:\temp\5问题\bb1\CSC5001\Project4')
import A
from ffd import ffd_best


def exact(w, m, k):
    full = (1 << k) - 1
    sub = [0] * (1 << k)
    for mask in range(1, 1 << k):
        low = mask & -mask
        sub[mask] = sub[mask ^ low] + w[low.bit_length()]
    inf = float('inf')
    dp = [inf] * (1 << k)
    dp[0] = 0
    for _ in range(m):
        nd = dp[:]
        for mask in range(1 << k):
            cur = dp[mask]
            if cur == inf:
                continue
            rest = full ^ mask
            s = rest
            while s:
                v = max(cur, sub[s])
                if v < nd[mask | s]:
                    nd[mask | s] = v
                s = (s - 1) & rest
        dp = nd
    return dp[full]


rng = random.Random(31)
print('small instances: mean ratio to OPT')
for k, m in [(8, 3), (10, 3), (12, 5)]:
    n = 100
    s_ref = s_best = 0.0
    better = 0
    for _ in range(n):
        w = [0] + [rng.randint(1, 100) for _ in range(k)]
        opt = exact(w, m, k)
        pa, la = A.assign(w, m, k)
        pb, lb = A.improve(w, m, k, list(pa), list(la))
        cur = max(lb[1:])
        res = ffd_best(w, k, m, cur - 1, max(max(w), -(-sum(w) // m)))
        best = cur if res is None else min(cur, res[0])
        s_ref += cur / opt
        s_best += best / opt
        better += best < cur
    print('  k=%2d m=%d   refine %.4f   best(refine,FFD) %.4f   FFD won on %d/%d' % (
        k, m, s_ref / n, s_best / n, better, n))

print()
print('large instances: makespan and seconds')
for k, m in [(1000, 40), (50000, 500), (200000, 2000)]:
    w = [0] + [rng.randint(1, 1000) for _ in range(k)]
    t0 = time.perf_counter()
    pa, la = A.assign(w, m, k)
    pb, lb = A.improve(w, m, k, list(pa), list(la))
    t1 = time.perf_counter()
    res = ffd_best(w, k, m, max(lb[1:]) - 1, max(max(w), -(-sum(w) // m)))
    t2 = time.perf_counter()
    print('  k=%6d m=%4d  refine %6d (%.2fs)  FFD %s (%.2fs)' % (
        k, m, max(lb[1:]), t1 - t0, res[0] if res else 'no strict gain', t2 - t1))
