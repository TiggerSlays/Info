"""Voice polish and final mastering.

- cap_silence: shorten every pause inside the narration to at most 0.3 s (word timings
  are shifted to match, so captions stay in sync)
- VOCAL_CHAIN: high-pass, gentle de-ess, light compression
- master: narration + sound effects + a quiet background bed ducked under the voice,
  normalised to -14 LUFS integrated, true peak <= -1 dBTP, 48 kHz stereo
"""
from __future__ import annotations

import json
import subprocess
import wave

import numpy as np

RATE = 48000
VOCAL_CHAIN = ("highpass=f=80,deesser=i=0.2:m=0.5:f=0.5:s=o,"
               "acompressor=threshold=-22dB:ratio=2:attack=8:release=120")


def decode(path: str, rate: int = RATE) -> np.ndarray:
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(rate), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0


def write_wav(path: str, audio: np.ndarray, rate: int = RATE):
    data = (np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes()
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(data)


def cap_silence(src: str, dst: str, words, max_gap: float = 0.3, edge: float = 0.05,
                thresh_db: float = -42.0, rate: int = RATE):
    """Shorten pauses longer than max_gap (and trim the ends to `edge`). Returns the words
    with shifted times and the new duration."""
    a = decode(src, rate)
    hop = int(0.01 * rate)
    n = len(a) // hop
    rms = np.sqrt(np.mean(a[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    loud = 20 * np.log10(rms) > thresh_db
    if not loud.any():
        write_wav(dst, a, rate)
        return words, len(a) / rate
    first, last = int(np.argmax(loud)), int(n - 1 - np.argmax(loud[::-1]))
    cuts = []                                    # (start_s, end_s) spans to delete
    lead = first * 0.01
    if lead > edge:
        cuts.append((0.0, lead - edge))
    i = first
    while i <= last:
        if not loud[i]:
            j = i
            while j <= last and not loud[j]:
                j += 1
            dur = (j - i) * 0.01
            if dur > max_gap:
                mid = (i + j) / 2 * 0.01
                cuts.append((mid - (dur - max_gap) / 2, mid + (dur - max_gap) / 2))
            i = j
        else:
            i += 1
    tail_start = (last + 1) * 0.01
    if len(a) / rate - tail_start > edge:
        cuts.append((tail_start + edge, len(a) / rate))
    keep, prev = [], 0
    for s, e in cuts:
        keep.append(a[prev:int(s * rate)])
        prev = int(e * rate)
    keep.append(a[prev:])
    out = np.concatenate(keep)
    write_wav(dst, out, rate)

    def shift(t):
        removed = 0.0
        for s, e in cuts:
            if t >= e:
                removed += e - s
            elif t > s:
                removed += t - s
        return max(0.0, t - removed)
    new_words = [(w, shift(s), shift(e)) for w, s, e in words]
    return new_words, len(out) / rate


def vocal_chain(src: str, dst: str):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", VOCAL_CHAIN, "-ar", str(RATE), "-ac", "1", dst],
                   check=True)


def _loudnorm_stats(src: str, graph_prefix: str = "") -> dict:
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-af",
                        f"{graph_prefix}loudnorm=I=-14:TP=-1:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1]
    return json.loads(txt)


def master(voice_mix: str, voice_only: str, bed: str | None, dst: str, bed_db: float = -24.0):
    """Mix a ducked bed under the voice+SFX mix, then two-pass loudnorm to -14 LUFS / -1 dBTP,
    48 kHz stereo WAV."""
    pre = dst.replace(".wav", "_pre.wav")
    if bed:
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                    voice_mix], capture_output=True, text=True, check=True).stdout)
        bed_long = dst.replace(".wav", "_bed.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", bed, "-t", f"{dur:.3f}",
                        "-ar", str(RATE), "-ac", "1", "-af", "afade=t=in:d=0.5", bed_long], check=True)
        bed = bed_long
        graph = (f"[2]volume={bed_db}dB,aformat=channel_layouts=mono[bed];"
                 f"[1]aformat=channel_layouts=mono[side];"
                 f"[bed][side]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=350[duck];"
                 f"[0]aformat=channel_layouts=mono[v];[v][duck]amix=inputs=2:normalize=0:duration=first[m]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", voice_mix, "-i", voice_only, "-i", bed,
                        "-filter_complex", graph, "-map", "[m]", "-ar", str(RATE), pre], check=True)
    else:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", voice_mix, "-ar", str(RATE), pre], check=True)
    st = _loudnorm_stats(pre)
    ln = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={st['input_i']}:measured_TP={st['input_tp']}:"
          f"measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true")
    norm = dst.replace(".wav", "_norm.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pre, "-af", ln, "-ar", str(RATE), "-ac", "2", norm], check=True)
    # loudnorm can undershoot; measure and apply the exact remaining gain, with a limiter
    # (oversampled peak detection) so the true peak stays at or below -1 dBTP
    st = _loudnorm_stats(norm)
    gain = -14.0 - float(st["input_i"])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", norm, "-af",
                    f"volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.84:attack=1:release=60:level=disabled,"
                    f"aresample={RATE}", "-ac", "2", dst], check=True)
    return _loudnorm_stats(dst)
