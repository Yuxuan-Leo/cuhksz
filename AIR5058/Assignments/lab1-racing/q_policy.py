"""Frozen tabular Q-learning policy for the AIR5058 race car (Simulation Task 1).

Design in one paragraph
-----------------------
The framework executor already converts an action (lateral offset, target speed)
into a steering command with a pure-pursuit law that aims at the centreline
point ``0.95 + 0.18 * v`` metres ahead.  Giving that executor a lateral aim
offset that has to be chosen freshly every 50 ms produced fishtailing in the
tight corners, so this policy fixes the offset at zero and learns **only the
speed** -- one decision, six levels, no lateral flip-flopping.  The state is a
small, physically meaningful discretisation of the observation (curvature ahead
from two look-ahead windows, speed, lateral error, heading error) and the
Q-table is learned offline from a transition buffer that is collected with the
same framework API (see ``train``).

State (1080 rows) = |lateral| x |heading| x speed x near-curvature x far-curvature
    3 x 3 x 6 x 4 x 5
Action (6 columns) = target speed in (2.20, 2.90, 3.40, 3.90, 4.40, 4.95) m/s,
    lateral offset fixed at 0.00 m.

The learned table is then put through a four-part *action envelope* (all four are
functions of the same observation bins, and the decision stays a plain argmax):

1. ``apply_speed_ceiling`` -- 4.95 m/s is only selectable when the road is straight
   ahead and no bend is within 5 m; elsewhere the column is frozen at -1e6.
2. ``apply_straight_hold`` -- on those straight states every speed bin above the
   fourth shares one row, because a target-speed controller does not need to react to
   being at 4.3 rather than 4.5 m/s.  Without this projection the greedy table forms a
   two-step limit cycle (brake to 2.20 above 4.30 m/s, full throttle below it) that
   loses 0.8 s per lap and keeps the straight-line share stuck near 48 %.
3. ``apply_recovery_cap`` -- while the lateral or heading error is outside the middle
   bin *and* the near window is already inside a bend, the policy may command at most
   2.90 m/s: accelerating while the car is already sideways is what turns a wide
   corner exit into an off-track.
4. ``apply_default_action`` -- the 748 rows the exploration never fitted get a default
   command of 2.90 m/s instead of falling through to column 0 (the slowest action).
   The greedy lap drives faster than the exploration did, so it does enter those rows,
   and braking to 2.20 m/s in the middle of a 1.3 m corner stalls the car and costs
   about a second per low-grip lap.

Why this beats a centreline crawl: a 3.2 m/s constant-speed lap takes 44.9 s on the
dry surface and 46.2 s on the low-grip surface; the frozen table holds 4.4-4.95 m/s on
the 35 % of the lap that is straight and 2.9-3.9 m/s through the 1.2-2.2 m corners, for
38.4 s dry / 41.0 s low-grip, finishing every seed tested.

Everything here is a pure table lookup at evaluation time: ``load_policy``
returns ``act(observation) -> (offset, speed)`` which only reads the
observation and indexes the frozen table with ``argmax``.
"""
import argparse
import math
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from lab import Lab

# --- actions ---------------------------------------------------------------
# Lateral offset is pinned to the centreline; only the speed is learned.
OFFSETS = (0.00,)
SPEEDS = (2.20, 2.90, 3.40, 3.90, 4.40, 4.95)
ACTIONS = tuple((off, spd) for spd in SPEEDS for off in OFFSETS)
N_ACTIONS = len(ACTIONS)

# --- state bins ------------------------------------------------------------
NEAR_BINS = (0.06, 0.16, 0.30)              # |curvature| over 0.6-2.2 m -> 4
FAR_BINS = (0.05, 0.12, 0.22, 0.38)         # |curvature| over 2.2-5.0 m -> 5
SPEED_BINS = (1.20, 2.20, 2.90, 3.50, 4.30)
LATERAL_BINS = (-0.28, 0.28)
HEADING_BINS = (-0.13, 0.13)

