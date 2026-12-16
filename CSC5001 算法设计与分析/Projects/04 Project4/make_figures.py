import random

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

import A

INK = '#1F2A44'
BLUE = '#2F5D8A'
GREY = '#94A7BF'
RED = '#A8443A'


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


def list_schedule(w, m, k):
    plan = [0] * (k + 1)
    load = [0] * (m + 1)
    for b in range(1, k + 1):
        c = min(range(1, m + 1), key=lambda d: (load[d], d))
        plan[b] = c
        load[c] += w[b]
    return max(load[1:])


def collect(rng, k, m, n):
    gaps = {'list': [], 'lpt': [], 'ref': []}
    opt_hit = {'lpt': 0, 'ref': 0}
    for _ in range(n):
        w = [0] + [rng.randint(1, 100) for _ in range(k)]
        opt = exact(w, m, k)
        gaps['list'].append(100.0 * (list_schedule(w, m, k) / opt - 1))
        pa, la = A.assign(w, m, k)
        pb, lb = A.improve(w, m, k, list(pa), list(la))
        gaps['lpt'].append(100.0 * (max(la[1:]) / opt - 1))
        gaps['ref'].append(100.0 * (max(lb[1:]) / opt - 1))
        opt_hit['lpt'] += max(la[1:]) == opt
        opt_hit['ref'] += max(lb[1:]) == opt
    return gaps, opt_hit


def main():
    rng = random.Random(23)
    gaps, _ = collect(rng, 10, 3, 400)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.0, 6.6), gridspec_kw={'height_ratios': [1, 1]})

    grid_x = np.linspace(0, 22, 441)
    for key, color, label in (('list', GREY, 'list scheduling'), ('lpt', BLUE, 'LPT'),
                              ('ref', INK, 'LPT + refinement')):
        arr = np.array(gaps[key])
        share = [(arr > x).mean() for x in grid_x]
        ax1.plot(grid_x, share, color=color, linewidth=1.8, label=label)
        ax1.fill_between(grid_x, 0, share, color=color, alpha=0.12)
    ax1.set_xlim(0, 22)
    ax1.set_ylim(0, 1.0)
    ax1.set_xlabel('gap to the optimum, x (%)')
    ax1.set_ylabel('share with gap > x')
    ax1.set_title('k = 10, m = 3, 400 random instances', fontsize=10, color=INK)
    ax1.legend(frameon=False, fontsize=9)
    ax1.grid(alpha=0.25, linewidth=0.6)
    for side in ('top', 'right'):
        ax1.spines[side].set_visible(False)

    grid = [(8, 2), (8, 3), (10, 2), (10, 3), (10, 5), (12, 3), (12, 5)]
    shares = []
    for k, m in grid:
        _, hit = collect(rng, k, m, 120)
        shares.append((hit['lpt'] / 120, hit['ref'] / 120))
    labels = ['%d/%d' % g for g in grid]
    xpos = np.arange(len(grid))
    w = 0.38
    ax2.bar(xpos - w / 2, [s[0] for s in shares], w, color=BLUE, label='LPT')
    ax2.bar(xpos + w / 2, [s[1] for s in shares], w, color=INK, label='LPT + refinement')
    ax2.set_xticks(xpos)
    ax2.set_xticklabels(labels, fontsize=9)
    ax2.set_xlabel('k / m')
    ax2.set_ylabel('share solved optimally')
    ax2.set_ylim(0, 1.05)
    ax2.set_title('how often the optimum is reached', fontsize=10, color=INK)
    ax2.legend(frameon=False, fontsize=9, loc='upper left', ncol=2)
    ax2.grid(axis='y', alpha=0.25, linewidth=0.6)
    for side in ('top', 'right'):
        ax2.spines[side].set_visible(False)

    fig.tight_layout(h_pad=1.8)
    fig.savefig('figures/gap.png', dpi=200)
    print('wrote figures/gap.png')


if __name__ == '__main__':
    main()
