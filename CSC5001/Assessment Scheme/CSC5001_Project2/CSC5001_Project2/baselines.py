"""The four standard methods.  Section 4 of the brief defines each of them.

Each method is complete except the one line marked TODO.  Replace that line with
an expression and the method is done; the loop, the capping and the fallback that
finishes the order at the limit are already written.

Until the line is replaced the placeholder makes the plan illegal, so
`python run.py` reports the method rather than printing a plausible wrong number.

Every function returns a list of T integers, x[t], the lots sold in minute t, or
None if the method cannot finish the order.
"""
from cost import legal, objective


def twap(sess, sc):
    """Sell the same clip in every minute, with the remainder over the first
    minutes, so that the clips sum to n.  Ignores the limit."""
    T, n = sess['T'], sess['n']
    x = [0] * T
    left = n
    for t in range(T):
        clip = left          # TODO: replace this line with an even split of what is left
        x[t] = clip
        left -= clip
    return x


def load_at_cap(sess, sc):
    """Sell as much as the limit allows, every minute, until the order is done."""
    T, n, cap = sess['T'], sess['n'], sc['cap']
    x = [0] * T
    left = n
    for t in range(T):
        clip = left          # TODO: replace this line with as much as cap[t] allows
        x[t] = clip
        left -= clip
        if left == 0:
            break
    return x


def capped_even(sess, sc, k):
    """Aim for n/k per minute over the first k minutes, never above the limit.

    If those k minutes cannot hold the order, keep selling at the limit in the
    following minutes until it is done, and return None only if even that leaves
    lots unsold.
    """
    T, n, cap = sess['T'], sess['n'], sc['cap']
    K = min(k, T)
    x = [0] * T
    left = n
    for t in range(K):
        if left == 0:
            break
        clip = left          # TODO: replace this line with an even split over the first k minutes
        x[t] = clip
        left -= clip
    for t in range(K, T):    # finish at the limit if needed
        if left == 0:
            break
        clip = min(cap[t], left)
        x[t] = clip
        left -= clip
    return x if left == 0 else None


def vwap(sess, sc, k):
    """In proportion to volume over the first k minutes, always capped.

    Minute t gets the share of what is still unsold that its volume bears to the
    total volume of minutes t to k-1.  Finish at the limit if that is not enough.
    """
    T, n, cap, vol = sess['T'], sess['n'], sc['cap'], sc['volume']
    K = min(k, T)
    x = [0] * T
    left = n
    for t in range(K):
        if left == 0:
            break
        clip = left          # TODO: replace this line with vol[t]'s share of t..k-1, capped
        x[t] = clip
        left -= clip
    for t in range(K, T):    # finish at the limit if needed
        if left == 0:
            break
        clip = min(cap[t], left)
        x[t] = clip
        left -= clip
    return x if left == 0 else None


def best_capped_even(sess, sc, c):
    """The capped-even plan over the choice of k with the lowest cost."""
    return _search(lambda k: capped_even(sess, sc, k), sess, sc, c)


def best_vwap(sess, sc, c):
    """The volume-weighted plan over the choice of k with the lowest cost."""
    return _search(lambda k: vwap(sess, sc, k), sess, sc, c)


def _search(make, sess, sc, c):
    """Try every k, keep the cheapest legal plan."""
    best, bx = float('inf'), None
    for k in range(1, sess['T'] + 1):
        x = make(k)
        if x is None:
            continue
        ok, _why = legal(x, sess, sc)
        if not ok:
            continue
        s = objective(x, c, sess['n'])
        if s < best:
            best, bx = s, x
    return bx
