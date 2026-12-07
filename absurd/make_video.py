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
import json
import math
import os
import shutil
import glob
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


def _episode_consts(path):
    """Evaluate the episode's top-level literal settings; names of earlier constants (e.g. CHIRP) are allowed."""
    tree = ast.parse(open(path).read())
    env = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            try:
                env[node.targets[0].id] = eval(compile(ast.Expression(node.value), path, "eval"),
                                               {"__builtins__": {}}, dict(env))
            except Exception:
                pass
    return env


def read_episode(path):
    env = _episode_consts(path)
    return env.get("TITLE", ""), env["LINES"], env.get("SFX", {})


def read_assign(path, name, default=None):
    return _episode_consts(path).get(name, default)


def read_word_sfx(path):
    """WORD_SFX = [(word_prefix, prompt, seconds, volume, at)] with at = "start" or "end" of the word."""
    return _episode_consts(path).get("WORD_SFX", [])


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
    words_by_line = [[w for w in re.findall(r"[\w'’-]+", re.sub(r"\[[^\]]*\]", "", ln))] for ln in lines]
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
           "--python", os.path.join(HERE, "render_shot.py"), "--", ep_file, str(i), str(frames), out + ".part.mp4",
           str(width), str(height)]
    t0 = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True)
    if "SHOT_DONE" in r.stdout:
        os.replace(out + ".part.mp4", out)        # only a finished render counts as done
    else:
        tail = "\n".join((r.stdout + r.stderr).splitlines()[-25:])
        raise RuntimeError(f"shot {i} failed:\n{tail}")
    print(f"  shot {i}: {frames} frames in {time.time() - t0:.0f}s")


STOP = set("the a an and to of your you is are it its this that at in on off by for with while then just like".split())


def captions_filter(words, height, workdir, line_of=None, line_colors=None):
    """One word at a time, centred, popping in (scale overshoot). The last strong word of
    each line is yellow for punch."""
    size = int(height * 0.068)
    punch = set()
    if line_of is not None:
        by_line = {}
        for k, li in enumerate(line_of):
            by_line.setdefault(li, []).append(k)
        for ks in by_line.values():
            strong = [k for k in ks if re.sub(r"\W", "", words[k][0]).lower() not in STOP and len(words[k][0]) > 3]
            if strong:
                punch.add(strong[-1])
    parts = []
    for k, (w, a, b) in enumerate(words):
        tf = os.path.join(workdir, f"w{k:03d}.txt")
        with open(tf, "w") as f:
            f.write(re.sub(r"[^\w'’-]", "", w).lower())
        color = "0xFFE14D" if k in punch else "white"
        if line_colors and line_of is not None and (line_of[k] + 1) in line_colors:
            color = line_colors[line_of[k] + 1]          # e.g. a second character speaking
        fs = f"'{size}*(1+0.28*max(0\\,1-(t-{a:.3f})/0.09))'"
        parts.append(
            f"drawtext=fontfile={CAPTION_FONT}:textfile={tf}:fontsize={fs}:fontcolor={color}:"
            f"borderw={max(5, size // 8)}:bordercolor=black:shadowx=0:shadowy=6:shadowcolor=black@0.45:"
            f"x=(w-text_w)/2:y=h*0.62-text_h/2:enable='between(t,{a:.3f},{b:.3f})'")
    return ",".join(parts)



def _get_sfx(eleven, prompt, secs, wav):
    """Sound effect into `wav`: this run's cache, then any earlier run's cache (same prompt+length), then
    ElevenLabs. If generation fails (e.g. out of credits) the effect is skipped with a warning."""
    if os.path.exists(wav):
        return True
    if prompt.startswith("mi:"):                         # myinstants.com clip (pinned path or search text)
        import myinstants
        try:
            used = myinstants.fetch(prompt, wav, secs)
            print(f"  sfx from myinstants: {used}")
            return True
        except Exception as e:  # noqa: BLE001
            print(f"WARNING: skipped myinstants sound {prompt!r}: {str(e)[:120]}")
            return False
    runs = os.path.dirname(os.path.dirname(os.path.dirname(wav)))
    for p in glob.glob(os.path.join(runs, "*", "work", os.path.basename(wav))):
        shutil.copy(p, wav)
        return True
    try:
        eleven.sound_effect(prompt, wav, seconds=secs)
        return True
    except Exception as e:  # noqa: BLE001
        print(f"WARNING: skipped sound effect {prompt!r}: {str(e)[:120]}")
        return False

