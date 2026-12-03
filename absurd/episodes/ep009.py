"""Episode 009: "Todd" (Dad's last wish). Format: the fix that keeps failing, 30-40 s. Script: ep009_script.md
Render: --polish --fast --tempo 1.1"""

TITLE = "He just wanted one thing"

# Sounds come from myinstants.com ("mi:" + pinned clip path; see myinstants.py).
DING = "mi:/media/sounds/ding-sound-effect_1.mp3"
THUD = "mi:/media/sounds/thud-sfx.mp3"
SCRATCH = "mi:/media/sounds/record-scratch-clean.mp3"

SFX = {
    3: [("mi:/media/sounds/instaowl.mp3", 0.0, 1.2, 0.3)],
    10: [("mi:/media/sounds/box-truck-in-reverse-drive.mp3", 0.0, 1.0, 0.25)],
}

WORD_SFX = [
    ("fill", "mi:/media/sounds/stock-whipped-cream.mp3", 2.2, 0.4, "start", 1),
    ("dead", SCRATCH, 0.7, 0.5, "start", 2),
    ("todd", "mi:/media/sounds/slurp-sound-effect_izdG11e.mp3", 1.6, 0.45, "end", 2),
    ("genius", DING, 0.8, 0.4, "start", 3),
    ("sleeps", "mi:/media/sounds/sound-effect-snoring-3.mp3", 2.4, 0.4, "start", 4),
    ("disgusting", "mi:/media/sounds/gagging-gagging.mp3", 1.1, 0.45, "start", 5),
    ("perfect", DING, 0.8, 0.4, "start", 5),
    ("chips", "mi:/media/sounds/eating-chips.mp3", 1.3, 0.5, "end", 6),
    ("guard", "mi:/media/sounds/walkie-talkie_wNKhgyY.mp3", 1.0, 0.35, "end", 7),
    ("todd", "mi:/media/sounds/vine-boom.mp3", 1.2, 0.55, "start", 8),
    ("mustache", THUD, 0.5, 0.35, "end", 8),
    ("firehose", "mi:/media/sounds/fire-in-the-hole-geometry-dash.mp3", 1.4, 0.5, "start", 9),
    ("mouth", "mi:/media/sounds/gulp-gulp-drinking.mp3", 1.2, 0.45, "end", 9),
    ("whale", "mi:/media/sounds/beto-whale-sound-efx.mp3", 1.6, 0.5, "start", 9),
    ("concrete", "mi:/media/sounds/stone-dragging.mp3", 1.2, 0.35, "start", 10),
    ("peace", "mi:/media/sounds/heavenly-ahh.mp3", 1.8, 0.4, "start", 10),
    ("knocks", "mi:/media/sounds/door-knock-sound_TBbtlYE.mp3", 1.2, 0.6, "start", 11),
    ("todd", SCRATCH, 0.8, 0.5, "end", 11),
]

LINES = [
    "I just need to fill my dad's hole with cream.",
    "He's dead. Last wish. But my bitch-ass roommate Todd keeps eating it.",
    "So I fill it at night. Genius!",
    "Todd sleeps in the fucking hole. He brought a pillow.",
    "So I switch to sour cream. Disgusting. Perfect!",
    "Todd brought chips.",
    "So I hire a security guard.",
    "The guard is Todd. In a fucking mustache.",
    "So I bring a firehose of cream. Todd opens his mouth. Like a fucking whale.",
    "So I pour concrete on top. Done. Dad's at peace.",
    "Then the coffin knocks... It's fucking Todd. He's been in there since the funeral.",
]

GUY = dict(shirt=(0.3, 0.5, 0.78), pants=(0.22, 0.32, 0.58))
EDGE = ((-0.8, -0.45, 0), 90)                     # you, standing beside the grave, facing +X (over the hole)
LEVEL = -0.45                                     # cream level in the grave
SPRAY = {"shoulderR": (-52, 0, -14), "elbowR": (-18, 0, 0), "head": (10, 0, 0), "shoulderL": (0, -4, 0),
         "elbowL": (-8, 0, 0)}
SPRAY_THUMB = dict(SPRAY, shoulderL=(-40, 0, 22), elbowL=(-100, 0, 0), head=(0, 0, 30))
PRONE = (1.5708, 0, 0)                            # lying face down, head toward -Y
SUPINE = (-1.5708, 0, 3.1416)                     # lying on the back, head toward -Y


