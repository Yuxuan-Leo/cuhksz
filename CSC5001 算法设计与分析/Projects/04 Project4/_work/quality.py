import itertools
import random
import time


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
    INF = float('inf')
    dp = [INF] * (1 << k)
    dp[0] = 0
    for _ in range(m):
        nd = dp[:]
        for mask in range(1 << k):
            cur = dp[mask]
            if cur == INF:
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


def main():
    import A

    random.seed(11)
    grid = [(8, 2), (8, 3), (10, 2), (10, 3), (10, 5), (12, 3), (12, 5)]
    print('k  m  instances  list   LPT    +refine   optimal-share(list/LPT/refine)')
    for k, m in grid:
        n = 200 if k <= 10 else 60
        agg = {'list': [], 'lpt': [], 'ref': []}
        for _ in range(n):
            w = [0] + [random.randint(1, 100) for _ in range(k)]
            opt = exact(w, m, k)
            pl = list_schedule(w, m, k)
            pa, la = A.assign(w, m, k)
            pb, lb = A.improve(w, m, k, [x for x in pa], [x for x in la])
            agg['list'].append(loads_of(pl, w, m) / opt)
            agg['lpt'].append(max(la[1:]) / opt)
            agg['ref'].append(max(lb[1:]) / opt)
        share = ['%.2f' % (sum(1 for x in agg[t] if abs(x - 1) < 1e-9) / n) for t in ('list', 'lpt', 'ref')]
        print('%2d %2d %9d  %.4f %.4f %.4f   %s' % (
            k, m, n,
            sum(agg['list']) / n, sum(agg['lpt']) / n, sum(agg['ref']) / n,
            ' / '.join(share)))

    print()
    print('larger instances, gap to the W/m lower bound')
    print('   k      m   list     LPT    +refine   seconds(LPT/refine)')
    for k, m in [(1000, 5), (1000, 40), (10000, 20), (50000, 500)]:
        w = [0] + [random.randint(1, 1000) for _ in range(k)]
        base = sum(w) / m
        pl = list_schedule(w, m, k)
        t0 = time.perf_counter()
        pa, la = A.assign(w, m, k)
        t1 = time.perf_counter()
        pb, lb = A.improve(w, m, k, [x for x in pa], [x for x in la])
        t2 = time.perf_counter()
        print('%6d %6d  %.4f  %.4f  %.4f    %.3f / %.3f' % (
            k, m, loads_of(pl, w, m) / base, max(la[1:]) / base, max(lb[1:]) / base, t1 - t0, t2 - t1))


main()