def mix_sfx(narration, sfx_items, out_wav):
    """sfx_items: [(wav, start_seconds, volume)]. Narration stays on top."""
    if not sfx_items:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", narration, out_wav], check=True)
        return
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", narration]
    chains = []
    for k, (wav, st, vol) in enumerate(sfx_items, 1):
        cmd += ["-i", wav]
        ms = int(st * 1000)
        chains.append(f"[{k}]aformat=channel_layouts=mono,adelay={ms}:all=1,volume={vol}[s{k}]")
    labels = "".join(f"[s{k}]" for k in range(1, len(sfx_items) + 1))
    graph = ";".join(chains) + f";[0]aformat=channel_layouts=mono[n];[n]{labels}amix=inputs={len(sfx_items) + 1}:normalize=0:duration=first[m]"
    subprocess.run(cmd + ["-filter_complex", graph, "-map", "[m]", out_wav], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--out", required=True)
    ap.add_argument("--hd", action="store_true", help="1080x1920 instead of 720x1280")
    ap.add_argument("--tts", choices=["eleven", "piper"], default="eleven")
    ap.add_argument("--voice", default="", help="ElevenLabs voice name/id (default adam) or Piper .onnx path")
    ap.add_argument("--model", default="eleven_v3", help="ElevenLabs model (eleven_v3 supports [tags])")
    ap.add_argument("--no-sfx", action="store_true")
    ap.add_argument("--per-line", action="store_true", help="narrate each line separately (old behaviour)")
    ap.add_argument("--take", default="", help="use an existing narration WAV (with WAV.words.json beside it)")
    ap.add_argument("--lines-dir", default="", help="pre-made per-line takes: lineN.mp3/.wav + lineN.words.json")
    ap.add_argument("--polish", action="store_true",
                    help="cap pauses at 0.3s, vocal chain, ducked bed, -14 LUFS / -1 dBTP, 48 kHz stereo")
    ap.add_argument("--bed", default="auto", help="background bed audio for --polish ('auto' = generate, 'none')")
    ap.add_argument("--voice-defaults", action="store_true", help="send no voice settings (ElevenLabs defaults)")
    ap.add_argument("--stability", type=float, default=0.0, help="ElevenLabs stability (v3: 0=creative, 0.5=natural)")
    ap.add_argument("--style", type=float, default=0.0, help="ElevenLabs style exaggeration (v2 models)")
    ap.add_argument("--tempo", type=float, default=1.0, help="speed up narration without changing pitch, e.g. 1.1")
    ap.add_argument("--speed", type=float, default=1.0, help="narration length scale (>1 = slower)")
    ap.add_argument("--fast", action="store_true",
                    help="30-40 s pacing: pauses inside lines capped at 0.2 s, 0.15 s between lines")
    ap.add_argument("--shots", default="", help="comma list of shots to (re)render; default all missing")
    ap.add_argument("--jobs", type=int, default=2, help="shots rendered in parallel")
    args = ap.parse_args()

    ep_file = os.path.abspath(args.episode)
    out = os.path.abspath(args.out)
    work = os.path.join(out, "work")
    os.makedirs(work, exist_ok=True)
    width, height = (1080, 1920) if args.hd else (720, 1280)
    title, lines, sfx = read_episode(ep_file)
    voice = args.voice or ("adam" if args.tts == "eleven" else DEFAULT_VOICE)
    print(f"episode: {title} ({len(lines)} lines)")

    narration = os.path.join(work, "narration.wav")
    if args.tts == "eleven" and not args.per_line and not args.lines_dir:
        # 1. narration in ONE take (natural flow between lines), then cut into shots
        import eleven
        full_text = " ".join(lines)
        h = hashlib.sha1(f"onetake|{full_text}|{voice}|{args.model}|{args.stability}|{args.style}".encode()).hexdigest()[:8]
        raw = os.path.join(work, f"take_{h}.wav")
        if args.take:
            raw = os.path.abspath(args.take)
        wj = raw.replace(".wav", ".words.json")
        if not os.path.exists(raw):
            ws = eleven.speak(full_text, voice, raw, model=args.model, stability=args.stability, style=args.style)
            with open(wj, "w") as f:
                json.dump(ws, f)
        ws = json.load(open(wj))
        take = raw
        if args.tempo != 1.0:
            take = raw.replace(".wav", f"_t{args.tempo}.wav")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-filter:a", f"atempo={args.tempo}", take], check=True)
            ws = [(w, a / args.tempo, b / args.tempo) for w, a, b in ws]
        counts = [len(re.sub(r"\[[^\]]*\]", "", ln).split()) for ln in lines]
        if sum(counts) != len(ws):
            raise SystemExit(f"word count mismatch: script {sum(counts)} vs voice {len(ws)}; use --per-line")
        groups, k = [], 0
        for c in counts:
            groups.append(ws[k:k + c])
            k += c
        with wave.open(take) as w:
            total = w.getnframes() / w.getframerate()
        cuts = [0.0] + [(g1[-1][2] + g2[0][1]) / 2 for g1, g2 in zip(groups, groups[1:])] + [total]
        starts = cuts[:-1]
        durs = [b - a for a, b in zip(cuts, cuts[1:])]
        gaps = [0.0] * (len(lines) - 1) + [TAIL]
        line_words = [[(w, a - st, b - st) for w, a, b in g] for g, st in zip(groups, starts)]
        join_audio([take], [TAIL], narration)
        t = total + TAIL
    else:
        # 1. narration (cached per line: only changed lines are regenerated)
        parts, durs, line_words = [], [], []
        for i, ln in enumerate(lines, 1):
            h = hashlib.sha1(f"{args.tts}|{ln}|{voice}|{args.model}|{args.speed}".encode()).hexdigest()[:8]
            p = os.path.join(work, f"line{i}_{h}.wav")
            wj = p.replace(".wav", ".words.json")
            if args.lines_dir:
                src = next(os.path.join(args.lines_dir, f"line{i}{ext}") for ext in (".wav", ".mp3", ".m4a")
                           if os.path.exists(os.path.join(args.lines_dir, f"line{i}{ext}")))
                p = os.path.join(work, f"line{i}_given.wav")
                af = ["-filter:a", f"atempo={args.tempo}"] if args.tempo != 1.0 else []
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, *af, "-ac", "1", "-ar", "48000", p], check=True)
                wj = p.replace(".wav", ".words.json")
                given = json.load(open(os.path.join(args.lines_dir, f"line{i}.words.json")))
                with open(wj, "w") as f:
                    json.dump([[w, a / args.tempo, b / args.tempo] for w, a, b in given], f)
            if not os.path.exists(p):
                if args.tts == "eleven":
                    import eleven
                    ws = eleven.speak(ln, voice, p, previous_text=" ".join(lines[:i - 1])[-300:],
                                      next_text=lines[i] if i < len(lines) else "", model=args.model,
                                      defaults=args.voice_defaults)
                    with open(wj, "w") as f:
                        json.dump(ws, f)
                else:
                    tts(ln, voice, p, args.speed)
            ws = json.load(open(wj)) if os.path.exists(wj) else None
            if args.polish and ws is not None:          # cap pauses inside the line at 0.3 s
                import audio_post
                capped = p.replace(".wav", "_capped.wav")
                ws, _ = audio_post.cap_silence(p, capped, ws, max_gap=0.2 if args.fast else 0.3,
                                               edge=0.03 if args.fast else 0.05)
                p = capped
            with wave.open(p) as w:
                durs.append(w.getnframes() / w.getframerate())
            line_words.append(ws)
            parts.append(p)
        # with --polish each line keeps <=0.05 s at its edges, so 0.2 s gaps keep every pause <= 0.3 s
        line_gap = 0.15 if args.fast else (0.2 if args.polish else GAP)
        gaps = [line_gap] * (len(lines) - 1) + [read_assign(ep_file, "TAIL", TAIL)]   # an episode may hold the end longer
        for li, sec in read_assign(ep_file, "PAUSE_AFTER", {}).items():   # e.g. the catchphrase beat
            if 1 <= li < len(lines):
                gaps[li - 1] = sec
        narration = os.path.join(work, "narration.wav")
        join_audio(parts, gaps, narration)
        if args.polish:
            import audio_post
            raw_narr = narration.replace(".wav", "_raw.wav")
            os.replace(narration, raw_narr)
            audio_post.vocal_chain(raw_narr, narration)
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

    # word timings per shot (frame numbers inside the shot) so shots can sync action to words
    shot_words = []
    for i in range(len(lines)):
        s0 = sum(frames[:i]) / FPS
        lw = line_words[i] or []
        shot_words.append([(w, max(1, int(round((starts[i] + a - s0) * FPS)) + 1),
                            max(1, int(round((starts[i] + b - s0) * FPS)) + 1)) for w, a, b in lw])
    sw_path = os.path.join(work, "shot_words.json")
    with open(sw_path, "w") as f:
        json.dump(shot_words, f)
    os.environ["SHOT_WORDS"] = sw_path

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
    if all(lw is not None for lw in line_words):      # exact timings from ElevenLabs
        words, line_of, line_end = [], [], []
        for li, (lw, st, d) in enumerate(zip(line_words, starts, durs)):
            for (w, a, b) in lw:
                words.append((w, st + a, st + b))
                line_of.append(li)
                line_end.append(st + d + 0.08)
        fixed = []
        for k, (w, a, b) in enumerate(words):
            nxt = words[k + 1][1] if k + 1 < len(words) else b + 0.4
            end = min(max(b, min(nxt, a + 1.2)), nxt, line_end[k]) if k + 1 < len(words) else b + 0.4
            fixed.append((w, a, max(a + 0.05, end)))
        words = fixed
    else:
        words = word_times(lines, durs, starts, narration)
        line_of = []
        for li, ln in enumerate(lines):
            line_of += [li] * len(re.findall(r"[\w'’-]+", ln))
    vf = captions_filter(words, height, work, line_of if len(line_of) == len(words) else None,
                         read_assign(ep_file, "CAPTION_COLORS", {}))

    audio = narration
    word_sfx = read_word_sfx(ep_file)
    if (sfx or word_sfx) and not args.no_sfx:
        import eleven
        items = []
        for spec in word_sfx:      # a sound on matching spoken words: (prefix, prompt, secs, vol, at[, line[, nth]])
            prefix, prompt, secs, vol, at = spec[:5]
            only_line = spec[5] if len(spec) > 5 else None
            nth = spec[6] if len(spec) > 6 else None
            h = hashlib.sha1(f"{prompt}|{secs}".encode()).hexdigest()[:8]
            wav = os.path.join(work, f"sfx_{h}.wav")
            if not _get_sfx(eleven, prompt, secs, wav):
                continue
            for li, lw in enumerate(line_words):
                if only_line is not None and li + 1 != only_line:
                    continue
                hits = [(a, b) for w, a, b in (lw or []) if re.sub(r"[^a-z]", "", w.lower()).startswith(prefix)]
                if nth is not None:
                    hits = hits[nth:nth + 1]
                for a, b in hits:
                    items.append((wav, starts[li] + (b if at == "end" else a), vol))
        for shot_no, effects in sfx.items():
            si = int(shot_no) - 1
            shot_start = sum(frames[:si]) / FPS
            shot_len = frames[si] / FPS
            for prompt, frac, secs, vol in effects:
                h = hashlib.sha1(f"{prompt}|{secs}".encode()).hexdigest()[:8]
                wav = os.path.join(work, f"sfx_{h}.wav")
                if not _get_sfx(eleven, prompt, secs, wav):
                    continue
                items.append((wav, shot_start + frac * shot_len, vol))
        audio = os.path.join(work, "mix.wav")
        mix_sfx(narration, items, audio)
        print(f"sound effects: {len(items)}")
    if args.polish:
        import audio_post
        bed = None
        if args.bed == "auto":
            bed = os.path.join(work, "bed.wav")
            if not os.path.exists(bed):
                prev = sorted(glob.glob(os.path.join(os.path.dirname(os.path.dirname(work)), "*", "work", "bed.wav")))
                if prev:                                   # reuse an earlier episode's bed (saves credits)
                    shutil.copy(prev[-1], bed)
            if not os.path.exists(bed):
                import eleven
                eleven.sound_effect("very subtle warm lo-fi background music bed, soft mellow keys and light "
                                    "brushed drums, no vocals, seamless loop", bed, seconds=20)
        elif args.bed != "none":
            bed = args.bed
        mastered = os.path.join(work, "master.wav")
        stats = audio_post.master(audio, narration, bed, mastered)
        print(f"master: {stats['input_i']} LUFS, true peak {stats['input_tp']} dBTP")
        audio = mastered
    final = os.path.join(out, "final.mp4")
    # Too many drawtext filters in one ffmpeg run use up the memory at HD sizes (the process
    # gets killed). Burn the captions in lossless passes of at most 30 filters, then finish
    # with the last batch.
    parts = vf.split(",drawtext=")
    parts = [parts[0]] + ["drawtext=" + p for p in parts[1:]]
    batches = [",".join(parts[i:i + 30]) for i in range(0, len(parts), 30)]
    src = silent
    for bi, batch in enumerate(batches[:-1]):
        tmp = os.path.join(work, f"cap_pass{bi}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", batch, "-c:v", "libx264",
                        "-preset", "ultrafast", "-qp", "0", "-pix_fmt", "yuv420p", tmp], check=True)
        src = tmp
    silent, vf = src, batches[-1]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", audio, "-vf", vf,
                    "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest", final], check=True)
    print(f"done: {final}")


if __name__ == "__main__":
    main()
