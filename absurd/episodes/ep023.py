"""Episode 023: "Never Hire a Drunk Hypnotist". User-written narration, all 18 lines word for word, Dan at 2x speed
(--tempo 2.0, matched to the reference TikTok's ~5 words/s). Todd (the roommate) is the drunk hypnotist: top hat,
red nose, a bottle and a pocket watch. You become a human microwave: a glass turntable appears under you, you glow
yellow, hum and slowly spin, then scream DING. Signature on line 2. Render: --polish --fast --hd --tempo 2.0.
Script: ep023_script.md"""

TITLE = "Never Hire a Drunk Hypnotist"

BASS = "mi:/media/sounds/taco-bell-boosted.mp3"
DING = "mi:/media/sounds/ding-sound-effect_1.mp3"
HUM = "mi:/media/sounds/normal-microwave.mp3"
RING = "mi:/media/sounds/ringing_phone-mike_koenig-1503628110.mp3"

WORD_SFX = [
    ("bedroom", "mi:/media/sounds/1-xxx-chicka-bow-bow.mp3", 1.6, 0.3, "end", 1),
    ("dumbass", BASS, 1.4, 0.5, "start", 2),
    ("dumbass", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.35, "start", 2),
    ("hypnotist", "mi:/media/sounds/hypnosis_c2KhdOi.mp3", 1.6, 0.35, "start", 3),
    ("microwave", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.35, "start", 6),
    ("touches", "mi:/media/sounds/cartoon-boing_7vRWDlc.mp3", 0.8, 0.3, "start", 7),
    ("humming", HUM, 2.4, 0.4, "start", 7),
    ("ding", DING, 1.0, 0.55, "start", 7),
    ("calls", RING, 1.2, 0.3, "start", 8),
    ("calls", RING, 1.2, 0.3, "start", 9),
    ("calls", RING, 1.2, 0.3, "start", 10),
    ("exorcist", "mi:/media/sounds/dun-dun-dun-sound-effect-brass_8nFBccR.mp3", 1.6, 0.35, "end", 10),
    ("burrito", HUM, 2.0, 0.3, "start", 11),
    ("shut", "mi:/media/sounds/shhhh-quitr.mp3", 1.2, 0.5, "start", 11),
    ("perfectly", DING, 1.0, 0.55, "end", 12),
    ("restaurant", "mi:/media/sounds/cha-chingg-se.mp3", 1.0, 0.35, "end", 14),
    ("dating", "mi:/media/sounds/meme-violin-sad-violin.mp3", 3.5, 0.3, "start", 18),
    ("fifty", "mi:/media/sounds/cha-chingg-se.mp3", 1.0, 0.35, "start", 4),
    ("alcoholic", "mi:/media/sounds/gulp-gulp-drinking.mp3", 1.2, 0.4, "start", 5),
    ("alcoholic", "mi:/media/sounds/casbi-hiccup.mp3", 0.8, 0.45, "end", 5),
    ("business", "mi:/media/sounds/cha-chingg-se.mp3", 1.0, 0.4, "start", 13),
    ("paid", "mi:/media/sounds/sadtrombone.swf.mp3", 1.6, 0.35, "end", 15),
    ("damage", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.4, "start", 16),
    ("chicken", DING, 1.0, 0.45, "end", 17),
]

LINES = [
    "Your girlfriend tells you she wants to spice things up in the bedroom.",
    "But you, being a certified dumbass,",
    "decide to hire a hypnotist.",
    "For fifty bucks, this guy promises to fix your sex life.",
    "Unfortunately, he's also a fucking alcoholic.",
    "Halfway through the session, he accidentally hypnotizes you into thinking you're a microwave.",
    "Every time your girlfriend touches you, you start humming for thirty seconds and scream DING.",
    "She calls your mother.",
    "Your mother calls a priest.",
    "The priest calls an exorcist.",
    "The exorcist shows up, puts a frozen burrito on your lap and tells everyone to shut the fuck up.",
    "Thirty seconds later, the burrito is perfectly cooked.",
    "Your girlfriend immediately sees a business opportunity.",
    "Six months later, you're working fourteen-hour shifts at a Mexican restaurant.",
    "You're not getting paid.",
    "You've got third-degree emotional damage.",
    "And every Tuesday, some fat bastard comes in and asks you to defrost his chicken.",
    "Meanwhile, your girlfriend is dating the fucking hypnotist.",
]

PAUSE_AFTER = {2: 0.4}
TAIL = 0.6

GUY = dict(shirt=(0.9, 0.5, 0.15), pants=(0.2, 0.25, 0.4))
HAIR = (0.22, 0.13, 0.06)
GF = dict(shirt=(0.75, 0.12, 0.3), hair=(0.55, 0.32, 0.12))
SUIT = (0.28, 0.1, 0.38)
GLOW = (1.0, 0.82, 0.35)

SIT = {"hipR": (-88, 0, -4), "hipL": (-88, 0, 4), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
       "shoulderR": (-10, 6, 0), "shoulderL": (-10, -6, 0), "elbowR": (-30, 0, 0), "elbowL": (-30, 0, 0),
       "_pelvis_z": 0.62}
STIFF = {"shoulderR": (0, 0, -3), "shoulderL": (0, 0, 3), "elbowR": (0, 0, 0), "elbowL": (0, 0, 0),
         "head": (0, 0, 0)}
DING_POSE = {"shoulderR": (-170, 0, -15), "shoulderL": (-170, 0, 15), "elbowR": (0, 0, 0), "elbowL": (0, 0, 0),
             "head": (-12, 0, 0)}
PHONE_EAR = {"shoulderR": (-30, 0, -50), "elbowR": (-140, 0, 0), "head": (5, 0, -10)}
SIT_LAP = dict(SIT, shoulderR=(-35, 0, 8), shoulderL=(-35, 0, -8), elbowR=(-45, 0, 0), elbowL=(-45, 0, 0))


def _hits(words, prefix, end=False):
    import re
    return [(w[2] if end and len(w) > 2 else w[1]) for w in words
            if re.sub(r"[^a-z0-9]", "", w[0].lower()).startswith(prefix)]


def _w(words, prefix, default, end=False, nth=0):
    h = _hits(words, prefix, end)
    return h[nth] if len(h) > nth else default


def _r(d):
    import math
    return math.radians(d)


def _you(loc=(0, 0, 0), rot=0, pose="stand", name="you"):
    from kit import Person
    p = Person(name, loc=loc, hair=HAIR, **GUY)
    p.root.rotation_euler = (0, 0, _r(rot))
    p.pose(1, pose)
    return p


def _gf(loc=(0, 0, 0), rot=0, name="gf"):
    from kit import woman
    return woman(name, loc, rot_z=_r(rot), **GF)


