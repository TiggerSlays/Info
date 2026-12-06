"""Episode 014: "Todd" (huss). Todd shadowboxes you in class; you die of a punch that never landed.
Signature on line 4 (STYLE.md rule 10). Script: ep014_script.md
Render: --polish --fast (normal-speed Dan)."""

TITLE = "Tag the friend who does this in class"

# Sounds come from myinstants.com ("mi:" + pinned clip path; see myinstants.py).
DUMBASS_STING = "mi:/media/sounds/tacobellsound.mp3"      # the signature sting (same as kit.DUMBASS_STING)
WOOSH = "mi:/media/sounds/woosh-punch.mp3"

SFX = {
    8: [("mi:/media/sounds/funeral-march.mp3", 0.02, 4.2, 0.2)],
}

WORD_SFX = [
    ("shadowboxing", WOOSH, 0.5, 0.35, "start", 1),
    ("huss", WOOSH, 0.5, 0.5, "start", 2),
    ("bets", "mi:/media/sounds/cash-register-sound-effect-meme-mp3.mp3", 1.2, 0.45, "end", 3),
    ("dumbass", DUMBASS_STING, 1.2, 0.55, "start", 4),
    ("shadowbox", "mi:/media/sounds/fast-whoosh.mp3", 0.8, 0.35, "start", 5),
    ("dodges", "mi:/media/sounds/slow-motion-punch.mp3", 2.2, 0.45, "start", 5),
    ("landed", "mi:/media/sounds/vine-boom.mp3", 1.1, 0.5, "end", 6),
    ("dead", "mi:/media/sounds/body-fall-sound-effect.mp3", 1.4, 0.55, "start", 6),
    ("huss", "mi:/media/sounds/record-scratch-clean.mp3", 0.6, 0.45, "start", 7),
    ("huss", WOOSH, 0.5, 0.5, "start", 9),
    ("huss", "mi:/media/sounds/gasp_SJHmiqB.mp3", 1.0, 0.45, "end", 9, 1),
    ("dodges", "mi:/media/sounds/record-scratch-clean.mp3", 0.6, 0.4, "start", 10),
    ("dodges", "mi:/media/sounds/omg-bruh-oh-hell-nah.mp3", 3.0, 0.5, "end", 10),
]

LINES = [
    "You're in class, and your friend Todd just starts randomly shadowboxing you.",
    "Huss! Huss! Huss! Huss!",
    "The teacher doesn't stop him. She's placing bets.",
    "And you, being a certified dumbass,",
    "shadowbox him back. Todd dodges a punch you never even fucking threw.",
    "Then he hits you with one that never landed. You drop dead.",
    "The coroner is confused. Cause of death: Huss.",
    "At your funeral, Todd steps up to give the fucking eulogy.",
    "Huss! Huss!",
    "And your dead body fucking dodges.",
]

PAUSE_AFTER = {4: 0.7}          # the signature beat after "certified dumbass,"
TAIL = 2.2                      # hold the freeze frame for the "oh hell nah"

GUY = dict(shirt=(0.3, 0.5, 0.78), pants=(0.22, 0.32, 0.58))
YOU_SEAT = (0.0, 0.05, 0.0)
TODD_AT = (1.0, 0.0, 0.0)
SIT = {"hipR": (-88, 0, -4), "hipL": (-88, 0, 4), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
       "shoulderR": (-35, 0, -10), "elbowR": (-60, 0, 0), "shoulderL": (-35, 0, 10), "elbowL": (-60, 0, 0),
       "_pelvis_z": 0.62}
SIT_GUARD = dict(SIT, shoulderR=(-75, 0, -20), elbowR=(-120, 0, 0), shoulderL=(-75, 0, 20), elbowL=(-120, 0, 0))
# Todd's boxing poses: right hand only, so the left keeps the cereal bowl level (kit.TODD_BOWL fills it in)
T_GUARD = {"shoulderR": (-75, 0, -20), "elbowR": (-120, 0, 0), "hipR": (-10, 0, 0), "hipL": (12, 0, 0),
           "torso": (-6, 0, 0), "head": (6, 0, 0)}
T_JAB = {"shoulderR": (-92, 0, 6), "elbowR": (-4, 0, 0), "hipR": (-10, 0, 0), "hipL": (12, 0, 0),
         "torso": (-10, 0, 18), "head": (8, 0, 0)}
