"""The cost model.  Complete.  You do not need to change this file.

A plan is a list of T integers, x[t], the number of lots sold in minute t.
Its cost is in basis points of the value of the order at the arrival price; the
four terms are described in Section 3 of the brief.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')

SESSIONS = ['w_typical', 'w_liquid', 'w_thin', 'w_alpha', 'w_halted']


def load(sid):
    """Return (sess, sc) for one session.

    sess holds the fixed parameters of the session; sc holds its per-minute
    arrays, each of length T: volume, cap, sigma and A.
    """
    with open(os.path.join(DATA, 'sessions.csv'), encoding='utf-8') as fh:
        table = {r['id']: r for r in csv.DictReader(fh)}
    r = table[sid]
    sess = dict(id=sid, T=int(r['T']), n=int(r['n']), unit=float(r['unit']),
                Q=float(r['Q']), P0=float(r['P0']), rho=float(r['rho']),
                eta=float(r['eta']), F=float(r['F']), lam=float(r['lam']),
                sigma_day=float(r['sigma_day']), blocked=r['blocked'],
                forecast=(r['forecast'] == 'yes'))
    sc = dict(volume=[], cap=[], sigma=[], A=[])
    with open(os.path.join(DATA, sid + '.csv'), encoding='utf-8') as fh:
        for row in csv.DictReader(fh):
            sc['volume'].append(float(row['volume']))
            sc['cap'].append(int(row['cap']))
            sc['sigma'].append(float(row['sigma']))
            sc['A'].append(float(row['A']))
    return sess, sc


def constants(sess, sc):
    """The four per-minute coefficients of the cost function."""
    unit, Q, P0, n = sess['unit'], sess['Q'], sess['P0'], sess['n']
    return dict(
        Kimp=[1e4 * sess['eta'] * unit ** 2 / (v * Q) for v in sc['volume']],
        Kfix=1e4 * sess['F'] / (Q * P0),
        Klin=[-1e4 * unit * a / Q for a in sc['A']],
        Kris=[1e4 * sess['lam'] * s ** 2 / n ** 2 for s in sc['sigma']])


def objective(x, c, n):
    """The cost of a plan, in basis points."""
    total = 0.0
    held = n
    for t, clip in enumerate(x):
        if clip:
            total += c['Kimp'][t] * clip * clip + c['Kfix']
        total += c['Klin'][t] * clip
        held -= clip
        total += c['Kris'][t] * held * held
    return total


def legal(x, sess, sc):
    """Check the three rules: length, total, and the per-minute limit.

    Returns (ok, why), where why explains a failure.
    """
    if x is None:
        return False, 'no plan'
    if len(x) != sess['T']:
        return False, 'wrong length'
    if sum(x) != sess['n']:
        return False, 'sells %d lots, not %d' % (sum(x), sess['n'])
    for t, clip in enumerate(x):
        if clip < 0:
            return False, 'negative clip in minute %d' % t
        if clip > sc['cap'][t]:
            return False, 'clip above the limit in minute %d' % t
    return True, ''
