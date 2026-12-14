import random
import sys
import time

import A


def make(k, m, high=100, seed=1):
    rng = random.Random(seed)
    return [0] + [rng.randint(1, high) for _ in range(k)]


def loads_of(plan, w, m):
    load = [0] * (m + 1)
    for b in range(1, len(w)):
        load[plan[b]] += w[b]
    return max(load[1:])


def list_schedule(w, m, k):
    plan = [0] * (k + 1)
    load = [0] * (m + 1)
    for b in range(1, k + 1):
        c = min(range(1, m + 1), key=lambda d: (load[d], d))
        plan[b] = c
        load[c] += w[b]
    return plan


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


def table_exact():
    rng = random.Random(11)
    print('k  m  n   list   LPT   +refine   optimal%')
    for k, m in [(8, 2), (8, 3), (10, 2), (10, 3), (10, 5), (12, 3), (12, 5)]:
        n = 200 if k <= 10 else 60
        acc = {'list': [], 'lpt': [], 'ref': []}
        for _ in range(n):
            w = [0] + [rng.randint(1, 100) for _ in range(k)]
            opt = exact(w, m, k)
            pl = list_schedule(w, m, k)
            pa, la = A.assign(w, m, k)
            pb, lb = A.improve(w, m, k, list(pa), list(la))
            acc['list'].append(loads_of(pl, w, m) / opt)
            acc['lpt'].append(max(la[1:]) / opt)
            acc['ref'].append(max(lb[1:]) / opt)
        opt_share = [sum(1 for x in acc[t] if abs(x - 1) < 1e-9) / n for t in ('list', 'lpt', 'ref')]
        print('%2d %2d %3d  %.4f %.4f %.4f   %.2f/%.2f/%.2f' % (
            k, m, n, sum(acc['list']) / n, sum(acc['lpt']) / n, sum(acc['ref']) / n,
            opt_share[0], opt_share[1], opt_share[2]))


def table_lower_bound():
    rng = random.Random(5)
    print()
    print('k      m   list   LPT   +refine   s(LPT)  s(refine)')
    for k, m in [(1000, 5), (1000, 40), (10000, 20), (50000, 500)]:
        w = [0] + [rng.randint(1, 1000) for _ in range(k)]
        base = sum(w) / m
        pl = list_schedule(w, m, k)
        t0 = time.perf_counter()
        pa, la = A.assign(w, m, k)
        t1 = time.perf_counter()
        pb, lb = A.improve(w, m, k, list(pa), list(la))
        t2 = time.perf_counter()
        print('%6d %4d  %.4f %.4f %.4f   %.3f   %.3f' % (
            k, m, loads_of(pl, w, m) / base, max(la[1:]) / base, max(lb[1:]) / base, t1 - t0, t2 - t1))


if __name__ == '__main__':
    table_exact()
    table_lower_bound()
