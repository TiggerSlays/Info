"""Build a finished absurd-advice short from an episode file.

    python3 make_video.py episodes/ep001.py --out runs/ep001            # 720x1280 draft
    python3 make_video.py episodes/ep001.py --out runs/ep001 --hd       # 1080x1920
    python3 make_video.py episodes/ep001.py --out runs/ep001 --shots 2,5   # re-render some shots

Steps: narration per line (Piper, free, local) -> shot lengths from the audio ->
render each shot in Blender -> join -> one-word captions -> final MP4 with audio.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import math
import os
import re
import subprocess
import time
import wave
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
GAP = 0.18          # silence between lines (seconds)
TAIL = 0.5          # extra hold on the last shot
CAPTION_FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
DEFAULT_VOICE = os.environ.get("ABSURD_VOICE", os.path.expanduser("~/.local/share/piper/en_US-ryan-high.onnx"))


def read_episode(path):
    tree = ast.parse(open(path).read())
    found = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            if node.targets[0].id in ("LINES", "TITLE"):
                found[node.targets[0].id] = ast.literal_eval(node.value)
    return found.get("TITLE", ""), found["LINES"]


def tts(text, voice, out_wav, length_scale=1.0):
    subprocess.run(["python3", "-m", "piper", "-m", voice, "-f", out_wav, "--length-scale", str(length_scale)],
                   input=text.encode(), check=True, capture_output=True)
    with wave.open(out_wav) as w:
        return w.getnframes() / w.getframerate()


def join_audio(parts, gaps, out_wav):
    with wave.open(parts[0]) as w0:
        params = w0.getparams()
    rate, width, ch = params.framerate, params.sampwidth, params.nchannels
    with wave.open(out_wav, "wb") as out:
        out.setparams(params)
        for p, gap in zip(parts, gaps):
            with wave.open(p) as w:
                out.writeframes(w.readframes(w.getnframes()))
            out.writeframes(b"\x00" * int(rate * gap) * width * ch)


def word_times(lines, durations, starts, audio_path):
    """Timing for every displayed word. Uses Whisper word timestamps when they line up
    with the script; otherwise spreads words through the line by character length."""
    words_by_line = [[w for w in re.findall(r"[\w'’-]+", ln)] for ln in lines]
    whisper_words = []
    try:
        from faster_whisper import WhisperModel
        import numpy as np
        pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", audio_path, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                             capture_output=True, check=True).stdout
        audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0
        model = WhisperModel("base.en", device="cpu", compute_type="int8")
        segs, _ = model.transcribe(audio, word_timestamps=True, beam_size=1,
                                   initial_prompt=" ".join(lines))
        for s in segs:
            whisper_words += [(w.start, w.end) for w in s.words]
    except Exception as e:  # noqa: BLE001 - captions still work without Whisper
        print(f"[captions] whisper unavailable, using even spacing ({e})")
    total = sum(len(w) for w in words_by_line)
    out = []
    if len(whisper_words) == total:
        i = 0
        for wl in words_by_line:
            for w in wl:
                out.append((w, whisper_words[i][0], whisper_words[i][1]))
                i += 1
    else:
        for wl, d, st in zip(words_by_line, durations, starts):
            chars = sum(len(w) + 1 for w in wl)
            t = st
            for w in wl:
                dt = d * (len(w) + 1) / chars
                out.append((w, t, t + dt))
                t += dt
    # each caption stays up until the next word starts (no flicker), but never past its line
    line_end = []
    for wl, d, st in zip(words_by_line, durations, starts):
        line_end += [st + d + 0.08] * len(wl)
    fixed = []
    for k, (w, a, b) in enumerate(out):
        nxt = out[k + 1][1] if k + 1 < len(out) else b + 0.4
        end = min(max(b, min(nxt, a + 1.2)), nxt, line_end[k])
        fixed.append((w, a, max(a + 0.05, end)))
    return fixed


def render_shot(ep_file, i, frames, out, width, height):
    cmd = ["xvfb-run", "-a", "-s", "-screen 0 1280x1024x24", "blender", "-b", "--factory-startup",
           "--python", os.path.join(HERE, "render_shot.py"), "--", ep_file, str(i), str(frames), out,
           str(width), str(height)]
    t0 = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True)
    if "SHOT_DONE" not in r.stdout:
        tail = "\n".join((r.stdout + r.stderr).splitlines()[-25:])
        raise RuntimeError(f"shot {i} failed:\n{tail}")
    print(f"  shot {i}: {frames} frames in {time.time() - t0:.0f}s")


def captions_filter(words, height, workdir):
    size = int(height * 0.06)
    parts = []
    for k, (w, a, b) in enumerate(words):
        tf = os.path.join(workdir, f"w{k:03d}.txt")
        with open(tf, "w") as f:
            f.write(w.lower())
        parts.append(
            f"drawtext=fontfile={CAPTION_FONT}:textfile={tf}:fontsize={size}:fontcolor=white:"
            f"borderw={max(4, size // 9)}:bordercolor=black@0.85:shadowx=0:shadowy=4:shadowcolor=black@0.5:"
            f"x=(w-text_w)/2:y=h*0.6:enable='between(t,{a:.3f},{b:.3f})'")
    return ",".join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--out", required=True)
    ap.add_argument("--hd", action="store_true", help="1080x1920 instead of 720x1280")
    ap.add_argument("--voice", default=DEFAULT_VOICE, help="Piper .onnx voice model")
    ap.add_argument("--speed", type=float, default=1.0, help="narration length scale (>1 = slower)")
    ap.add_argument("--shots", default="", help="comma list of shots to (re)render; default all missing")
    ap.add_argument("--jobs", type=int, default=2, help="shots rendered in parallel")
    args = ap.parse_args()

    ep_file = os.path.abspath(args.episode)
    out = os.path.abspath(args.out)
    work = os.path.join(out, "work")
    os.makedirs(work, exist_ok=True)
    width, height = (1080, 1920) if args.hd else (720, 1280)
    title, lines = read_episode(ep_file)
    print(f"episode: {title} ({len(lines)} lines)")

    # 1. narration
    parts, durs = [], []
    for i, ln in enumerate(lines, 1):
        h = hashlib.sha1(f"{ln}|{args.voice}|{args.speed}".encode()).hexdigest()[:8]
        p = os.path.join(work, f"line{i}_{h}.wav")
        if os.path.exists(p):          # reuse: Piper timing varies run to run
            with wave.open(p) as w:
                durs.append(w.getnframes() / w.getframerate())
        else:
            durs.append(tts(ln, args.voice, p, args.speed))
        parts.append(p)
    gaps = [GAP] * (len(lines) - 1) + [TAIL]
    narration = os.path.join(work, "narration.wav")
    join_audio(parts, gaps, narration)
    starts, t = [], 0.0
    for d, g in zip(durs, gaps):
        starts.append(t)
        t += d + g
    # shot lengths are cut on whole frames so video and audio stay in sync
    frames = []
    edge = 0
    for i, (st, d, g) in enumerate(zip(starts, durs, gaps)):
        end_t = st + d + g
        end_f = round(end_t * FPS)
        frames.append(max(1, end_f - edge))
        edge = end_f
    print("narration:", f"{t:.1f}s", "shots (frames):", frames)

    # 2. render shots
    wanted = {int(x) for x in args.shots.split(",") if x} or set(range(1, len(lines) + 1))
    shot_paths = [os.path.join(work, f"shot{i}_{frames[i - 1]}f_{height}.mp4") for i in range(1, len(lines) + 1)]
    missing = {i for i in range(1, len(lines) + 1) if not os.path.exists(shot_paths[i - 1])}
    todo = sorted((wanted if args.shots else set()) | missing)
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        list(pool.map(lambda i: render_shot(ep_file, i, frames[i - 1], shot_paths[i - 1], width, height), sorted(todo)))
    print(f"rendered {len(todo)} shots in {time.time() - t0:.0f}s")

    # 3. join + captions + audio
    lst = os.path.join(work, "shots.txt")
    with open(lst, "w") as f:
        for p in shot_paths:
            f.write(f"file '{p}'\n")
    silent = os.path.join(work, "silent.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    words = word_times(lines, durs, starts, narration)
    vf = captions_filter(words, height, work)
    final = os.path.join(out, "final.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", narration, "-vf", vf,
                    "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", final], check=True)
    print(f"done: {final}")


if __name__ == "__main__":
    main()
