"""Episode 021: "Never Donate Sperm for Extra Money". User-written narration (kept word for word).
Everything sexual stays off-screen: the clinic is played as a burger joint (menu board, 'the usual', a loyalty card).
Signature on line 2 with a short sarcastic beat. Dad's line is in a gruff old-man voice. Ends on you staring at the
phone in silence, another knock, hard cut to black. Render: --polish --fast --hd. Script: ep021_script.md"""

TITLE = "Never Donate Sperm for Extra Money"

BASS = "mi:/media/sounds/taco-bell-boosted.mp3"
SCRATCH = "mi:/media/sounds/record-scratch-clean.mp3"
KNOCK = "mi:/media/sounds/crazy-realistic-knocking-sound-troll-twitch-streamers_small.mp3"

SFX = {21: [(KNOCK, 0.8, 1.2, 0.55)]}

WORD_SFX = [
    ("tomorrow", "mi:/media/sounds/sadtrombone.swf.mp3", 1.6, 0.35, "end", 1),
    ("dumbass", BASS, 1.4, 0.5, "start", 2),
    ("dumbass", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.35, "start", 2),
    ("donor", "mi:/media/sounds/ding-sound-effect_1.mp3", 0.9, 0.4, "end", 3),
    ("month", "mi:/media/sounds/crowd-cheering-applause.mp3", 1.6, 0.3, "start", 4),
    ("order", "mi:/media/sounds/service-bell-scr.mp3", 0.8, 0.45, "end", 5),
    ("loyalty", "mi:/media/sounds/cha-chingg-se.mp3", 1.0, 0.35, "start", 6),
    ("twenty", SCRATCH, 0.6, 0.4, "start", 7),
    ("knocks", KNOCK, 1.2, 0.5, "start", 7),
    ("son", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.35, "start", 8),
    ("another", "mi:/media/sounds/door-bell-sound-effect.mp3", 1.0, 0.35, "start", 9),
    ("another", "mi:/media/sounds/door-bell-sound-effect.mp3", 1.0, 0.35, "start", 10),
    ("people", "mi:/media/sounds/crowd-murmur-loop.mp3", 2.5, 0.3, "start", 11),
    ("police", "mi:/media/sounds/whoop-police.mp3", 1.0, 0.35, "start", 12),
    ("dentist", "mi:/media/sounds/dentist-drill.mp3", 1.2, 0.3, "start", 13),
    ("djs", "mi:/media/sounds/dj-airhorn-sound-effect.mp3", 1.4, 0.35, "start", 14),
    ("dating", "mi:/media/sounds/oh-no-no-no-laugh.mp3", 1.6, 0.35, "end", 15),
    ("reunion", "mi:/media/sounds/windows-error-sound_9PcNR0C.mp3", 1.0, 0.4, "end", 16),
    ("cards", "mi:/media/sounds/crowd-murmur-loop.mp3", 1.0, 0.01, "start", 17),
    ("thousand", "mi:/media/sounds/man-screaming-aaaah.mp3", 1.4, 0.35, "start", 17),
    ("advice", "mi:/media/sounds/09-phone-dialing-out.mp3", 1.4, 0.3, "start", 18),
    ("left", "mi:/media/sounds/11-hang-up-phone.mp3", 1.0, 0.45, "end", 20),
]

LINES = [
    "You're broke as fuck and rent is due tomorrow.",
    "But you, being a certified dumbass,",
    "decide to become a full-time sperm donor.",
    "Within six months, you've practically become an employee of the month.",
    "The receptionist knows your order.",
    "They've installed a fucking loyalty card system specifically for you.",
    "Twenty years later, you're sitting peacefully at home when someone knocks on your door.",
    "It's your biological son.",
    "Then another one arrives.",
    "Then another.",
    "Within fifteen minutes, there are eighty-seven people standing on your front lawn.",
    "One's a police officer.",
    "One's a registered dentist.",
    "Three of them are fucking DJs.",
    "And somehow, six of them are dating each other.",
    "Your neighbourhood has accidentally become a family reunion.",
    "You receive eighty-seven Father's Day cards and a collective request for one hundred and seventy-four thousand dollars in birthday money.",
    "You immediately call your dad for advice.",
    "He says,",
    "Now you know why I fucking left.",
    "And hangs up.",
]

PAUSE_AFTER = {2: 0.45, 19: 0.1, 20: 0.35}
TAIL = 2.6                         # silent stare at the phone... knock... black

GUY = dict(shirt=(0.95, 0.65, 0.15), pants=(0.35, 0.25, 0.18))       # mustard tee - every son wears it too
HAIR = (0.25, 0.15, 0.08)
SALT = (0.3, 0.28, 0.27)
WHITE = (0.93, 0.93, 0.95)
DOOR = (0.9, 2.5, 0)                 # front door (in the back wall of the living room)
CHAIR = (-0.6, 1.2, 0)
SIT = {"hipR": (-88, 0, -4), "hipL": (-88, 0, 4), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
       "shoulderR": (-10, 6, 0), "shoulderL": (-10, -6, 0), "elbowR": (-30, 0, 0), "elbowL": (-30, 0, 0),
       "_pelvis_z": 0.62}
