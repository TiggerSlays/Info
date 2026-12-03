"""Episode 005: "The smoke detector that won't stop chirping"  — script: ep005_script.md"""

TITLE = "Send this to the person whose smoke detector chirps at 4am"

CHIRP = "single short high-pitched smoke detector low battery chirp, one beep, clean"

# per shot: (sound, when 0-1, seconds, volume)
SFX = {
    1: [(CHIRP, 0.0, 0.6, 0.5), ("record scratch", 0.5, 0.8, 0.5), ("night crickets ambience", 0.0, 3.0, 0.2)],
    2: [("cassette tape rewind whoosh", 0.0, 0.8, 0.5)],
    6: [("shovel patting down dirt twice", 0.02, 1.2, 0.4)],
    7: [("single owl hoot at night", 0.78, 1.0, 0.4)],
    8: [("cold arctic wind with soft crunching snow footsteps", 0.0, 3.0, 0.35)],
    10: [("match strike and ignite", 0.03, 0.6, 0.6), ("big house fire roaring and crackling", 0.15, 3.0, 0.45)],
    11: [("loud smoke alarm beeping repeatedly, three fast beeps pattern", 0.2, 3.0, 0.4), ("fire crackling", 0.0, 3.0, 0.3)],
}

# word-synced sounds: (word prefix, sound, seconds, volume, "start"|"end"[, line[, nth occurrence]])
WORD_SFX = [
    ("chirp", CHIRP, 0.6, 0.5, "end"),                                       # every "chirp/chirps/chirping"
    ("out", "plastic battery cover snapping open", 0.6, 0.55, "start", 3),
    ("trash", "metal trash can lid slammed shut", 0.7, 0.55, "start", 5, 0),
    ("and", CHIRP, 0.6, 0.5, "end", 7, 0),                                   # the priest chirps in the pause
    ("detector", "horror movie string sting", 1.5, 0.45, "start", 9),
    ("detector", CHIRP, 0.6, 0.5, "end", 9),
]

LINES = [
    "There's a priest chirping in your backyard. And it's entirely your fault.",
    "Four a.m. Your smoke detector chirps. Every... forty... seconds.",
    "So you rip the battery out.",
    "[deadpan] It keeps chirping.",
    "So you throw it in the trash. The trash chirps.",
    "So you bury it in the backyard... and the ground fucking chirps.",
    "So you call a priest. And... yeah. You saw how that went.",
    "So you move to Iceland. New house. No smoke detector.",
    "[whispers] There's a smoke detector.",
    "So you burn the whole fucking house down.",
    "[sighs] And for the first time ever... it does its job.",
]

GUY = dict(shirt=(0.3, 0.5, 0.78), pants=(0.2, 0.22, 0.3))      # you: blue tee, grey sweatpants


def _hits(words, prefix, end=False):
    """Frames of words starting with `prefix` (start frame, or end frame with end=True)."""
    import re
    out = []
    for w in words:
        if re.sub(r"[^a-z]", "", w[0].lower()).startswith(prefix):
            out.append(w[2] if end and len(w) > 2 else w[1])
    return out


def _first(words, prefix, default, end=False):
    h = _hits(words, prefix, end)
    return h[0] if h else default


def _yard_night():
    from kit import backyard_set, box, moon, night
    night()
    backyard_set()
    moon((-8, 45, 16), r=3)
    for x in (-2, 2):
        box((0.92, 0.1, 0.92), (x, 6.42, 1.98), (1.0, 0.8, 0.45), emit=2.0, bevel=0)


def _guy_with_shovel(loc, rot_z=0):
    import math
    from kit import Person, shovel
    guy = Person("you", loc=loc, **GUY)
    guy.root.rotation_euler = (0, 0, math.radians(rot_z))
    hold = {"shoulderR": (-25, 0, 0), "elbowR": (-25, 0, 0), "shoulderL": (0, -4, 0), "elbowL": (-8, 0, 0)}
    guy.pose(1, hold)
    shovel(guy.hand("R"), loc=(0, -0.02, 0.0), rot=(math.radians(50), 0, 0))
    return guy, hold


