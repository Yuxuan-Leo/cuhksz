"""Price every method on every session and print a table.

    python run.py

For each session and method it prints the cost in basis points, whether the plan is
legal, how long the method took, and the memory it needed.  Methods you have not
written yet are reported as not implemented, so the script always runs to the end.

The time is measured with the memory tracer off, so that tracing does not inflate
it, and a method that finishes in under 50 ms is repeated, because one run of a
fast method is mostly timer noise.  The memory comes from a second run with the
tracer on, so a slow planner is run twice.
"""
import time
import tracemalloc

from baselines import twap, load_at_cap, best_capped_even, best_vwap
from cost import SESSIONS, constants, legal, load, objective
from solver import plan

# name, function, does it take the cost coefficients?
METHODS = [('TWAP', twap, False),
           ('load-at-cap', load_at_cap, False),
           ('capped-even', best_capped_even, True),
           ('VWAP', best_vwap, True),
           ('your planner', plan, False)]

FAST = 0.05          # repeat a method that finishes faster than this


def run_one(fn, takes_c, sess, sc, c):
    """Return (plan, seconds, peak KB)."""
    call = (lambda: fn(sess, sc, c)) if takes_c else (lambda: fn(sess, sc))
    t0 = time.perf_counter()
    x = call()
    seconds = time.perf_counter() - t0
    for _ in range(2):                      # up to three runs for a fast method
        if seconds >= FAST:
            break
        t0 = time.perf_counter()
        call()
        seconds = min(seconds, time.perf_counter() - t0)
    tracemalloc.start()
    try:
        call()
        peak = tracemalloc.get_traced_memory()[1] / 1e3
    finally:
        tracemalloc.stop()
    return x, seconds, peak


def main():
    head = '%-11s %-14s %10s %6s %9s %8s' % (
        'session', 'method', 'cost bps', 'legal', 'seconds', 'peak KB')
    print(head)
    print('-' * len(head))
    for sid in SESSIONS:
        sess, sc = load(sid)
        c = constants(sess, sc)
        for name, fn, takes_c in METHODS:
            try:
                x, seconds, peak = run_one(fn, takes_c, sess, sc, c)
            except NotImplementedError as exc:
                print('%-11s %-14s %10s' % (sid, name, 'not implemented: %s' % exc))
                continue
            except Exception as exc:                       # noqa: BLE001
                print('%-11s %-14s %10s   %s: %s'
                      % (sid, name, 'error', type(exc).__name__, exc))
                continue
            ok, why = legal(x, sess, sc)
            cost = objective(x, c, sess['n']) if ok else float('nan')
            print('%-11s %-14s %10.4f %6s %9.6f %8.1f   %s'
                  % (sid, name, cost, 'yes' if ok else 'NO', seconds, peak, why))
        print('-' * len(head))
    print('seconds: the best of up to three runs, with the memory tracer off.')
    print('peak KB: the Python objects the method allocates, in a second traced run.')


if __name__ == '__main__':
    main()