PHONE_EAR = {"shoulderR": (-30, 0, -50), "elbowR": (-140, 0, 0), "head": (5, 0, -10)}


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


def _you(loc=(0, 0, 0), rot=0, pose="stand", name="you", hair=HAIR):
    from kit import Person
    p = Person(name, loc=loc, hair=hair, **GUY)
    p.root.rotation_euler = (0, 0, _r(rot))
    p.pose(1, pose)
    return p


def _apartment():
    """Your shabby flat (hook + signature)."""
    from kit import _glow_light, reset_scene, sofa, wall_note, _wall
    reset_scene(sky=(0.5, 0.5, 0.55), sky_strength=0.3, sun_energy=0.2)
    from kit import box, noise_mat
    fl = box((8, 8, 0.1), (0, 0, -0.05), (0.45, 0.38, 0.3), bevel=0)
    fl.data.materials[0] = noise_mat((0.45, 0.38, 0.3), (0.35, 0.3, 0.25), scale=2.0)
    _wall("x", 2.4, (-3, 3), 2.8, color=(0.7, 0.68, 0.6))
    _wall("y", -2.4, (-3, 2.5), 2.8, color=(0.66, 0.64, 0.56))
    for k in range(4):                                                   # damp stains
        box((0.4 + 0.2 * k, 0.01, 0.3), (-1.6 + k * 1.1, 2.33, 2.2 - 0.15 * k), (0.55, 0.5, 0.38), bevel=0)
    sofa((-1.0, 1.7, 0), color=(0.4, 0.32, 0.3))
    wall_note((1.1, 2.33, 1.5), "RENT DUE\nTOMORROW\n!!!", size=(0.5, 0.45), font=0.07, ink=(0.8, 0.1, 0.1))
    _glow_light("bulb", (0.2, 0.8, 2.6), (1.0, 0.9, 0.7), 160, radius=0.15)
    _glow_light("fill", (0, -2.5, 1.7), (0.9, 0.9, 1.0), 60, radius=1.2)


def _home(n, cal=None):
    """Your living room 20 years later. Front door in the back wall at x=0.9. Returns dict(door)."""
    import math
    from kit import (_glow_light, _wall, box, empty, noise_mat, reset_scene, sofa, year_calendar)
    reset_scene(sky=(0.6, 0.7, 0.85), sky_strength=0.4, sun_energy=0.4)
    fl = box((8, 8, 0.1), (0, 0, -0.05), (0.55, 0.4, 0.28), bevel=0)
    fl.data.materials[0] = noise_mat((0.55, 0.4, 0.28), (0.46, 0.33, 0.22), scale=1.5)
    _wall("x", 2.5, (-3, 3), 2.8, hole=(0.45, 1.35, 0.0, 2.1), color=(0.82, 0.76, 0.62))
    _wall("y", -2.5, (-3, 2.6), 2.8, color=(0.78, 0.72, 0.58))
    pv = empty("door", (0.45, 2.5, 0))
    box((0.9, 0.05, 2.1), (0.45, 0, 1.05), (0.55, 0.3, 0.18), pv, bevel=0.01)
    from kit import ball
    ball(0.035, (0.82, -0.05, 1.0), (0.85, 0.75, 0.3), pv, metal=0.8)
    box((3, 0.1, 3), (0.9, 3.2, 1.5), (0.4, 0.6, 0.35), bevel=0)                 # outside (lawn green)
    sofa((-1.6, 1.4, 0), color=(0.35, 0.45, 0.55), rot_z=math.radians(0))
    box((0.7, 0.7, 0.45), (CHAIR[0], CHAIR[1], 0.23), (0.55, 0.25, 0.2), bevel=0.06)       # armchair
    box((0.7, 0.2, 0.6), (CHAIR[0], CHAIR[1] + 0.3, 0.75), (0.55, 0.25, 0.2), bevel=0.06)
    for x in (-0.3, 0.3):
        box((0.12, 0.7, 0.25), (CHAIR[0] + x, CHAIR[1], 0.55), (0.55, 0.25, 0.2), bevel=0.05)
    if cal is not None:
        year_calendar((-0.4, 2.44, 1.75), *cal)
    else:
        from kit import text
        box((0.6, 0.03, 0.7), (-0.4, 2.44, 1.75), (0.98, 0.98, 0.97), bevel=0.01)
        text("2046", (-0.4, 2.42, 1.7), (0.1, 0.1, 0.12), size=0.17, extrude=0.0)
    _glow_light("home_main", (0, 0.8, 2.6), (1.0, 0.9, 0.75), 170, radius=0.8)
    _glow_light("home_fill", (0, -2.6, 1.7), (1.0, 0.95, 0.9), 70, radius=1.2)
    return dict(door=pv)