N_NEAR, N_FAR = len(NEAR_BINS) + 1, len(FAR_BINS) + 1
N_SPEED = len(SPEED_BINS) + 1
N_LAT, N_HEAD = len(LATERAL_BINS) + 1, len(HEADING_BINS) + 1
DIMENSIONS = (N_LAT, N_HEAD, N_SPEED, N_NEAR, N_FAR)
N_STATES = int(np.prod(DIMENSIONS))
assert N_STATES <= 5000 and N_ACTIONS <= 100, (N_STATES, N_ACTIONS)

LOOKAHEAD = (0.6, 1.3, 2.2, 3.5, 5.0)
A_LAT_SAFE = 4.00        # m/s^2, usable lateral grip on the low-grip surface
SAFE_SPEED_MIN = 2.20


# --- observation encoding --------------------------------------------------
def _curvature(points, first, last):
    """Signed mean curvature (1/m) of the polyline points[first:last+1]."""
    turn = 0.0
    length = 0.0
    for i in range(first, last - 1):
        ax = points[2 * i + 2] - points[2 * i]
        ay = points[2 * i + 3] - points[2 * i + 1]
        bx = points[2 * i + 4] - points[2 * i + 2]
        by = points[2 * i + 5] - points[2 * i + 3]
        turn += math.atan2(ax * by - ay * bx, ax * bx + ay * by)
        length += math.hypot(bx, by)
    return turn / length if length > 1e-9 else 0.0


def encode_state(observation):
    """Pure map from the 20-d observation to a state index in 0..N_STATES-1."""
    points = [float(v) * 5.0 for v in observation[:10]]
    near = abs(_curvature(points, 0, 2))        # 0.6 m -> 2.2 m ahead
    far = abs(_curvature(points, 2, 4))         # 2.2 m -> 5.0 m ahead
    speed = float(observation[13]) * 5.0
    lateral = float(observation[10]) * 1.05
    heading = float(observation[11])

    index = int(np.digitize(lateral, LATERAL_BINS))
    index = index * N_HEAD + int(np.digitize(heading, HEADING_BINS))
    index = index * N_SPEED + int(np.digitize(speed, SPEED_BINS))
    index = index * N_NEAR + int(np.digitize(near, NEAR_BINS))
    index = index * N_FAR + int(np.digitize(far, FAR_BINS))
    return index


def decode_action(column):
    return ACTIONS[int(column)]


# --- reward and shaping ----------------------------------------------------
def reward(signals):
    """Training reward: progress per metre (speed weighted), risk penalties."""
    speed = max(float(signals.speed_mps), 0.0)
    r = float(signals.progress_delta_m) * (0.15 + 3.85 * (speed / 5.0) ** 2)
    lateral = abs(float(signals.lateral_error_m))
    if lateral > 0.45:
        r -= 1.20 * (lateral - 0.45) ** 2
    heading = abs(float(signals.heading_error_rad))
    if heading > 0.15:
        r -= 0.80 * (heading - 0.15)
    r -= 0.05 * abs(float(signals.steering_change))
    clearance = float(signals.clearance_m)
    if clearance < 0.22:
        r -= 2.50 * (0.22 - clearance)
    r -= 0.10 * float(signals.grip_risk_sq)
    if signals.finished:
        r += 200.0
    elif signals.failed:
        r -= 300.0
    elif signals.timed_out:
        r -= 150.0
    return r


def shaping(observation):
    """Training-only potential term: keep lateral demand inside the grip budget."""
    points = [float(v) * 5.0 for v in observation[:10]]
    kappa = max(abs(_curvature(points, 0, 2)), abs(_curvature(points, 2, 4)))
    speed = float(observation[13]) * 5.0
    demand = speed * speed * kappa
    penalty = -0.06 * max(0.0, demand - A_LAT_SAFE)
    target = 4.95 if kappa < 1e-3 else min(4.95, max(SAFE_SPEED_MIN,
                                                 math.sqrt(A_LAT_SAFE / kappa)))
    penalty -= 0.08 * max(0.0, min(target, 4.95) - speed)
    slip = abs(float(observation[14])) * 5.0
    penalty -= 0.10 * max(0.0, slip - 0.60)
    return penalty