def _hypnotist(loc=(0, 0, 0), rot=0, name="hyp"):
    """Todd moonlighting as a hypnotist: his stained tank top and messy hair, plus a top hat, a red drinker's nose
    and flushed cheeks. self.bottle in the left fist, self.watch (a pendulum pivot: rotate about local Y) hanging
    from the right fist."""
    from kit import Todd, ball, box, cyl, empty, top_hat
    p = Todd(loc, rot_z=_r(rot), bowl=False)
    top_hat(p.head, (0, 0, 0.27))
    ball(0.034, (0, -0.19, 0.06), (0.85, 0.15, 0.15), p.head)                             # red nose
    for side in (-1, 1):
        ball(0.03, (side * 0.09, -0.155, 0.03), (0.95, 0.45, 0.45), p.head, scale=(1, 0.4, 0.7))  # flushed cheeks
    b = empty(name + "_bottle", (0, 0, -0.11), p.hand("L"))
    cyl(0.04, 0.2, (0, 0, -0.02), (0.15, 0.45, 0.2), b, rough=0.15)
    cyl(0.016, 0.08, (0, 0, 0.11), (0.15, 0.45, 0.2), b, rough=0.15)
    box((0.07, 0.005, 0.07), (0, -0.042, -0.02), (0.95, 0.9, 0.7), b, bevel=0)           # label
    p.bottle = b
    w = empty(name + "_watch", (0, 0, -0.08), p.hand("R"))
    cyl(0.004, 0.3, (0, 0, -0.15), (0.85, 0.7, 0.25), w, metal=0.9, rough=0.25)            # chain
    cyl(0.055, 0.015, (0, 0, -0.32), (0.9, 0.75, 0.25), w, rot=(_r(90), 0, 0), metal=0.9, rough=0.2)
    cyl(0.045, 0.017, (0, 0, -0.32), (0.97, 0.97, 0.94), w, rot=(_r(90), 0, 0))
    p.watch = w
    p.pose(1, {"shoulderL": (-35, 0, 15), "elbowL": (-85, 0, 0)})
    return p


def _swing(watch, f0, f1, amp=35, period=16, wild_from=None):
    from kit import key
    import math
    for f in range(f0, f1 + 1, 2):
        a = amp * (1.8 if wild_from and f >= wild_from else 1.0)
        key(watch, f, rot=(0, _r(a * math.sin(2 * math.pi * (f - f0) / period)), 0))


def _swig(p, f, side="L", hold=10):
    """Bottle up to the mouth and back."""
    up = {"shoulderL": (-95, 0, -35), "elbowL": (-110, 0, 0), "head": (-25, 0, 0)}
    p.pose(f, {"shoulderL": (-35, 0, 15), "elbowL": (-85, 0, 0), "head": (0, 0, 0)})
    p.pose(f + 5, up)
    p.pose(f + 5 + hold, up)
    p.pose(f + 10 + hold, {"shoulderL": (-35, 0, 15), "elbowL": (-85, 0, 0), "head": (0, 0, 0)})


def _sway(p, f0, f1, base_rot, amp=8, period=26):
    from kit import key
    import math
    for f in range(f0, f1 + 1, 3):
        key(p.root, f, rot=(_r(amp * 0.4 * math.sin(2 * math.pi * f / period)), _r(amp * math.sin(2 * math.pi * f / (period * 1.3))),
                            _r(base_rot)))


def _bedroom(fill=70):
    """Bedroom: back wall y=3.5, side wall x=-4, bed (head at the wall) at (0.9, 2.25). Warm lamp + face fill."""
    from kit import _glow_light, bed, bedroom_set, nightstand, reset_scene, wall_note
    reset_scene(sky=(0.5, 0.55, 0.7), sky_strength=0.3, sun_energy=0.3)
    bedroom_set(night=True)
    bed((0.9, 2.25, 0), blanket=(0.75, 0.2, 0.3))
    nightstand((-0.35, 3.0, 0))
    wall_note((2.4, 3.38, 1.6), "LIVE\nLAUGH\nLOVE", size=(0.5, 0.45), font=0.07)
    _glow_light("bed_fill", (0, -3.0, 2.0), (1.0, 0.95, 0.9), fill, radius=1.4)
    _glow_light("bed_top", (0.5, 0.8, 2.8), (1.0, 0.85, 0.7), 60, radius=1.0)


def _turntable(loc, f0):
    """The glass microwave plate that appears under you. Returns its root (spin it about Z)."""
    from kit import clear_mat, cyl, empty, grow, torus
    root = empty("plate", loc)
    g = cyl(0.62, 0.03, (0, 0, 0.016), (0.85, 0.92, 0.95), root)
    g.data.materials[0] = clear_mat((0.85, 0.92, 0.95), alpha=0.35, name="plate_glass")
    torus(0.45, 0.012, (0, 0, 0.034), (0.75, 0.82, 0.86), root)
    root.scale = (1, 1, 1)
    grow(root, f0, dur=5, axis=0)
    grow(root, f0, dur=5, axis=1)
    return root