def _lawn():
    from kit import _glow_light, box, ground, house, reset_scene, tree
    reset_scene(sky=(0.45, 0.68, 1.0), sky_strength=0.8, sun_energy=2.4)
    ground((0.35, 0.62, 0.3), size=60)
    house((0, 5.0, 0), w=8, d=5, h=3.2, wall=(0.85, 0.8, 0.68))
    box((1.0, 5.0, 0.03), (0, 0.0, 0.015), (0.7, 0.68, 0.62), bevel=0)               # path
    box((60, 3, 0.04), (0, -4.2, 0.02), (0.35, 0.35, 0.38), bevel=0)                 # road
    for x in (-7, 7):
        house((x * 1.8, 6.0, 0), w=7, d=5, h=3.0, wall=(0.75, 0.82, 0.88) if x < 0 else (0.88, 0.78, 0.7))
    tree((-4.5, 1.5, 0))
    tree((5.0, 2.0, 0), s=1.2)
    _glow_light("lawn_fill", (0, -6, 3), (1, 0.97, 0.9), 200, radius=2.0)


CROWD_COLORS = [(0.95, 0.65, 0.15)]


def _crowd(n_people=60, f0=None, f1=None, seed=3, keep_clear=(), ymin=-2.8):
    """The 87 sons (cheap figures) spread over the lawn. If f0/f1 given they pop in progressively."""
    import random
    from kit import key, mini_clone
    r = random.Random(seed)
    out = []
    k = 0
    while len(out) < n_people and k < 400:
        k += 1
        x, y = r.uniform(-5.5, 5.5), r.uniform(ymin, 2.0)
        if abs(x) < 0.7 and y > 0.5:
            continue
        if any((x - a) ** 2 + (y - b) ** 2 < 0.6 for a, b in keep_clear):
            continue
        if any((x - o.location.x) ** 2 + (y - o.location.y) ** 2 < 0.3 for o in out):
            continue
        c = mini_clone((x, y, 0), rot_z=_r(r.uniform(-25, 25)), s=r.uniform(0.92, 1.05), seed=k)
        if f0 is not None:
            fa = f0 + int((f1 - f0) * (len(out) / n_people) ** 0.7)
            key(c, 1, scale=0.001)
            key(c, fa - 1, scale=0.001)
            key(c, fa + 2, scale=1.0)
        for j, f in enumerate(range(1 + (k % 7), 400, 14)):
            key(c, f, loc=(x, y, 0.04 * (j % 2)))
        out.append(c)
    return out


def _son(loc, rot=0, name="son"):
    return _you(loc, rot, name=name)


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: your grim flat. You shake out an empty wallet: a moth flutters out, one coin bounces. RENT DUE TOMORROW."""
    from kit import ball, box, camera, cyl, fly, key, push_in
    _apartment()
    you = _you((0.3, 0.9, 0))
    you.pose(1, {"shoulderR": (-80, 0, -10), "elbowR": (-40, 0, 0), "head": (15, 0, 0)})
    wl = box((0.14, 0.03, 0.1), (0, -0.05, -0.05), (0.3, 0.18, 0.1), you.hand("R"), bevel=0.01)
    del wl
    br = _w(words, "broke", 3)
    for k, f in enumerate(range(br, n, 6)):
        you.pose(f, {"shoulderR": (-80 - 20 * (k % 2), 0, -10), "elbowR": (-40, 0, 0), "head": (15, 0, 0)})
    moth = ball(0.03, (0.4, 0.4, 1.3), (0.6, 0.6, 0.55))
    for side in (-1, 1):
        w = box((0.06, 0.005, 0.04), (side * 0.04, 0, 0.01), (0.7, 0.7, 0.65), moth, bevel=0)
        for f in range(1, n, 3):
            key(w, f, rot=(0, side * (0.6 if (f // 3) % 2 else -0.4), 0))
    fly(moth, br + 4, n, (0.4, 0.5, 1.2), (-0.4, -0.6, 2.1), arc=0.6, spin=(0, 0, 0))
    coin = cyl(0.02, 0.005, (0.4, 0.5, 1.15), (0.85, 0.7, 0.3), metal=0.9, rough=0.3)
    fly(coin, br + 8, br + 20, (0.4, 0.5, 1.15), (0.6, 0.3, 0.01), arc=0.3, spin=(720, 0, 0))
    key(you.mouth, br, scale=(1, 1, 2.0))
    cam, tgt = camera((0.35, 1.0, 1.25), offset=(0.3, -2.9, 0.25), lens=24)
    push_in(cam, 1, n, 0.3)


def shot_2(n, words):
    """SIGNATURE: snap zoom, stamp, beat."""
    from kit import camera, signature
    _apartment()
    you = _you((0.3, 0.9, 0))
    cam, tgt = camera((0.3, 0.9, 1.6), offset=(0.25, -1.6, 0.1), lens=30)
    signature(cam, tgt, you, _w(words, "dumbass", n // 2))


def shot_3(n, words):
    """The clinic: it's a burger joint. SEED & GO, DRIVE-THRU OPEN 24/7, NOW HIRING DONORS. You march in."""
    from kit import camera, clinic_front, ground, push_in, reset_scene, walk
    reset_scene(sky=(0.45, 0.68, 1.0), sky_strength=0.8, sun_energy=2.4)
    ground((0.35, 0.35, 0.38), size=60)
    clinic_front()
    you = _you((0.8, -1.8, 0), rot=180)
    walk(you, 1, n, (0.8, -1.8, 0), (0.1, 1.0, 0))
    cam, tgt = camera((0.0, 1.5, 2.4), offset=(0.6, -6.5, -1.2), lens=22)
    push_in(cam, 1, n, 0.15)