# the Neo lean: knees forward, torso way back, right arm out; the bowl arm compensates for the torso tilt
NEO = {"torso": (-58, 0, 0), "head": (-12, 0, 0), "hipR": (-55, 0, 0), "hipL": (-55, 0, 0),
       "kneeR": (75, 0, 0), "kneeL": (75, 0, 0), "shoulderR": (-20, 75, 0), "elbowR": (-25, 0, 0),
       "shoulderL": (-12, 0, 8), "elbowL": (-20, 0, 0), "_pelvis_z": 0.78}
KIDS = [((0.85, 0.3, 0.3), (0.1, 0.08, 0.06)), ((0.3, 0.7, 0.4), (0.6, 0.4, 0.15)), ((0.9, 0.75, 0.2), (0.2, 0.12, 0.06)),
        ((0.55, 0.35, 0.75), (0.08, 0.06, 0.05)), ((0.95, 0.5, 0.2), (0.35, 0.2, 0.1)), ((0.3, 0.6, 0.85), (0.7, 0.55, 0.3)),
        ((0.8, 0.8, 0.82), (0.15, 0.1, 0.05)), ((0.4, 0.3, 0.25), (0.1, 0.08, 0.06))]


def _hits(words, prefix, end=False):
    import re
    return [(w[2] if end and len(w) > 2 else w[1]) for w in words
            if re.sub(r"[^a-z0-9]", "", w[0].lower()).startswith(prefix)]


def _w(words, prefix, default, end=False, nth=0):
    h = _hits(words, prefix, end)
    return h[nth] if len(h) > nth else default


def _jab(t, f, hold=2):
    """Todd snaps a right jab that lands on frame f, then back to guard."""
    t.pose(max(1, f - 3), T_GUARD)
    t.pose(f, T_JAB)
    t.pose(f + hold, T_JAB)
    t.pose(f + hold + 4, T_GUARD)


def _class(n, look_from=1, look_to=1, board=True, skip=()):
    """The classroom with the kids staring at Todd. Returns the set dict."""
    import math
    from kit import board_text, classroom_set, key, student
    d = classroom_set()
    if board:
        board_text("FRACTIONS", -0.6, 2.0, size=0.18)
        board_text("1/2 + 1/4 = ?", -0.6, 1.62, size=0.14)
    for k, ((x, y), (shirt, hair)) in enumerate(zip(
            [(-1.7, 1.3), (0.0, 1.3), (1.7, 1.3), (-1.7, 2.6), (0.0, 2.6), (1.7, 2.6), (-1.7, 0.0), (1.7, 0.0)], KIDS)):
        if k in skip:
            continue
        kid = student((x, y + 0.05, 0), shirt, hair=hair, name=f"kid{k}")
        ang = math.degrees(math.atan2(TODD_AT[0] - x, -(TODD_AT[1] - y - 0.05)))   # head turn toward Todd
        ang = max(-70, min(70, ang))
        key(kid.head, 1, rot=(0, 0, 0) if look_to > 1 else (math.radians(-8), 0, math.radians(ang)))
        if look_to > 1:
            key(kid.head, look_from + k, rot=(0, 0, 0))
            key(kid.head, look_to + k, rot=(math.radians(-8), 0, math.radians(ang)))
        kid.brows_up(1, 0.02)
    return d


def _todd(loc=TODD_AT, rot=-90):
    import math
    from kit import Todd
    t = Todd(loc=loc, rot_z=math.radians(rot))
    t.pose(1, T_GUARD)
    return t