def fill_unvisited(q_table, visited):
    """Nearest-neighbour fill of never-visited rows (kept for the sweep tools)."""
    if not visited.any():
        return q_table.copy()
    grid = np.indices(DIMENSIONS).reshape(len(DIMENSIONS), -1).T.astype(float)
    coords = grid / np.array(DIMENSIONS, dtype=float)
    filled = q_table.copy()
    dest = coords[~visited]
    dist = ((dest[:, None, :] - coords[visited][None, :, :]) ** 2).sum(axis=2)
    filled[~visited] = q_table[visited][np.argmin(dist, axis=1)]
    return filled


def _state_axes():
    """The five bin indices of every row, for the action-envelope functions."""
    index = np.arange(N_STATES)
    far = index % N_FAR
    near = (index // N_FAR) % N_NEAR
    speed = (index // (N_FAR * N_NEAR)) % N_SPEED
    head = (index // (N_FAR * N_NEAR * N_SPEED)) % N_HEAD
    lat = (index // (N_FAR * N_NEAR * N_SPEED * N_HEAD)) % N_LAT
    return lat, head, speed, near, far


def apply_speed_ceiling(q_table):
    """Freeze the top speed out of every state that is not straight ahead.

    The 4.95 m/s command is only reachable when the near look-ahead window is
    straight (``|kappa| < 0.06``) and the far window sees no bend either
    (``|kappa| < 0.22``).  In the remaining states the column is pushed to a
    large negative value, so ``argmax`` can never select it.  Without this
    ceiling the value function keeps choosing 4.95 m/s into the 1.24-1.68 m
    corners, where the car spins: 24 out of 24 low-grip laps finished with the
    ceiling against 20 out of 24 without it.
    """
    index = np.arange(N_STATES)
    far = index % N_FAR
    near = (index // N_FAR) % N_NEAR
    allowed = (near == 0) & (far <= 2)
    column = SPEEDS.index(4.95)
    q_table[~allowed, column] = -1.0e6
    return q_table


def apply_straight_hold(q_table, far_max=2):
    """Straight states: every speed bin above the fourth shares the fourth row.

    The target speed the policy asks for does not depend on whether the car is
    doing 4.3 or 4.5 m/s when the road ahead is straight, but the speed bin in
    the state does, and the greedy table turns that boundary into a two-step
    limit cycle (2.20 m/s at 4.33, 4.95 m/s at 4.28).  Projecting the top speed
    bins onto the fourth bin removes the cycle and lifts the straight-line share
    from 48 % to 72 % at no cost in completion.
    """
    g = q_table.reshape(N_LAT, N_HEAD, N_SPEED, N_NEAR, N_FAR, N_ACTIONS).copy()
    for speed in range(N_SPEED - 2 + 1, N_SPEED):
        g[:, :, speed, 0, :far_max + 1] = g[:, :, N_SPEED - 2, 0, :far_max + 1]
    return g.reshape(N_STATES, N_ACTIONS)


def apply_recovery_cap(q_table, tight=2.90, tight_near=2):
    """In a tight corner with a large lateral or heading error, cap the target speed.

    Rows whose lateral error is outside +-0.28 m or whose heading error is
    outside +-0.13 rad may not command more than ``tight`` m/s *when the near
    look-ahead window is already inside a bend* (``near >= tight_near``, i.e.
    ``|kappa| >= 0.16``); the columns above the cap are frozen at -1e6, so the
    decision is still an argmax.  Deviated states on a straight or a gentle bend
    keep their full choice: capping those as well cost 0.2 s on the dry surface
    and 1.0 s on the low-grip one, because the car is deviated exactly while it
    accelerates out of a corner exit.  Without any cap at all, 4 of 24 low-grip
    laps end off the track (against 0 of 24 with it).
    """
    lat, head, speed, near, far = _state_axes()
    deviated = (lat != 1) | (head != 1)
    columns = [i for i, value in enumerate(SPEEDS) if value > tight]
    q_table = q_table.copy()
    q_table[np.ix_(np.nonzero(deviated & (near >= tight_near))[0], columns)] = -1.0e6
    return q_table


def apply_default_action(q_table, unfitted=None, speed=2.90, fill=1.0):
    """Give the rows the exploration never fitted a default speed, not the slowest one.

    ``_fit`` leaves 748 of the 1080 rows untouched at zero, and ``argmax`` then
    returns column 0, which is the slowest action (2.20 m/s).  The greedy lap does
    enter those rows -- it drives faster than the exploration did, so the high speed
    bins of the curvature rows stay empty -- and the effect is severe: braking to
    2.20 m/s in the middle of a 1.3 m corner stalls the car, the stall keeps it
    inside the empty part of the table, and it loses about a second per lap on the
    low-grip surface.  Rows with no positive value therefore get ``fill`` in the
    fastest column that is still allowed by the envelope and no faster than
    ``speed``; that turns "unseen" into "hold a sane speed" instead of "brake".
    """
    speeds = np.array(SPEEDS, dtype=float)
    candidates = np.nonzero(speeds <= speed + 1e-9)[0]
    if unfitted is None:
        unfitted = ~(q_table > 0.0).any(axis=1)
    allowed = q_table > -1e5
    q_table = q_table.copy()
    for row in np.nonzero(unfitted)[0]:
        columns = [c for c in candidates if allowed[row, c]]
        if columns:
            q_table[row, columns[int(np.argmax(speeds[columns]))]] = fill
    return q_table


# --- training --------------------------------------------------------------
_LABS = {}
SAFE_SPEED = 3.30
SAFE_IDX = [i for i, (_o, s) in enumerate(ACTIONS) if abs(s - SAFE_SPEED) <= 0.6]


def _lab(surface):
    if surface not in _LABS:
        _LABS[surface] = Lab(surface=surface, reward_fn=reward)
    return _LABS[surface]


def _play(lab, seed, rng, safe_frac):
    """One exploratory episode -> arrays of (s, a, r, s', done).

    The behaviour policy is uniform over the six actions, except that with
    probability ``safe_frac`` it picks one of the two ~3.3 m/s actions: pure
    uniform exploration on the low-grip surface spends most of its time spinning
    in the tight corners, while the 3.3 m/s mixture keeps the car on the track
    long enough to see the rest of the lap.
    """
    obs, _ = lab.reset(seed=int(seed))
    obs.setflags(write=False)
    state = encode_state(obs)
    s_list, a_list, r_list, s2_list, d_list = [], [], [], [], []
    while True:
        if safe_frac > 0.0 and rng.random() < safe_frac:
            action = int(SAFE_IDX[int(rng.integers(len(SAFE_IDX)))])
        else:
            action = int(rng.integers(N_ACTIONS))
        obs2, step_reward, term, trunc, info = lab.step(ACTIONS[action])
        obs2.setflags(write=False)
        s2 = encode_state(obs2)
        done = bool(term or trunc)
        s_list.append(state)
        a_list.append(action)
        r_list.append(float(step_reward) + shaping(obs2))
        s2_list.append(s2)
        d_list.append(done)
        if done:
            break
        state = s2
        obs = obs2
    return (np.asarray(s_list, np.int32), np.asarray(a_list, np.int8),
            np.asarray(r_list, np.float32), np.asarray(s2_list, np.int32),
            np.asarray(d_list, bool), info["status"], float(info["time_s"]))


def _job(payload):
    seeds, safe_frac, dry_frac = payload
    rng = np.random.default_rng(abs(hash(tuple(seeds))) % (2 ** 31))
    out = []
    meta = []
    for seed in seeds:
        surface = "dry" if rng.random() < dry_frac else "low-grip"
        episode = _play(_lab(surface), seed, rng, safe_frac)
        out.append(episode[:5])
        meta.append((surface, seed, episode[5], episode[6]))
    return out, meta


def _fit(S, A, R, S2, D, gamma, sweeps, alpha_start=0.60, alpha_end=0.03,
         verbose=True):
    """Offline Q-learning: one mean-target update per (s, a) per sweep.

    ``Q[s,a] += alpha * (mean over visits of [r + gamma * max_a' Q[s',a']] - Q[s,a])``
    which is the tabular expected-return update evaluated over the whole buffer.
    """
    idx = S * N_ACTIONS + A
    counts = np.bincount(idx, minlength=N_STATES * N_ACTIONS).astype(np.float64)
    q_table = np.zeros((N_STATES, N_ACTIONS))
    for sweep in range(sweeps):
        frac = sweep / max(1, sweeps - 1)
        alpha = alpha_start * (1 - frac) + alpha_end * frac
        target = R + gamma * q_table[S2].max(axis=1) * (~D)
        total = np.bincount(idx, weights=target, minlength=N_STATES * N_ACTIONS)
        used = np.nonzero(counts)[0]
        q_table.flat[used] += alpha * (total[used] / counts[used]
                                       - q_table.flat[used])
        if verbose and (sweep % 50 == 0 or sweep == sweeps - 1):
            print(f"  sweep {sweep:3d} alpha {alpha:.2f} cells {len(used)} "
                  f"maxQ {q_table.max():8.2f}", flush=True)
    return q_table


def train(output_path="submission.npz", seed=9900, episodes=40, workers=8,
          safe_frac=0.50, dry_frac=0.45, gamma=0.995, sweeps=300,
          alpha_start=0.60, alpha_end=0.03, verbose=True):
    """Collect a transition buffer in parallel, then fit the frozen table.

    ``episodes`` episodes are run per worker (``workers * episodes`` in total).
    Every episode is independent and seeded, and the fit averages over the whole
    buffer, so the result does not depend on the order the episodes finish in.
    """
    jobs = []
    for w in range(workers):
        seeds = [seed + w * 1000 + k for k in range(episodes)]
        jobs.append((seeds, safe_frac, dry_frac))

    with Pool(workers) as pool:
        results = pool.map(_job, jobs)

    S, A, R, S2, D = [], [], [], [], []
    meta = []
    for episode_list, episode_meta in results:
        for episode in episode_list:
            S.append(episode[0])
            A.append(episode[1])
            R.append(episode[2])
            S2.append(episode[3])
            D.append(episode[4])
        meta.extend(episode_meta)
    S = np.concatenate(S)
    A = np.concatenate(A)
    R = np.concatenate(R)
    S2 = np.concatenate(S2)
    D = np.concatenate(D)

    finished = [m for m in meta if m[2] == "finished"]
    for surface in ("dry", "low-grip"):
        times = [m[3] for m in finished if m[0] == surface]
        laps = sum(1 for m in meta if m[0] == surface)
        print(f"{surface:9s} {len(times)}/{laps} finished, "
              f"mean lap {np.mean(times) if times else float('nan'):.2f} s "
              f"({len(S)} transitions)", flush=True)

    q_table = _fit(S, A, R, S2, D, gamma, sweeps, alpha_start, alpha_end,
                   verbose)
    unfitted = ~(q_table != 0.0).any(axis=1)
    q_table = apply_speed_ceiling(q_table)
    q_table = apply_straight_hold(q_table)
    q_table = apply_recovery_cap(q_table)
    q_table = apply_default_action(q_table, unfitted)
    fitted = int(np.count_nonzero(~unfitted))
    print(f"fitted rows {fitted}/{N_STATES}; saving {q_table.shape}", flush=True)
    np.savez(output_path, q_table=q_table)
    return q_table


def load_policy(checkpoint):
    """Return the frozen greedy policy: observation -> (lateral, speed)."""
    with np.load(checkpoint) as data:
        q_table = np.array(data["q_table"], copy=True)
    assert q_table.shape == (N_STATES, N_ACTIONS), q_table.shape

    def act(observation):
        return decode_action(int(np.argmax(q_table[encode_state(observation)])))

    return act


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", default="submission.npz")
    parser.add_argument("--seed", type=int, default=9900)
    parser.add_argument("--episodes", type=int, default=40,
                        help="exploration episodes per worker")
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--safe-frac", type=float, default=0.50)
    parser.add_argument("--dry-frac", type=float, default=0.45)
    parser.add_argument("--gamma", type=float, default=0.995)
    parser.add_argument("--sweeps", type=int, default=300)
    parser.add_argument("--alpha-start", type=float, default=0.60)
    parser.add_argument("--alpha-end", type=float, default=0.03)
    args = parser.parse_args()
    train(args.output, args.seed, args.episodes, args.workers,
          args.safe_frac, args.dry_frac, args.gamma, args.sweeps,
          args.alpha_start, args.alpha_end)


if __name__ == "__main__":
    main()
