import random
import time


class MinTree:
    def __init__(self, m):
        self.n = 1
        while self.n < m:
            self.n <<= 1
        self.t = [0] * (2 * self.n)
        self.size = m

    def build(self):
        for i in range(self.n - 1, 0, -1):
            self.t[i] = min(self.t[2 * i], self.t[2 * i + 1])

    def add(self, pos, val):
        i = pos + self.n
        self.t[i] += val
        i >>= 1
        while i:
            self.t[i] = min(self.t[2 * i], self.t[2 * i + 1])
            i >>= 1

    def first_le(self, limit):
        if self.t[1] > limit:
            return -1
        i = 1
        while i < self.n:
            i <<= 1
            if self.t[i] > limit:
                i += 1
        pos = i - self.n
        return pos if pos < self.size else -1


def ffd_feasible(w, k, m, cap):
    tree = MinTree(m)
    tree.build()
    loads = [0] * m
    plan = [0] * (k + 1)
    order = sorted(range(1, k + 1), key=lambda b: -w[b])
    for b in order:
        pos = tree.first_le(cap - w[b])
        if pos < 0:
            return None
        loads[pos] += w[b]
        tree.add(pos, w[b])
        plan[b] = pos + 1
    return plan


def ffd_best(w, k, m, upper, lower, budget=14):
    best = None
    lo, hi = lower, upper
    for _ in range(budget):
        if lo >= hi:
            break
        mid = (lo + hi) // 2
        plan = ffd_feasible(w, k, m, mid)
        if plan is None:
            lo = mid + 1
        else:
            best = (mid, plan)
            hi = mid
    return best


if __name__ == '__main__':
    import sys
    sys.path.insert(0, r'E:\temp\5问题\bb1\CSC5001\Project4')
    import A

    rng = random.Random(3)
    print('quality: exact optimum vs LPT+refine vs binary-FFD (k small)')
    for k, m in [(8, 2), (8, 3), (10, 2), (10, 3), (12, 3)]:
        n = 100
        agg = [0.0, 0.0, 0.0]
        for _ in range(n):
            w = [0] + [rng.randint(1, 100) for _ in range(k)]
            tot = sum(w)
            pa, la = A.assign(w, m, k)
            pb, lb = A.improve(w, m, k, list(pa), list(la))
            cur = max(lb[1:])
            res = ffd_best(w, k, m, cur - 1, max(max(w), -(-tot // m)))
            best = cur if res is None else min(cur, res[0])
            opt = exact_opt(w, m, k) if False else None
            agg[0] += 0
            agg[1] += max(lb[1:])
            agg[2] += best
        print('  k=%2d m=%d  LPT+refine %.1f   +FFD %.1f' % (k, m, agg[1] / n, agg[2] / n))

    print()
    print('time at scale')
    for k, m in [(1000, 40), (10000, 20), (50000, 500), (200000, 2000)]:
        w = [0] + [rng.randint(1, 1000) for _ in range(k)]
        t0 = time.perf_counter()
        pa, la = A.assign(w, m, k)
        pb, lb = A.improve(w, m, k, list(pa), list(la))
        t1 = time.perf_counter()
        res = ffd_best(w, k, m, max(lb[1:]) - 1, max(max(w), -(-sum(w) // m)))
        t2 = time.perf_counter()
        print('  k=%6d m=%4d  LPT+refine %6d (%.2fs)   FFD best %s (%.2fs)' % (
            k, m, max(lb[1:]), t1 - t0, res[0] if res else 'n/a', t2 - t1))
