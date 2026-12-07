"""Episode 019: "Never Trust a Gas Station Boner Pill". User-written narration (kept word for word).
Sexual humour stays implied: reactions, a censor bar, the horse box, the dancing X-ray heart. No real logos.
Signature twice (lines 2 and 16) with a short sarcastic beat after each (user request for this batch).
Render: --polish --fast --hd (1080x1920). Script: ep019_script.md"""

TITLE = "Never Trust a Gas Station Boner Pill"

DUMBASS_STING = "mi:/media/sounds/tacobellsound.mp3"
BASS = "mi:/media/sounds/taco-bell-boosted.mp3"               # distorted bass hit under the stamp
SCRATCH = "mi:/media/sounds/record-scratch-clean.mp3"

SFX = {}

WORD_SFX = [
    ("youve", "mi:/media/sounds/spray-paint-beautiful-way.mp3", 1.2, 0.3, "start", 1),
    ("dumbass", BASS, 1.4, 0.5, "start", 2),
    ("dumbass", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.35, "start", 2),
    ("decide", "mi:/media/sounds/500-flies.mp3", 3.5, 0.22, "start", 3),
    ("pill", "mi:/media/sounds/cash-register-sound-effect-meme-mp3.mp3", 1.0, 0.3, "start", 3),
    ("lightning", "mi:/media/sounds/thunder-sound-effect.mp3", 1.8, 0.45, "start", 4),
    ("trustworthy", "mi:/media/sounds/a-real-fart.mp3", 1.0, 0.45, "end", 5),
    ("three", "mi:/media/sounds/gulp-gulp-drinking.mp3", 1.4, 0.45, "start", 6),
    ("minutes", "mi:/media/sounds/heart-beat-speeds-up.mp3", 1.4, 0.45, "start", 7),
    ("dubstep", "mi:/media/sounds/dubstep-monster.mp3", 2.0, 0.4, "start", 7),
    ("call", "mi:/media/sounds/09-phone-dialing-out.mp3", 1.6, 0.3, "start", 8),
    ("paramedic", "mi:/media/sounds/wail-siren-common-cop-siren.mp3", 1.4, 0.25, "start", 9),
    ("fuck", "mi:/media/sounds/man-screaming-aaaah.mp3", 1.4, 0.35, "start", 9),
    ("veterinarian", "mi:/media/sounds/horse-neighing-sound-effect.mp3", 1.6, 0.4, "end", 10),
    ("drill", "mi:/media/sounds/drill_RqZ87yx.mp3", 1.6, 0.4, "start", 11),
    ("fucking", SCRATCH, 0.6, 0.4, "start", 12),
    ("permit", "mi:/media/sounds/gavel.mp3", 0.8, 0.45, "start", 12),
    ("recovered", "mi:/media/sounds/bird-chirping-sound-effect.mp3", 1.6, 0.25, "end", 13),
    ("girlfriend", "mi:/media/sounds/meme-violin-sad-violin.mp3", 3.0, 0.3, "start", 14),
    ("coupon", "mi:/media/sounds/ding-sound-effect_1.mp3", 0.9, 0.4, "start", 15),
    ("dumbass", BASS, 1.4, 0.5, "start", 16),
    ("dumbass", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.35, "start", 16),
    ("six", SCRATCH, 0.6, 0.45, "end", 17),
]

LINES = [
    "You've got a hot date tonight.",
    "But you, being a certified dumbass,",
    "decide to purchase a sexual enhancement pill from a gas station bathroom.",
    "The packaging has a picture of a horse being struck by lightning.",
    "Seems medically trustworthy.",
    "You swallow three.",
    "Within minutes, your heart starts playing fucking dubstep.",
    "You call 911.",
    'The paramedic takes one look at you and says, "What the fuck did you take?"',
    "You show him the packaging. He immediately calls a veterinarian.",
    "You wake up in a hospital surrounded by six doctors, a priest and an employee from Home Depot holding a power drill.",
    "Apparently, you're the first person in medical history whose health insurance requires a fucking building permit.",
    "Three months later, you're completely recovered.",
    "Your girlfriend left you. You've lost your job.",
    "And the gas station sends you a coupon. Buy two, get one free.",
    "But you, still being a certified dumbass...",
    "Buy six.",
]

PAUSE_AFTER = {2: 0.45, 16: 0.45}      # the sarcastic beat after each "certified dumbass"
TAIL = 0.9                              # "Buy six." then straight to black

GUY = dict(shirt=(0.85, 0.2, 0.25), pants=(0.15, 0.17, 0.25))      # date-night red shirt
VEND = (-0.1, 1.42, 1.35)
YOU_VEND = (0.1, 0.86, 0.0)
FLOOR_YOU = (-0.55, -0.6, 0.14)          # lying on the bathroom floor (feet), head toward +Y
SIT_FLOOR = {"hipR": (-88, 0, -10), "hipL": (-88, 0, 10), "kneeR": (20, 0, 0), "kneeL": (35, 0, 0),
             "shoulderR": (-150, 0, -30), "elbowR": (-130, 0, 0), "shoulderL": (-20, -10, 0),
             "torso": (-10, 0, 0), "_pelvis_z": 0.16}


