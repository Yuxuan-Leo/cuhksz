import heapq, random, time

def read_instance(path):
    data = open(path, 'rb').read().split()
    it = iter(data)
    n = int(next(it)); m = int(next(it)); k = int(next(it))
    w = [0] * (k + 1)
    for b in range(1, k + 1):
        w[b] = int(next(it))
    for _ in range(n):
        b = int(next(it)); t = int(next(it))
        w[b] += t
    return n, m, k, w


def lpt(m, k, w):
    order = sorted(range(1, k + 1), key=lambda b: -w[b])
    loads = [0] * (m + 1)
    assign = [0] * (k + 1)
    heap = [(0, c) for c in range(1, m + 1)]
    for b in order:
        load, c = heapq.heappop(heap)
        assign[b] = c
        load += w[b]
        loads[c] = load
        heapq.heappush(heap, (load, c))
    return assign, loads


def refine(m, k, w, assign, loads, passes=8, budget=200000):
    """move the heaviest job off the critical courier; restart while it helps"""
    jobs = [[] for _ in range(m + 1)]
    for b in range(1, k + 1):
        jobs[assign[b]].append(b)
    work = 0
    for _ in range(passes):
        mx = max(loads[1:])
        crit = [c for c in range(1, m + 1) if loads[c] == mx]
        if not crit:
            break
        improved = False
        for c in crit:
            js = sorted(jobs[c], key=lambda b: -w[b])
            for b in js[:64]:
                if w[b] == 0:
                    continue
                tgt = min(range(1, m + 1), key=lambda d: loads[d] if d != c else 10 ** 18)
                work += 1
                if loads[tgt] + w[b] < mx:
                    jobs[c].remove(b)
                    jobs[tgt].append(b)
                    assign[b] = tgt
                    loads[c] -= w[b]
                    loads[tgt] += w[b]
                    improved = True
                    break
            if improved:
                break
            if work > budget:
                return assign, loads, work
        if not improved:
            break
    return assign, loads, work


def exact(m, k, w):
    """DP over subsets; k small"""
    INF = 10 ** 18
    full = (1 << k) - 1
    sub = [0] * (1 << k)
    for mask in range(1, 1 << k):
        low = mask & -mask
        b = low.bit_length()
        sub[mask] = sub[mask ^ low] + w[b]
    dp = [INF] * (1 << k)
    dp[0] = 0
    for _ in range(m):
        nd = dp[:]
        for mask in range(1 << k):
            if dp[mask] == INF:
                continue
            rest = full ^ mask
            s = rest
            while s:
                v = max(dp[mask], sub[s])
                if v < nd[mask | s]:
                    nd[mask | s] = v
                s = (s - 1) & rest
        dp = nd
    return dp[full]


def naive(m, k, w):
    loads = [0] * (m + 1)
    assign = [0] * (k + 1)
    for b in range(1, k + 1):
        c = min(range(1, m + 1), key=lambda d: (loads[d], d))
        assign[b] = c
        loads[c] += w[b]
    return assign, loads


if __name__ == '__main__':
    for name in ['data/A-sample-1.in', 'data/A-sample-2.in', 'data/A-practice.in']:
        n, m, k, w = read_instance(name)
        a1, l1 = lpt(m, k, w)
        a2, l2, wk = refine(m, k, w, a1[:], l1[:])
        print(name, 'LPT', max(l1[1:]), 'refined', max(l2[1:]), 'work', wk)

    random.seed(7)
    stats = {'naive': [], 'lpt': [], 'ref': []}
    for _ in range(60):
        k = random.randint(6, 10); m = random.randint(2, 4)
        w = [0] + [random.randint(1, 50) for _ in range(k)]
        opt = exact(m, k, w)
        _, ln = naive(m, k, w)
        a1, l1 = lpt(m, k, w)
        a2, l2, _ = refine(m, k, w, a1[:], l1[:])
        stats['naive'].append(max(ln[1:]) / opt)
        stats['lpt'].append(max(l1[1:]) / opt)
        stats['ref'].append(max(l2[1:]) / opt)
    for key, v in stats.items():
        print(key, 'mean %.4f' % (sum(v) / len(v)), 'max %.4f' % max(v))