def shot_4(n, words):
    """Six months: the WALL OF FAME is six EMPLOYEE OF THE MONTH photos - all you. You stand beside them in a visor."""
    from kit import camera, clinic_inside, key, push_in, visor
    clinic_inside()
    you = _you((-1.95, -0.75, 0), rot=60)
    visor(you)
    you.pose(1, "thumbs_up")
    key(you.mouth, 1, scale=(1.8, 1, 1.4))
    cam, tgt = camera((-2.3, 0.2, 1.7), offset=(1.7, -1.4, 0.0), lens=22)
    key(cam, 1, loc=(-0.6, 1.6, 1.75))
    key(tgt, 1, loc=(-2.4, 1.6, 1.7))
    key(cam, n, loc=(-0.6, -1.4, 1.75))
    key(tgt, n, loc=(-2.4, -0.4, 1.6))


def shot_5(n, words):
    """The receptionist (visor, headset) slides a to-go cup labelled THE USUAL across before you say a word."""
    import math
    from kit import Person, camera, clinic_inside, cyl, key, push_in, text, visor
    clinic_inside()
    rc = Person("recep", shirt=(0.85, 0.12, 0.1), pants=(0.2, 0.2, 0.25), hair=(0.15, 0.08, 0.05), loc=(0, 1.55, 0))
    visor(rc)
    you = _you((0.0, 0.25, 0), rot=180)
    kn = _w(words, "knows", 8)
    cup = cyl(0.06, 0.16, (0.0, 1.0, 1.17), (0.98, 0.98, 0.96))
    lid = cyl(0.065, 0.02, (0, 0, 0.09), (0.85, 0.12, 0.1), cup)
    del lid
    t = text("THE\nUSUAL", (0, -0.062, 0.0), (0.85, 0.12, 0.1), size=0.03, parent=cup, extrude=0.0)
    t.location = (0, -0.062, 0.0)
    key(cup, 1, loc=(0.0, 1.25, 1.17))
    key(cup, kn, loc=(0.0, 1.25, 1.17))
    key(cup, kn + 8, loc=(0.0, 0.8, 1.17))
    rc.pose(kn, {"shoulderR": (-60, 0, 0), "elbowR": (-30, 0, 0), "head": (5, 0, 0)})
    rc.pose(kn + 8, {"shoulderR": (-80, 0, 0), "elbowR": (-5, 0, 0), "head": (5, 0, 10)})
    key(rc.mouth, kn + 8, scale=(1.6, 1, 1.2))
    rc.brows_up(kn + 8, 0.025, tilt=0.3)
    you.pose(kn + 10, {"shoulderR": (-90, 0, -10), "elbowR": (-20, 0, 0), "shoulderL": (-90, 0, 10), "elbowL": (-20, 0, 0)})
    cam, tgt = camera((0.0, 1.0, 1.4), offset=(1.1, -1.4, 0.25), lens=26)
    push_in(cam, 1, n, 0.2)
    del math