def _priest_scene():
    """The cold-open staging (shared by shots 1 and 7)."""
    from kit import Priest, grave
    _yard_night()
    mound, glow = grave((0, 2.6, 0))
    pr = Priest(loc=(0, 4.3, 0))
    pr.pose(1, {"shoulderL": (-62, 0, 18), "elbowL": (-70, 0, 0), "shoulderR": (-100, 0, -10), "elbowR": (-30, 0, 0),
                "head": (4, 0, 0)})
    pr.glow(1, True, 40)
    return pr


def _bedroom(clock="4:00"):
    from kit import alarm_clock, bed, bedroom_set, ceiling, night, nightstand
    night()
    bedroom_set(night=True)
    ceiling()
    bed((0, 2.1, 0))
    nightstand((1.3, 2.9, 0))
    return alarm_clock((1.3, 2.85, 0.6), label=clock)


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """COLD OPEN: chirping priest over a grave, snap-zoom, then you holding the shovel."""
    from kit import camera, key, shake
    pr = _priest_scene()
    guy, hold = _guy_with_shovel((1.7, 1.6, 0), rot_z=35)
    guy.brows_up(1, -0.012)
    pr.chirp(1)
    for f in _hits(words, "chirp", end=True):
        pr.chirp(f)
    cut = _first(words, "and", int(n * 0.55))
    cam, tgt = camera((0, 4.3, 1.86), offset=(0, -4.2, -0.5), lens=30)
    key(cam, 1, loc=(0, 0.1, 1.36))
    key(cam, 6, loc=(0, 2.95, 1.8))              # snap zoom into his face
    key(cam, cut - 1, loc=(0, 3.05, 1.82))
    key(tgt, 1, loc=(0, 4.3, 1.86))
    key(tgt, cut - 1, loc=(0, 4.3, 1.86))
    head = (1.7, 1.6, 1.86)
    key(cam, cut, loc=(head[0] + 0.62, head[1] - 1.3, 1.78))   # cut: you, blank, holding a shovel
    key(cam, n, loc=(head[0] + 0.55, head[1] - 1.15, 1.78))
    key(tgt, cut, loc=(head[0], head[1], 1.62))
    key(tgt, n, loc=(head[0], head[1], 1.64))
    guy.blink(min(n - 4, cut + 28))
    for fc in cam.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"


def shot_2(n, words):
    """4 a.m. You in bed, eyes wide open. The googly-eyed smoke detector on the ceiling."""
    import math
    from kit import Person, blanket, camera, chirp_flash, key, push_in, shake, smoke_detector
    _bedroom("4:00")
    guy = Person("you", loc=(0, 0.95, 0.72), **GUY)
    guy.root.rotation_euler = (math.radians(-90), 0, 0)
    guy.pose(1, "stand")
    guy.brows_up(1, 0.035)
    for e in guy.eyes:
        key(e, 1, scale=(1.25, 1.25, 1.25))
    blanket((0, 1.6, 0.8), size=(1.66, 1.6, 0.12))
    det = smoke_detector((0.0, 2.6, 2.7), s=1.0, ceiling=True)
    for f in _hits(words, "chirp", end=True):
        chirp_flash(det, f)
        guy.brows_up(f, 0.05)
        guy.brows_up(f + 10, 0.035)
    cam, _ = camera((0.0, 2.65, 1.75), offset=(1.2, -1.4, -0.2), lens=20)
    shake(cam, 1, 8, 0.05)
    push_in(cam, 10, n, 0.1)


def shot_3(n, words):
    """You on a wobbly chair, yanking the battery out. Triumph."""
    from kit import Person, battery_9v, camera, chair, jiggle, smoke_detector
    _bedroom("4:01")
    smoke_detector((0.6, 0.6, 2.7), s=1.0, ceiling=True, battery_door=True)
    ch = chair((0.89, 0.75, 0))
    guy = Person("you", loc=(0.89, 0.8, 0.5), **GUY)
    battery_9v(guy.hand("R"), loc=(0, 0, 0.02))
    out = _first(words, "out", int(n * 0.75))
    reach = {"shoulderR": (-168, -4, 0), "elbowR": (-6, 0, 0), "shoulderL": (-30, 0, 30), "elbowL": (-40, 0, 0),
             "head": (-25, 0, 0), "torso": (2, 0, 0), "_pelvis_z": 0.86, "kneeR": (12, 0, 0), "kneeL": (12, 0, 0)}
    tug = dict(reach, shoulderR=(-160, -8, 0), torso=(6, 0, -4), head=(-20, 0, 0))
    f, alt = 1, False
    while f < out - 2:
        guy.pose(f, tug if alt else reach)
        alt = not alt
        f += 3
    yank = {"shoulderR": (-105, 0, -10), "elbowR": (-35, 0, 0), "shoulderL": (-20, 30, 0), "elbowL": (-110, 0, 0),
            "head": (10, 0, 12), "torso": (6, 0, 0)}
    guy.pose(out, yank)
    guy.pose(n, yank)
    guy.brows_up(out, 0.04)
    jiggle(ch, 1, n, amount=0.04, rate=3)
    camera((0.8, 0.8, 1.9), offset=(0.6, -3.5, -0.85), lens=24)


