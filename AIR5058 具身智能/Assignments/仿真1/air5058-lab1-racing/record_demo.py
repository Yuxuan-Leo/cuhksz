"""Record one 1x lap of the frozen policy to an mp4 (offscreen, with lap timer).

    python record_demo.py --checkpoint submission.npz --surface dry --out demo_dry.mp4
    python record_demo.py --checkpoint submission.npz --surface low-grip --out demo_low-grip.mp4

Only the policy table is read: the module imports ``q_policy.load_policy`` and drives the
environment through the framework's ``lab.Lab``, so the video is the same lap the grader
sees.  The camera is the framework's ``overview`` fixed camera; the lap timer, status and
checkpoint counter are drawn on top of the rendered frame.
"""
import argparse
import pathlib
import sys

import imageio
import mujoco
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import q_policy  # noqa: E402
from lab import Lab  # noqa: E402

W, H, FPS = 1280, 720, 20


def font(size, bold=False):
    for name in (("arialbd.ttf" if bold else "arial.ttf"), "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def frame_with_overlay(rgb, status, lap_s, gates, total, speed, surface, seed):
    img = Image.fromarray(rgb)
    draw = ImageDraw.Draw(img, "RGBA")
    draw.rectangle([16, 14, 430, 108], fill=(0, 0, 0, 165))
    draw.text((30, 20), status.upper(), font=font(30, True), fill=(255, 255, 255))
    draw.text((30, 58), f"{lap_s:6.2f} s", font=font(38, True), fill=(255, 235, 59))
    draw.rectangle([16, H - 132, 430, H - 20], fill=(0, 0, 0, 165))
    draw.text((30, H - 124), f"checkpoints  {gates} / {total}", font=font(22), fill=(255, 255, 255))
    draw.text((30, H - 94), f"speed  {speed:4.2f} m/s", font=font(22), fill=(255, 255, 255))
    draw.text((30, H - 64), f"{surface} surface  ·  seed {seed}", font=font(20), fill=(210, 210, 210))
    return np.asarray(img)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkpoint", default="submission.npz")
    ap.add_argument("--surface", default="dry", choices=("dry", "low-grip"))
    ap.add_argument("--seed", type=int, default=1000)
    ap.add_argument("--out", default="demo_dry.mp4")
    args = ap.parse_args()

    act = q_policy.load_policy(args.checkpoint)
    lab = Lab(surface=args.surface, visual=True)
    total = len(lab._env.track.gates)
    obs, _ = lab.reset(args.seed)
    lab.model.vis.global_.offwidth = W
    lab.model.vis.global_.offheight = H
    renderer = mujoco.Renderer(lab.model, H, W)
    cam_id = lab.model.camera("overview").id
    info = {"status": "running", "time_s": 0.0, "gates": 0}
    frames = []
    try:
        while True:
            obs.setflags(write=False)
            offset, speed = act(obs)
            obs, _r, term, trunc, info = lab.step((offset, speed))
            renderer.update_scene(lab.data, camera=cam_id)
            frames.append(frame_with_overlay(
                renderer.render(), info["status"], info["time_s"], info["gates"],
                total, float(obs[13]) * lab.max_speed, args.surface, args.seed))
            if term or trunc:
                break
    finally:
        renderer.close()
        lab.close()
    for _ in range(FPS):
        frames.append(frames[-1])
    imageio.mimsave(args.out, frames, fps=FPS, quality=7, macro_block_size=8)
    print(f"[{args.surface}] {info['status']} {info['time_s']:.2f} s "
          f"{info['gates']}/{total} gates -> {args.out} ({len(frames)} frames)")


if __name__ == "__main__":
    main()