def _microwave_on(p, f0, f1, loc, base_rot=0, turns=1.0, plate=True, light=55):
    """You as a running microwave: plate under you, slow spin, yellow glow, slight hum-vibration."""
    from kit import _glow_light, key, key_energy
    pl = _turntable(loc, f0) if plate else None
    glow = _glow_light(p.root.name + "_glow", (0, -0.45, 1.2), GLOW, 0, p.root, radius=0.5)
    key_energy(glow, f0 - 1, 0)
    key_energy(glow, f0 + 3, light)
    key_energy(glow, f1, light)
    key_energy(glow, f1 + 1, 0)
    for f in range(f0, f1 + 1, 2):
        t = (f - f0) / max(1, f1 - f0)
        a = base_rot + 360 * turns * t
        key(p.root, f, rot=(0, 0, _r(a)), loc=(loc[0] + 0.006 * ((f // 2) % 2), loc[1], loc[2]))
        if pl:
            key(pl, f, rot=(0, 0, _r(a)))
    return glow


def _burrito(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), frozen=True, name="burrito"):
    """A foil burrito lying along X. Frost crystals in self-named 'frost' children."""
    from kit import ball, cyl, empty
    import random
    root = empty(name, loc, parent)
    root.rotation_euler = rot
    cyl(0.055, 0.26, (0, 0, 0), (0.8, 0.8, 0.82), root, rot=(0, _r(90), 0), metal=0.85, rough=0.3)
    ball(0.055, (0.13, 0, 0), (0.8, 0.8, 0.82), root, metal=0.85, rough=0.3, scale=(0.5, 1, 1))
    ball(0.055, (-0.13, 0, 0), (0.95, 0.8, 0.55), root, scale=(0.4, 1, 1))                 # tortilla end
    frost = []
    if frozen:
        r = random.Random(3)
        for k in range(14):
            x = r.uniform(-0.12, 0.12)
            a = r.uniform(0, 6.28)
            import math
            frost.append(ball(0.012, (x, 0.056 * math.cos(a), 0.056 * math.sin(a)), (0.85, 0.95, 1.0), root,
                              emit=0.6, rough=0.2))
    return root, frost


def _papel_picado(y, z, x0, x1, n=12):
    """Strings of colourful cut-paper flags across the restaurant."""
    from kit import box, cyl
    cols = [(0.95, 0.25, 0.4), (0.2, 0.7, 0.9), (0.98, 0.8, 0.2), (0.4, 0.8, 0.3), (0.9, 0.45, 0.1), (0.7, 0.35, 0.85)]
    cyl(0.004, x1 - x0, ((x0 + x1) / 2, y, z), (0.9, 0.9, 0.9), rot=(0, _r(90), 0))
    for k in range(n):
        x = x0 + (k + 0.5) * (x1 - x0) / n
        box((0.2, 0.004, 0.24), (x, y, z - 0.13), cols[k % len(cols)], bevel=0)


def _restaurant():
    """A bright generic Mexican restaurant: tiled floor, terracotta back wall y=3.0, counter along y=1.6."""
    from kit import _glow_light, box, checker_mat, menu_board, neon, reset_scene
    reset_scene(sky=(0.85, 0.75, 0.6), sky_strength=0.5, sun_energy=0.6)
    fl = box((14, 14, 0.1), (0, 0, -0.05), (0.75, 0.5, 0.35), bevel=0)
    fl.data.materials[0] = checker_mat((0.82, 0.55, 0.38), (0.92, 0.85, 0.7), scale=3.0, rough=0.5)
    box((14, 0.2, 5), (0, 3.0, 2.5), (0.85, 0.45, 0.25), bevel=0)                         # terracotta wall
    box((0.2, 14, 5), (-3.5, 0, 2.5), (0.95, 0.85, 0.55), bevel=0)
    box((3.4, 0.7, 1.0), (0, 1.6, 0.5), (0.2, 0.55, 0.5), bevel=0.02)                      # counter
    box((3.5, 0.8, 0.06), (0, 1.6, 1.03), (0.9, 0.85, 0.75), bevel=0.01)
    for k, c in enumerate([(0.95, 0.25, 0.4), (0.98, 0.8, 0.2), (0.2, 0.7, 0.9), (0.4, 0.8, 0.3)]):
        box((0.85, 0.02, 0.18), (-1.27 + 0.85 * k, 1.24, 0.75), c, bevel=0)                  # tile strip
    menu_board((0.0, 2.88, 2.25), [("BURRITO", "$9"), ("TACOS", "$4"), ("NACHOS", "$6"),
                                   ("HUMAN MICROWAVE", "FREE"), ("CHURROS", "$3"), ("HORCHATA", "$2")],
               w=2.8, h=0.95)
    neon("BURRITOS", (-2.2, 2.88, 2.4), size=0.32, color=(0.2, 1.0, 0.5))
    _papel_picado(1.0, 2.9, -3.3, 3.3)
    _papel_picado(-0.4, 2.9, -3.3, 3.3, n=13)
    _glow_light("rest_main", (0, 0.2, 2.9), (1.0, 0.92, 0.8), 140, radius=1.5)
    _glow_light("rest_fill", (0, -3.0, 1.8), (1.0, 0.95, 0.9), 70, radius=1.4)


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: your girlfriend sits on the end of the bed, eyebrows up, purring the request. Red chili peppers and
    'SPICE IT UP' pop above her. You stand there blank, then your eyes go wide."""
    from kit import camera, cone, empty, float_text, key, push_in
    _bedroom()
    gf = _gf((0.55, 1.3, 0), rot=-25)
    gf.pose(1, dict(SIT, shoulderL=(-20, 0, 30), elbowL=(-60, 0, 0), _pelvis_z=0.6))
    you = _you((-0.75, 0.25, 0), rot=55)
    sp = _w(words, "spice", n // 2)
    bd = _w(words, "bedroom", n - 25)
    gf.talk(3, bd + 6, rate=4)
    gf.brows_up(sp, 0.035, tilt=0.3)
    gf.pose(sp, dict(SIT, shoulderR=(-60, 0, -20), elbowR=(-90, 0, 0), shoulderL=(-20, 0, 30), elbowL=(-60, 0, 0),
                     head=(0, 8, -8), _pelvis_z=0.6))
    for e in gf.eyes[:1]:                                                                     # wink
        key(e, bd, scale=1.0)
        key(e, bd + 3, scale=(1, 1, 0.1))
        key(e, bd + 9, scale=(1, 1, 0.1))
        key(e, bd + 12, scale=1.0)
    for k in range(3):
        c = empty(f"chili{k}", (0.25 + 0.3 * k, 0.6, 2.1 + 0.08 * (k % 2)))
        cone(0.05, 0.005, 0.24, (0, 0, 0), (0.9, 0.08, 0.05), c, rot=(0, _r(100), 0))
        cone(0.02, 0.012, 0.05, (-0.125, 0, 0.01), (0.2, 0.6, 0.15), c, rot=(0, _r(90), 0))
        key(c, 1, scale=0.001)
        key(c, sp + 2 * k - 1, scale=0.001)
        key(c, sp + 2 * k + 4, scale=1.4)
        key(c, sp + 2 * k + 8, scale=1.0)
        key(c, n, loc=(0.25 + 0.3 * k, 0.6, 2.35 + 0.08 * (k % 2)), rot=(0, 0, _r(30 * (k - 1))))
    float_text("SPICE\nIT UP", (0.55, 0.55, 1.75), sp, n, color=(1.0, 0.25, 0.15), size=0.16, rise=0.15, drift=0.0)
    for e in you.eyes:
        key(e, bd, scale=1.0)
        key(e, bd + 5, scale=1.45)
    you.brows_up(bd + 5, 0.03)
    cam, tgt = camera((0.0, 0.6, 1.2), offset=(0.15, -3.3, 0.3), lens=26)
    push_in(cam, 1, n, 0.12)


def shot_2(n, words):
    """SIGNATURE."""
    from kit import camera, signature
    _bedroom()
    you = _you((-0.75, 0.25, 0), rot=10)
    _gf((0.55, 1.3, 0), rot=-25).pose(1, dict(SIT, _pelvis_z=0.6))
    head = (-0.75, 0.25, 1.79)
    cam, tgt = camera(head, offset=(0.25, -1.6, 0.05), lens=30)
    signature(cam, tgt, you, _w(words, "dumbass", n // 2))


def shot_3(n, words):
    """'Hire a hypnotist': a purple smoke puff and he's there - top hat, red nose, bottle in hand. He bows and
    swings his pocket watch. A '$50 - HYPNOTIST' card pops up. You and your girlfriend look on."""
    from kit import ball, camera, float_text, key, push_in
    import random
    _bedroom()
    hy = _hypnotist((0.3, 0.5, 0), rot=0)
    hi = _w(words, "hypnotist", n // 3)
    key(hy.root, 1, scale=0.001)
    key(hy.root, hi - 1, scale=0.001)
    key(hy.root, hi + 4, scale=1.08)
    key(hy.root, hi + 7, scale=1.0)
    r = random.Random(4)
    for k in range(9):
        b = ball(0.18 * r.uniform(0.7, 1.3), (0.3 + r.uniform(-0.4, 0.4), 0.45, r.uniform(0.2, 1.8)),
                 (0.65, 0.4, 0.85), emit=0.3, rough=1.0)
        key(b, 1, scale=0.001)
        key(b, hi - 2, scale=0.001)
        key(b, hi + 3, scale=1.4)
        key(b, hi + 16, scale=0.001)
    hy.pose(hi + 6, {"shoulderR": (-80, 0, -10), "elbowR": (-10, 0, 0), "torso": (0, 0, 0)})
    hy.pose(hi + 14, {"shoulderR": (-80, 0, -10), "elbowR": (-10, 0, 0), "torso": (30, 0, 0)})        # bow
    hy.pose(n, {"shoulderR": (-80, 0, -10), "elbowR": (-10, 0, 0), "torso": (0, 0, 0)})
    _swing(hy.watch, hi + 6, n)
    you = _you((-1.0, 0.0, 0), rot=60)
    gf = _gf((1.5, 0.3, 0), rot=-60)
    for p in (you, gf):
        for e in p.eyes:
            key(e, hi, scale=1.0)
            key(e, hi + 4, scale=1.4)
    float_text("TODD THE\nHYPNOTIST", (0.3, 0.3, 2.25), hi + 4, n, color=(1.0, 0.85, 0.2), size=0.15, rise=0.1, drift=0.0)
    cam, tgt = camera((0.2, 0.4, 1.25), offset=(0.0, -3.4, 0.25), lens=26)
    push_in(cam, 1, n, 0.12)


def shot_6(n, words):
    """The session: you sit on a chair staring at the swinging watch. He swigs, hiccups ('HIC!'), sways and the
    watch goes wild. On 'microwave' a thought bubble pops over your head with a microwave in it and your face
    goes stiff."""
    from kit import ball, camera, chair, cut, float_text, key, microwave, push_in
    _bedroom()
    chair((-0.5, 0.6, 0))
    you = _you((-0.5, 0.5, 0))
    you.pose(1, SIT)
    hy = _hypnotist((0.55, 0.0, 0), rot=-65)
    hy.pose(1, {"shoulderR": (-85, 0, 5), "elbowR": (-5, 0, 0), "shoulderL": (-35, 0, 15), "elbowL": (-85, 0, 0)})
    se = _w(words, "session", n // 4, end=True)
    ac = _w(words, "accidentally", n // 2)
    mi = _w(words, "microwave", n - 25)
    _swing(hy.watch, 1, n, wild_from=se)
    _swig(hy, max(4, se - 14), hold=8)
    float_text("HIC!", (0.6, -0.2, 2.0), se, se + 25, color=(0.4, 1.0, 0.4), size=0.14, rise=0.3, drift=0.1)
    _sway(hy, se, n, -65, amp=9)
    key(hy.watch, 1, scale=1.0)
    for e in you.eyes:
        key(e, 1, scale=1.0)
        key(e, ac, scale=1.0)
        key(e, ac + 6, scale=1.5)
    # thought bubble with a microwave
    bub = []
    for k, (dx, dz, r) in enumerate([(0.18, 0.45, 0.04), (0.3, 0.62, 0.06)]):
        b = ball(r, (-0.5 + dx, 0.45, 1.5 + dz), (0.97, 0.97, 0.97))
        bub.append(b)
    big = ball(0.36, (-0.05, 0.5, 2.55), (0.97, 0.97, 0.97), scale=(1.25, 0.5, 0.95))
    bub.append(big)
    mw = microwave((-0.05, 0.3, 2.42))
    mw.scale = (0.75, 0.75, 0.75)
    for k, b in enumerate(bub + [mw]):
        s = tuple(b.scale)
        key(b, 1, scale=0.001)
        key(b, mi + 2 * k - 1, scale=0.001)
        key(b, mi + 2 * k + 4, scale=s)
    you.pose(mi, dict(SIT, shoulderR=(-10, 0, -3), shoulderL=(-10, 0, 3), elbowR=(0, 0, 0), elbowL=(0, 0, 0),
                      head=(0, 0, 0)))
    cam, tgt = camera((0.0, 0.3, 1.25), offset=(-0.2, -3.0, 0.2), lens=26)
    cut(cam, tgt, mi, (-0.25, -2.3, 1.95), (-0.25, 0.4, 1.85), lens=28)
    push_in(cam, mi, n, 0.12)


def shot_7(n, words):
    """Microwave mode: your girlfriend pokes your shoulder - a glass turntable appears under you, you glow yellow,
    hum and slowly turn (a 0:30 timer counts down over your head). On 'DING' you throw your arms up screaming and
    she leaps back."""
    from kit import camera, float_text, hide_until, key, push_in, text
    _bedroom(fill=55)
    Y = (-0.2, 0.7, 0)
    you = _you(Y)
    you.pose(1, STIFF)
    gf = _gf((0.55, 0.45, 0), rot=-75)
    to = _w(words, "touches", n // 4)
    hu = _w(words, "humming", n // 3)
    di = _w(words, "ding", n - 15)
    gf.pose(1, "stand")
    gf.pose(to - 4, {"shoulderR": (-80, 0, -10), "elbowR": (-5, 0, 0)})
    gf.pose(to + 4, {"shoulderR": (-30, 0, 0), "elbowR": (-20, 0, 0)})
    _microwave_on(you, to + 2, di - 2, Y, base_rot=0, turns=1.0)
    you.pose(di - 2, STIFF)
    you.pose(di + 2, DING_POSE)
    key(you.mouth, di - 2, scale=1.0)
    key(you.mouth, di + 2, scale=(1.8, 1, 5.0))
    for e in you.eyes:
        key(e, di - 2, scale=1.0)
        key(e, di + 2, scale=1.6)
    key(you.root, di - 2, rot=(0, 0, _r(360)))
    key(you.root, di + 2, rot=(0, 0, _r(360)), loc=(Y[0], Y[1], 0.15))
    key(you.root, di + 6, loc=Y)
    gf.brows_up(di + 1, 0.04)
    key(gf.root, di, loc=(0.55, 0.45, 0))
    key(gf.root, di + 5, loc=(1.05, 0.25, 0.2))
    key(gf.root, di + 9, loc=(1.15, 0.2, 0))
    gf.pose(di + 3, {"shoulderR": (-150, 0, -30), "shoulderL": (-150, 0, 30), "elbowR": (-20, 0, 0), "elbowL": (-20, 0, 0)})
    timers = []
    marks = [hu + k * max(1, (di - 2 - hu) // 4) for k in range(4)]
    for k, (lab, f) in enumerate(zip(["0:30", "0:20", "0:10", "0:01"], marks)):
        t = text(lab, (Y[0], Y[1] - 0.2, 2.15), (0.3, 1.0, 0.4), size=0.14, extrude=0.0)
        from kit import mat
        t.data.materials[0] = mat((0.3, 1.0, 0.4), emit=3.0)
        hide_until(t, f, show=True)
        hide_until(t, marks[k + 1] if k < 3 else di, show=False)
    float_text("DING!", (Y[0], Y[1] - 0.3, 2.0), di, n, color=(1.0, 0.85, 0.2), size=0.3, rise=0.15, drift=0.0)
    float_text("hmmmmm", (Y[0] + 0.35, Y[1] - 0.2, 1.75), hu, di - 2, color=(1, 1, 1), size=0.09, rise=0.25, drift=0.1)
    cam, tgt = camera((0.1, 0.6, 1.2), offset=(0.0, -3.3, 0.3), lens=26)
    push_in(cam, 1, n, 0.12)


def shot_8(n, words):
    """She calls your mother: close on her, phone to her ear, panicking. You keep turning and glowing behind her."""
    from kit import camera, phone_prop, push_in
    _bedroom()
    gf = _gf((0.6, 0.0, 0), rot=10)
    gf.pose(1, dict(PHONE_EAR, shoulderL=(-30, 0, 40), elbowL=(-100, 0, 0)))
    phone_prop(gf.hand("R"), (0.0, 0.0, -0.11))
    gf.brows_up(1, 0.04, tilt=-0.3)
    gf.talk(4, n - 2, rate=3)
    you = _you((-0.7, 1.2, 0))
    you.pose(1, STIFF)
    _microwave_on(you, 1, n, (-0.7, 1.2, 0), base_rot=120, turns=0.3)
    cam, tgt = camera((0.35, 0.2, 1.55), offset=(0.15, -1.9, 0.0), lens=30)
    push_in(cam, 1, n, 0.15)


def shot_9(n, words):
    """Your mother (cardigan, bun) in her kitchen, phone to ear, gasping, then crossing herself."""
    from kit import _glow_light, camera, kitchen_set, old_person, phone_prop, push_in, reset_scene
    reset_scene(sky=(0.6, 0.7, 0.85), sky_strength=0.5, sun_energy=0.6)
    kitchen_set(table=False)
    _glow_light("k_fill", (0, -2.5, 1.8), (1.0, 0.95, 0.9), 70, radius=1.2)
    mom = old_person("mom", (0.3, 1.6, 0), rot_z=_r(-10), shirt=(0.85, 0.5, 0.65), hair=(0.55, 0.5, 0.48), bun=True)
    mom.pose(1, dict(PHONE_EAR, shoulderL=(-30, 0, 20), elbowL=(-110, 0, 0)))
    phone_prop(mom.hand("R"), (0.0, 0.0, -0.11))
    pr = _w(words, "priest", n // 2)
    mom.brows_up(3, 0.04)
    mom.talk(3, n - 2, rate=3)
    mom.pose(pr, dict(PHONE_EAR, shoulderL=(-75, 0, -25), elbowL=(-120, 0, 0), head=(-10, 0, -10)))
    cam, tgt = camera((0.3, 1.6, 1.55), offset=(-0.1, -1.9, 0.0), lens=30)
    push_in(cam, 1, n, 0.15)


def shot_10(n, words):
    """The priest in church, phone to ear, looking up to the heavens, then a slow nod."""
    from kit import Priest, _glow_light, camera, church_set, phone_prop, push_in
    church_set()
    _glow_light("ch_fill", (0, -1.0, 2.0), (1.0, 0.95, 0.9), 60, radius=1.2)
    pr = Priest((0.0, -0.5, 0))
    pr.pose(1, dict(PHONE_EAR, shoulderL=(-40, 0, 10), elbowL=(-80, 0, 0)))
    phone_prop(pr.hand("R"), (0.0, 0.0, -0.11))
    ex = _w(words, "exorcist", n // 2)
    pr.talk(3, n - 2, rate=3)
    pr.pose(ex, dict(PHONE_EAR, shoulderL=(-40, 0, 10), elbowL=(-80, 0, 0), head=(-25, 0, -10)))
    pr.brows_up(ex, 0.04)
    cam, tgt = camera((0.0, -0.5, 1.6), offset=(0.15, -1.9, -0.05), lens=30)
    push_in(cam, 1, n, 0.15)


def _exorcist(loc, rot=0):
    """Long black coat, purple stole, shades, slicked grey hair. Carries the frozen burrito in the right fist."""
    from kit import Person, ball, box
    p = Person("exo", loc=loc, shirt=(0.08, 0.08, 0.09), pants=(0.06, 0.06, 0.07), hair=(0.6, 0.6, 0.62))
    p.root.rotation_euler = (0, 0, _r(rot))
    for side in (-1, 1):
        box((0.06, 0.02, 0.5), (side * 0.07, -0.135, 0.3), (0.5, 0.15, 0.6), p.torso, bevel=0.005)   # stole
    box((0.12, 0.03, 0.06), (0, -0.135, 0.58), (1, 1, 1), p.torso, bevel=0.01)                      # collar tab
    box((0.36, 0.25, 0.5), (0, 0, -0.32), (0.08, 0.08, 0.09), p.torso, bevel=0.03)                 # coat skirt
    for side in (-1, 1):                                                                             # shades
        box((0.085, 0.02, 0.05), (side * 0.062, -0.18, 0.05), (0.02, 0.02, 0.02), p.head, bevel=0.01, rough=0.1)
    box((0.06, 0.02, 0.012), (0, -0.18, 0.06), (0.02, 0.02, 0.02), p.head, bevel=0)
    p.pose(1, "stand")
    return p


def _bystanders():
    """Girlfriend, mother and priest huddled at the side of the bedroom."""
    from kit import Priest, old_person
    gf = _gf((1.25, 0.3, 0), rot=-60)
    mom = old_person("mom", (1.45, 0.95, 0), rot_z=_r(-70), shirt=(0.85, 0.5, 0.65), hair=(0.55, 0.5, 0.48), bun=True)
    pr = Priest((0.95, 1.35, 0))
    pr.root.rotation_euler = (0, 0, _r(-45))
    return gf, mom, pr


def shot_11(n, words):
    """The exorcist strides in (shades, purple stole), drops a frosty foil burrito onto your lap - you're sitting
    stiff on a chair on the glass turntable - then spins to the room, finger to lips: 'SHHH'. Everyone freezes."""
    from kit import camera, chair, cut, empty, float_text, fly, hide_until, key, push_in, walk
    _bedroom()
    Y = (-0.55, 0.75, 0)
    _turntable(Y, 1)
    ch = chair((Y[0], Y[1] + 0.1, 0))
    you = _you(Y)
    you.pose(1, SIT_LAP)
    gf, mom, pr = _bystanders()
    for p in (gf, mom):
        p.pose(1, {"shoulderR": (-60, 0, -20), "elbowR": (-100, 0, 0), "shoulderL": (-60, 0, 20), "elbowL": (-100, 0, 0)})
    sh = _w(words, "shows", 10)
    pu = _w(words, "puts", n // 3)
    bu = _w(words, "burrito", pu + 15)
    st = _w(words, "shut", n - 30)
    ex = _exorcist((2.6, -0.6, 0), rot=-90)
    walk(ex, 1, pu - 2, (2.6, -0.6, 0), (0.2, 0.35, 0))
    key(ex.root, pu - 2, rot=(0, 0, _r(-90)))
    key(ex.root, pu + 2, rot=(0, 0, _r(-75)))
    ex.pose(pu - 2, {"shoulderR": (-40, 0, -10), "elbowR": (-70, 0, 0)})
    ex.pose(pu + 6, {"shoulderR": (-75, 0, -5), "elbowR": (-20, 0, 0), "torso": (25, 0, 0)})
    ex.pose(bu + 8, {"shoulderR": (-10, 0, 0), "elbowR": (-10, 0, 0), "torso": (0, 0, 0)})
    # burrito: carried in the fist, then lands on your lap
    carried, _ = _burrito(ex.hand("R"), (0, 0, -0.1), rot=(_r(90), 0, 0), name="b_carry")
    hide_until(carried, pu + 6, show=False)
    lap, frost = _burrito(None, (Y[0], Y[1] - 0.3, 0.74), rot=(0, 0, _r(10)), name="b_lap")
    hide_until(lap, pu + 6, show=True)
    key(lap, pu + 5, loc=(Y[0] + 0.5, Y[1] - 0.35, 1.0))
    key(lap, pu + 10, loc=(Y[0], Y[1] - 0.3, 0.74))
    # turn to the room, finger to lips
    key(ex.root, st - 6, rot=(0, 0, _r(-75)))
    key(ex.root, st, rot=(0, 0, _r(0)))
    ex.pose(st, {"shoulderR": (-150, 0, -40), "elbowR": (-150, 0, 0), "head": (5, 0, 0)})
    float_text("SHHH!", (0.2, 0.0, 2.15), st, n, color=(1, 1, 1), size=0.2, rise=0.1, drift=0.0)
    for p in (gf, mom, pr):
        p.pose(st + 3, "stand")
        for e in p.eyes:
            key(e, st, scale=1.0)
            key(e, st + 4, scale=1.4)
    for e in you.eyes:
        key(e, 1, scale=1.25)
    cam, tgt = camera((0.2, 0.55, 1.2), offset=(-0.1, -3.6, 0.3), lens=24)
    cut(cam, tgt, st - 4, (0.25, -1.3, 1.75), (0.2, 0.35, 1.7), lens=30)
    push_in(cam, st - 4, n, 0.1)
    del ch, sh


def shot_12(n, words):
    """Close on the burrito on your glowing, turning lap: the frost melts away, steam starts to curl up. On
    'perfectly cooked' everyone gasps and your girlfriend's eyes turn into dollar signs."""
    from kit import ball, camera, cut, empty, float_text, key, mat, push_in, text
    _bedroom(fill=55)
    Y = (-0.55, 0.75, 0)
    ttb = empty("tt", Y)
    from kit import chair
    ch = chair((0, 0.1, 0))
    ch.parent = ttb
    you = _you((0, 0, 0))
    you.root.parent = ttb
    you.pose(1, SIT_LAP)
    lap, frost = _burrito(you.root, (0, -0.3, 0.74), rot=(0, 0, _r(10)), name="b_lap")
    _turntable(Y, 1)
    pe = _w(words, "perfectly", n // 2)
    co = _w(words, "cooked", pe + 10)
    from kit import _glow_light, key_energy
    glow = _glow_light("lapglow", (0, -0.7, 1.1), GLOW, 0, you.root, radius=0.5)
    key_energy(glow, 1, 55)
    key_energy(glow, co, 55)
    key_energy(glow, co + 2, 0)
    for f in range(1, co + 1, 2):
        key(ttb, f, rot=(0, 0, _r(-25 + 50 * f / max(1, co))))
    for k, fr in enumerate(frost):
        key(fr, 1, scale=1.0)
        key(fr, 4 + k * max(1, (pe - 6) // max(1, len(frost))), scale=1.0)
        key(fr, 8 + k * max(1, (pe - 6) // max(1, len(frost))), scale=0.001)
    for k in range(5):                                                               # steam
        s = ball(0.035, (Y[0] - 0.1 + 0.05 * k, Y[1] - 0.3, 0.8), (0.95, 0.95, 0.95), emit=0.4, rough=1.0)
        f0 = pe - 10 + 4 * k
        key(s, 1, scale=0.001)
        key(s, f0, scale=0.001, loc=(Y[0] - 0.1 + 0.05 * k, Y[1] - 0.3, 0.8))
        key(s, f0 + 22, scale=2.2, loc=(Y[0] - 0.15 + 0.07 * k, Y[1] - 0.3, 1.25))
        key(s, f0 + 30, scale=0.001)
    float_text("PERFECTLY\nCOOKED", (Y[0], Y[1] - 0.55, 1.15), pe, co + 8, color=(1.0, 0.85, 0.2), size=0.09,
               rise=0.05, drift=0.0)
    gf, mom, pr = _bystanders()
    for p in (gf, mom, pr):
        p.pose(co - 2, "stand")
        p.pose(co + 2, {"shoulderR": (-40, 0, -30), "elbowR": (-120, 0, 0), "shoulderL": (-40, 0, 30),
                        "elbowL": (-120, 0, 0)})
        key(p.mouth, co, scale=(1.5, 1, 3.5))
    cam, tgt = camera((Y[0], Y[1] - 0.3, 0.95), offset=(0.15, -1.25, 0.35), lens=30)
    cut(cam, tgt, co, (0.9, -0.9, 1.65), (1.25, 0.3, 1.62), lens=32)
    push_in(cam, co, n, 0.15)


def shot_14(n, words):
    """Six months later: the restaurant. You stand behind the counter in a visor, glowing and slowly turning on a
    glass plate, arms out flat, a burrito on your palms. A queue of customers with burritos. Your girlfriend works
    the till, cash flying. A wall clock spins through the shift."""
    from kit import Person, camera, cam_text, cash_bill, fly, hide_until, key, push_in, spin_clock, visor, wall_clock
    _restaurant()
    Y = (0.0, 2.1, 0)
    you = _you(Y)
    you.pose(1, {"shoulderR": (-85, 0, 8), "shoulderL": (-85, 0, -8), "elbowR": (0, 0, 0), "elbowL": (0, 0, 0)})
    visor(you)
    _burrito(None, (0, 1.6, 1.32), name="b_hold")
    _microwave_on(you, 1, n, Y, base_rot=0, turns=0.0, plate=False, light=45)
    for e in you.eyes:
        key(e, 1, scale=(1, 1, 0.55))                                                  # tired eyes
    gf = _gf((1.15, 2.1, 0), rot=-20)
    from kit import box
    box((0.45, 0.35, 0.3), (1.15, 1.6, 1.21), (0.25, 0.25, 0.3), bevel=0.02)            # till
    gf.pose(1, {"shoulderR": (-70, 0, -10), "elbowR": (-40, 0, 0)})
    re = _w(words, "restaurant", n // 2)
    for k in range(4):
        b = cash_bill(None, (1.15, 1.45, 1.4), label="$9")
        fly(b, re + 3 * k, re + 3 * k + 14, (1.15, 1.45, 1.4), (0.8 + 0.25 * k, 0.4, 2.0 + 0.1 * k), arc=0.3,
            spin=(0, 0, 360))
        hide_until(b, re + 3 * k, show=True)
    cols = [(0.3, 0.6, 0.9), (0.5, 0.75, 0.35), (0.85, 0.35, 0.3)]
    for k in range(3):
        c = Person(f"cust{k}", loc=(-0.85 - 0.2 * k, 0.75 - 0.75 * k, 0), shirt=cols[k], pants=(0.2, 0.2, 0.25),
                   hair=(0.15 + 0.1 * k, 0.1, 0.05))
        c.root.rotation_euler = (0, 0, _r(180))
        c.pose(1, {"shoulderR": (-60, 0, 0), "elbowR": (-50, 0, 0)})
        _burrito(c.hand("R"), (0, 0, -0.1), rot=(_r(90), 0, 0), name=f"b_c{k}")
    hands = wall_clock((-2.2, 2.88, 1.7))
    spin_clock(hands, 1, n, hours=14.0)
    cam, tgt = camera((0.2, 1.4, 1.35), offset=(0.6, -3.6, 0.45), lens=24)
    t = cam_text(cam, "6 MONTHS LATER", (0, 0.36, -1.0), size=0.05, color=(1, 1, 1))
    hide_until(t, re, show=False)
    push_in(cam, 1, n, 0.12)


def shot_18(n, words):
    """Meanwhile: your girlfriend and the hypnotist at a restaurant table, her arm around him, hearts floating up,
    he swigs from his bottle. Behind them you keep turning and glowing at the counter, a tear rolling down."""
    from kit import black_cut, camera, chair, heart_shape, key, push_in, tear_run
    _restaurant()
    Y = (0.0, 2.1, 0)
    you = _you(Y)
    you.pose(1, {"shoulderR": (-85, 0, 8), "shoulderL": (-85, 0, -8), "elbowR": (0, 0, 0), "elbowL": (0, 0, 0),
                 "head": (10, 0, 0)})
    from kit import visor
    visor(you)
    _burrito(None, (0, 1.6, 1.32), name="b_hold")
    _microwave_on(you, 1, n, Y, base_rot=-10, turns=0.06, plate=False, light=40)
    tear_run(you.head, 1, n, side=1)
    from kit import box, cyl
    box((1.0, 0.6, 0.05), (-1.15, 0.15, 0.75), (0.55, 0.35, 0.2), bevel=0.02)             # table
    cyl(0.05, 0.73, (-1.15, 0.15, 0.365), (0.3, 0.2, 0.12))
    chair((-1.5, 0.85, 0))
    chair((-0.8, 0.85, 0))
    gf = _gf((-1.5, 0.75, 0), rot=0)
    hy = _hypnotist((-0.8, 0.75, 0), rot=0)
    da = _w(words, "dating", n // 3)
    gf.pose(1, dict(SIT, shoulderR=(-20, 0, -85), elbowR=(-30, 0, 0)))
    hy.pose(1, dict(SIT, shoulderR=(-30, 0, 0), elbowR=(-40, 0, 0)))
    _swig(hy, da + 4, hold=12)
    key(gf.head, da, rot=(0, _r(15), 0))
    for k in range(4):
        h = heart_shape(None, (-1.15, 0.6, 1.7), s=0.25)
        key(h, 1, scale=0.001)
        key(h, da + 5 * k - 1, scale=0.001)
        key(h, da + 5 * k + 3, scale=0.3, loc=(-1.25 + 0.07 * k, 0.6, 1.7))
        key(h, n, loc=(-1.45 + 0.12 * k, 0.6, 2.2 + 0.1 * k))
    cam, tgt = camera((-0.6, 1.2, 1.4), offset=(0.0, -3.6, 0.3), lens=24)
    push_in(cam, 1, n, 0.12)
    black_cut(cam, n - 1)


def _dollar_eyes(p, f):
    from kit import key, mat, text
    for e in p.eyes:
        d = text("$", (0, -0.03, 0), (0.2, 0.9, 0.3), size=0.07, parent=e, extrude=0.0)
        d.location = (0, -0.03, -0.02)
        d.data.materials[0] = mat((0.2, 0.95, 0.3), emit=3.0)
        key(d, 1, scale=0.001)
        key(d, max(1, f - 1), scale=0.001)
        key(d, f + 4, scale=1.6)


def shot_4(n, words):
    """'For fifty bucks': you hand Todd a $50 bill (it flies into his fist), he gives a big thumbs up.
    '100% GUARANTEED' pops over him."""
    from kit import camera, cash_bill, float_text, fly, hide_until, key, push_in
    _bedroom()
    you = _you((-0.55, 0.3, 0), rot=55)
    hy = _hypnotist((0.55, 0.45, 0), rot=-55)
    fi = _w(words, "fifty", 4)
    pr = _w(words, "promises", n // 2)
    you.pose(fi - 2, {"shoulderR": (-75, 0, -10), "elbowR": (-10, 0, 0)})
    b = cash_bill(None, (-0.2, 0.05, 1.25), label="$50", s=1.4)
    key(b, 1, rot=(0, 0, _r(30)))
    fly(b, fi + 2, fi + 10, (-0.2, 0.05, 1.25), (0.3, 0.2, 1.2), arc=0.2, spin=(0, 0, 200))
    hide_until(b, fi + 11, show=False)
    hy.pose(fi + 8, {"shoulderR": (-60, 0, -10), "elbowR": (-30, 0, 0)})
    hy.pose(pr, {"shoulderR": (-100, 0, -20), "elbowR": (-90, 0, 0), "head": (0, 0, 8)})       # thumbs up
    hy.talk(pr, n - 4, rate=3)
    float_text("100%\nGUARANTEED", (0.55, 0.2, 2.15), pr, n, color=(0.3, 1.0, 0.4), size=0.13, rise=0.1, drift=0.0)
    for e in you.eyes:
        key(e, 1, scale=1.2)
    cam, tgt = camera((0.0, 0.4, 1.35), offset=(0.1, -2.7, 0.2), lens=26)
    push_in(cam, 1, n, 0.12)


def shot_5(n, words):
    """'He's also a fucking alcoholic': close on Todd chugging the bottle, empties rolling at his feet, a big
    'HIC!' and he sways."""
    from kit import camera, cyl, float_text, push_in
    _bedroom()
    hy = _hypnotist((0.2, 0.6, 0), rot=-10)
    for k, (x, y, a) in enumerate([(-0.2, 0.35, 20), (0.45, 0.3, -40), (0.1, 0.15, 75), (0.7, 0.55, 10)]):
        cyl(0.04, 0.24, (x, y, 0.04), (0.15, 0.45, 0.2), rot=(_r(90), 0, _r(a)), rough=0.15)
    al = _w(words, "alcoholic", n // 2)
    _swig(hy, 2, hold=max(4, al - 10))
    float_text("HIC!", (0.4, 0.3, 2.05), al + 4, n, color=(0.4, 1.0, 0.4), size=0.15, rise=0.25, drift=0.1)
    _sway(hy, al, n, -10, amp=10)
    cam, tgt = camera((0.2, 0.6, 1.5), offset=(0.1, -2.0, 0.0), lens=28)
    push_in(cam, 1, n, 0.15)


def shot_13(n, words):
    """'Business opportunity': close on your girlfriend, eyes turning into green dollar signs, rubbing her hands.
    '$$$' floats up. You glow behind her with the burrito."""
    from kit import camera, float_text, push_in
    _bedroom()
    gf = _gf((0.35, 0.2, 0), rot=10)
    bu = _w(words, "business", n // 2)
    gf.pose(1, "stand")
    for k, f in enumerate(range(bu, n, 6)):
        z = 8 if k % 2 else -8
        gf.pose(f, {"shoulderR": (-55, 0, -35 + z), "elbowR": (-80, 0, 0), "shoulderL": (-55, 0, 35 + z),
                    "elbowL": (-80, 0, 0), "head": (0, 0, 0)})
    _dollar_eyes(gf, bu)
    gf.brows_up(bu, 0.03, tilt=0.4)
    float_text("$$$", (0.35, 0.0, 2.0), bu + 2, n, color=(0.3, 1.0, 0.4), size=0.15, rise=0.3, drift=0.0)
    you = _you((-0.65, 1.3, 0))
    you.pose(1, SIT_LAP)
    from kit import chair
    chair((-0.65, 1.4, 0))
    _microwave_on(you, 1, n, (-0.65, 1.3, 0), base_rot=0, turns=0.15)
    _burrito(None, (-0.65, 1.0, 0.74), name="b_lap")
    cam, tgt = camera((0.25, 0.3, 1.55), offset=(0.1, -1.9, 0.0), lens=30)
    push_in(cam, 1, n, 0.15)


def _you_at_counter(n, head_tilt=0, light=45):
    from kit import visor
    Y = (0.0, 2.1, 0)
    you = _you(Y)
    you.pose(1, {"shoulderR": (-85, 0, 8), "shoulderL": (-85, 0, -8), "elbowR": (0, 0, 0), "elbowL": (0, 0, 0),
                 "head": (head_tilt, 0, 0)})
    visor(you)
    _burrito(None, (0, 1.6, 1.32), name="b_hold")
    _microwave_on(you, 1, n, Y, base_rot=0, turns=0.0, plate=False, light=light)
    return you


def shot_15(n, words):
    """'You're not getting paid': close on you glowing behind the counter; a paycheck flips up in front of you:
    $0.00. Your girlfriend pockets a wad of cash at the till."""
    from kit import box, camera, float_text, key, mat, paper, push_in, text
    _restaurant()
    you = _you_at_counter(n)
    for e in you.eyes:
        key(e, 1, scale=(1, 1, 0.55))
    pa = _w(words, "paid", n // 2)
    chk = paper((0.3, 1.15, 1.6), rot=(0, 0, 0))
    chk.scale = (1.6, 1, 0.8)
    t = text("PAYCHECK\n$0.00", (0, -0.006, 0.0), (0.1, 0.4, 0.15), size=0.055, parent=chk, extrude=0.0)
    t.data.materials[0] = mat((0.1, 0.45, 0.15))
    key(chk, 1, scale=0.001)
    key(chk, max(2, pa - 8), scale=0.001)
    key(chk, pa - 2, scale=(1.6, 1, 0.8))
    gf = _gf((1.15, 2.1, 0), rot=-20)
    box((0.45, 0.35, 0.3), (1.15, 1.6, 1.21), (0.25, 0.25, 0.3), bevel=0.02)
    gf.pose(1, {"shoulderR": (-70, 0, -10), "elbowR": (-40, 0, 0)})
    gf.pose(pa, {"shoulderR": (-20, 0, -10), "elbowR": (-60, 0, 0)})
    float_text("$0.00", (0.3, 1.0, 2.1), pa, n, color=(1.0, 0.3, 0.25), size=0.14, rise=0.1, drift=0.0)
    cam, tgt = camera((0.35, 1.6, 1.65), offset=(0.0, -2.4, 0.0), lens=28)
    push_in(cam, 1, n, 0.15)


def shot_16(n, words):
    """'Third-degree emotional damage': extreme close-up on your face, tears streaming, smoke rising off your head,
    '3RD DEGREE EMOTIONAL DAMAGE' in red."""
    from kit import ball, camera, float_text, key, push_in, tear_run
    import random
    _restaurant()
    you = _you_at_counter(n, head_tilt=8, light=55)
    tear_run(you.head, 1, n, side=1, period=10)
    tear_run(you.head, 4, n, side=-1, period=10)
    key(you.mouth, 1, scale=(1.3, 1, 0.6))
    you.brows_up(1, 0.02, tilt=-0.5)
    r = random.Random(7)
    for k in range(7):
        b = ball(0.06 * r.uniform(0.7, 1.3), (r.uniform(-0.15, 0.15), 2.1, 2.0), (0.4, 0.4, 0.42), rough=1.0)
        f0 = 1 + 5 * k
        key(b, 1, scale=0.001)
        key(b, f0, scale=0.001, loc=(r.uniform(-0.12, 0.12), 2.1, 1.98))
        key(b, f0 + 24, scale=2.0, loc=(r.uniform(-0.3, 0.3), 2.1, 2.5))
    da = _w(words, "damage", n // 2)
    em = _w(words, "emotional", n // 3)
    float_text("3RD DEGREE\nEMOTIONAL\nDAMAGE", (0.0, 1.85, 2.05), em, n, color=(1.0, 0.2, 0.15), size=0.06,
               rise=0.03, drift=0.0)
    cam, tgt = camera((0.0, 2.1, 1.8), offset=(0.0, -1.1, 0.0), lens=30)
    push_in(cam, 1, n, 0.2)
    del da


def shot_17(n, words):
    """'Every Tuesday': EVERY TUESDAY card. A big-bellied customer waddles up and slams a frozen chicken on the
    counter in front of you. You start glowing on 'defrost'."""
    from kit import Person, belly, cam_text, camera, hide_until, key, push_in, turkey, walk
    _restaurant()
    you = _you_at_counter(n, light=0)
    de = _w(words, "defrost", n * 2 // 3)
    from kit import _glow_light, key_energy
    gl = _glow_light("defrost_glow", (0, 1.5, 1.3), GLOW, 0, radius=0.5)
    key_energy(gl, de - 1, 0)
    key_energy(gl, de + 3, 60)
    fat = Person("fatguy", loc=(1.8, 0.0, 0), shirt=(0.35, 0.55, 0.3), pants=(0.25, 0.22, 0.2), hair=(0.12, 0.1, 0.08))
    belly(fat, (0.35, 0.55, 0.3), size=0.55)
    fa = _w(words, "fat", n // 3)
    co = _w(words, "comes", fa + 10)
    asks = _w(words, "asks", n // 2)
    key(fat.root, 1, rot=(0, 0, _r(-135)))
    walk(fat, max(1, fa - 6), asks - 2, (1.8, 0.0, 0), (0.75, 1.0, 0), step_frames=7)
    key(fat.root, asks - 2, rot=(0, 0, _r(-135)))
    key(fat.root, asks + 2, rot=(0, 0, _r(-120)))
    tk, _ = turkey((0.25, 1.0, 1.0), s=0.5, frozen=True)
    tk.parent = None
    key(tk, 1, loc=(0.6, 0.6, 1.0))
    for f in range(max(1, fa - 6), asks - 1, 2):
        t = (f - max(1, fa - 6)) / max(1, asks - 2 - max(1, fa - 6))
        key(tk, f, loc=(1.6 + (0.6 - 1.6) * t, 0.0 + 1.1 * t, 1.05))
    key(tk, asks + 2, loc=(0.3, 1.3, 1.4))
    key(tk, asks + 5, loc=(0.3, 1.35, 1.08))
    fat.pose(asks + 2, {"shoulderR": (-80, 0, -10), "elbowR": (-20, 0, 0), "shoulderL": (-80, 0, 10),
                        "elbowL": (-20, 0, 0)})
    fat.talk(asks, n - 3, rate=4)
    for e in you.eyes:
        key(e, asks, scale=1.0)
        key(e, asks + 4, scale=1.4)
    cam, tgt = camera((0.3, 1.2, 1.4), offset=(-1.0, -3.0, 0.35), lens=24)
    t = cam_text(cam, "EVERY TUESDAY", (0, 0.36, -1.0), size=0.05, color=(1, 1, 1))
    hide_until(t, co + 15, show=False)
    push_in(cam, 1, n, 0.12)