def shot_4(n, words):
    """Close-up: no battery, still chirping, smug as hell."""
    from kit import box, camera, chirp_flash, key, night, push_in, smoke_detector, _glow_light
    import math
    night()
    box((8, 0.2, 8), (0, 0.25, 1.5), (0.82, 0.81, 0.78), bevel=0)        # the ceiling, seen from below
    _glow_light("bedside", (1.2, -1.8, 0.4), (1.0, 0.8, 0.6), 60, radius=0.5)
    det = smoke_detector((0, 0, 1.5), s=1.0, battery_door=True)
    for f in _hits(words, "chirp", end=True):
        chirp_flash(det, f, light=25)
        key(det["root"], max(1, f - 1), rot=(0, 0, 0))
        key(det["root"], f + 2, rot=(0, math.radians(-8), 0))
        key(det["root"], f + 10, rot=(0, math.radians(-5), 0))
    cam, _ = camera((0, 0, 1.5), offset=(0.05, -1.25, -0.05), lens=40)
    push_in(cam, 1, n, 0.12)


def shot_5(n, words):
    """Kitchen. Lid slam. The trash can hops when it chirps."""
    import math
    from kit import Person, camera, dark_kitchen, fly, hide_until, key, smoke_detector, trash_can
    dark_kitchen()
    can, lid = trash_can((1.0, 1.0, 0))
    guy = Person("you", loc=(0.15, 1.0, 0), **GUY)
    guy.root.rotation_euler = (0, 0, math.radians(90))
    slam = _first(words, "trash", int(n * 0.33))
    chirps = _hits(words, "chirp", end=True)
    det = smoke_detector((0, 0, 0), s=0.35)
    fly(det["root"], 1, slam - 3, (0.55, 1.0, 1.35), (1.0, 1.0, 1.05), arc=0.5, spin=(360, 0, 0))
    hide_until(det["root"], slam - 2, show=False)
    key(lid, 1, loc=(0, 0.3, 1.1), rot=(math.radians(-75), 0, 0))
    key(lid, slam - 3, loc=(0, 0.3, 1.1), rot=(math.radians(-75), 0, 0))
    key(lid, slam, loc=(0, 0, 0.82), rot=(0, 0, 0))
    guy.pose(1, "throw_fwd")
    guy.pose(slam - 6, {"shoulderR": (-110, 0, 0), "elbowR": (-20, 0, 0), "torso": (-15, 0, 0)})
    guy.pose(slam, {"shoulderR": (-60, 0, 0), "elbowR": (-5, 0, 0), "torso": (-25, 0, 0), "head": (15, 0, 0)})
    guy.pose(slam + 8, {"shoulderR": (-55, 0, 0), "elbowR": (-5, 0, 0), "torso": (-20, 0, 0), "head": (10, 0, 0)})
    guy.pose(n, "stand")
    for f in chirps:
        for k, ff in enumerate((f, f + 9)):
            key(can, ff - 1, loc=(1.0, 1.0, 0), rot=(0, 0, 0))
            key(can, ff + 2, loc=(1.0, 1.0, 0.22 - 0.08 * k), rot=(0, math.radians(6 - 12 * k), 0))
            key(can, ff + 5, loc=(1.0, 1.0, 0), rot=(0, 0, 0))
        guy.brows_up(f, 0.045)
    guy.auto_blink(n)
    camera((0.65, 1.0, 1.1), offset=(0.25, -3.9, 0.45), lens=28)


