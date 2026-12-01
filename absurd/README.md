# absurd: deadpan nonsense-advice shorts

Makes 9:16 shorts in the "absurd fake life hack" format. A calm narrator gives ridiculous advice in a serious tutorial voice, every phrase is animated literally in simple 3D, and one-word captions pop in the center of the screen. Everything is made in this repo: 3D in Blender (headless), narration with Piper (free, local), captions and edit with ffmpeg.

## Make an episode

```bash
python3 make_video.py episodes/ep001.py --out ../runs/absurd_ep001        # 720x1280 draft
python3 make_video.py episodes/ep001.py --out ../runs/absurd_ep001 --hd   # 1080x1920 final
python3 make_video.py episodes/ep001.py --out ../runs/absurd_ep001 --shots 3,5   # redo some shots
```

**Narration and sound:** the default narrator is ElevenLabs (`--tts eleven`, voice `brian`; also `eric`, `daniel`, `bill`, or any voice ID via `--voice`). ElevenLabs returns exact character timings, so captions sync perfectly. Each episode's `SFX` dict generates sound effects with ElevenLabs and mixes them under the narration (`--no-sfx` to skip). `--tts piper` uses the free local voice instead. Narration and effects are cached, so only changed lines or effects cost credits.

**Captions:** one word at a time, popping in with a slight overshoot. The strongest word of each line is yellow.

**Look:** soft shadows, ambient occlusion, gradient skies, textured grass, depth of field. Characters blink (`auto_blink`), raise or furrow eyebrows (`brows_up`) and can talk (`talk`).

Output: `final.mp4`, with shot files, narration and per-line audio in `work/`. Shots that already exist at the right length are reused, so editing one shot only re-renders that one.

**Requirements** (all installed in this environment): Blender 4.x, `xvfb` (a virtual display, so Eevee renders headless), `ffmpeg`, `piper-tts` plus a voice model (default `~/.local/share/piper/en_US-ryan-high.onnx`), and optionally `faster-whisper` for word-accurate caption timing.

## Writing an episode

Copy `episodes/ep001.py`. Set `LINES` (one line per shot) and write a `shot_N(n)` function for each line, where `n` is the shot length in frames (it comes from the narration).

**Script template (keep it under ~25 seconds):**

1. **Weird problem:** "If your [object] starts [human activity]…"
2. **The wrong fix:** "most people will [absurd but calm action]."
3. **"This is a mistake."** A deadpan close-up, always.
4. **"Instead, …"** 2–3 escalating literal actions. Each must be showable in one shot.
5. **Loop ending:** "And just like that, [the opening, flipped]." It should flow back into line 1 so people rewatch.

**Rules that make it work:** one action per shot; every noun on screen; the narrator never laughs; no music; cut on every line.

## The kit (`kit.py`)

- **Character:** `Person(...)` is a rigged character (pivot joints). Use `.pose(frame, "pose_name", root_loc=..., root_rot=...)`. Poses: `stand, walk_a/b, arms_up, throw_back/fwd, push/push_b, ride/ride_b, crouch, tuck, hold_horn, shrug, point, nod`. `frank=True` gives a Frankenstein head; change the colors for other characters.
- **Motion helpers:** `walk`, `fly` (arc plus spin plus shrink), `hide_until`, `world_pos`, `key`.
- **Sets:** `kitchen_set`, `backyard_set`, `street_set`, `rooftop_set`.
- **Props:** `microwave`, `paper`, `paper_stack`, `sofa`, `rubber_duck`, `goose`, `trombone`, `moon`, `bank`, `filing_cabinet`, `dirt_mound`, `tree`, `house`, plus primitives `box/ball/cyl/cone/torus/text` and `googly_eyes` (put eyes on anything).
- **Camera:** `camera(target, offset, lens)`, `push_in`, `shake`.

New props and sets are just new functions built from primitives. Add them as episodes need them.
