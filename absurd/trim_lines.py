"""Cut whole narration lines (shots) out of a finished episode to make it shorter.

Each line is its own shot, so cutting on shot boundaries keeps the voice, picture and
burned-in captions in sync. A 20 ms audio fade at every join avoids clicks.

usage: python3 trim_lines.py runs/absurd_epXXX "5,8,11" [out.mp4]
       (1-based line numbers to cut; frames are read from the run's draft_log.txt)
"""
import ast, os, re, subprocess, sys

FPS = 30
run, cut = sys.argv[1], {int(x) for x in sys.argv[2].split(",") if x.strip()}
out = sys.argv[3] if len(sys.argv) > 3 else os.path.join(run, "final_short.mp4")
log = open(os.path.join(run, "draft_log.txt")).read()
frames = ast.literal_eval(re.search(r"shots \(frames\): (\[[^\]]*\])", log).group(1))
src = os.path.join(run, "final.mp4")

segs, t = [], 0
for i, f in enumerate(frames, 1):
    if i not in cut:
        if segs and segs[-1][1] == t:
            segs[-1][1] = t + f          # join neighbouring kept shots
        else:
            segs.append([t, t + f])
    t += f

fc, cat = [], ""
for k, (a, b) in enumerate(segs):
    d = (b - a) / FPS
    fc.append(f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{k}]")
    fc.append(f"[0:a]atrim=start={a / FPS}:end={b / FPS},asetpts=PTS-STARTPTS,"
              f"afade=t=in:d=0.02,afade=t=out:st={d - 0.02:.3f}:d=0.02[a{k}]")
    cat += f"[v{k}][a{k}]"
fc.append(f"{cat}concat=n={len(segs)}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", ";".join(fc),
                "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-threads", "2", "-preset", "medium", "-crf", "19",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out], check=True)
kept = sum(b - a for a, b in segs) / FPS
print(f"{out}: {kept:.1f}s (was {sum(frames) / FPS:.1f}s)")