def _hits(words, prefix, end=False):
    import re
    return [(w[2] if end and len(w) > 2 else w[1]) for w in words
            if re.sub(r"[^a-z0-9]", "", w[0].lower()).startswith(prefix)]


def _w(words, prefix, default, end=False, nth=0):
    h = _hits(words, prefix, end)
    return h[nth] if len(h) > nth else default


def _rz(d):
    import math
    return math.radians(d)


def _you(loc=(0, 0, 0), rot=0, pose="stand", bandage=False):
    import math
    from kit import Person, box
    p = Person("you", loc=loc, **GUY)
    p.root.rotation_euler = (0, 0, math.radians(rot))
    p.pose(1, pose)
    if bandage:
        box((0.38, 0.38, 0.07), (0, 0.02, 0.22), (0.98, 0.98, 0.96), p.head, bevel=0.03)
    return p


def _bedroom():
    import bpy
    from kit import _glow_light, bed, bedroom_set, reset_scene
    reset_scene(sky=(0.3, 0.3, 0.5), sky_strength=0.5, sun_energy=0.3)
    bedroom_set(night=True)
    bpy.data.objects["Lamp"].data.energy = 160
    bed((-2.2, 2.2, 0))
    _glow_light("bed_fill", (0.8, -1.6, 1.8), (1.0, 0.92, 0.85), 120, radius=1.0)


def _bath(n):
    from kit import flicker, filthy_bathroom, room_flies, wall_vending
    d = filthy_bathroom()
    flicker(d["bulb"], 1, n, 160)
    room_flies((-0.9, 1.1, 0.7), 1, n, n=7)
    room_flies((0.2, 0.5, 1.5), 1, n, n=4, seed=9)
    wall_vending(VEND)
    return d


