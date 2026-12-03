"""Run inside Blender: render one shot of an episode to an MP4 (no audio).

    blender -b --python render_shot.py -- EPISODE_FILE SHOT_NUMBER FRAMES OUT.mp4 [WIDTH HEIGHT]
"""
import importlib.util
import os
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

args = sys.argv[sys.argv.index("--") + 1:]
ep_file, shot_no, frames, out = args[0], int(args[1]), int(args[2]), args[3]
width = int(args[4]) if len(args) > 4 else 720
height = int(args[5]) if len(args) > 5 else 1280

spec = importlib.util.spec_from_file_location("episode", ep_file)
episode = importlib.util.module_from_spec(spec)
spec.loader.exec_module(episode)
import inspect
import json
shot_fn = getattr(episode, f"shot_{shot_no}")
if len(inspect.signature(shot_fn).parameters) >= 2:
    words = []
    if os.environ.get("SHOT_WORDS") and os.path.exists(os.environ["SHOT_WORDS"]):
        words = json.load(open(os.environ["SHOT_WORDS"]))[shot_no - 1]
    shot_fn(frames, words)        # words: [(word, frame), ...] for this shot
else:
    shot_fn(frames)

s = bpy.context.scene
if os.environ.get("QUALITY", "fast") == "fast":
    s.eevee.taa_render_samples = int(os.environ.get("SAMPLES", "8"))
    s.eevee.use_gtao = os.environ.get("GTAO", "1") == "1"
    s.eevee.use_soft_shadows = os.environ.get("SOFT", "1") == "1"
    s.eevee.shadow_cube_size = "512"
    s.eevee.shadow_cascade_size = "1024"
s.frame_start, s.frame_end = 1, frames
s.render.resolution_x, s.render.resolution_y = width, height
s.render.resolution_percentage = 100
if out.endswith(".png"):
    s.frame_set(int(frames * float(os.environ.get("STILL_AT", "0.5"))))
    s.render.filepath = out
    bpy.ops.render.render(write_still=True)
    print(f"STILL_DONE {shot_no} {out}")
    raise SystemExit(0)
s.render.image_settings.file_format = "FFMPEG"
s.render.ffmpeg.format = "MPEG4"
s.render.ffmpeg.codec = "H264"
s.render.ffmpeg.constant_rate_factor = "HIGH"
s.render.filepath = out
bpy.ops.render.render(animation=True)
print(f"SHOT_DONE {shot_no} {frames} {out}")
