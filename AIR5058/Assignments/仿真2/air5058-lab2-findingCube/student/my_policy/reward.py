"""Reward design for Simulation 2: dig towards the hidden red cube with few, safe picks.

Design in one paragraph
-----------------------
The reference reward mostly pays for "a green cube disappeared", "the red cube
became visible" and "the red cube reached the tray".  This design keeps those
three events but makes *which* cube is worth removing and *what a failed pick
costs* explicit, because the hidden evaluation scores delivery, number of picks,
time, collisions and empty grasps:

1. a productive pick (a green cube really carried to a tray slot) earns a small
   base bonus; removing a cube of the current top layer pays considerably more,
   because a cube three or more layers deep can only be reached by peeling the
   heap layer by layer;

2. removing a buried cube while taller cubes stand next to it pays less: such
   picks need a side approach and end in a blocked pose or a collision more
   often than a pick from the exposed top, and collisions count against the
   hidden score;

3. the first time the hidden red cube becomes visible is the single most
   valuable information event of the episode, so it pays a large bonus;

4. once the red cube is visible, every green cube that is set down close to it
   pays a proximity-weighted bonus (closer = more), while a productive pick far
   away from a visible red cube pays a small penalty: the arm should stop
   opening holes elsewhere and clear the last few cubes around the target;

5. delivering the red cube to the tray is the dominant terminal bonus;

6. failed picks are priced by the outcome the common executor measured: a hard
   collision, an empty grasp, a dropped or a misplaced cube costs much more than
   an unreachable or blocked pose, which costs more than an invalid target;

7. the simulated duration of the pick is a small cost, so when several candidates
   are equally promising the network prefers the ones the arm can reach quickly,
   and finishing an episode without the red cube in the tray is penalised.

Every term is a pure function of the public observation and of ``info``; no
simulator internals are touched.  All terms are masked by ``info["active"]`` so a
scene that is rebuilding its mound receives exactly 0 and never contaminates the
temporal-difference targets of the other scenes.
"""
import torch

import api

# --- weights (chosen so that one delivered episode is worth a few dozen picks) ---
W_REMOVED = 1.0        # a green cube really went to a tray slot
W_TOP = 3.0            # ... and it came from the current top layer
W_DEEP = -1.0          # removing a buried cube before its neighbours is risky
W_REVEAL = 20.0        # the hidden red cube became visible for the first time
W_CLEAR = 5.0          # clearing a cube next to an already visible red cube
W_AWAY = -1.5          # productive pick far away while the red cube is visible
W_DELIVER = 60.0       # red cube parked in the tray
W_TIME = 0.05          # per simulated second of the pick
W_DONE = -25.0         # episode ended without the red cube in the tray
W_NO_PLACE = -8.0      # no free tray slot left for the cube in the gripper
W_COLLISION = -17.0
W_EMPTY = -17.0
W_DROPPED = -15.0
W_MISPLACED = -15.0
W_TIMEOUT = -25.0
W_BLOCKED = -3.0       # unreachable / blocked approach (cheap, often not the policy's fault)
W_INVALID = -2.0

# api.OUTCOMES indices, resolved once so the code never guesses a position.
_COLLISION = api.OUTCOMES.index("collision_stop")
_EMPTY = api.OUTCOMES.index("empty_grasp")
_DROPPED = api.OUTCOMES.index("dropped")
_MISPLACED = api.OUTCOMES.index("misplaced")
_NO_PLACE = api.OUTCOMES.index("no_free_place")
_TIMEOUT = api.OUTCOMES.index("timeout")
_UNREACHABLE = api.OUTCOMES.index("unreachable")
_BLOCKED = api.OUTCOMES.index("blocked")
_INVALID = api.OUTCOMES.index("invalid_target")

_NEAR_RED = 0.075      # metres: green cubes closer than this count as "around the target"
_TOP_MARGIN = 0.005    # metres: a cube this close to the highest green is a top cube


def _heap_features(before):
    """Top-layer and around-the-red features from the public candidate table (no camera work)."""
    rows, mask = before["candidates"], before["mask"]
    red = rows[..., 5] > 0.5
    green = mask & ~red
    height = rows[..., 2] * api.HEIGHT_SCALE
    highest = height.masked_fill(~green, -torch.inf).amax(1, keepdim=True)
    top = green & (height >= highest - _TOP_MARGIN)
    xy = rows[..., :2] * api.POSITION_SCALE
    # distance from every row to the closest *visible* red row (inf when red is still hidden)
    distance = torch.cdist(xy, xy).masked_fill(~red[:, None, :], torch.inf).amin(2)
    near = green & (distance <= _NEAR_RED)
    proximity = near * (1.0 - distance.clamp(max=_NEAR_RED) / (_NEAR_RED + 0.015))
    return top, near, proximity, red.any(1)


def reward(before, actions, info, after):
    """One finite scalar per simulated scene for the pick described by ``info``."""
    rows = before["candidates"].shape[1]
    world = torch.arange(len(actions), device=actions.device)
    row = actions.clamp(0, rows - 1)
    valid = (actions >= 0) & (actions < rows) & before["mask"][world, row]

    top, near, proximity, seen = _heap_features(before)
    picked_top = top[world, row] & valid
    picked_near = near[world, row] & valid
    picked_prox = proximity[world, row]
    seen = seen & valid

    removed = (info["removed"] & valid).float()
    delivered = (info["delivered"] & valid).float()
    outcome = info["outcome"]
    zero = torch.zeros([], device=actions.device)
    value = torch.zeros(len(actions), device=actions.device)

    # 1.-2. progress: peel the top layer, do not dig under standing cubes.
    value += removed * (W_REMOVED + W_TOP * picked_top.float() + W_DEEP * (~picked_top).float())
    # 3. information: the first sight of the red cube.
    value += W_REVEAL * (info["newly_revealed"] & valid).float()
    # 4. focus: once the target is visible, clear close to it and stop digging elsewhere.
    value += W_CLEAR * removed * seen.float() * picked_prox
    value += W_AWAY * removed * seen.float() * (~picked_near).float()
    # 5. success.
    value += W_DELIVER * delivered
    # 6. failed or dangerous picks, priced by what the executor measured.
    value += torch.where(outcome == _COLLISION, torch.as_tensor(W_COLLISION, dtype=value.dtype, device=value.device), zero)
    value += torch.where(outcome == _EMPTY, torch.as_tensor(W_EMPTY, dtype=value.dtype, device=value.device), zero)
    value += torch.where(outcome == _DROPPED, torch.as_tensor(W_DROPPED, dtype=value.dtype, device=value.device), zero)
    value += torch.where(outcome == _MISPLACED, torch.as_tensor(W_MISPLACED, dtype=value.dtype, device=value.device), zero)
    value += torch.where(outcome == _NO_PLACE, torch.as_tensor(W_NO_PLACE, dtype=value.dtype, device=value.device), zero)
    value += torch.where(outcome == _TIMEOUT, torch.as_tensor(W_TIMEOUT, dtype=value.dtype, device=value.device), zero)
    value += torch.where((outcome == _BLOCKED) | (outcome == _UNREACHABLE),
                         torch.as_tensor(W_BLOCKED, dtype=value.dtype, device=value.device), zero)
    value += torch.where(outcome == _INVALID, torch.as_tensor(W_INVALID, dtype=value.dtype, device=value.device), zero)
    # 7. time: part of the hidden score.
    value -= W_TIME * info["step_time"].to(value.dtype)
    # 8. ending without the target is a failure.
    value += W_DONE * (info["done"] & ~info["delivered"] & info["active"]).float()
    return torch.where(info["active"], value, zero)
