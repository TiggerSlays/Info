"""Sound effects from myinstants.com (the project's sound source; see STYLE.md for the copyright note).

In an episode, a sound prompt that starts with "mi:" comes from myinstants instead of ElevenLabs:
    "mi:/media/sounds/door-creak-sfx.mp3"   a pinned clip (reproducible; preferred)
    "mi:door creak"                         the first search result for that text

CLI:  python3 myinstants.py search "door creak" [N]     -> lists titles + pinnable paths
      python3 myinstants.py get "mi:..." out.wav [secs]  -> fetch + clean one clip
Downloads are cached in runs/_sounds/myinstants/ (gitignored). Each clip is trimmed of leading
silence, cut to `secs` with a short fade, loudness-normalised and written as mono 44.1 kHz WAV.
"""
from __future__ import annotations

import html
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request

BASE = "https://www.myinstants.com"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"}
CACHE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "runs", "_sounds", "myinstants")
_PLAY = re.compile(r"play\('(/media/sounds/[^']+\.mp3)'")
_TITLE = re.compile(r'class="instant-link[^"]*">([^<]*)<')


def _get(url: str, timeout: int = 30) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read()


def search(query: str, n: int = 10) -> list[tuple[str, str]]:
    """[(title, '/media/sounds/....mp3'), ...] for a search."""
    page = _get(f"{BASE}/en/search/?name={urllib.parse.quote_plus(query)}").decode("utf-8", "replace")
    paths, titles = _PLAY.findall(page), [html.unescape(t).strip() for t in _TITLE.findall(page)]
    out, seen = [], set()
    for i, p in enumerate(paths):
        if p not in seen:
            seen.add(p)
            out.append((titles[i] if i < len(titles) else os.path.basename(p), p))
    return out[:n]


def download(path: str) -> str:
    """Cache a /media/sounds/... mp3 locally; returns the local file."""
    if not re.fullmatch(r"/media/sounds/[A-Za-z0-9_.%()\-]+\.mp3", path):
        raise ValueError(f"not a myinstants sound path: {path!r}")
    os.makedirs(CACHE, exist_ok=True)
    local = os.path.join(CACHE, os.path.basename(urllib.parse.unquote(path)))
    if not os.path.exists(local):
        data = _get(BASE + path, timeout=60)
        if len(data) < 1000:
            raise RuntimeError(f"download too small for {path}")
        with open(local + ".part", "wb") as f:
            f.write(data)
        os.replace(local + ".part", local)
    return local


def resolve(spec: str) -> str:
    """'mi:/media/sounds/x.mp3' or 'mi:search words' -> /media/sounds/x.mp3"""
    s = spec[3:] if spec.startswith("mi:") else spec
    s = s.strip()
    if s.startswith("/media/sounds/"):
        return s
    hits = search(s, 1)
    if not hits:
        raise RuntimeError(f"no myinstants results for {s!r}")
    return hits[0][1]


def fetch(spec: str, wav_path: str, seconds: float | None = None) -> str:
    """Download, clean and write one clip to wav_path. Returns the myinstants path used."""
    path = resolve(spec)
    src = download(path)
    af = ["silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02"]
    if seconds:
        fade = min(0.15, seconds * 0.25)
        af += [f"atrim=0:{seconds}", f"afade=t=out:st={max(0.0, seconds - fade):.3f}:d={fade:.3f}"]
    af += ["loudnorm=I=-16:TP=-1.5:LRA=11", "aresample=44100"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", ",".join(af), "-ac", "1", wav_path], check=True)
    return path


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "search":
        for title, p in search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 10):
            print(f"{p}\t{title}")
    elif len(sys.argv) >= 4 and sys.argv[1] == "get":
        print(fetch(sys.argv[2], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else None))
    else:
        print(__doc__)