def _hits(words, prefix, end=False):
    import re
    return [(w[2] if end and len(w) > 2 else w[1]) for w in words
            if re.sub(r"[^a-z]", "", w[0].lower()).startswith(prefix)]


def _w(words, prefix, default, end=False, nth=0):
    h = _hits(words, prefix, end)
    return h[nth] if len(h) > nth else default


def _you(pose=None, loc=EDGE[0], rz=EDGE[1]):
    import math
    from kit import Person
    p = Person("you", loc=loc, **GUY)
    p.root.rotation_euler = (0, 0, math.radians(rz))
    p.pose(1, pose or "stand")
    return p


def _hand(p, side="L", frame=1):
    from kit import world_pos
    return world_pos(p.hand(side), frame)


def _can_spray(p, f_on, n, to_z=LEVEL, jitter=False):
    """Can in your right hand, upside down; the cream stream runs from f_on to the end."""
    from kit import cream_can, hide_until, key, stream, world_pos
    from mathutils import Vector
    h = _hand(p, "R")
    can, tip = cream_can(h + Vector((0.02, 0, -0.03)), rot=(0, 0.25, 0))
    tp = world_pos(tip, 1)
    s = stream(tp, (tp.x + 0.03, tp.y, to_z), r=0.018)
    hide_until(s, f_on)
    f = f_on
    while f < n:
        key(s, f, scale=(1.0, 1.0, 1.0))
        key(s, f + 2, scale=(1.25, 1.25, 1.0))
        f += 4
    if jitter:
        base = can.location.copy()
        for f in range(1, n, 3):
            key(can, f, loc=base + Vector((0.0, 0.03 if (f // 3) % 2 else -0.03, 0.02 if (f // 3) % 2 else 0)))
    return can


def _todd_lying(rot, level, x=0.0, scale=1.0, bowl=False):
    from kit import Todd
    t = Todd(loc=(x, 0.95 * scale, level + 0.19), bowl=bowl, scale=scale)
    t.root.rotation_euler = rot
    t.pose(1, "stand")
    return t


def _shut(t, f0=1, f1=None):
    from kit import key
    for e in t.eyes:
        key(e, f0, scale=(1, 1, 0.1))
    if f1 is not None:
        key(t.eyes[0], f1 - 1, scale=(1, 1, 0.1))
        key(t.eyes[0], f1 + 2, scale=(1.2, 1.2, 1.2))


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: low close-up, dead serious, spraying a huge can of whipped cream down out of frame."""
    from kit import camera, cemetery_set, push_in
    cemetery_set("day", fill_level=LEVEL)
    you = _you(SPRAY)
    you.auto_blink(n)
    _can_spray(you, _w(words, "fill", 18), n, to_z=-0.6)
    cam, tgt = camera((-0.5, -0.55, 1.2), offset=(1.25, -1.15, -0.3), lens=30)
    push_in(cam, 1, n, 0.12)


def shot_2(n, words):
    """Pull back: it's Dad's grave. Todd lying face down in the cream, slurping. You keep spraying."""
    import math
    from kit import camera, cemetery_set, cereal_bowl, key
    cemetery_set("day", fill_level=LEVEL)
    you = _you(SPRAY)
    you.auto_blink(n)
    _can_spray(you, 1, n, to_z=LEVEL + 0.1)
    td = _w(words, "todd", 70)
    t = _todd_lying(PRONE, LEVEL)
    f = 1
    while f < td - 8:                                        # slurp: head dips and lifts
        key(t.head, f, rot=(0, 0, 0))
        key(t.head, f + 4, rot=(math.radians(-18), 0, 0))
        f += 8
    key(t.head, td - 2, rot=(0, 0, 0))
    key(t.head, td + 4, rot=(math.radians(-55), 0, 0))       # looks up at you, chewing
    key(t.head, n, rot=(math.radians(-55), 0, 0))
    t.chew(1, n, rate=4)
    from kit import cream_face
    cream_face(t, n=6)
    cereal_bowl(None, (0.27, -0.55, LEVEL + 0.02))
    cam, tgt = camera((-0.4, -0.5, 1.2), offset=(0.9, -0.9, 0.4), lens=32)
    key(cam, 1, loc=(0.4, -1.3, 1.5))
    key(tgt, 1, loc=(-0.5, -0.5, 1.15))
    key(cam, 10, loc=(1.3, -3.5, 2.3))
    key(tgt, 10, loc=(-0.25, -0.2, 0.15))
    key(cam, max(11, td), loc=(1.25, -3.3, 2.2))
    key(cam, n, loc=(1.0, -2.8, 1.9))
    key(tgt, n, loc=(-0.2, -0.35, 0.0))
    cam.data.dof.aperture_fstop = 8.0


def shot_3(n, words):
    """Night, headlamp on, spraying like a maniac. Genius! Thumbs up."""
    from kit import camera, cemetery_set, headlamp, push_in
    cemetery_set("night", fill_level=LEVEL)
    gen = _w(words, "genius", n - 30)
    you = _you(SPRAY)
    you.pose(gen - 2, SPRAY)
    you.pose(gen + 3, SPRAY_THUMB)
    you.pose(n, SPRAY_THUMB)
    you.brows_up(gen, 0.03)
    headlamp(you)
    _can_spray(you, 1, n, jitter=True)
    cam, tgt = camera((-0.45, -0.5, 1.15), offset=(1.5, -1.3, -0.05), lens=28)
    push_in(cam, 1, n, 0.1)


def shot_4(n, words):
    """Flashlight hits the grave: Todd tucked in on the cream with a pillow and blanket. One eye opens."""
    from kit import box, camera, cemetery_set, flashlight_beam, key, pillow
    cemetery_set("night", fill_level=LEVEL)
    t = _todd_lying(SUPINE, LEVEL)
    pw = _w(words, "pillow", n - 25)
    _shut(t, 1, pw)
    f = 1
    while f < n:                                             # big slow snore
        key(t.mouth, f, scale=(1, 1, 1))
        key(t.mouth, f + 9, scale=(0.9, 1, 5.0))
        f += 18
    pillow((0, -0.9, LEVEL + 0.12))
    box((0.74, 1.2, 0.1), (0, 0.3, LEVEL + 0.3), (0.35, 0.5, 0.85), bevel=0.04)            # blanket
    flashlight_beam((-0.9, -1.7, 1.5), (0, -0.55, LEVEL), energy=320.0, size=34)
    cam, tgt = camera((0.0, -0.65, LEVEL + 0.25), offset=(0.85, -0.25, 1.25), lens=28)
    key(cam, 1, loc=(0.95, -0.95, 0.95))
    key(cam, n, loc=(0.82, -0.9, 0.8))


def shot_5(n, words):
    """You pour a bucket of sour cream in, gagging. Perfect! Thumbs up."""
    import math
    from kit import camera, cemetery_set, hide_until, key, sour_bucket, stream, world_pos
    from mathutils import Vector
    d = cemetery_set("day", fill_level=LEVEL, fill_color=(0.93, 0.95, 0.85))
    pour = {"shoulderL": (-62, 0, 8), "elbowL": (-15, 0, 0), "shoulderR": (-58, 0, -8), "elbowR": (-15, 0, 0),
            "head": (8, 0, 0)}
    gag = dict(pour, head=(-20, 0, 15), torso=(8, 0, 0))
    thumb = dict(pour, shoulderR=(-70, 0, -10), elbowR=(-95, 0, 0), head=(0, 0, -25))
    dis, per = _w(words, "disgusting", 60), _w(words, "perfect", n - 25)
    you = _you(pour)
    you.pose(dis - 1, pour)
    you.pose(dis + 3, gag)
    you.pose(dis + 9, dict(gag, head=(15, 0, -10)))
    you.pose(dis + 15, gag)
    you.pose(per - 1, pour)
    you.pose(per + 4, thumb)
    you.pose(n, thumb)
    key(you.mouth, dis + 2, scale=(1.4, 1, 6.0))
    key(you.mouth, per - 2, scale=(1, 1, 1))
    you.brows_up(dis + 2, 0.04, tilt=0.3)
    you.brows_up(per - 2, 0.0)
    h = (_hand(you, "L") + _hand(you, "R")) / 2
    b = sour_bucket(h + Vector((0.12, 0, 0.0)), rot=(0, math.radians(105), 0))
    mouth = world_pos(b, 1) + Vector((0.2, 0, -0.05))
    s = stream(mouth, (mouth.x + 0.15, mouth.y, LEVEL), r=0.05, color=(0.93, 0.95, 0.85))
    hide_until(s, 4)
    key(d["fill"], 1, loc=(0, 0, LEVEL - 0.08))
    key(d["fill"], n, loc=(0, 0, LEVEL + 0.05))
    cam, tgt = camera((-0.55, -0.45, 1.05), offset=(1.25, -1.15, 0.25), lens=28)
    key(cam, 1, loc=(0.7, -1.6, 1.3))
    key(cam, n, loc=(0.55, -1.45, 1.27))


def shot_6(n, words):
    """Todd, waist deep in the sour cream, dips a chip. Crunch. Dead eye contact."""
    from kit import Todd, camera, cemetery_set, chip, chip_bag, hide_until, key
    lvl = -0.1
    cemetery_set("day", fill_level=lvl, fill_color=(0.93, 0.95, 0.85))
    t = Todd(loc=(0, -0.3, -1.2), bowl=False)
    hold = {"shoulderL": (-55, 0, 15), "elbowL": (-65, 0, 0)}
    dip = dict(hold, shoulderR=(-35, 0, -8), elbowR=(-20, 0, 0))
    eat = dict(hold, shoulderR=(-75, 0, 32), elbowR=(-112, 0, 0), head=(-6, 0, 0))
    chip_bag(t.hand("L"), (0, -0.05, 0.08), rot=(1.5708, 0, 0))
    c = chip(t.hand("R"), (0, -0.04, -0.02))
    ch = _w(words, "chips", n // 2)
    t.pose(1, hold)
    t.pose(ch - 10, dip)
    t.pose(ch - 4, dip)
    t.pose(ch + 2, eat)
    t.pose(n, eat)
    hide_until(c, ch + 6, show=False)
    t.chew(ch + 4, n, rate=4)
    t.auto_blink(n)
    key(t.head, 1, rot=(0, 0, 0))
    cam, tgt = camera((0, -0.3, 0.4), offset=(0.6, -1.7, 0.2), lens=30)
    key(cam, 1, loc=(0.65, -2.1, 0.62))
    key(cam, n, loc=(0.55, -1.85, 0.6))


GUARD_STAND = {"hipR": (0, 0, -8), "hipL": (0, 0, 8), "shoulderR": (12, 0, -10), "shoulderL": (12, 0, 10),
               "elbowR": (-25, 0, 0), "elbowL": (-25, 0, 0)}


def _guard(loc=(0.85, 0.85, 0), rz=180, pose="arms_crossed"):
    import math
    from kit import Todd, guard_gear, mustache, cream_face
    t = Todd(loc=loc, rot_z=math.radians(rz), bowl=False)
    guard_gear(t)
    st = mustache(t)
    cream_face(t)
    t.pose(1, pose)
    return t, st


def shot_7(n, words):
    """A security guard stands at the grave, arms crossed, back to us. You nod. Problem solved."""
    from kit import camera, cemetery_set, push_in
    cemetery_set("day", fill_level=LEVEL)
    _guard(pose=GUARD_STAND)
    gd = _w(words, "guard", n // 2)
    you = _you("stand", loc=(-0.65, -1.35, 0), rz=-15)
    you.pose(gd, "stand")
    you.pose(gd + 5, "thumbs_up")
    you.pose(n, "thumbs_up")
    you.auto_blink(n)
    cam, tgt = camera((0.05, 0.35, 0.95), offset=(0.15, -2.9, 0.6), lens=28)
    push_in(cam, 1, n, 0.1)


def shot_8(n, words):
    """The guard turns around: it's Todd. Crooked mustache, cream on his face. The mustache falls off."""
    import math
    from kit import camera, cemetery_set, fly, key
    cemetery_set("day", fill_level=LEVEL)
    t, st = _guard()
    td = _w(words, "todd", 12)
    key(t.root, 1, rot=(0, 0, math.pi))
    key(t.root, max(2, td - 6), rot=(0, 0, math.pi))
    key(t.root, td, rot=(0, 0, math.radians(-8)))
    key(t.root, td + 3, rot=(0, 0, 0))
    t.chew(td + 2, n - 2, rate=5)
    ms = _w(words, "mustache", n - 15, end=True)
    p0 = st.location.copy()
    key(st, ms - 4, loc=p0, rot=(0, 0.25, 0))
    fly(st, ms - 3, ms + 6, p0, (p0.x + 0.05, p0.y - 0.08, -1.55), arc=0.05, spin=(0, 0, 200))
    cam, tgt = camera((0.85, 0.85, 1.62), offset=(-0.05, -1.2, 0.0), lens=40)
    key(cam, 1, loc=(0.75, -0.6, 1.65))
    key(cam, n, loc=(0.78, -0.4, 1.64))


def shot_9(n, words):
    """Firehose of cream. Todd opens his mouth like a whale and swallows the lot. His belly balloons."""
    import math
    from kit import (Todd, belly, camera, cemetery_set, firehose, hide_until, key, stream, world_pos)
    from mathutils import Vector
    cemetery_set("day", fill_level=LEVEL)
    fh, op, wh = _w(words, "firehose", 20), _w(words, "opens", 70), _w(words, "whale", n - 25)
    hose_pose = {"shoulderR": (-50, 0, -18), "elbowR": (-45, 0, 0), "shoulderL": (-50, 0, 18),
                 "elbowL": (-45, 0, 0), "hipR": (-10, 0, 0), "hipL": (14, 0, 0), "torso": (6, 0, 0)}
    you = _you(hose_pose, loc=(-1.45, -0.2, 0), rz=90)
    t = Todd(loc=(0.1, 0.15, -1.2), rot_z=math.radians(-90), bowl=False)
    gulp = {"head": (-35, 0, 0), "shoulderR": (-30, 0, -35), "shoulderL": (-30, 0, 35), "torso": (-8, 0, 0)}
    t.pose(1, "stand")
    t.pose(op, gulp)
    t.pose(n, gulp)
    key(t.mouth, 1, scale=(1, 1, 1))
    key(t.mouth, op, scale=(1, 1, 1))
    key(t.mouth, op + 4, scale=(2.4, 1, 12.0))
    bl = belly(t, (0.96, 0.95, 0.9), size=0.42)
    key(bl, 1, scale=0.5)
    key(bl, op + 2, scale=0.5)
    key(bl, wh, scale=1.3)
    key(bl, n, scale=1.9)
    nz = (_hand(you, "L") + _hand(you, "R")) / 2
    mouth = world_pos(t.mouth, op + 6)
    aim = (mouth - nz).normalized()
    hose, tip = firehose(None, nz, rot=aim.to_track_quat("Y", "Z").to_euler())
    tp = world_pos(tip, 1)
    from kit import cyl
    stream(nz - aim * 0.12, nz + Vector((-0.5, -0.1, -nz.z + 0.05)), r=0.05, color=(0.8, 0.1, 0.1))   # the hose
    cyl(0.05, 3.0, (-3.4, -0.3, 0.05), (0.8, 0.1, 0.1), rot=(0, 1.5708, 0))
    jet = stream(tp, mouth + aim * 0.05, r=0.05)
    hide_until(jet, fh)
    f = fh
    while f < n:
        key(jet, f, scale=(1, 1, 1))
        key(jet, f + 2, scale=(1.3, 1.3, 1))
        f += 4
    you.auto_blink(n)
    cam, tgt = camera((-0.55, -0.05, 0.75), offset=(0.75, -3.0, 0.45), lens=26)
    key(cam, 1, loc=(0.2, -3.05, 1.2))
    key(cam, n, loc=(0.1, -2.6, 1.15))


def shot_10(n, words):
    """Sunset. A cement mixer pours concrete over the grave. Flowers on top. The pigeon pays respects."""
    import math
    from kit import (camera, cemetery_set, fill, flowers, grow, hide_until, key, mixer_truck, pigeon,
                     stream, world_pos, CONCRETE)
    d = cemetery_set("sunset", fill_level=LEVEL)
    con, done, pc = _w(words, "concrete", 15), _w(words, "done", 60), _w(words, "peace", n - 25)
    truck, drum, tip = mixer_truck((2.9, 0.0, 0), rot_z=math.radians(-90))
    key(drum, 1, rot=(math.radians(-12), 0, 0))
    key(drum, n, rot=(math.radians(-12), math.radians(720), 0))
    slab = fill(LEVEL - 0.05, CONCRETE, dollops=False, name="concrete")
    key(slab, 1, loc=(0, 0, LEVEL - 0.05))
    key(slab, con, loc=(0, 0, LEVEL - 0.05))
    key(slab, done, loc=(0, 0, -0.01))
    tp = world_pos(tip, 1)
    s = stream(tp, (0.25, 0.0, -0.3), r=0.07, color=CONCRETE)
    hide_until(s, con)
    hide_until(s, done + 2, show=False)
    fl = flowers((0.05, 0.35, -0.01))
    grow(fl, pc, dur=6)
    pg, neck = pigeon((0.0, d["stone"].location.y, 1.25), s=1.1)
    key(neck, 1, rot=(0, 0, 0))
    key(neck, pc, rot=(math.radians(25), 0, 0))                # head bowed
    you = _you("stand", loc=(-0.85, -0.35, 0), rz=90)
    you.pose(pc, "stand")
    you.pose(pc + 6, dict(POSE_BOW))
    you.pose(n, dict(POSE_BOW))
    cam, tgt = camera((0.3, 0.4, 0.4), offset=(-1.2, -3.6, 1.6), lens=24)
    key(cam, 1, loc=(-1.0, -3.3, 2.0))
    key(cam, n, loc=(-0.85, -2.85, 1.8))
    del d


POSE_BOW = {"head": (25, 0, 0), "shoulderR": (-20, 0, -20), "elbowR": (-60, 0, 0), "shoulderL": (-20, 0, 20),
            "elbowL": (-60, 0, 0)}


def shot_11(n, words):
    """The slab knocks. Cut inside the coffin: Todd lying next to Dad's skeleton, eating cream with a spoon."""
    import math
    from kit import (Todd, camera, cemetery_set, coffin, cream_face, cut, cyl, fill, flowers, hide_until, key,
                     skeleton, splat, _glow_light, CONCRETE)
    d = cemetery_set("sunset", fill_level=None, coffin_in=False)
    coffin((0, 0, -1.2), open_lid=True)
    slab = fill(-0.01, CONCRETE, dollops=False, name="concrete")
    fl = flowers((0.05, 0.35, -0.01))
    kn = _w(words, "knocks", 12)
    its = _w(words, "its", 50)
    for i, f in enumerate((kn, kn + 7, kn + 14)):           # three knocks: the slab and flowers jump
        for o, base in ((slab, -0.01), (fl, -0.01)):
            p = o.location.copy()
            key(o, f - 1, loc=(p.x, p.y, base))
            key(o, f + 1, loc=(p.x, p.y, base + 0.03))
            key(o, f + 3, loc=(p.x, p.y, base))
        splat((0.1 * (i - 1), 0.0, 0.02), 4, f, color=(0.7, 0.7, 0.7), spread=0.25, seed=i, size=0.03)
    hide_until(slab, its, show=False)
    hide_until(fl, its, show=False)
    inner = fill(-1.08, name="cream_in")                     # cream inside the coffin
    hide_until(inner, its)
    skeleton((-0.15, 0.05, -1.08))
    t = Todd(loc=(0.14, 0.82, -0.98), bowl=False, scale=0.85)
    t.root.rotation_euler = (-1.5708, 0, math.pi)
    cream_face(t, n=6)
    spoon = cyl(0.008, 0.16, (0, -0.03, -0.06), (0.8, 0.8, 0.82), t.hand("R"), metal=0.7, rough=0.25)
    del spoon
    rest = {"shoulderR": (-35, 0, 20), "elbowR": (-70, 0, 0)}
    eat = {"shoulderR": (-70, 0, 30), "elbowR": (-95, 0, 0), "head": (0, 0, 0)}
    from kit import cereal_bowl
    cereal_bowl(None, (0.1, -0.28, -0.86))
    f = its
    t.pose(1, rest)
    while f < n - 20:
        t.pose(f, rest)
        t.pose(f + 6, eat)
        f += 14
    sup = _w(words, "funeral", n - 15)
    t.pose(sup - 3, eat)
    t.pose(sup, dict(eat, head=(0, 0, -20)))
    t.pose(n, dict(eat, head=(0, 0, -20)))
    t.chew(its + 6, sup - 4, rate=5)
    t.brows_up(sup, 0.03)
    key(t.mouth, sup + 2, scale=(1.6, 1, 2.2))                # "Sup."
    _glow_light("coffin_light", (0.0, -0.3, -0.25), (1.0, 0.85, 0.65), 0.0)
    lt = [o for o in __import__("bpy").data.objects if o.name.startswith("coffin_light")][0]
    from kit import key_energy
    key_energy(lt, its - 1, 0.0)
    key_energy(lt, its, 18.0)
    cam, tgt = camera((0.0, 0.0, 0.0), offset=(0.85, -1.55, 0.95), lens=32)
    key(cam, 1, loc=(0.85, -1.55, 0.95))
    key(cam, its - 1, loc=(0.7, -1.3, 0.8))
    cut(cam, tgt, its, (0.0, 0.12, 0.6), (0.0, -0.08, -1.1), lens=26)
    key(cam, n, loc=(0.0, 0.1, 0.5))
    del d