def _lying(loc=FLOOR_YOU, censor=True):
    import math
    from kit import censor_bar
    p = _you(pose={"shoulderR": (0, 0, -20), "shoulderL": (0, 0, 20), "elbowR": (-20, 0, 0),
                   "elbowL": (-20, 0, 0), "head": (-20, 0, 0)})
    p.root.location = loc
    p.root.rotation_euler = (math.radians(-90), 0, 0)
    bar = censor_bar(p.root, (0, -0.32, 0.92), w=0.36, h=0.12, rot=(math.pi / 2, 0, 0)) if censor else None
    return p, bar


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: you in your room blasting body spray, finger guns, a heart pops over your head."""
    import math
    from kit import ball, camera, cyl, float_text, heart_shape, key, push_in
    _bedroom()
    you = _you((0.2, 0.9, 0))
    can = cyl(0.035, 0.16, (0, -0.04, -0.06), (0.15, 0.15, 0.2), you.hand("R"), rot=(math.radians(80), 0, 0))
    del can
    you.pose(1, {"shoulderR": (-120, 0, -20), "elbowR": (-70, 0, 0), "head": (-5, 0, 0)})
    for k in range(9):                                                   # spray cloud
        b = ball(0.12, (0.05 + (k % 3) * 0.1 - 0.1, 0.62 - (k // 3) * 0.05, 1.78 + (k % 2) * 0.1), (0.95, 0.95, 0.95),
                 rough=0.9)
        key(b, 1, scale=0.01)
        key(b, 3 + k * 2, scale=0.01)
        key(b, 12 + k * 2, scale=1.4)
        key(b, 26 + k * 2, scale=0.01)
    ho = _w(words, "hot", 18)
    you.pose(ho - 2, {"shoulderR": (-120, 0, -20), "elbowR": (-70, 0, 0)})
    guns = {"shoulderR": (-85, 0, -10), "elbowR": (0, 0, 0), "shoulderL": (-85, 0, 10), "elbowL": (0, 0, 0),
            "head": (-6, 0, 8), "torso": (-4, 0, 0)}
    you.pose(ho + 3, guns)
    you.pose(n, dict(guns, head=(-6, 0, -6)))
    key(you.eyes[1], ho + 4, scale=(1, 1, 1))
    key(you.eyes[1], ho + 6, scale=(1, 1, 0.1))                          # wink
    key(you.eyes[1], ho + 14, scale=(1, 1, 0.1))
    key(you.eyes[1], ho + 16, scale=(1, 1, 1))
    h = heart_shape(None, (0.2, 0.85, 2.35), s=1.0)
    key(h, 1, scale=0.001)
    key(h, ho, scale=0.001)
    key(h, ho + 4, scale=1.4)
    key(h, ho + 8, scale=1.0)
    for f in range(ho + 8, n, 8):
        key(h, f, scale=1.0)
        key(h, f + 4, scale=1.2)
    float_text("♥", (0.6, 0.8, 2.0), ho + 6, n, color=(1, 0.3, 0.5), size=0.2)
    cam, tgt = camera((0.2, 0.9, 1.55), offset=(0.3, -3.0, 0.15), lens=30)
    push_in(cam, 1, n, 0.15)


def shot_2(n, words):
    """SIGNATURE: snap zoom into your stupid face + the CERTIFIED DUMBASS stamp. Hold the beat."""
    from kit import camera, push_in, signature
    _bedroom()
    you = _you((0.2, 0.9, 0), pose={"shoulderR": (-30, 0, -10), "elbowR": (-60, 0, 0), "head": (-4, 0, 6)})
    da = _w(words, "dumbass", n - 30)
    cam, tgt = camera((0.2, 0.9, 1.55), offset=(-0.4, -2.6, 0.2), lens=28)
    push_in(cam, 1, da - 2, 0.12)
    signature(cam, tgt, you, da)


def shot_3(n, words):
    """Start on the vending box (RHINO THUNDER), pull back to reveal the filthiest bathroom on earth. You pay,
    a box drops out, you grab it."""
    import math
    from kit import camera, cut, key, pill_box
    _bath(n)
    you = _you(YOU_VEND, rot=180)
    pu = _w(words, "purchase", 12)
    pi = _w(words, "pill", pu + 20)
    ga = _w(words, "gas", pi + 20)
    reach = {"shoulderR": (-100, 0, -10), "elbowR": (-30, 0, 0), "head": (-10, 0, 0)}
    you.pose(pu - 4, "stand")
    you.pose(pu + 4, reach)
    you.pose(pi + 2, dict(reach, shoulderR=(-60, 0, 10), elbowR=(-40, 0, 0)))
    box = pill_box(None, (VEND[0], VEND[1] - 0.12, VEND[2] - 0.2), s=0.55)
    key(box["root"], 1, loc=(VEND[0], VEND[1] - 0.12, VEND[2] - 0.2), scale=0.001)
    key(box["root"], pi, loc=(VEND[0], VEND[1] - 0.12, VEND[2] - 0.2), scale=0.55)
    key(box["root"], pi + 6, loc=(VEND[0] + 0.05, VEND[1] - 0.25, VEND[2] - 0.26), scale=0.55)
    you.pose(ga, {"shoulderR": (-70, 0, 10), "elbowR": (-70, 0, 0), "head": (5, 0, 0)},
             root_rot=(0, 0, 180))
    you.pose(ga + 8, {"shoulderR": (-70, 0, 10), "elbowR": (-70, 0, 0), "head": (-5, 0, 0)},
             root_rot=(0, 0, 20))                                         # turns round, holding it up
    key(box["root"], ga, loc=(VEND[0] + 0.05, VEND[1] - 0.25, VEND[2] - 0.26))
    key(box["root"], ga + 8, loc=(YOU_VEND[0] - 0.05, YOU_VEND[1] - 0.45, 1.25), rot=(0, 0, math.radians(20)))
    cam, tgt = camera(VEND, offset=(-0.32, -0.58, 0.08), lens=30)
    key(cam, ga - 1, loc=(VEND[0] - 0.36, VEND[1] - 0.72, VEND[2] + 0.1))
    cut(cam, tgt, ga, (0.6, -2.4, 1.85), (-0.2, 0.7, 1.05), lens=22)
    key(cam, n, loc=(0.5, -2.1, 1.8))


def shot_4(n, words):
    """Close on the box: a horse being struck by lightning. The bolt flashes on 'lightning'."""
    import math
    from kit import _glow_light, camera, key, key_energy, pill_box, push_in
    _bath(n)
    bx = pill_box(None, (-0.1, 0.2, 1.35), rot=(0, 0, math.radians(-8)), s=2.4)
    li = _w(words, "lightning", n - 30)
    for f in range(1, n, 12):
        key(bx["root"], f, rot=(0, math.radians(-2 if (f // 12) % 2 else 2), math.radians(-8)))
    fl = _glow_light("flash", (0.6, -1.2, 1.9), (0.85, 0.9, 1.0), 0.0, radius=0.5)
    for k, f in enumerate((li, li + 3, li + 6, li + 9)):
        key_energy(fl, f, 220.0 if k % 2 == 0 else 0.0)
        key(bx["bolt"], f, scale=1.6 if k % 2 == 0 else 1.0)
    key_energy(fl, 1, 0.0)
    cam, tgt = camera((-0.1, 0.2, 1.33), offset=(0.0, -1.35, 0.05), lens=34)
    push_in(cam, 1, n, 0.25)


def shot_5(n, words):
    """You nod at the box, totally convinced, thumbs up. Then a fart and green stink lines."""
    from kit import camera, key, pill_box, push_in, stink_lines
    _bath(n)
    you = _you((-0.1, 0.4, 0), rot=0)
    pill_box(you.hand("L"), (0, -0.06, -0.05), s=0.55)
    hold = {"shoulderL": (-70, 0, 10), "elbowL": (-60, 0, 0)}
    you.pose(1, hold)
    me = _w(words, "medically", 6)
    tr = _w(words, "trustworthy", 30, end=True)
    you.pose(me + 6, dict(hold, shoulderR=(-70, 0, -10), elbowR=(-95, 0, 0)))          # thumbs up
    for k, f in enumerate(range(me, tr, 7)):
        key(you.head, f, rot=(_rz(12 if k % 2 else -4), 0, 0))
    you.brows_up(me, 0.03)
    stink_lines((-0.1, 0.55, 0.9), tr, n + 20, n=3, spread=0.15)
    key(you.eyes[0], tr, scale=(1, 1, 1))
    key(you.eyes[0], tr + 3, scale=(1.3, 1.3, 1.3))
    key(you.eyes[1], tr, scale=(1, 1, 1))
    key(you.eyes[1], tr + 3, scale=(1.3, 1.3, 1.3))
    cam, tgt = camera((-0.1, 0.4, 1.35), offset=(0.25, -2.2, 0.2), lens=28)
    push_in(cam, 1, n, 0.12)


def shot_6(n, words):
    """Close-up: three giant capsules fly into your mouth, one, two, three. Gulp."""
    import math
    from kit import camera, cyl, empty, fly, hide_until, key
    _bath(n)
    you = _you((-0.1, 0.4, 0), pose={"head": (-14, 0, 0), "shoulderR": (-60, 0, -10), "elbowR": (-80, 0, 0)})
    sw = _w(words, "swallow", 4)
    head_world = (-0.1, 0.4 - 0.18, 1.72)
    for k in range(3):
        f = sw + k * 9
        cap = empty("cap", (0.15, 0.1, 1.5))
        cyl(0.03, 0.09, (0, 0, 0), (0.2, 0.45, 0.95), cap, rot=(0, math.pi / 2, 0))
        hide_until(cap, f)
        fly(cap, f, f + 6, (0.12, 0.0, 1.45), head_world, arc=0.3, spin=(0, 720, 0), shrink=0.3)
        hide_until(cap, f + 7, show=False)
        key(you.mouth, f, scale=(1.3, 1, 5.5))
        key(you.mouth, f + 6, scale=(1.3, 1, 5.5))
        key(you.mouth, f + 8, scale=(1, 1, 1))
        key(you.head, f + 7, rot=(_rz(-14), 0, 0))
        key(you.head, f + 9, rot=(_rz(8), 0, 0))
    cam, tgt = camera((-0.1, 0.35, 1.68), offset=(0.15, -0.9, 0.05), lens=30)
    key(cam, n, loc=(0.02, -0.4, 1.72))


def shot_7(n, words):
    """You vibrate uncontrollably. Cut on 'heart': a cartoon X-ray, your heart in sunglasses dancing to dubstep."""
    import math
    from kit import camera, cut, key, text, vibrate, xray_set, mat
    _bath(n)
    you = _you((-0.1, 0.4, 0), pose={"shoulderR": (-20, 40, 0), "shoulderL": (-20, -40, 0), "elbowR": (-30, 0, 0),
                                     "elbowL": (-30, 0, 0), "head": (-8, 0, 0)})
    for e in you.eyes:
        key(e, 1, scale=1.5)
    key(you.mouth, 1, scale=(1.6, 1, 2.5))
    vibrate(you.root, 1, n, amt=0.035, base=(-0.1, 0.4, 0), rot_amt=0.06)
    he = _w(words, "heart", n // 3)
    h = xray_set((80, 0, 0))
    for k, f in enumerate(range(he, n + 4, 4)):
        big = k % 2 == 0
        key(h, f, scale=1.75 if big else 1.25, rot=(0, math.radians((k % 4 - 1.5) * 12), math.radians(8 if big else -8)))
    t = text("BPM: 420", (80, -0.2, 2.72), (1, 0.2, 0.2), size=0.18, extrude=0.0)
    t.data.materials[0] = mat((1, 0.25, 0.2), emit=3.0)
    cam, tgt = camera((-0.1, 0.4, 1.3), offset=(0.3, -2.4, 0.15), lens=26)
    cut(cam, tgt, he, (80, -2.6, 1.6), (80, 0, 1.55), lens=30)
    key(cam, n, loc=(80, -2.2, 1.55))


def shot_8(n, words):
    """On the filthy floor, still vibrating, you call 911 - the phone keeps shaking out of your hand."""
    from kit import camera, float_text, key, phone_prop, push_in, vibrate, mat
    _bath(n)
    you = _you((0.2, 0.1, 0), rot=10, pose=SIT_FLOOR)
    phone_prop(you.hand("R"), (0, -0.05, 0.02), rot=(0, 0, 0))
    vibrate(you.root, 1, n, amt=0.03, base=(0.2, 0.1, 0), rot_amt=0.05)
    for e in you.eyes:
        key(e, 1, scale=1.4)
    ca = _w(words, "911", _w(words, "9", n // 2))
    t = float_text("911", (0.55, -0.1, 1.2), ca, n, color=(1, 0.2, 0.2), size=0.22, rise=0.4)
    t.data.materials[0] = mat((1, 0.2, 0.2), emit=2.0)
    cam, tgt = camera((0.2, 0.1, 0.85), offset=(0.25, -1.9, 0.35), lens=28)
    push_in(cam, 1, n, 0.15)


def shot_9(n, words):
    """The door bursts open. The paramedic strides in like a hero... sees you on the floor (censor bar) and panics."""
    import math
    from kit import camera, cut, key, paramedic, vibrate
    d = _bath(n)
    you, bar = _lying()
    vibrate(you.root, 1, n, amt=0.02, base=FLOOR_YOU, rot_amt=0.03)
    vibrate(bar, 1, n, amt=0.01, base=bar.location.copy(), rot_amt=0.0, seed=8)
    pv = d["door_pivot"]
    key(pv, 1, rot=(0, 0, 0))
    key(pv, 4, rot=(0, 0, math.radians(100)))
    m = paramedic((1.5, 0.25, 0), rot_z=math.radians(-90))
    lk = _w(words, "look", 30)
    wh = _w(words, "what", lk + 30)
    f, k = 4, 0
    key(m.root, 4, loc=(1.6, 0.25, 0), rot=(0, 0, math.radians(-90)))
    key(m.root, lk - 2, loc=(0.55, 0.15, 0), rot=(0, 0, math.radians(-90)))
    while f < lk - 2:
        m.pose(f, dict(__import__("kit").POSES["walk_a" if k % 2 else "walk_b"], torso=(-6, 0, 0), head=(-10, 0, 0)))
        f += 7
        k += 1
    m.pose(lk, {"shoulderR": (-20, 0, -40), "elbowR": (-110, 0, 0), "shoulderL": (-20, 0, 40),
                "elbowL": (-110, 0, 0), "torso": (-8, 0, 0), "head": (-12, 0, 0)})   # hands on hips, hero
    key(m.root, lk + 4, rot=(0, 0, math.radians(-108)))                                   # looks down at you
    key(m.head, lk + 4, rot=(math.radians(20), 0, 0))
    m.pose(wh, {"shoulderR": (-170, 0, -20), "elbowR": (-30, 0, 0), "shoulderL": (-170, 0, 20),
                "elbowL": (-30, 0, 0), "torso": (-15, 0, 0), "head": (-15, 0, 0)},
           root_loc=(0.75, 0.3, 0.15))
    key(m.root, wh + 6, loc=(0.9, 0.4, 0.0))
    m.brows_up(wh, 0.05)
    key(m.mouth, wh, scale=(1.4, 1, 6.0))
    for e in m.eyes:
        key(e, wh, scale=1.5)
    cam, tgt = camera((0.6, 0.2, 1.2), offset=(0.6, -2.7, 0.5), lens=24)
    key(cam, wh - 1, loc=(1.0, -2.3, 1.65))
    cut(cam, tgt, wh, (-1.35, -1.05, 1.95), (0.35, 0.3, 0.95), lens=22)


def shot_10(n, words):
    """You hold up the horse box. The paramedic drops his bag and immediately dials: CALLING: VET."""
    import math
    from kit import camera, cut, float_text, key, medic_bag, paramedic, phone_prop, pill_box, vibrate, mat
    _bath(n)
    you, bar = _lying()
    pill_box(you.hand("R"), (0, -0.02, -0.08), s=0.6)
    you.pose(1, {"shoulderR": (-95, 0, -10), "elbowR": (-10, 0, 0), "head": (-30, 0, 20)})
    vibrate(you.root, 1, n, amt=0.02, base=FLOOR_YOU, rot_amt=0.03)
    m = paramedic((0.6, 0.35, 0), rot_z=math.radians(-105))
    bag = medic_bag(None, (0.55, 0.05, 0.85))
    sh = _w(words, "show", 3)
    ca = _w(words, "calls", 50)
    ve = _w(words, "veterinarian", ca + 10)
    m.pose(1, {"shoulderL": (-20, 0, 5), "head": (25, 0, 0)})
    key(bag, ca - 4, loc=(0.55, 0.05, 0.85))
    key(bag, ca + 3, loc=(0.45, -0.1, 0.11), rot=(0, 0, math.radians(30)))
    phone_prop(m.hand("R"), (0, -0.05, 0.0))
    m.pose(ca, {"shoulderR": (-150, 0, -30), "elbowR": (-130, 0, 0), "head": (-5, 0, -10)})
    m.brows_up(sh + 10, 0.05)
    key(m.mouth, sh + 10, scale=(1.2, 1, 4.0))
    t = float_text("CALLING: VET", (-0.5, -0.6, 1.9), ve, n, color=(0.3, 1.0, 0.4), size=0.1, rise=0.15,
                   drift=0.0)
    t.data.materials[0] = mat((0.3, 1.0, 0.4), emit=2.0)
    t.rotation_euler[2] = math.radians(-62)
    cam, tgt = camera((-0.3, 0.2, 0.6), offset=(0.6, -1.6, 0.6), lens=26)
    key(cam, ca - 1, loc=(0.2, -1.3, 1.15))
    cut(cam, tgt, ca, (-1.35, -1.05, 1.95), (0.3, 0.3, 1.05), lens=22)


def _hospital(n, crowd=True, absurd=False):
    """Hospital room with you in bed + the crowd. Returns dict."""
    import math
    from kit import Priest, apron, blanket, doctor, ecg_line, hospital_room, power_drill, spin, Person
    h = hospital_room()
    you = _you(pose={"shoulderR": (0, 0, -6), "shoulderL": (0, 0, 6), "elbowR": (-10, 0, 0), "elbowL": (-10, 0, 0)},
               bandage=False)
    you.root.location = (0, 0.5, 0.97)
    you.root.rotation_euler = (math.radians(-90), 0, 0)
    blanket((0, 1.05, 1.0), color=(0.75, 0.88, 0.95), size=(0.92, 1.3, 0.14))
    ecg_line(h["monitor_screen"], 1, n, mode="dance" if absurd else "beat")
    out = dict(you=you, docs=[], h=h)
    if not crowd:
        return out
    spots = [(-0.95, 0.7, 90), (-0.95, 1.5, 90), (-0.95, 2.3, 90), (0.95, 0.6, -90), (0.95, 1.4, -90), (1.25, 2.1, -120)]
    for k, (x, y, r) in enumerate(spots):
        dct = doctor((x, y, 0), rot_z=math.radians(r), name=f"doc{k}", scrubs=k % 2 == 1, seed=k)
        dct.pose(1, {"shoulderR": (-20, 0, -30), "elbowR": (-100, 0, 0), "head": (15, 0, 0)})
        out["docs"].append(dct)
    pr = Priest(loc=(-0.45, -0.75, 0))
    pr.root.rotation_euler = (0, 0, math.radians(165))
    pr.pose(1, {"shoulderL": (-60, 0, 10), "elbowL": (-70, 0, 0), "shoulderR": (-30, 0, 0), "head": (10, 0, 0)})
    out["priest"] = pr
    hd = Person("hdguy", shirt=(0.9, 0.9, 0.9), pants=(0.3, 0.3, 0.35), hair=(0.3, 0.2, 0.1), loc=(0.75, -0.75, 0))
    hd.root.rotation_euler = (0, 0, math.radians(200))
    apron(hd)
    hd.pose(1, {"shoulderR": (-95, 0, -10), "elbowR": (-40, 0, 0), "head": (5, 0, 0)})
    dr, bit = power_drill(hd.hand("R"), (0, -0.02, -0.05), rot=(math.radians(-90), 0, 0))
    out["hd"], out["bit"] = hd, bit
    return out


def shot_11(n, words):
    """Your eyes open in the hospital bed. Each cut is wider and worse: six doctors, a priest, the hardware guy."""
    from kit import camera, cut, key, spin
    d = _hospital(n, absurd=True)
    you = d["you"]
    wk = _w(words, "wake", 6)
    for e in you.eyes:
        key(e, 1, scale=(1, 1, 0.1))
        key(e, wk + 2, scale=(1, 1, 0.1))
        key(e, wk + 5, scale=(1.3, 1.3, 1.3))
    si = _w(words, "six", 40)
    pr = _w(words, "priest", si + 25)
    ho = _w(words, "home", pr + 30)
    dr = _w(words, "drill", ho + 30)
    spin(d["bit"], dr, n, turns_per_frame=0.9)
    d["hd"].pose(dr, {"shoulderR": (-120, 0, -10), "elbowR": (-30, 0, 0), "head": (-5, 0, 0)})
    d["priest"].talk(pr, n, rate=5)
    for k, dc in enumerate(d["docs"]):
        dc.brows_up(si + k * 2, 0.03)
    # your face (from above) -> doctors -> priest -> the whole circus
    cam, tgt = camera((0, 0.75 + 1.1, 0.98 + 0.12), offset=(0.0, -0.45, 0.75), lens=30)
    cut(cam, tgt, si, (0.0, 3.15, 2.5), (0, 0.9, 1.1), lens=22)
    cut(cam, tgt, pr, (-0.7, 3.15, 2.6), (-0.45, -0.75, 1.35), lens=26)
    cut(cam, tgt, ho, (0.5, 3.2, 2.3), (0.4, -0.2, 1.2), lens=20)
    key(cam, n, loc=(0.4, 3.0, 2.2))


def shot_12(n, words):
    """Caution tape round the bed, cones, doctors in hard hats, the drill going. Cut on 'fucking': the clipboard -
    BUILDING PERMIT - and APPROVED slams down on 'permit'."""
    import math
    from kit import box, camera, caution_tape, clipboard, cut, hard_hat, key, mat, spin, text, traffic_cone
    d = _hospital(n, absurd=True)
    for dc in d["docs"]:
        hard_hat(dc.head)
    hard_hat(d["priest"].head)
    hard_hat(d["hd"].head, color=(0.98, 0.5, 0.05))
    corners = [(-1.4, -0.3), (1.6, -0.3), (1.6, 2.9), (-1.4, 2.9)]
    for a, b in zip(corners, corners[1:] + corners[:1]):
        caution_tape(a, b, z=0.95)
    for (x, y) in corners:
        traffic_cone((x, y, 0), s=0.9)
    spin(d["bit"], 1, n, turns_per_frame=0.9)
    fk = _w(words, "fucking", n - 50)
    pm = _w(words, "permit", fk + 20)
    cb = clipboard(None, (40.0, 0.0, 1.4), label="BUILDING\nPERMIT")
    cb.scale = (2.2, 2.2, 2.2)
    st = text("APPROVED", (40.0, -0.06, 1.25), (0.85, 0.08, 0.08), size=0.13, extrude=0.0)
    st.rotation_euler = (math.pi / 2, math.radians(14), 0)
    st.data.materials[0] = mat((0.85, 0.08, 0.08), emit=1.5)
    key(st, 1, scale=0.001)
    key(st, pm - 1, scale=0.001)
    key(st, pm, scale=2.2)
    key(st, pm + 3, scale=1.0)
    box((6, 0.1, 6), (40.0, 0.3, 1.4), (0.72, 0.86, 0.84), bevel=0)
    from kit import _glow_light
    _glow_light("cb_light", (40.3, -1.0, 2.0), (1, 1, 0.97), 45, radius=0.6)
    cam, tgt = camera((0.1, 0.6, 1.0), offset=(-0.6, 2.6, 1.5), lens=19)
    key(cam, fk - 1, loc=(-0.3, 2.9, 2.3))
    cut(cam, tgt, fk, (40.0, -1.1, 1.42), (40.0, 0, 1.38), lens=30)
    key(cam, n, loc=(40.0, -0.95, 1.4))


def shot_13(n, words):
    """3 MONTHS LATER: you stroll out of the hospital with a head bandage, thumbs up, birds singing."""
    from kit import box, cam_text, camera, ground, key, mat, push_in, reset_scene, text, walk
    reset_scene()
    ground()
    box((10, 4, 6), (0, 4.5, 3), (0.85, 0.88, 0.9), bevel=0.03)
    t = text("HOSPITAL", (0, 2.45, 4.8), (0.85, 0.1, 0.1), size=0.6, extrude=0.03)
    t.data.materials[0] = mat((0.9, 0.12, 0.1), emit=0.8)
    box((1.8, 0.1, 2.4), (0, 2.48, 1.2), (0.4, 0.55, 0.65), bevel=0.01, rough=0.1)
    box((6, 3, 0.05), (0, 1.0, 0.025), (0.7, 0.7, 0.7), bevel=0)
    you = _you((0, 2.2, 0), bandage=True)
    walk(you, 1, n - 20, (0, 2.2, 0), (0, 0.4, 0))
    you.pose(n - 14, {"shoulderR": (-70, 0, -10), "elbowR": (-95, 0, 0), "head": (-6, 0, 6)},
             root_loc=(0, 0.4, 0))
    key(you.mouth, n - 14, scale=(1.5, 1, 2.0))
    cam, tgt = camera((0, 1.0, 1.3), offset=(0.4, -4.2, 0.4), lens=26)
    push_in(cam, 1, n, 0.15)
    cam_text(cam, "3 MONTHS LATER", (0, 0.4, -1.0), size=0.1, color=(0.08, 0.08, 0.12))


def shot_14(n, words):
    """An empty apartment, a 'BYE LOSER' note. Cut on 'You've': you on a curb with your desk in a box."""
    import math
    from kit import box, camera, clipboard, cut, cyl, ground, living_set, reset_scene, text, ball
    reset_scene(sky=(0.6, 0.65, 0.75), sky_strength=0.6, sun_energy=1.2)
    living_set()
    you = _you((0.3, 1.0, 0), pose={"shoulderL": (-55, 0, 6), "elbowL": (-60, 0, 0), "shoulderR": (-55, 0, -6),
                                    "elbowR": (-60, 0, 0), "head": (14, 0, 0)})
    note = box((0.44, 0.006, 0.3), (0.3, 0.52, 1.22), (1, 1, 0.9), bevel=0)         # held up to camera
    t = text("BYE\nLOSER", (0.3, 0.514, 1.22), (0.85, 0.1, 0.4), size=0.1, extrude=0.0)
    del note
    for k in range(4):
        box((0.04, 0.04, 0.04), (-1.5 + k * 0.8, 2.0 - k * 0.3, 0.02), (0.9, 0.9, 0.88), bevel=0)  # outlines of furniture
    yv = _w(words, "youve", n // 2)
    # the curb, far away
    ground((0.35, 0.36, 0.38), size=30).location = (50, 0, 0)
    box((8, 0.4, 0.15), (50, 0.5, 0.075), (0.6, 0.6, 0.6), bevel=0.01)
    box((10, 0.2, 5), (50, 3.0, 2.5), (0.55, 0.6, 0.7), bevel=0)
    p2 = _you((50, 0.55, 0), pose={"hipR": (-88, 0, -6), "hipL": (-88, 0, 6), "kneeR": (88, 0, 0),
                                    "kneeL": (88, 0, 0), "shoulderR": (-50, 0, -10), "elbowR": (-60, 0, 0),
                                    "shoulderL": (-50, 0, 10), "elbowL": (-60, 0, 0), "head": (25, 0, 0),
                                    "_pelvis_z": 0.6})
    box((0.45, 0.35, 0.3), (50, 0.2, 0.75), (0.7, 0.55, 0.35), bevel=0.01)                          # cardboard box
    cyl(0.05, 0.12, (50.1, 0.2, 0.95), (0.6, 0.35, 0.2))
    ball(0.12, (50.1, 0.2, 1.08), (0.25, 0.6, 0.25))                                               # sad plant
    del p2
    cam, tgt = camera((0.3, 1.0, 1.3), offset=(0.3, -2.6, 0.2), lens=28)
    cut(cam, tgt, yv, (50.2, -2.4, 1.3), (50, 0.4, 0.85), lens=28)


def shot_15(n, words):
    """You open your mailbox. A coupon flutters out to camera: BUY 2 GET 1 FREE."""
    import math
    from kit import camera, coupon, cut, ground, house, key, mailbox, reset_scene, tree
    reset_scene()
    ground()
    house((0, 7, 0), w=6, d=5, h=3)
    tree((-4, 6, 0), 1.2)
    mb, flap = mailbox((0.6, 0.6, 0), rot_z=math.radians(-90))
    you = _you((-0.1, 0.55, 0), rot=-90)
    co = _w(words, "coupon", 30)
    bu = _w(words, "buy", co + 20)
    you.pose(co - 6, "stand")
    you.pose(co, {"shoulderL": (-90, 0, 10), "elbowL": (-20, 0, 0)})
    key(flap, 1, rot=(0, 0, 0))
    key(flap, co, rot=(0, 0, 0))
    key(flap, co + 4, rot=(math.radians(-100), 0, 0))
    c = coupon(None, (0.6, 0.6, 1.15), s=0.4)
    key(c, co + 2, loc=(0.6, 0.6, 1.15), scale=0.4, rot=(0, 0, math.radians(90)))
    key(c, bu - 2, loc=(0.4, -0.6, 1.45), scale=1.0, rot=(math.radians(20), math.radians(10), 0))
    key(c, bu + 4, loc=(0.25, -1.55, 1.45), scale=1.0, rot=(0, 0, 0))
    cam, tgt = camera((0.3, 0.6, 1.25), offset=(0.0, -3.3, 0.3), lens=26)
    key(cam, bu, loc=(0.27, -2.4, 1.48))
    key(tgt, bu, loc=(0.25, -1.55, 1.45))


def shot_16(n, words):
    """SIGNATURE 2: you with the coupon - snap zoom + stamp. Beat."""
    import math
    from kit import camera, coupon, ground, house, mailbox, push_in, reset_scene, signature, tree
    reset_scene()
    ground()
    house((0, 7, 0), w=6, d=5, h=3)
    tree((-4, 6, 0), 1.2)
    mailbox((0.9, 0.9, 0), rot_z=math.radians(-90))
    you = _you((0.0, 0.6, 0), pose={"shoulderL": (-75, 0, 10), "elbowL": (-50, 0, 0)})
    coupon(you.hand("L"), (0, -0.06, -0.05), rot=(math.radians(-20), 0, 0), s=0.5)
    da = _w(words, "dumbass", n - 30)
    cam, tgt = camera((0.0, 0.6, 1.55), offset=(0.5, -2.6, 0.1), lens=28)
    push_in(cam, 1, da - 2, 0.1)
    signature(cam, tgt, you, da)


def shot_17(n, words):
    """You stroll out of the gas station hugging a whole bag of pills, boxes falling out. Hard cut to black."""
    import math
    from kit import black_cut, camera, fly, gas_station, key, pill_bag, pill_box, push_in, walk
    gas_station()
    you = _you((0, 2.8, 0), rot=0)
    walk(you, 1, n, (0, 2.8, 0), (0, 0.6, 0), step_frames=7)
    hug = {"shoulderR": (-70, 0, -20), "elbowR": (-70, 0, 0), "shoulderL": (-70, 0, 20), "elbowL": (-70, 0, 0)}
    for f in range(1, n, 7):
        you.pose(f, dict(hug, hipR=(-20 if (f // 7) % 2 else 20, 0, 0), hipL=(20 if (f // 7) % 2 else -20, 0, 0)))
    pill_bag(you.torso, (0, -0.42, 0.35))
    for k in range(3):
        b = pill_box(None, (0, 2.5, 1.2), s=0.5)
        f0 = 8 + k * 9
        fly(b["root"], f0, f0 + 10, (0.1 * k - 0.1, 2.4 - k * 0.6, 1.3), (0.3 * k - 0.3, 2.0 - k * 0.6, 0.05),
            arc=0.3, spin=(300, 0, 200))
    six = _w(words, "six", 2, end=True)
    cam, tgt = camera((0, 1.2, 1.2), offset=(0.6, -4.0, 0.2), lens=24)
    push_in(cam, 1, n, 0.15)
    black_cut(cam, six + 10)
    del math