def _you_seated(pose=SIT, head_turn=28):
    import math
    from kit import Person, cyl, key
    p = Person("you", loc=YOU_SEAT, **GUY)
    p.pose(1, dict(pose, head=(0, 0, head_turn)))
    cyl(0.008, 0.16, (0, -0.03, -0.02), (0.95, 0.8, 0.2), p.hand("R"), rot=(math.radians(70), 0, 0))   # pencil
    key(p.head, 1, rot=(0, 0, math.radians(head_turn)))
    return p


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: Todd jabbing an inch from your face, bowl level. You frozen with a pencil. The class turns around."""
    from kit import camera, push_in
    td = _w(words, "todd", 40)
    _class(n, look_from=td - 6, look_to=td + 2)
    you = _you_seated(head_turn=22)
    you.brows_up(1, 0.035)
    t = _todd()
    f = 1
    while f < n - 4:
        _jab(t, f, hold=1)
        f += 8
    t.chew(1, n, rate=5)
    cam, tgt = camera((0.5, 0.05, 1.45), offset=(0.0, -2.1, 0.05), lens=24)
    push_in(cam, 1, n, 0.12)


def shot_2(n, words):
    """POV: Todd's fist stops at the lens on every 'Huss'. Dead-eyed, chewing, hair flicking."""
    import math
    from kit import camera, key, shake
    _class(n)
    t = _todd()
    hits = _hits(words, "huss") or [4, 22, 40, 58]
    for h in hits:
        _jab(t, max(4, h), hold=2)
        key(t.head, max(4, h) - 1, rot=(math.radians(8), 0, 0))
        key(t.head, max(4, h) + 1, rot=(math.radians(14), 0, math.radians(6)))
        key(t.head, max(4, h) + 5, rot=(math.radians(8), 0, 0))
    t.chew(1, n, rate=4)
    cam, tgt = camera((1.0, 0.05, 1.6), offset=(-1.15, -0.05, -0.12), lens=22)
    for h in hits:
        shake(cam, max(4, h), max(4, h) + 4, 0.012)