def shot_6(n, words):
    """A giant DONOR REWARDS punch card fills the screen; ten stamps slam in, one per beat."""
    from kit import camera, clinic_inside, key, loyalty_card
    clinic_inside()
    stamps = loyalty_card((0, 0.0, 1.5), s=1.0)
    lo = _w(words, "loyalty", 6)
    step = max(2, (n - lo - 8) // 10)
    for k, st in enumerate(stamps):
        f = lo + k * step
        key(st, f - 1, scale=0.001)
        key(st, f, scale=1.6)
        key(st, f + 2, scale=1.0)
    cam, tgt = camera((0, 0.0, 1.5), offset=(0.0, -1.55, 0.0), lens=30)
    key(cam, n, loc=(0, -1.35, 1.5))


def shot_7(n, words):
    """'Twenty years later' - the wall calendar rips through 2026..2046 over your armchair. You, greying, sip tea.
    On 'knocks' you turn to the door."""
    from kit import camera, cyl, key, push_in, stress_age
    tw = _w(words, "twenty", 3)
    la = _w(words, "later", tw + 12, end=True)
    _home(n, cal=(tw, la + 18))
    you = _you((CHAIR[0], CHAIR[1] - 0.05, 0.05))
    you.pose(1, dict(SIT, shoulderR=(-60, 0, -10), elbowR=(-100, 0, 0)))
    cyl(0.04, 0.08, (0, -0.04, 0.0), (0.95, 0.95, 0.95), you.hand("R"))
    stress_age(you, [(1, HAIR), (tw, HAIR), (la + 18, SALT)])
    kn = _w(words, "knocks", n - 30)
    you.pose(kn, dict(SIT, shoulderR=(-60, 0, -10), elbowR=(-100, 0, 0)))
    you.pose(kn + 6, dict(SIT, shoulderR=(-60, 0, -10), elbowR=(-100, 0, 0), head=(0, 0, -55)))
    you.brows_up(kn + 6, 0.03)
    cam, tgt = camera((-0.3, 1.6, 1.25), offset=(0.5, -2.8, 0.35), lens=24)
    push_in(cam, 1, n, 0.2)


def _door_scene(n, sons, opened=1):
    """You at the open front door; `sons` = list of (loc, appear_frame)."""
    from kit import camera, key
    d = _home(n)
    key(d["door"], 1, rot=(0, 0, _r(-100)) if opened else (0, 0, 0))
    you = _you((1.65, 2.0, 0), rot=-110)
    from kit import stress_age
    stress_age(you, [(1, SALT)])
    out = []
    for k, (loc, fa) in enumerate(sons):
        s = _son(loc, rot=30, name=f"son{k}")
        if fa > 1:
            key(s.root, 1, scale=0.001)
            key(s.root, fa - 1, scale=0.001)
            key(s.root, fa + 3, scale=1.0)
        out.append(s)
    cam, tgt = camera((1.1, 2.45, 1.45), offset=(-0.85, -2.2, 0.1), lens=24)
    return you, out, cam, tgt


def shot_8(n, words):
    """The door opens: a young man in your exact outfit with your exact face. HI DAD!"""
    from kit import float_text, key, mat
    you, sons, cam, tgt = _door_scene(n, [((0.9, 2.95, 0), 1)])
    s = sons[0]
    so = _w(words, "son", n // 2)
    s.pose(so, {"shoulderR": (-160, 0, -20), "elbowR": (-30, 0, 0), "head": (-5, 0, 0)})
    key(s.mouth, so, scale=(1.8, 1, 1.4))
    t = float_text("HI DAD!", (0.9, 2.7, 2.15), so, n, color=(1, 0.85, 0.2), size=0.14, rise=0.15, drift=0.0)
    t.data.materials[0] = mat((1, 0.85, 0.2), emit=2.0)
    for e in you.eyes:
        key(e, so + 4, scale=1.5)


def shot_9(n, words):
    """'Then another one arrives' - a second identical son pops up behind the first."""
    from kit import key
    an = _w(words, "another", n // 3)
    you, sons, cam, tgt = _door_scene(n, [((0.9, 2.95, 0), 1), ((0.65, 3.4, 0), an)])
    for s in sons:
        s.pose(1, {"shoulderR": (-160, 0, -20), "elbowR": (-30, 0, 0)})
    key(cam, n, loc=(0.35, 0.0, 1.6))


def shot_10(n, words):
    """'Then another.' A third son squeezes into the doorway."""
    from kit import key
    an = _w(words, "another", n // 3)
    you, sons, cam, tgt = _door_scene(n, [((0.9, 2.95, 0), 1), ((0.65, 3.4, 0), 1), ((1.2, 3.35, 0), an)])
    for s in sons:
        s.pose(1, {"shoulderR": (-160, 0, -20), "elbowR": (-30, 0, 0)})
    key(cam, 1, loc=(0.35, 0.0, 1.6))
    key(cam, n, loc=(0.3, -0.5, 1.65))


def shot_11(n, words):
    """Fifteen minutes later: the front lawn fills up with sons. A counter ticks up to 87."""
    from kit import cam_text, camera, hide_until, push_in
    _lawn()
    wi = _w(words, "within", 3)
    pe = _w(words, "people", n - 30)
    _crowd(60, f0=wi, f1=pe)
    you = _you((0.0, 2.3, 0), rot=0)
    from kit import stress_age
    stress_age(you, [(1, SALT)])
    you.pose(1, {"shoulderR": (-20, 0, -10), "shoulderL": (-20, 0, 10)})
    cam, tgt = camera((0, 0.0, 1.2), offset=(0.0, -9.5, 3.2), lens=22)
    push_in(cam, 1, n, 0.15)
    nums = [3, 9, 21, 40, 63, 87]
    for k, v in enumerate(nums):
        t = cam_text(cam, str(v), (0.22, 0.48, -1.0), size=0.09, color=(1, 0.85, 0.2))
        fa = wi + int(k * (pe - wi) / (len(nums) - 1))
        hide_until(t, fa, show=True)
        if k < len(nums) - 1:
            fb = wi + int((k + 1) * (pe - wi) / (len(nums) - 1))
            hide_until(t, fb, show=False)


def _lawn_with(n, seed=3, keep=()):
    _lawn()
    _crowd(45, seed=seed, keep_clear=keep, ymin=min(b for a, b in keep) + 0.55)


def shot_12(n, words):
    """One's a cop: a son in a police hat salutes."""
    from kit import camera, police_hat, push_in
    _lawn_with(n, keep=((0.0, -1.0),))
    s = _son((0.0, -1.0, 0))
    police_hat(s.head, (0, 0.01, 0.28), s=1.2)
    s.pose(1, {"shoulderR": (-150, 0, -60), "elbowR": (-120, 0, 0), "head": (-5, 0, 0)})
    cam, tgt = camera((0.0, -1.0, 1.55), offset=(0.3, -1.8, 0.0), lens=28)
    push_in(cam, 1, n, 0.25)


def shot_13(n, words):
    """One's a dentist: white coat, mask, spinning drill."""
    from kit import camera, power_drill, push_in, spin, white_coat
    _lawn_with(n, keep=((0.8, -1.2),))
    s = _son((0.8, -1.2, 0), rot=-15)
    white_coat(s)
    dr, bit = power_drill(s.hand("R"), (0, -0.02, -0.05), rot=(_r(-90), 0, 0))
    s.pose(1, {"shoulderR": (-100, 0, -10), "elbowR": (-50, 0, 0), "head": (-5, 0, 0)})
    spin(bit, 1, n, turns_per_frame=0.9)
    cam, tgt = camera((0.8, -1.2, 1.45), offset=(-0.2, -1.9, 0.0), lens=28)
    push_in(cam, 1, n, 0.25)


def shot_14(n, words):
    """Three of them are DJs: three sons in headphones behind a turntable table, arms up on the airhorn."""
    from kit import box, camera, cyl, headphones, key, push_in, spin
    _lawn_with(n, keep=((-0.6, -1.0), (0.0, -1.0), (0.6, -1.0)))
    box((1.9, 0.6, 0.85), (0, -1.45, 0.425), (0.1, 0.1, 0.12), bevel=0.02)
    for x in (-0.5, 0.5):
        rec = cyl(0.2, 0.02, (x, -1.45, 0.87), (0.05, 0.05, 0.05))
        cyl(0.06, 0.022, (0, 0, 0.0), (0.85, 0.15, 0.1), rec)
        spin(rec, 1, n, axis=2, turns_per_frame=0.08)
    dj = _w(words, "djs", n // 2)
    for k, x in enumerate((-0.6, 0.0, 0.6)):
        s = _son((x, -0.95, 0), name=f"dj{k}")
        headphones(s.head)
        s.pose(1, {"shoulderR": (-60, 0, -10), "elbowR": (-60, 0, 0), "head": (15, 0, 0)})
        for j, f in enumerate(range(dj, n, 6)):
            s.pose(f, {"shoulderR": (-170, 0, -15), "shoulderL": (-170 + 30 * (j % 2), 0, 15),
                       "head": (-10 + 15 * (j % 2), 0, 0)})
    cam, tgt = camera((0.0, -1.0, 1.4), offset=(0.0, -2.8, 0.2), lens=24)
    push_in(cam, 1, n, 0.15)
    del key


def shot_15(n, words):
    """Six of them are dating each other: three couples holding hands, hearts popping. You facepalm in the doorway."""
    from kit import camera, heart_shape, key, push_in
    _lawn_with(n, keep=((-1.2, -1.0), (-0.75, -1.0), (0.0, -1.3), (0.45, -1.3), (1.2, -1.0), (1.65, -1.0)))
    da = _w(words, "dating", n // 2)
    for k, (xa, y) in enumerate(((-1.2, -1.0), (0.0, -1.3), (1.2, -1.0))):
        a = _son((xa, y, 0), rot=-10, name=f"ca{k}")
        b = _son((xa + 0.45, y, 0), rot=10, name=f"cb{k}")
        a.pose(1, {"shoulderL": (-10, 0, 25), "head": (0, 0, 25)})
        b.pose(1, {"shoulderR": (-10, 0, -25), "head": (0, 0, -25)})
        h = heart_shape(None, (xa + 0.22, y, 2.25), s=0.35)
        key(h, 1, scale=0.001)
        key(h, da + k * 3 - 1, scale=0.001)
        key(h, da + k * 3 + 3, scale=0.45)
        key(h, da + k * 3 + 6, scale=0.35)
    cam, tgt = camera((0.2, -1.1, 1.3), offset=(0.0, -3.4, 0.4), lens=24)
    push_in(cam, 1, n, 0.15)


def shot_16(n, words):
    """Wide: a FAMILY REUNION banner, balloons, BBQ smoke, neighbours staring. Cut: your laptop's family-tree app
    multiplies until it blue-screens."""
    from kit import (balloon, banner, box, camera, cut, family_tree, key, laptop, smoke_puffs)
    _lawn()
    _crowd(60, seed=5)
    banner("FAMILY REUNION", (0, 2.2, 3.0), w=5.0)
    for k, (x, c) in enumerate(((-2.8, (0.95, 0.3, 0.3)), (2.8, (0.3, 0.6, 0.95)), (-2.4, (1, 0.85, 0.2)))):
        balloon((x, 2.3, 2.2 + 0.2 * k), c, string=1.6)
    box((0.7, 0.45, 0.9), (3.0, -0.5, 0.45), (0.15, 0.15, 0.15), bevel=0.04)          # BBQ
    smoke_puffs((3.0, -0.5, 1.0), n, n=6, rise=2.5, size=0.3)
    ne = _w(words, "neighbourhood", 3)
    fa = _w(words, "family", n // 2)
    lp = laptop((40.0, 0.0, 0.8), s=1.0)
    box((1.2, 0.8, 0.8), (40.0, 0.1, 0.4), (0.45, 0.32, 0.22), bevel=0.01)
    family_tree(lp["screen"], fa, n - 12, n - 10)
    cam, tgt = camera((0, 0.5, 1.8), offset=(0.0, -10.5, 2.8), lens=22)
    cut(cam, tgt, fa, (40.0, -0.42, 1.0), (40.0, 0.12, 0.93), lens=30)
    key(cam, n, loc=(40.0, -0.36, 0.98))
    del ne


def shot_17(n, words):
    """An avalanche of Father's Day cards pours through the door and buries you to the chest. Cut: an invoice unrolls -
    BIRTHDAY MONEY $174,000 - and on 'thousand' your hair goes white."""
    import random
    from kit import box, camera, cut, key, scroll_sheet, stress_age, text, mat
    d = _home(n)
    key(d["door"], 1, rot=(0, 0, _r(-100)))
    you = _you((0.6, 1.4, 0), rot=0)
    re = _w(words, "receive", 3)
    co = _w(words, "collective", n // 2)
    th = _w(words, "thousand", co + 30)
    stress_age(you, [(1, SALT), (th - 1, SALT), (th + 2, WHITE)])
    for e in you.eyes:
        key(e, th - 1, scale=1.0)
        key(e, th + 2, scale=1.7)
    key(you.mouth, th, scale=(1.4, 1, 5.0))
    r = random.Random(4)
    for k in range(40):
        c = (r.choice([(0.95, 0.4, 0.5), (0.4, 0.7, 0.95), (1, 0.85, 0.3), (0.98, 0.98, 0.95)]))
        card = box((0.18, 0.01, 0.13), (0.9, 2.9, 1.3), c, rot=(r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1)),
                   bevel=0)
        f0 = re + k * max(1, (co - re) // 40)
        end = (0.6 + r.uniform(-0.6, 0.6), 1.4 + r.uniform(-0.6, 0.5), r.uniform(0.05, 0.9))
        key(card, 1, loc=(0.9, 3.3, 1.3), scale=0.001)
        key(card, f0, loc=(0.9, 3.0, 1.3), scale=1.0)
        key(card, f0 + 10, loc=end, rot=(r.uniform(-3, 3), r.uniform(-3, 3), r.uniform(-3, 3)))
    pile = box((1.6, 1.4, 1.0), (0.6, 1.4, 0.0), (0.95, 0.75, 0.8), bevel=0.3)
    key(pile, 1, scale=(1, 1, 0.001))
    key(pile, re, scale=(1, 1, 0.001))
    key(pile, co, scale=(1, 1, 1.0))
    sh = box((0.9, 0.01, 2.4), (40.0, 0.0, 1.2), (0.97, 0.96, 0.9), bevel=0)
    for k, (line, sz, col) in enumerate((("INVOICE", 0.12, (0.1, 0.1, 0.1)), ("BIRTHDAY MONEY", 0.07, (0.2, 0.2, 0.2)),
                                         ("87 KIDS x 20 YRS", 0.06, (0.3, 0.3, 0.3)),
                                         ("TOTAL: $174,000", 0.1, (0.85, 0.1, 0.1)))):
        t = text(line, (40.0, -0.02, 2.0 - k * 0.3), col, size=sz, extrude=0.0)
        del t
    from kit import _glow_light
    _glow_light("inv", (40.0, -1.5, 1.8), (1, 1, 1), 120, radius=0.8)
    key(sh, 1, scale=(1, 1, 0.001))
    key(sh, co, scale=(1, 1, 0.001), loc=(40.0, 0.0, 2.3))
    key(sh, co + 10, scale=(1, 1, 1.0), loc=(40.0, 0.0, 1.2))
    cam, tgt = camera((0.6, 1.4, 1.45), offset=(-0.3, -2.0, 0.2), lens=26)
    cut(cam, tgt, co, (40.0, -2.4, 1.6), (40.0, 0.0, 1.55), lens=26)
    cut(cam, tgt, th, (0.55, 0.6, 1.62), (0.6, 1.4, 1.6), lens=30)
    del mat, scroll_sheet


def _old_you(loc=(0.4, 1.0, 0), rot=0):
    from kit import box, stress_age
    you = _you(loc, rot)
    stress_age(you, [(1, WHITE)])
    for side in (-1, 1):                                                  # eye bags
        box((0.07, 0.01, 0.02), (side * 0.062, -0.165, 0.11), (0.6, 0.45, 0.45), you.head, bevel=0.005)
    return you


def shot_18(n, words):
    """White-haired, hunched, eye bags: you dial your dad."""
    from kit import camera, key, phone_prop, push_in
    _home(n)
    you = _old_you()
    phone_prop(you.hand("R"), (0.0, 0.0, -0.11))
    ca = _w(words, "call", 4)
    you.pose(1, {"shoulderR": (-80, 0, -10), "elbowR": (-70, 0, 0), "torso": (14, 0, 0), "head": (20, 0, 0)})
    you.pose(ca + 10, dict(PHONE_EAR, torso=(14, 0, 0)))
    key(you.mouth, 1, scale=(1.2, 1, 1.0))
    cam, tgt = camera((0.4, 1.0, 1.55), offset=(0.3, -1.7, 0.1), lens=28)
    push_in(cam, 1, n, 0.2)


def _dad(n):
    from kit import beach_chair, beach_set, camera, cyl, ball, old_person, phone_prop, sunglasses
    beach_set()
    beach_chair((0, 0.5, 0))
    dad = old_person("dad", (0, 0.55, 0), 0.0, shirt=(0.2, 0.7, 0.75), pants=(0.95, 0.95, 0.9),
                     hair=(0.9, 0.9, 0.92), bald=True, glasses=False)
    dad.pose(1, {"hipR": (-80, 0, -10), "hipL": (-80, 0, 10), "kneeR": (60, 0, 0), "kneeL": (60, 0, 0),
                 "torso": (-25, 0, 0), "_pelvis_z": 0.42, **PHONE_EAR,
                 "shoulderL": (-50, 0, 20), "elbowL": (-70, 0, 0)})
    sunglasses(dad, 1, drop=0.0)
    phone_prop(dad.hand("R"), (0.0, 0.0, -0.11))
    g = cyl(0.04, 0.12, (0, -0.02, 0.02), (0.95, 0.5, 0.6), dad.hand("L"))
    ball(0.02, (0.03, 0, 0.08), (0.3, 0.8, 0.3), g)
    for k in range(5):                                                     # hawaiian flowers
        ball(0.03, (-0.15 + k * 0.08, -0.13, 0.45 - (k % 2) * 0.15), (1, 0.9, 0.3), dad.torso, scale=(1, 0.3, 1))
    cam, tgt = camera((0, 0.5, 0.95), offset=(0.25, -1.9, 0.15), lens=28)
    return dad, cam, tgt


def shot_19(n, words):
    """Cut to Dad - decades gone - lounging on a beach with a cocktail, phone to his ear."""
    from kit import push_in
    dad, cam, tgt = _dad(n)
    push_in(cam, 1, n, 0.15)


def shot_20(n, words):
    """Dad: 'Now you know why I fucking left.' He takes the phone from his ear and hangs up, sipping his drink."""
    from kit import key, push_in
    dad, cam, tgt = _dad(n)
    no = _w(words, "now", 3)
    le = _w(words, "left", n - 10, end=True)
    dad.talk(no, le, rate=4)
    dad.pose(le + 2, {"hipR": (-80, 0, -10), "hipL": (-80, 0, 10), "kneeR": (60, 0, 0), "kneeL": (60, 0, 0),
                      "torso": (-25, 0, 0), "_pelvis_z": 0.42, "shoulderR": (-20, 0, -20), "elbowR": (-30, 0, 0),
                      "shoulderL": (-90, 0, 20), "elbowL": (-110, 0, 0)})
    key(dad.mouth, le + 4, scale=(1.8, 1, 1.0))
    push_in(cam, 1, n, 0.3)


def shot_21(n, words):
    """'And hangs up.' You stare at the phone. Long silence. Another knock at the door. Black."""
    from kit import black_cut, camera, key, phone_prop
    _home(n)
    you = _old_you((0.4, 1.0, 0))
    phone_prop(you.hand("R"), (0.0, 0.0, -0.11), rot=(0, 0, 0))
    hold = {"shoulderR": (-50, 0, 25), "elbowR": (-100, 0, 0), "torso": (16, 0, 0), "head": (28, 0, 0)}
    you.pose(1, dict(PHONE_EAR, torso=(14, 0, 0)))
    ha = _w(words, "hangs", 4)
    you.pose(ha + 6, hold)
    kf = int(n * 0.8)
    you.pose(kf + 6, hold)
    you.pose(kf + 12, dict(hold, head=(10, 0, 25)))           # eyes slide toward the door
    for e in you.eyes:
        key(e, kf + 8, scale=1.0)
        key(e, kf + 11, scale=1.4)
    cam, tgt = camera((0.4, 1.0, 1.3), offset=(0.15, -1.9, 0.05), lens=30)
    key(cam, n, loc=(0.45, -0.6, 1.4))
    black_cut(cam, n - 3)
