"""Run an episode end to end.

    python -m moneysim.run --out runs/ep01                      # free rule-based AIs
    python -m moneysim.run --out runs/ep01 --brain claude       # Claude makes the decisions
    python -m moneysim.run --out runs/ep01 --still 120          # also save a frame as PNG
"""
from __future__ import annotations

import argparse
import json
import os
import pickle
import time

from .brains import ClaudeBrain, RuleBrain
from .render import render_still, render_video
from .story import beat_sheet_markdown, highlights
from .world import Config, World


def main():
    ap = argparse.ArgumentParser(description="AI money experiment: simulate, summarize, render")
    ap.add_argument("--out", required=True, help="output folder for this episode")
    ap.add_argument("--agents", type=int, default=100)
    ap.add_argument("--days", type=int, default=365)
    ap.add_argument("--start-cash", type=float, default=1000.0)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--brain", choices=["rules", "claude"], default="rules")
    ap.add_argument("--model", default="claude-opus-5-5", help="Claude model for --brain claude")
    ap.add_argument("--decide-every", type=int, default=7, help="days between Claude decision rounds")
    ap.add_argument("--title", default="", help="text shown at the top of the dashboard")
    ap.add_argument("--frames-per-day", type=int, default=6)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--no-video", action="store_true")
    ap.add_argument("--still", type=int, action="append", default=[], help="save a PNG of this day")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    cfg = Config(agents=args.agents, days=args.days, start_cash=args.start_cash, seed=args.seed)
    world = World(cfg)
    brain = (ClaudeBrain(args.model, args.decide_every, args.seed) if args.brain == "claude"
             else RuleBrain(args.seed))

    t0 = time.time()
    for _ in range(cfg.days):
        world.step(brain.decide(world))
    print(f"simulated {cfg.days} days in {time.time() - t0:.1f}s, {len(world.events)} events")
    if isinstance(brain, ClaudeBrain):
        print(f"claude calls: {brain.calls}, fallbacks: {brain.failures}, usage: {brain.usage}")

    h = highlights(world)
    with open(os.path.join(args.out, "highlights.json"), "w") as f:
        json.dump(h, f, indent=2, default=str)
    with open(os.path.join(args.out, "beat_sheet.md"), "w") as f:
        f.write(beat_sheet_markdown(h))
    with open(os.path.join(args.out, "events.jsonl"), "w") as f:
        for e in world.events:
            f.write(json.dumps(e) + "\n")
    with open(os.path.join(args.out, "world.pkl"), "wb") as f:
        pickle.dump(world, f)
    print(f"wrote beat sheet: {os.path.join(args.out, 'beat_sheet.md')}")

    for day in args.still:
        p = render_still(world, os.path.join(args.out, f"day{day:03d}.png"), day, title=args.title)
        print(f"wrote still: {p}")
    if not args.no_video:
        t0 = time.time()
        p = render_video(world, os.path.join(args.out, "simulation.mp4"), fps=args.fps,
                         frames_per_day=args.frames_per_day, title=args.title)
        print(f"rendered {p} in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
