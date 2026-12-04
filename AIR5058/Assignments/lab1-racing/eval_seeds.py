"""Multi-seed evaluation of a frozen Q table on both surfaces.

For every surface it drives the greedy policy on seeds 1000..1000+N-1 with the
recording lab enabled and prints the four rubric quantities:

    completion  : share of laps that cross the line (>= 95 % is the pass bar)
    lap time    : mean / best lap time in seconds
    straight    : share of straight samples with speed >= 4.25 m/s (70 % target)
    corner grip : mean effective inward grip on bend samples (50 % target)

    python eval_seeds.py submission.npz --seeds 10

Numbers are computed exactly like performance_plot.py: `Lab(record=True)` fills
the per-surface profile from the same 0.10 m grid, so the shares here match the
printed plots.
"""
import argparse
import pathlib
import sys

import numpy as np

from lab import SURFACES, Lab, InvalidAction
import q_policy


def run_lap(lab, seed, act):
    obs, _ = lab.reset(seed)
    while True:
        obs.setflags(write=False)
        try:
            action = act(obs)
        except Exception as error:                      # noqa: BLE001
            return {"status": f"policy_error:{error}",
                    "time_s": float(lab._env.data.time)}
        try:
            obs, _, term, trunc, info = lab.step(action)
        except InvalidAction:
            return {"status": "invalid_action",
                    "time_s": float(lab._env.data.time)}
        if term or trunc:
            info = dict(info)
            info["profile"] = lab.performance()
            return info


def summarise(results):
    finished = [r for r in results if r["status"] == "finished"]
    times = [r["time_s"] for r in finished]
    straight_hits, straight_all, grips = 0, 0, []
    for result in results:
        profile = result.get("profile")
        if profile is None:
            continue
        speed = np.asarray([np.nan if v is None else v for v in profile["speed_mps"]],
                           dtype=float)
        straight = np.asarray(profile["straight"], dtype=bool)
        valid = np.isfinite(speed)
        straight_hits += int(np.sum(speed[valid & straight] >= 4.25))
        straight_all += int(np.sum(valid & straight))
        grips.extend(v for v in profile["effective_grip"] if v is not None)
    return {
        "finished": len(finished),
        "laps": len(results),
        "completion": len(finished) / max(1, len(results)),
        "time_mean": float(np.mean(times)) if times else float("nan"),
        "time_best": float(np.min(times)) if times else float("nan"),
        "straight_share": straight_hits / straight_all if straight_all else 0.0,
        "grip_mean": float(np.mean(grips)) if grips else 0.0,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("checkpoints", nargs="+", type=pathlib.Path)
    parser.add_argument("--seeds", type=int, default=10)
    parser.add_argument("--offset", type=int, default=0)
    args = parser.parse_args()

    seeds = list(range(1000 + args.offset, 1000 + args.offset + args.seeds))
    for checkpoint in args.checkpoints:
        act = q_policy.load_policy(checkpoint)
        print(f"=== {checkpoint.name} ===")
        for surface in SURFACES:
            lab = Lab(surface=surface, record=True)
            try:
                results = [run_lap(lab, seed, act) for seed in seeds]
            finally:
                lab.close()
            stats = summarise(results)
            print(f"  {surface:9s} finished {stats['finished']}/{stats['laps']}"
                  f"  time mean {stats['time_mean']:6.2f} s"
                  f" (best {stats['time_best']:6.2f})"
                  f"  straight>=4.25 {stats['straight_share']*100:5.1f}%"
                  f"  corner grip {stats['grip_mean']*100:5.1f}%")
            bad = [f"{seed}:{r['status']}@{r['time_s']:.1f}s"
                   for seed, r in zip(seeds, results) if r["status"] != "finished"]
            if bad:
                print("     failures: " + ", ".join(bad))


if __name__ == "__main__":
    main()
