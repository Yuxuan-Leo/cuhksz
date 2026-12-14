import sys
import heapq


PASSES = 6
CANDIDATES = 4
SCAN = 48


def parse():
    data = sys.stdin.buffer.read().split()
    if not data:
        return None
    n, m, k = int(data[0]), int(data[1]), int(data[2])
    w = [0] * (k + 1)
    p = 3
    for b in range(1, k + 1):
        w[b] = int(data[p])
        p += 1
    for _ in range(n):
        b = int(data[p])
        t = int(data[p + 1])
        p += 2
        w[b] += t
    return m, k, w


def assign(w, m, k):
    order = sorted(range(1, k + 1), key=lambda b: -w[b])
    loads = [0] * (m + 1)
    plan = [0] * (k + 1)
    heap = [(0, c) for c in range(1, m + 1)]
    for b in order:
        load, c = heapq.heappop(heap)
        load += w[b]
        plan[b] = c
        loads[c] = load
        heapq.heappush(heap, (load, c))
    return plan, loads


def improve(w, m, k, plan, loads):
    jobs = [[] for _ in range(m + 1)]
    for b in range(1, k + 1):
        jobs[plan[b]].append(b)
    for _ in range(PASSES):
        top = max(loads[1:])
        crit = max(range(1, m + 1), key=lambda c: loads[c])
        pool = [(loads[c], c) for c in range(1, m + 1) if c != crit]
        heapq.heapify(pool)
        cand = []
        while pool and len(cand) < CANDIDATES:
            load, c = heapq.heappop(pool)
            if load == loads[c]:
                cand.append(c)
        if not cand:
            break
        moved = False
        for b in sorted(jobs[crit], key=lambda x: -w[x])[:SCAN]:
            if w[b] == 0:
                continue
            for c in cand:
                if loads[c] + w[b] < top:
                    jobs[crit].remove(b)
                    jobs[c].append(b)
                    plan[b] = c
                    loads[crit] -= w[b]
                    loads[c] += w[b]
                    moved = True
                    break
            if moved:
                break
            for c in cand:
                if loads[c] >= top:
                    continue
                for e in sorted(jobs[c], key=lambda x: -w[x])[:SCAN]:
                    if w[e] >= w[b]:
                        continue
                    if loads[crit] - w[b] + w[e] < top and loads[c] - w[e] + w[b] < top:
                        jobs[crit].remove(b)
                        jobs[c].remove(e)
                        jobs[crit].append(e)
                        jobs[c].append(b)
                        plan[b] = c
                        plan[e] = crit
                        loads[crit] += w[e] - w[b]
                        loads[c] += w[b] - w[e]
                        moved = True
                        break
                if moved:
                    break
            if moved:
                break
        if not moved:
            break
    return plan, loads


def solve():
    inst = parse()
    if inst is None:
        return
    m, k, w = inst
    plan, loads = assign(w, m, k)
    plan, loads = improve(w, m, k, plan, loads)
    out = [str(max(loads[1:])) + "\n", " ".join(str(plan[b]) for b in range(1, k + 1)) + "\n"]
    sys.stdout.write("".join(out))


solve()
