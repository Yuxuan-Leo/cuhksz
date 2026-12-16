"""Your planner.  This is where your own design goes.

`plan(sess, sc)` returns a list of T integers, x[t], the lots sold in minute t,
and the plan must satisfy

    len(x) == sess['T'],   sum(x) == sess['n'],   0 <= x[t] <= sc['cap'][t].

`sess` holds the session parameters (T, n, unit, Q, P0, eta, F, lam, ...) and
`sc` the per-minute arrays (volume, cap, sigma, A); see cost.py.  Run

    python run.py

to price your plan on all five sessions, next to the four standard methods.
"""


def plan(sess, sc):
    """Return the lots to sell in each minute.

    TODO: your Dynamic Programming algorithm.
    """
    raise NotImplementedError('plan')
