"""Minimal ElevenLabs client: narration with word timings, and sound effects.

The API key is added by this environment's network proxy, so the header below only
carries a placeholder. Elsewhere, set ELEVENLABS_API_KEY.
"""
from __future__ import annotations

import base64
import json
import os
import subprocess
import urllib.error
import urllib.request

API = "https://api.elevenlabs.io"
KEY = os.environ.get("ELEVENLABS_API_KEY", "proxy-injected")

VOICES = {  # premade voices that suit a calm, deadpan narrator
    "adam": "pNInz6obpgDQGcFmaJgB",    # best match for the viral 3D-story narrator (voiceprint test)
    "brian": "nPczCjzI2devNBz1zQrb",
    "eric": "cjVigY5qzO86Huf0OWal",
    "daniel": "onwK4e9ZLuTAKqWW03F9",
    "bill": "pqHfZKP75CvOlQylNhV4",
}


class ElevenError(RuntimeError):
    pass


def _post(path: str, body: dict, accept: str = "application/json") -> bytes:
    req = urllib.request.Request(API + path, data=json.dumps(body).encode(), method="POST",
                                 headers={"xi-api-key": KEY, "Content-Type": "application/json",
                                          "Accept": accept})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        raise ElevenError(f"{e.code} {path}: {e.read()[:300].decode(errors='replace')}") from None


def _mp3_to_wav(mp3: bytes, wav_path: str, rate: int = 44100):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "-", "-ar", str(rate), "-ac", "1", wav_path],
                   input=mp3, check=True)


def speak(text: str, voice: str, wav_path: str, previous_text: str = "", next_text: str = "",
          model: str = "eleven_multilingual_v2", stability: float = 0.55, style: float = 0.0,
          defaults: bool = False):
    """Narrate `text` to a WAV file. Returns [(word, start_s, end_s), ...] from the API's
    character alignment, so captions match the voice exactly."""
    voice_id = VOICES.get(voice.lower(), voice)
    body = {"text": text, "model_id": model}
    if not defaults:
        body["voice_settings"] = {"stability": stability, "similarity_boost": 0.8, "style": style,
                                  "use_speaker_boost": True}
    if previous_text and model != "eleven_v3":   # v3 doesn't take request context
        body["previous_text"] = previous_text
    if next_text and model != "eleven_v3":
        body["next_text"] = next_text
    data = json.loads(_post(f"/v1/text-to-speech/{voice_id}/with-timestamps?output_format=mp3_44100_128", body))
    _mp3_to_wav(base64.b64decode(data["audio_base64"]), wav_path)
    al = data.get("alignment") or data.get("normalized_alignment")
    words, cur, start, end = [], "", None, 0.0
    for ch, a, b in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if ch.isspace():
            if cur:
                words.append((cur, start, end))
            cur, start = "", None
            continue
        if start is None:
            start = a
        cur += ch
        end = b
    if cur:
        words.append((cur, start, end))
    # drop v3 delivery tags such as [sighs] from the caption words
    return [w for w in words if not (w[0].startswith("[") or w[0].endswith("]"))]


def sound_effect(prompt: str, wav_path: str, seconds: float | None = None, influence: float = 0.45):
    """Generate a sound effect from a text description into a WAV file."""
    body = {"text": prompt, "prompt_influence": influence}
    if seconds:
        body["duration_seconds"] = max(0.5, min(22.0, seconds))
    _mp3_to_wav(_post("/v1/sound-generation", body, accept="audio/mpeg"), wav_path)


def credits_left() -> tuple[int, int]:
    req = urllib.request.Request(API + "/v1/user/subscription", headers={"xi-api-key": KEY})
    with urllib.request.urlopen(req, timeout=30) as r:
        d = json.loads(r.read())
    return d["character_count"], d["character_limit"]
