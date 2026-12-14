import heapq, random, time
from proto import read_instance, lpt, exact, naive


def refine2(m, k, w, assign, loads, passes=6, jobcap=48):
    jobs = [[] for _ in range(m + 1)]
    for b in range(1, k + 1):
        jobs[assign[b]].append(b)
    work = 0
    for _ in range(passes):
        mx = max(loads[1:])
        crit = [c for c in range(1, m + 1) if loads[c] == mx]
        if not crit:
            break
        done = False
        for c in crit:
            heavy = sorted((b for b in jobs[c] if w[b] > 0), key=lambda b: -w[b])[:jobcap]
            for b in heavy:
                for d in sorted(range(1, m + 1), key=lambda x: loads[x]):
                    if d == c:
                        continue
                    work += 1
                    if loads[d] + w[b] < mx:
                        jobs[c].remove(b); jobs[d].append(b)
                        assign[b] = d
                        loads[c] -= w[b]; loads[d] += w[b]
                        done = True
                        break
                if done:
                    break
                for d in sorted(range(1, m + 1), key=lambda x: loads[x]):
                    if d == c:
                        continue
                    if loads[d] >= mx:
                        continue
                    for e in sorted((x for x in jobs[d] if w[x] < w[b]), key=lambda x: -w[x])[:jobcap]:
                        work += 1
                        if loads[c] - w[b] + w[e] < mx and loads[d] - w[e] + w[b] < mx:
                            jobs[c].remove(b); jobs[d].remove(e)
                            jobs[c].append(e); jobs[d].append(b)
                            assign[b], assign[e] = d, c
                            loads[c] += w[e] - w[b]
                            loads[d] += w[b] - w[e]
                            done = True
                            break
                    if done:
                        break
                if done:
                    break
            if done:
                break
        if not done:
            break
    return assign, loads, work


if __name__ == '__main__':
    for name in ['data/A-sample-1.in', 'data/A-sample-2.in', 'data/A-practice.in', 'data/A-scale.in']:
        n, m, k, w = read_instance(name)
        a1, l1 = lpt(m, k, w)
        t0 = time.perf_counter()
        a2, l2, wk = refine2(m, k, w, a1[:], l1[:])
        dt = time.perf_counter() - t0
        print('%-22s LPT %6d  refined %6d  work %5d  %.2fs' % (name.split('/')[-1], max(l1[1:]), max(l2[1:]), wk, dt))

    random.seed(7)
    res = {'lpt': [], 'ref': []}
    t0 = time.perf_counter()
    for _ in range(120):
        k = random.randint(6, 11); m = random.randint(2, 5)
        w = [0] + [random.randint(1, 60) for _ in range(k)]
        opt = exact(m, k, w)
        a1, l1 = lpt(m, k, w)
        a2, l2, _ = refine2(m, k, w, a1[:], l1[:])
        res['lpt'].append(max(l1[1:]) / opt)
        res['ref'].append(max(l2[1:]) / opt)
    for key, v in res.items():
        print('%-4s mean %.4f  worst %.4f  max-gap-instances %d' % (key, sum(v) / len(v), max(v), sum(1 for x in v if x > 1.0000001)))
    print('elapsed %.1fs' % (time.perf_counter() - t0))