def shot_3(n, words):
    """The teacher at her desk fanning cash, the odds go up on the board: TODD 1:5."""
    import math
    from kit import board_text, camera, cash_fan, hide_until, key, push_in, teacher
    _class(n, board=False, skip=(6, 7))
    pl, be = _w(words, "placing", n // 2), _w(words, "bets", n - 25)
    hd = board_text("TONIGHT'S FIGHT", 0.25, 2.0, size=0.15)
    t1 = board_text("TODD  1:5", 0.25, 1.68, size=0.17)
    t2 = board_text("YOU  500:1", 0.25, 1.38, size=0.17, color=(1.0, 0.6, 0.6))
    for o, f in ((hd, max(2, pl - 10)), (t1, pl), (t2, be)):
        hide_until(o, f)
    tc = teacher((-1.6, -2.55, 0), rot_z=math.pi)
    fan_a = {"shoulderR": (-150, 0, -15), "elbowR": (-30, 0, 0), "shoulderL": (-20, 0, 35), "elbowL": (-100, 0, 0)}
    fan_b = dict(fan_a, shoulderR=(-135, 0, -30), elbowR=(-45, 0, 0))
    for k, f in enumerate(range(1, n, 5)):
        tc.pose(f, fan_a if k % 2 else fan_b)
    cash_fan(tc.hand("R"), (0, -0.03, -0.06), rot=(math.radians(-90), 0, math.pi))
    tc.talk(pl, be + 8, rate=4)
    key(tc.head, 1, rot=(math.radians(-6), 0, 0))
    cam, tgt = camera((-0.55, -2.7, 1.6), offset=(0.55, 3.0, 0.05), lens=19)
    push_in(cam, 1, n, 0.12)


def shot_4(n, words):
    """SIGNATURE: 'And you, being a certified dumbass,' -> fists up, snap zoom into your stupid face. Hold the pause."""
    from kit import camera, dumb_face, dumbass_zoom, push_in
    _class(n)
    you = _you_seated(head_turn=18)
    t = _todd()
    f = 3
    while f < n - 4:
        _jab(t, f, hold=1)
        f += 8
    yo, da = _w(words, "you", 8), _w(words, "dumbass", n - 30)
    you.pose(yo, dict(SIT, head=(0, 0, 18)))
    you.pose(yo + 6, dict(SIT_GUARD, head=(0, 0, 10)))
    you.pose(da - 1, dict(SIT_GUARD, head=(0, 0, 10)))
    you.pose(da + 2, dict(SIT_GUARD, head=(-6, 0, 4)))
    dumb_face(you, da)
    cam, tgt = camera((0.0, 0.05, 1.42), offset=(0.25, -2.0, 0.08), lens=26)
    push_in(cam, 1, da - 2, 0.08)
    dumbass_zoom(cam, tgt, you.head, da)


FIGHT_Y = -1.15
YOU_FIGHT = (-0.3, FIGHT_Y, 0.0)
TODD_FIGHT = (0.85, FIGHT_Y, 0.0)


def _fight_set(n):
    _class(n)


def shot_5(n, words):
    """You flail at the air from three feet away. Todd leans back in slow motion like Neo, bowl dead level."""
    import math
    from kit import Person, key
    _fight_set(n)
    you = Person("you", loc=YOU_FIGHT, **GUY)
    you.root.rotation_euler = (0, 0, math.radians(90))
    t = _todd(loc=TODD_FIGHT)
    tc = _w(words, "todd", n // 3)
    dg = _w(words, "dodges", tc + 6)
    nv = _w(words, "never", dg + 20)
    f, k = 1, 0
    flail_a = dict(__import__("kit").POSES["jab_R"], head=(-10, 0, 0))
    flail_b = dict(__import__("kit").POSES["jab_L"], head=(-10, 0, 0))
    while f < tc - 3:                                       # windmill at nothing
        you.pose(f, flail_a if k % 2 else flail_b)
        f += 3
        k += 1
    you.pose(tc, "guard")
    you.pose(n, "guard")
    you.talk(1, tc - 4, rate=3)
    you.brows_up(nv, 0.04, tilt=0.3)
    t.pose(dg, T_GUARD)
    t.pose(dg + 40, NEO)                                     # slow motion
    t.pose(n, dict(NEO, torso=(-62, 0, 0)))
    for e in t.lids:
        key(e, 1, scale=(1, 1, 1))
    t.chew(1, n, rate=6)
    from kit import camera
    cam, tgt = camera((0.25, FIGHT_Y, 1.25), offset=(0.0, -1.65, 0.15), lens=16)
    # the Matrix orbit around Todd while he leans (round to his front)
    import math as m
    key(cam, dg, loc=(0.25, FIGHT_Y - 1.65, 1.4))
    key(tgt, dg, loc=(0.25, FIGHT_Y, 1.25))
    for i in range(1, 6):
        a = m.radians(-90 - i * 7)
        key(cam, dg + i * 9, loc=(0.85 + 1.5 * m.cos(a), FIGHT_Y + 1.5 * m.sin(a) * 0.95, 1.4 - i * 0.03))
        key(tgt, dg + i * 9, loc=(0.75, FIGHT_Y, 1.1))


def shot_6(n, words):
    """Todd's fist stops an inch from your nose. Beat. You fall straight back like a plank."""
    import math
    from kit import Person, camera, key, shake
    _fight_set(n)
    you = Person("you", loc=YOU_FIGHT, **GUY)
    you.root.rotation_euler = (0, 0, math.radians(90))
    you.pose(1, "guard")
    t = _todd(loc=TODD_FIGHT)
    hi = _w(words, "hits", 12)
    ld = _w(words, "landed", n // 2, end=True)
    dr = _w(words, "drop", ld + 10)
    t.pose(1, dict(NEO, torso=(-62, 0, 0)))
    t.pose(hi - 6, T_GUARD, root_loc=TODD_FIGHT)
    t.pose(hi - 2, T_GUARD, root_loc=(0.7, FIGHT_Y, 0))
    t.pose(hi, T_JAB, root_loc=(0.7, FIGHT_Y, 0))
    t.pose(n, T_JAB, root_loc=(0.7, FIGHT_Y, 0))
    t.chew(1, n, rate=6)
    you.pose(hi - 1, "guard")
    you.pose(hi + 2, dict(POSES_YOU_FLINCH))
    you.pose(dr, dict(POSES_YOU_FLINCH))
    you.brows_up(hi + 1, 0.045)
    key(you.mouth, hi + 1, scale=(0.8, 1, 4))
    # the plank: pivot on the heels, straight back (away from Todd), with a little bounce
    key(you.root, 1, loc=YOU_FIGHT, rot=(0, 0, math.radians(90)))
    key(you.root, dr, loc=YOU_FIGHT, rot=(0, 0, math.radians(90)))
    key(you.root, dr + 4, rot=(math.radians(-30), 0, math.radians(90)))
    key(you.root, dr + 8, loc=(YOU_FIGHT[0], FIGHT_Y, 0.13), rot=(math.radians(-90), 0, math.radians(90)))
    key(you.root, dr + 10, loc=(YOU_FIGHT[0], FIGHT_Y, 0.16), rot=(math.radians(-86), 0, math.radians(90)))
    key(you.root, dr + 12, loc=(YOU_FIGHT[0], FIGHT_Y, 0.13), rot=(math.radians(-90), 0, math.radians(90)))
    for e in you.eyes:
        key(e, dr + 7, scale=(1, 1, 1))
        key(e, dr + 8, scale=(1, 1, 0.1))
    cam, tgt = camera((0.15, FIGHT_Y, 1.3), offset=(-0.2, -1.65, 0.1), lens=16)
    key(cam, ld - 2, loc=(-0.05, FIGHT_Y - 1.65, 1.4))
    key(tgt, ld - 2, loc=(0.15, FIGHT_Y, 1.3))
    key(cam, ld + 2, loc=(-0.2, FIGHT_Y - 1.2, 1.55))                 # punch in on the near-miss
    key(tgt, ld + 2, loc=(-0.2, FIGHT_Y, 1.55))
    key(cam, dr + 2, loc=(-0.2, FIGHT_Y - 1.2, 1.55))
    key(tgt, dr + 2, loc=(-0.2, FIGHT_Y, 1.55))
    key(cam, dr + 9, loc=(0.6, FIGHT_Y - 1.45, 1.6))
    key(tgt, dr + 9, loc=(-1.0, FIGHT_Y, 0.4))
    shake(cam, dr + 8, dr + 16, 0.03)


POSES_YOU_FLINCH = {"shoulderR": (-75, 0, -20), "elbowR": (-120, 0, 0), "shoulderL": (-75, 0, 20),
                    "elbowL": (-120, 0, 0), "torso": (6, 0, 0), "head": (-10, 0, 0)}


def shot_7(n, words):
    """The morgue. The coroner scratches his head over the sheet. Close-up of the form: CAUSE OF DEATH: HUSS."""
    import math
    from kit import box, camera, clipboard, coroner, cut, float_text, hide_until, key, morgue_set, push_in, \
        sheet_body, shake, text, unique_emit_mat
    morgue_set()
    sheet_body((0, 0, 0.905))
    c = coroner((0.25, 0.65, 0))
    scratch_a = {"shoulderR": (-160, 0, -25), "elbowR": (-115, 0, 0), "shoulderL": (-55, 0, 10), "elbowL": (-50, 0, 0),
                 "head": (8, 0, -10)}
    scratch_b = dict(scratch_a, elbowR=(-125, 0, 0), head=(8, 0, -14))
    for k, f in enumerate(range(1, n, 4)):
        c.pose(f, scratch_a if k % 2 else scratch_b)
    clipboard(c.hand("L"), (0, -0.05, -0.02), rot=(math.radians(-60), 0, 0), label="REPORT")
    c.brows_up(1, 0.035, tilt=0.4)
    co = _w(words, "confused", 30)
    float_text("?", (0.55, 0.5, 2.15), co, co + 40, color=(1, 0.85, 0.2), size=0.3, rise=0.35)
    float_text("?", (0.0, 0.5, 2.25), co + 8, co + 50, color=(1, 0.85, 0.2), size=0.22, rise=0.3, drift=-0.2)
    # the form, off to the side, shot in close-up
    fx, fy, fz = 3.0, -1.0, 1.2
    box((0.62, 0.03, 0.82), (fx, fy, fz), (0.55, 0.38, 0.22), bevel=0.01)
    box((0.54, 0.01, 0.7), (fx, fy - 0.02, fz - 0.03), (0.98, 0.98, 0.95), bevel=0)
    box((0.2, 0.04, 0.06), (fx, fy - 0.025, fz + 0.38), (0.75, 0.75, 0.78), bevel=0.005, metal=0.7)
    ink = (0.1, 0.1, 0.12)
    for body, z, s in (("CORONER'S REPORT", 0.25, 0.042), ("NAME:  YOU", 0.13, 0.035), ("TIME:  10:42 AM", 0.06, 0.035),
                       ("CAUSE OF DEATH:", -0.04, 0.042)):
        t = text(body, (fx - 0.24, fy - 0.03, fz + z), ink, size=s, extrude=0.0)
        t.data.align_x = "LEFT"
    for i in range(3):
        box((0.44, 0.003, 0.004), (fx, fy - 0.026, fz - 0.27 - i * 0.05), (0.6, 0.6, 0.65), bevel=0)
    hs = _w(words, "huss", n - 15)
    huss = text("HUSS", (fx, fy - 0.035, fz - 0.15), (0.85, 0.05, 0.05), size=0.13, extrude=0.0,
                rot=(math.pi / 2, math.radians(-8), 0))
    huss.data.materials[0] = unique_emit_mat((0.85, 0.05, 0.05), 0.8, "huss")
    hide_until(huss, hs)
    key(huss, hs, scale=1.6)
    key(huss, hs + 3, scale=1.0)
    from kit import _glow_light
    _glow_light("form", (fx - 0.3, fy - 0.9, fz + 0.6), (1.0, 0.97, 0.9), 80, radius=0.5)
    ca = _w(words, "cause", n // 2)
    cam, tgt = camera((0.1, 0.3, 1.25), offset=(0.6, -2.6, 0.55), lens=24)
    push_in(cam, 1, ca - 1, 0.12)
    cut(cam, tgt, ca, (fx, fy - 0.95, fz + 0.02), (fx, fy, fz))
    key(cam, n, loc=(fx, fy - 0.8, fz + 0.0))
    shake(cam, hs, hs + 6, 0.012)


def _church(you_in=True):
    """The funeral. Returns (set dict, corpse or None)."""
    import math
    from kit import Person, ToddMom, cash_fan, coroner, corpse, key, pigeon, teacher, tear_run, tux_on_pigeon
    d = __import__("kit").church_set()
    body = corpse((0.88, 4.6, 1.1), scale=0.92, **GUY) if you_in else None
    sit = dict(SIT, shoulderR=(-30, 0, -8), elbowR=(-50, 0, 0), shoulderL=(-30, 0, 8), elbowL=(-50, 0, 0),
               _pelvis_z=0.62)
    m = ToddMom(loc=(-1.25, 2.68, 0), rot_z=math.pi)
    m.pose(1, dict(sit, shoulderR=(-120, 0, -15), elbowR=(-120, 0, 0)))           # hanky to her eye
    tear_run(m.head, 1, 400, side=-1, period=12)
    tear_run(m.head, 5, 400, side=1, period=14)
    pg, neck = pigeon((-0.75, 2.62, 0.48), s=1.0, rot_z=math.pi)
    tux_on_pigeon(pg)
    tc = teacher((1.3, 2.68, 0), rot_z=math.pi)
    tc.pose(1, dict(sit, shoulderR=(-70, 0, 0), elbowR=(-60, 0, 0)))
    cash_fan(tc.hand("R"), (0, -0.03, -0.05), rot=(math.radians(-90), 0, math.pi))
    co = coroner((2.35, 1.58, 0), rot_z=math.pi)
    co.pose(1, sit)
    mourners = [(-2.4, 2.68), (-1.6, 1.58), (-2.5, 1.58), (0.9, 1.58), (1.6, 0.48), (-1.2, 0.48), (-2.2, -0.62),
                (2.5, -0.62)]
    for k, (x, y) in enumerate(mourners):
        p = Person(f"mourner{k}", shirt=(0.08, 0.08, 0.1), pants=(0.08, 0.08, 0.1),
                   hair=[(0.1, 0.08, 0.06), (0.5, 0.35, 0.15), (0.8, 0.8, 0.82)][k % 3], loc=(x, y, 0))
        p.root.rotation_euler = (0, 0, math.pi)
        p.pose(1, dict(sit, head=(12, 0, 0)))
    return d, body, dict(mom=m, pigeon=(pg, neck), teacher=tc, coroner=co)


def shot_8(n, words):
    """Todd walks up the aisle with his cereal and takes the podium. Mom sobbing, the pigeon in a tux."""
    import math
    from kit import Todd, camera, cut, key, push_in
    d, body, crowd = _church()
    t = Todd(loc=(0, 0.2, 0), rot_z=math.pi)
    gv = _w(words, "give", n // 2)
    f, k = 1, 0
    key(t.root, 1, loc=(0, 0.2, 0), rot=(0, 0, math.pi))
    key(t.root, gv - 1, loc=(0, 3.4, 0), rot=(0, 0, math.pi))
    while f < gv - 1:
        t.pose(f, "walk_a" if k % 2 else "walk_b")
        f += 8
        k += 1
    t.pose(gv, "stand", root_loc=(1.75, 4.95, 0.3), root_rot=(0, 0, 0))     # at the podium, facing the crowd
    t.pose(n, "stand")
    t.chew(gv, n, rate=5)
    cam, tgt = camera((0, 3.0, 1.2), offset=(0.0, -6.0, 0.9), lens=24)
    push_in(cam, 1, gv - 1, 0.15)
    cut(cam, tgt, gv, (1.4, 2.9, 1.95), (1.75, 4.95, 1.85), lens=28)
    key(cam, n, loc=(1.45, 3.2, 1.95))
    del body, crowd


def _coffin_todd():
    import math
    from kit import Todd
    t = Todd(loc=(0.3, 3.82, 0), rot_z=math.pi)                  # facing the coffin (and the camera behind it)
    return t


T_DOWN_GUARD = dict(T_GUARD, torso=(14, 0, 0), head=(18, 0, 0))
T_DOWN_JAB = dict(T_JAB, shoulderR=(-62, 0, 6), torso=(20, 0, 18), head=(22, 0, 0))


def _down_jab(t, f, hold=2):
    t.pose(max(1, f - 3), T_DOWN_GUARD)
    t.pose(f, T_DOWN_JAB)
    t.pose(f + hold, T_DOWN_JAB)
    t.pose(f + hold + 4, T_DOWN_GUARD)


def shot_9(n, words):
    """Todd shadowboxes the open coffin: 'Huss! Huss!' The crowd gasps."""
    from kit import camera, key, push_in
    d, body, crowd = _church()
    t = _coffin_todd()
    t.pose(1, T_DOWN_GUARD)
    hits = _hits(words, "huss") or [3, 30]
    for h in hits:
        _down_jab(t, max(4, h))
    t.chew(1, n, rate=5)
    g = _w(words, "huss", n - 10, end=True, nth=1)
    m = crowd["mom"]
    gasp = dict(SIT, shoulderR=(-150, 0, -30), elbowR=(-110, 0, 0), shoulderL=(-150, 0, 30), elbowL=(-110, 0, 0),
                _pelvis_z=0.62)
    m.pose(g - 2, dict(SIT, shoulderR=(-120, 0, -15), elbowR=(-120, 0, 0), _pelvis_z=0.62))
    m.pose(g + 2, gasp)
    key(m.mouth, g, scale=(0.9, 1, 5))
    m.brows_up(g, 0.04)
    tc = crowd["teacher"]
    tc.pose(g + 2, dict(SIT, shoulderR=(-170, 0, 0), elbowR=(-20, 0, 0), _pelvis_z=0.62))      # cash up: still betting
    pg, neck = crowd["pigeon"]
    import math
    key(neck, g - 1, rot=(0, 0, 0))
    key(neck, g + 2, rot=(math.radians(-25), 0, 0))
    cam, tgt = camera((-0.15, 3.95, 1.15), offset=(0.1, 2.0, 1.05), lens=20)
    push_in(cam, 1, n, 0.1)
    del d, body


def shot_10(n, words):
    """Todd swings again and your corpse leans out of the way like Neo. Freeze frame."""
    import math
    from kit import camera, key
    d, body, crowd = _church()
    t = _coffin_todd()
    t.pose(1, T_DOWN_GUARD)
    bo = _w(words, "body", 15)
    dg = _w(words, "dodges", bo + 12)
    t.pose(dg - 3, T_DOWN_GUARD)
    t.pose(dg + 4, dict(T_DOWN_JAB, shoulderR=(-50, 0, 6), torso=(28, 0, 18)))
    t.chew(1, dg, rate=5)
    # the corpse dodges: sits up out of the punch, leans back, arms out, eyes still shut
    body.pose(dg - 1, __import__("kit").CORPSE_REST)
    dodge = {"torso": (55, 0, -25), "head": (-30, 0, 0), "shoulderR": (-30, 80, 0), "elbowR": (-30, 0, 0),
             "shoulderL": (-30, -80, 0), "elbowL": (-30, 0, 0)}
    body.pose(dg + 18, dodge)
    body.pose(dg + 30, dict(dodge, torso=(60, 0, -30)))
    m = crowd["mom"]
    gasp = dict(SIT, shoulderR=(-150, 0, -30), elbowR=(-110, 0, 0), shoulderL=(-150, 0, 30), elbowL=(-110, 0, 0),
                _pelvis_z=0.62)
    m.pose(1, gasp)
    key(m.mouth, dg + 6, scale=(0.9, 1, 5))
    cam, tgt = camera((-0.3, 4.1, 1.2), offset=(0.3, 1.85, 0.95), lens=20)
    key(cam, dg, loc=(0.0, 5.95, 2.15))
    key(cam, dg + 26, loc=(-0.1, 5.75, 2.05))                   # creep in, then freeze
    key(tgt, dg + 26, loc=(-0.4, 4.3, 1.25))
    del d
    _ = math