def shot_6(n, words):
    """Night backyard. Fresh dirt. The ground chirps, glowing red. You, dead inside."""
    from kit import camera, grave, key, key_energy, push_in
    _yard_night()
    mound, glow = grave((0, 2.6, 0))
    guy, hold = _guy_with_shovel((1.25, 1.9, 0), rot_z=40)
    pat = dict(hold, shoulderR=(-70, 0, 20), elbowR=(-35, 0, 0), torso=(-14, 0, 0))
    for f0 in (2, 16):
        guy.pose(f0, hold)
        guy.pose(f0 + 5, pat)
        guy.pose(f0 + 11, hold)
    guy.brows_up(1, -0.015)
    for f in range(1, n, 20):                    # slow ominous pulse
        key_energy(glow, f, 2)
        key_energy(glow, f + 10, 12)
    for f in _hits(words, "chirp", end=True):
        key_energy(glow, f - 1, 5)
        key_energy(glow, f, 160)
        key_energy(glow, f + 10, 12)
        key(mound, f - 1, scale=(0.9, 1.4, 1.0))
        key(mound, f + 1, scale=(0.95, 1.45, 1.25))
        key(mound, f + 5, scale=(0.9, 1.4, 1.0))
        guy.blink(f + 12)
    cam, _ = camera((0.6, 2.4, 0.8), offset=(0.2, -4.4, 0.55), lens=26)
    push_in(cam, 1, n, 0.12)


def shot_7(n, words):
    """Callback to the cold open: the priest chirps, you both just stare."""
    from kit import camera, key, push_in
    pr = _priest_scene()
    guy, hold = _guy_with_shovel((1.7, 1.6, 0), rot_z=35)
    guy.brows_up(1, -0.012)
    ch = _first(words, "and", int(n * 0.45), end=True)
    pr.chirp(ch)
    look = _first(words, "you", int(n * 0.72))
    for p in (guy, pr):
        key(p.head, look - 1, rot=(0, 0, 0))
    key(guy.head, look + 5, rot=(0, 0, -0.55))        # you turn to the camera
    key(pr.head, look + 8, rot=(0, 0, 0.25))          # so does he
    guy.blink(look + 16)
    cam, _ = camera((0.7, 3.0, 1.3), offset=(-0.4, -5.6, 0.3), lens=30)
    push_in(cam, 1, n, 0.1)


def shot_8(n, words):
    """Iceland. Snow, northern lights, a little red house. Peace. Suitcase."""
    import math
    from kit import Person, camera, iceland_set, suitcase, walk
    iceland_set()
    guy = Person("you", loc=(-4, 2.5, 0), **GUY)
    guy.root.rotation_euler = (0, 0, math.radians(128))
    suitcase(guy.hand("R"), loc=(0, 0, -0.02))
    walk(guy, 1, n, (-4.2, 1.6, 0), (-1.2, 4.0, 0), step_frames=9)
    guy.brows_up(1, 0.02, tilt=-0.15)
    camera((-1.8, 4.0, 2.8), offset=(3.6, -7.2, -1.2), lens=24)


