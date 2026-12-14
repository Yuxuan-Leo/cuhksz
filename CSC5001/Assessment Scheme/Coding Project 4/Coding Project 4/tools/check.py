"""Local checker for CSC5001 Coding Project 4, Problem A (courier workload balancing).

It plays the role of the missing online judge: it verifies that your output is
(i) syntactically well formed, (ii) a feasible building -> courier assignment,
(iii) self-consistent (the printed makespan really is the maximum courier load),
and, when the optimum is known, (iv) within the promised 3/2 factor.

Usage
    python tools/check.py data/A-sample-1.in my-output.txt
    python tools/check.py data/A-sample-1.in my-output.txt --opt 7
    python tools/check.py my-own-test.in my-output.txt --opt 42

If --opt is omitted, the checker looks for a sibling file with the same base
name and the extension .out (as shipped for the supplied samples and the
practice instance).  Without an optimum it can only check feasibility.

Exit code 0 = accepted, 1 = rejected.
"""

import os
import sys


def read_instance(path):
    with open(path, "r", encoding="utf-8") as f:
        tok = f.read().split()
    n, m, k = int(tok[0]), int(tok[1]), int(tok[2])
    p = 3
    dock = [int(tok[p + b]) for b in range(k)]
    p += k
    parcels = []
    for _ in range(n):
        b = int(tok[p]) - 1
        t = int(tok[p + 1])
        p += 2
        parcels.append((b, t))
    w = list(dock)
    for b, t in parcels:
        w[b] += t
    return n, m, k, w


def read_output(path, k):
    with open(path, "r", encoding="utf-8") as f:
        tok = f.read().split()
    if len(tok) < 1 + k:
        raise ValueError("expected 1 + k = %d tokens (makespan + %d courier ids), got %d"
                         % (1 + k, k, len(tok)))
    makespan = int(tok[0])
    assign = [int(x) for x in tok[1:1 + k]]
    return makespan, assign


def find_opt(inst_path, explicit):
    if explicit is not None:
        return int(explicit)
    cand = os.path.splitext(inst_path)[0] + ".out"
    if os.path.exists(cand):
        with open(cand, "r", encoding="utf-8") as f:
            return int(f.read().split()[0])
    return None


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 1
    inst, outp = argv[1], argv[2]
    explicit = None
    if "--opt" in argv:
        explicit = argv[argv.index("--opt") + 1]

    n, m, k, w = read_instance(inst)
    try:
        makespan, assign = read_output(outp, k)
    except (ValueError, OSError) as e:
        print("REJECTED  output format: %s" % e)
        return 1

    bad = [b + 1 for b, c in enumerate(assign) if not (1 <= c <= m)]
    if bad:
        print("REJECTED  courier id out of range 1..%d at buildings %s"
              % (m, bad[:10]))
        return 1

    load = [0] * m
    for b, c in enumerate(assign):
        load[c - 1] += w[b]
    real = max(load) if load else 0
    busy = sum(1 for x in load if x > 0)
    total = sum(w)

    print("instance     %s   n=%d m=%d k=%d  total weight=%d" % (inst, n, m, k, total))
    print("schedule     %d courier(s) used, max load printed=%d, recomputed=%d"
          % (busy, makespan, real))
    if makespan != real:
        print("REJECTED  printed makespan %d != max courier load %d" % (makespan, real))
        return 1

    opt = find_opt(inst, explicit)
    if opt is None:
        print("feasibility  OK (no optimum available, 3/2 check skipped)")
        return 0
    limit = (3 * opt) // 2
    print("optimum      %d   acceptable makespan <= %d   ratio = %.3f"
          % (opt, limit, real / opt if opt else 1.0))
    if real < opt:
        print("REJECTED  your makespan is below the proven optimum: output is inconsistent")
        return 1
    if real > limit:
        print("REJECTED  makespan %d exceeds 3/2 * OPT = %d" % (real, limit))
        return 1
    print("ACCEPTED")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