def shot_9(n, words):
    """Inside: you slowly look up... it's there. It winks."""
    from kit import Person, box, camera, ceiling, chirp_flash, key, smoke_detector, wink, _glow_light
    from kit import reset_scene
    reset_scene(sky=(0.05, 0.07, 0.15), sky_strength=0.4, sun_energy=0.05)
    wood = (0.55, 0.36, 0.22)
    box((14, 14, 0.2), (0, 0, -0.1), (0.4, 0.27, 0.17), bevel=0)
    box((14, 0.2, 6), (0, 3.0, 3), wood, bevel=0)
    box((0.2, 14, 6), (-3.0, 0, 3), tuple(c * 0.9 for c in wood), bevel=0)
    ceiling(color=(0.62, 0.42, 0.27))
    _glow_light("lamp", (1.5, -0.8, 1.6), (1.0, 0.75, 0.5), 140, radius=0.6)
    guy = Person("you", loc=(0, 0.4, 0), **GUY)
    guy.pose(1, "stand")
    det = smoke_detector((0.0, 0.75, 2.7), s=1.0, ceiling=True)
    cut = _first(words, "detector", int(n * 0.45))
    tail = _first(words, "detector", int(n * 0.8), end=True)
    key(guy.head, 1, rot=(0, 0, 0))
    key(guy.head, cut - 2, rot=(-0.55, 0, 0))         # slowly looks up
    guy.brows_up(1, 0.0)
    guy.brows_up(cut - 2, 0.05)
    cam, tgt = camera((0, 0.4, 1.75), offset=(0.25, -1.6, 0.05), lens=40)
    key(cam, 1, loc=(0.25, -1.2, 1.8))
    key(cam, cut - 1, loc=(0.2, -0.95, 1.72))
    key(tgt, 1, loc=(0, 0.4, 1.75))
    key(tgt, cut - 1, loc=(0, 0.4, 1.78))
    key(cam, cut, loc=(0.05, 0.05, 1.75))             # cut: straight up at the ceiling
    key(cam, n, loc=(0.05, 0.15, 1.85))
    key(tgt, cut, loc=(0.0, 0.76, 2.7))
    key(tgt, n, loc=(0.0, 0.76, 2.7))
    for fc in cam.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    wink(det, tail, side=1)
    chirp_flash(det, tail, light=30)


def shot_10(n, words):
    """The house is on fire. You, holding a match, lit orange, no expression."""
    from kit import Person, camera, flames, iceland_set, key, match_stick, push_in, smoke_puffs
    iceland_set(fire=True)
    fire = flames((0, 8, 0.2), 46, n, spread=(2.9, 2.2), height=5.0, light=9000)
    key(fire, 1, scale=(0.3, 0.3, 0.15))
    key(fire, 14, scale=(1, 1, 1))
    flames((0, 5.9, 1.6), 10, n, spread=(2.2, 0.1), height=1.4, seed=4, light=0)
    guy = Person("you", loc=(0.8, 0.6, 0), **GUY)
    guy.pose(1, {"shoulderR": (-62, 0, -12), "elbowR": (-55, 0, 0)})
    match_stick(guy.hand("R"), loc=(0, -0.04, 0.03))
    guy.brows_up(1, -0.012)
    guy.blink(int(n * 0.7))
    cam, _ = camera((0.8, 0.6, 1.55), offset=(0.6, -3.1, -0.25), lens=28)
    push_in(cam, 1, n, 0.12)


def shot_11(n, words):
    """In the flames: alarm blaring, eyes closed in pure joy. It finally does its job."""
    import math
    from kit import (box, camera, chirp_flash, flames, happy_eyes, key, night, push_in, smoke_detector,
                     smoke_puffs, torus, mat, _glow_light)
    night((0.08, 0.04, 0.03))
    box((10, 0.2, 10), (0, 0.25, 1.5), (0.45, 0.4, 0.36), bevel=0)        # scorched ceiling
    det = smoke_detector((0, 0, 1.5), s=1.0)
    happy_eyes(det)
    _glow_light("fire_front", (0.4, -1.2, 0.6), (1.0, 0.45, 0.12), 35, radius=0.6)
    _glow_light("key", (-0.6, -1.4, 2.2), (0.9, 0.9, 1.0), 25, radius=0.4)
    flames((0, -0.5, -0.1), 26, n, spread=(1.3, 0.25), height=0.9, seed=9, light=140)
    start = _first(words, "and", 20)
    for f in range(4, n - 6, 7):                       # BEEP BEEP BEEP: blaring, happy
        chirp_flash(det, f, light=30)
        key(det["root"], f, rot=(0, math.radians(3 if (f // 7) % 2 else -3), 0))
    for k, f0 in enumerate(range(4, n - 10, 14)):      # alarm sound rings
        ring = torus(0.32, 0.012, (0, -0.1, 1.5), (1, 0.95, 0.85), rot=(math.pi / 2, 0, 0), emit=4)
        key(ring, 1, scale=0.01)
        key(ring, f0 - 1, scale=0.01)
        key(ring, f0, scale=1.0)
        key(ring, f0 + 14, scale=2.6)
        key(ring, f0 + 15, scale=0.01)
    cam, _ = camera((0, 0, 1.5), offset=(0.08, -1.7, -0.25), lens=38)
    push_in(cam, start, n, 0.3)
