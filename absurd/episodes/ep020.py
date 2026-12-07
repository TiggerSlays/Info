"""Episode 020: "Never Hire a Stripper for a Retirement Home". User-written narration (kept word for word).
The stripper is fully clothed (sequin jumpsuit + boa); the dancing is suggestive, nothing more. Grandpa's death is
cartoon and non-graphic (he goes stiff as a plank, X-eyes). Grandma's last line is in an old-lady voice.
Signature on line 3 with a short sarcastic beat after it. Render: --polish --fast --hd. Script: ep020_script.md"""

TITLE = "Never Hire a Stripper for a Retirement Home"

BASS = "mi:/media/sounds/taco-bell-boosted.mp3"
SCRATCH = "mi:/media/sounds/record-scratch-clean.mp3"

SFX = {}

WORD_SFX = [
    ("birthday", "mi:/media/sounds/partyblower.mp3", 1.2, 0.3, "end", 1),
    ("balloons", "mi:/media/sounds/squish-sound-effect.mp3", 0.8, 0.3, "start", 2),
    ("dinner", "mi:/media/sounds/awkward-cricket-sound-effect_YK6dDJG.mp3", 1.6, 0.3, "end", 2),
    ("dumbass", BASS, 1.4, 0.5, "start", 3),
    ("dumbass", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.35, "start", 3),
    ("stripper", "mi:/media/sounds/1-xxx-chicka-bow-bow.mp3", 2.4, 0.4, "start", 4),
    ("twenty", "mi:/media/sounds/crickets-chirping.mp3", 1.6, 0.25, "start", 5),
    ("suddenly", SCRATCH, 0.6, 0.4, "start", 6),
    ("motherfucker", "mi:/media/sounds/glass-breaking-sound-effect_wLZSIYn.mp3", 1.4, 0.4, "end", 6),
    ("miracle", "mi:/media/sounds/hallelujahshort.swf.mp3", 1.6, 0.4, "start", 7),
    ("excited", "mi:/media/sounds/dubstep-monster.mp3", 1.2, 0.3, "start", 8),
    ("dies", "mi:/media/sounds/heartbeat-flatline-sound.mp3", 2.0, 0.4, "start", 8),
    ("paying", "mi:/media/sounds/cash-register-sound-effect-meme-mp3.mp3", 1.0, 0.3, "end", 9),
    ("fifty", "mi:/media/sounds/cha-chingg-se.mp3", 1.0, 0.35, "start", 10),
    ("moment", "mi:/media/sounds/love-impact.mp3", 1.0, 0.35, "end", 11),
    ("dementia", "mi:/media/sounds/musica-elevador-short.mp3", 3.5, 0.25, "start", 12),
    ("vegas", "mi:/media/sounds/slot-machine-med-payout.mp3", 1.6, 0.35, "start", 13),
    ("uno", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.4, "start", 14),
    ("paramedics", "mi:/media/sounds/wail-siren-common-cop-siren.mp3", 1.6, 0.25, "start", 15),
    ("recognizes", SCRATCH, 0.6, 0.4, "start", 16),
    ("wife", "mi:/media/sounds/dun-dun-dun-sound-effect-brass_8nFBccR.mp3", 1.8, 0.45, "end", 17),
    ("drops", "mi:/media/sounds/metal-pipe-clang.mp3", 1.2, 0.4, "end", 18),
    ("ramp", "mi:/media/sounds/man-screaming-aaaah.mp3", 1.6, 0.35, "start", 19),
    ("cake", "mi:/media/sounds/pie-in-the-face.mp3", 1.2, 0.5, "start", 19),
]

LINES = [
    "It's your grandpa's ninetieth birthday.",
    "Everyone's expecting cake, balloons and a nice family dinner.",
    "But you, being a certified dumbass,",
    "decide to hire a stripper.",
    "Grandpa hasn't moved without assistance since twenty fourteen.",
    "Suddenly, this motherfucker is standing unassisted.",
    "The doctors are calling it a medical miracle.",
    "Unfortunately, Grandpa gets a little too excited and fucking dies.",
    "The stripper panics and asks who's paying her.",
    "Your grandma pulls out fifty bucks and tells her to keep dancing.",
    "Apparently, she's been waiting sixty-three years for this moment.",
    "Meanwhile, the retirement home's dementia patient wanders into the room.",
    "He thinks he's in Las Vegas.",
    "He bets his entire pension on a fucking Uno game.",
    "The paramedics arrive to collect Grandpa.",
    "One of them recognizes the stripper.",
    "It's his wife.",
    "He drops the stretcher.",
    "Grandpa rolls down the wheelchair ramp, straight into a birthday cake.",
    "Your grandma looks directly at you and says...",
    "Same time next year?",
]

PAUSE_AFTER = {3: 0.45, 17: 0.5, 20: 0.7}     # sarcastic beat, "his wife" sting, uncomfortable silence
TAIL = 0.9

GUY = dict(shirt=(0.3, 0.62, 0.45), pants=(0.2, 0.2, 0.28))          # you: green polo
GPA_CHAIR = (-1.1, 1.35, 0)
GPA_STAND = (-1.1, 0.75, 0)
GMA = (1.15, 1.35, 0)
YOU = (0.35, 0.55, 0)
STRIP = (0.25, 0.25, 0)
MON = (-1.85, 1.55, 0)
SIT = {"hipR": (-88, 0, -4), "hipL": (-88, 0, 4), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
       "shoulderR": (-10, 6, 0), "shoulderL": (-10, -6, 0), "elbowR": (-30, 0, 0), "elbowL": (-30, 0, 0),
       "_pelvis_z": 0.62}
KNIT = dict(SIT, shoulderR=(-45, 0, 25), elbowR=(-80, 0, 0), shoulderL=(-45, 0, -25), elbowL=(-80, 0, 0),
            head=(18, 0, 0))
RAVE_A = {"shoulderR": (-170, 0, -20), "elbowR": (-20, 0, 0), "shoulderL": (-30, 0, 30), "elbowL": (-90, 0, 0),
          "head": (-12, 0, 8), "kneeR": (20, 0, 0), "hipR": (-20, 0, 0)}
RAVE_B = {"shoulderL": (-170, 0, 20), "elbowL": (-20, 0, 0), "shoulderR": (-30, 0, -30), "elbowR": (-90, 0, 0),
          "head": (-12, 0, -8), "kneeL": (20, 0, 0), "hipL": (-20, 0, 0)}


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


def _you(loc=YOU, rot=0, pose="stand"):
    from kit import Person
    p = Person("you", loc=loc, **GUY)
    p.root.rotation_euler = (0, 0, _r(rot))
    p.pose(1, pose)
    return p


def _room(n, sign="HAPPY 90TH", gpa="chair", gma=True, you=False, strip=None, table=True, monitor=True):
    """The common room with the regulars. gpa: chair | stand | floor | None. strip: None or (loc, rot)."""
    from kit import (_glow_light, dining_table, flicker, grandma, grandpa, heart_monitor, retirement_room,
                     rocking_chair, walker, wedding_cake, chair, stripper)
    d = retirement_room(n, sign=sign)
    flicker(d["light"], 1, n, 150, seed=3)
    rocking_chair(GPA_CHAIR, rot_z=0.0)
    if table:
        dining_table((0.0, 1.75, 0), candle=False, r=0.5)
        wedding_cake((0.0, 1.75, 0.78)).scale = (0.35, 0.35, 0.35)
    chair(GMA, rot_z=0.0, color=(0.5, 0.4, 0.5))
    out = dict(room=d)
    if gpa == "chair":
        g = grandpa((GPA_CHAIR[0], GPA_CHAIR[1] + 0.05, 0))
        g.pose(1, dict(SIT, head=(25, 0, 18), shoulderR=(-5, 10, 0), shoulderL=(-5, -10, 0)))
        walker((GPA_STAND[0], GPA_STAND[1] - 0.05, 0))
        out["gpa"] = g
    elif gpa == "stand":
        out["gpa"] = grandpa(GPA_STAND)
    if monitor:
        out["mon"] = heart_monitor(MON, rot_z=_r(25))
    if gma:
        gm = grandma((GMA[0], GMA[1] + 0.05, 0))
        gm.pose(1, KNIT)
        out["gma"] = gm
    if you:
        out["you"] = _you()
    if strip is not None:
        loc, rot = strip
        out["strip"] = stripper(loc, rot_z=_r(rot))
    _glow_light("face_fill", (0.2, -1.6, 1.7), (1.0, 0.95, 0.9), 60, radius=1.0)
    return out


def _floor_gpa(loc=(-0.25, 0.75, 0.0)):
    """Grandpa lying on his side on the floor, stiff as a plank, X-eyes (non-graphic)."""
    from kit import grandpa, x_eyes
    g = grandpa(loc)
    g.root.rotation_euler = (0, _r(90), 0)
    g.root.location = (loc[0] - 0.95, loc[1], 0.2)
    g.pose(1, {"shoulderR": (0, 0, -8), "shoulderL": (0, 0, 8)})
    x_eyes(g)
    return g


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: a depressing care-home common room. Grandpa asleep in his rocker in a party hat, one sad balloon,
    the banner's letters falling off. Party horn: pfff."""
    from kit import camera, flies, key, push_in
    d = _room(n, gma=False)
    g = d["gpa"]
    key(g.mouth, 1, scale=(1, 1, 3.0))
    for f in range(1, n, 18):
        key(g.mouth, f, scale=(1, 1, 3.5))
        key(g.mouth, f + 9, scale=(1, 1, 1.5))
    for e in g.eyes:
        key(e, 1, scale=(1, 1, 0.1))
    flies(g.head, 1, n, n=3, seed=4)
    cam, tgt = camera((-0.9, 1.3, 1.0), offset=(0.75, -2.3, 0.55), lens=26)
    push_in(cam, 1, n, 0.35)


def shot_2(n, words):
    """The family 'party': Grandma knitting, you, a cake the size of a muffin, a balloon that pops on 'balloons'.
    Crickets on 'dinner'."""
    from kit import balloon, camera, key, push_in
    d = _room(n, you=True)
    you = d["you"]
    you.pose(1, {"shoulderR": (-40, 0, -20), "elbowR": (-60, 0, 0), "head": (-5, 0, 0)})
    ba = _w(words, "balloons", n // 2)
    b = balloon((0.95, 0.45, 1.5), (0.95, 0.3, 0.6), string=0.6)
    key(b, ba - 1, scale=1.0)
    key(b, ba, scale=1.35)
    key(b, ba + 1, scale=0.001)
    for k, f in enumerate(range(1, n, 10)):
        key(d["gma"].joints["elbowR"], f, rot=(_r(-80 - 15 * (k % 2)), 0, 0))
    cam, tgt = camera((0.0, 1.2, 0.9), offset=(0.3, -3.3, 0.85), lens=22)
    push_in(cam, 1, n, 0.2)


def shot_3(n, words):
    """SIGNATURE: snap zoom into your face, the stamp slams down. Beat."""
    from kit import camera, signature
    d = _room(n, you=True)
    you = d["you"]
    you.pose(1, {"shoulderR": (-20, 0, -10), "head": (-5, 0, 0)})
    cam, tgt = camera((0.35, 0.55, 1.6), offset=(0.25, -1.6, 0.1), lens=30)
    du = _w(words, "dumbass", n // 2)
    signature(cam, tgt, you, du)


def shot_4(n, words):
    """The door bursts open: the stripper (sequins, boa, fully clothed) strikes a pose in the doorway. Disco lights."""
    import math
    from kit import _glow_light, camera, cut, key, key_energy, push_in, stars_orbit
    d = _room(n, strip=((2.95, 0.45, 0), -90))
    s = d["strip"]
    pv = d["room"]["door_pivot"]
    de = _w(words, "decide", 3)
    st = _w(words, "stripper", n // 2)
    key(pv, 1, rot=(0, 0, 0))
    key(pv, st - 2, rot=(0, 0, 0))
    key(pv, st + 1, rot=(0, 0, math.radians(100)))
    key(s.root, st, loc=(2.95, 0.45, 0))
    key(s.root, st + 8, loc=(2.25, 0.45, 0))
    s.pose(st, {"shoulderR": (-170, 0, -25), "elbowR": (-40, 0, 0), "shoulderL": (-20, 0, 40), "elbowL": (-110, 0, 0),
                "torso": (0, 0, 12), "head": (-8, 0, -10), "hipL": (-15, 0, 0), "kneeL": (25, 0, 0)})
    for k, c in enumerate(((1, 0.2, 0.6), (0.2, 0.5, 1), (1, 0.9, 0.2))):
        li = _glow_light(f"disco{k}", (1.0 + k * 0.4, -0.6 + k * 0.6, 2.6), c, 0.0, radius=0.3)
        key_energy(li, 1, 0.0)
        key_energy(li, st - 1, 0.0)
        for j, f in enumerate(range(st, n + 1, 4)):
            key_energy(li, f, 80.0 if (j + k) % 3 == 0 else 8.0)
    del de
    cam, tgt = camera((2.3, 0.45, 1.2), offset=(-1.9, -1.9, 0.45), lens=26)
    push_in(cam, st, n, 0.25)


def shot_5(n, words):
    """Grandpa hasn't moved since 2014: cobwebs from his hat to the rocker, a spider, dust. '2014' pops up."""
    from kit import box, camera, cyl, float_text, key, mat, push_in
    d = _room(n, gma=False)
    g = d["gpa"]
    for e in g.eyes:
        key(e, 1, scale=(1, 1, 0.15))
    web = mat((0.95, 0.95, 0.95), rough=0.9)
    gx, gy = GPA_CHAIR[0], GPA_CHAIR[1]
    for (a, b) in (((gx - 0.3, gy + 0.2, 1.65), (gx - 0.05, gy, 1.55)), ((gx + 0.3, gy + 0.2, 1.6), (gx + 0.1, gy, 1.5)),
                   ((gx - 0.25, gy - 0.1, 0.7), (gx - 0.25, gy - 0.6, 0.15)), ((gx + 0.3, gy, 0.75), (gx + 0.15, gy - 0.6, 0.6))):
        from mathutils import Vector
        va, vb = Vector(a), Vector(b)
        mid, L = (va + vb) / 2, (vb - va).length
        o = cyl(0.006, L, mid, (0.95, 0.95, 0.95))
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = (vb - va).to_track_quat("Z", "Y")
        o.data.materials[0] = web
    sp = box((0.04, 0.03, 0.03), (gx + 0.12, gy - 0.25, 1.3), (0.05, 0.05, 0.05), bevel=0.01)
    for f in range(1, n, 12):
        key(sp, f, loc=(gx + 0.12, gy - 0.25, 1.3 - 0.08 * ((f // 12) % 2)))
    tw = _w(words, "twenty", n // 2)
    t = float_text("LAST MOVED:\n2014", (gx + 0.08, gy - 0.65, 1.0), tw, n, color=(1, 0.95, 0.4), size=0.075,
                   rise=0.1, drift=0.0)
    t.data.materials[0] = mat((1, 0.95, 0.4), emit=2.0)
    cam, tgt = camera((gx, gy, 1.15), offset=(0.45, -1.6, 0.3), lens=28)
    push_in(cam, 1, n, 0.3)


def shot_6(n, words):
    """'Suddenly' - Grandpa shoots up out of the rocker. On 'motherfucker' he hurls the walker through the window.
    The stripper keeps dancing in the foreground."""
    import math
    from kit import camera, dance_sexy, fly, grandpa, hide_until, key, splat, walker
    d = _room(n, gpa=None, strip=((0.0, 0.35, 0), -125))
    dance_sexy(d["strip"], 1, n)
    su = _w(words, "suddenly", 4)
    mf = _w(words, "motherfucker", su + 25)
    un = _w(words, "unassisted", mf + 20)
    g = grandpa((GPA_CHAIR[0], GPA_CHAIR[1] + 0.05, 0))
    g.pose(1, dict(SIT, head=(25, 0, 18)))
    g.pose(su, dict(SIT, head=(25, 0, 18)))
    g.pose(su + 4, {"shoulderR": (-20, 0, -30), "shoulderL": (-20, 0, 30), "head": (-10, 0, 0)},
           root_loc=GPA_STAND)
    for e in g.eyes:
        key(e, su + 4, scale=1.6)
    g.brows_up(su + 4, 0.05)
    w = walker((GPA_STAND[0], GPA_STAND[1] - 0.05, 0))
    g.pose(mf - 4, {"shoulderR": (-160, 0, -20), "elbowR": (-60, 0, 0), "shoulderL": (-150, 0, 20),
                    "elbowL": (-60, 0, 0), "torso": (-15, 0, 0), "head": (-15, 0, 0)}, root_loc=GPA_STAND)
    g.pose(mf + 2, {"shoulderR": (-60, 0, -20), "shoulderL": (-60, 0, 20), "torso": (15, 0, 0)}, root_loc=GPA_STAND)
    key(w, mf - 4, loc=(GPA_STAND[0], GPA_STAND[1] - 0.05, 0))
    key(w, mf - 2, loc=(GPA_STAND[0], GPA_STAND[1] + 0.05, 1.6), rot=(0, 0, 0))
    fly(w, mf, mf + 8, (GPA_STAND[0], GPA_STAND[1] + 0.05, 1.6), (-1.2, 2.75, 1.4), arc=0.4, spin=(300, 0, 200))
    hide_until(d["room"]["window_glass"], mf + 8, show=False)
    splat((-1.2, 2.55, 1.5), 14, mf + 8, color=(0.8, 0.9, 0.95), spread=0.6, size=0.04)
    g.pose(un, {"shoulderR": (-90, 0, -80), "elbowR": (-120, 0, 0), "shoulderL": (-90, 0, 80), "elbowL": (-120, 0, 0),
                "head": (-10, 0, 0)}, root_loc=GPA_STAND)                     # flex
    key(g.mouth, un, scale=(1.5, 1, 3.0))
    del math
    cam, tgt = camera((-0.9, 1.0, 1.15), offset=(0.9, -2.7, 0.45), lens=24)


def shot_7(n, words):
    """Two doctors in the doorway weeping at the medical miracle; holy light on Grandpa, who is now dancing."""
    from kit import _glow_light, camera, doctor, grandpa, key, key_energy, push_in
    d = _room(n, gpa=None)
    g = grandpa(GPA_STAND)
    for k, f in enumerate(range(1, n, 8)):
        g.pose(f, RAVE_A if k % 2 else RAVE_B, root_loc=GPA_STAND)
    for k, (loc, r) in enumerate((((0.5, 0.0, 0), -60), ((0.95, -0.45, 0), -55))):
        dc = doctor(loc, rot_z=_r(r), name=f"doc{k}", seed=k + 3)
        dc.pose(1, {"shoulderR": (-60, 0, -40), "elbowR": (-100, 0, 0), "shoulderL": (-60, 0, 40),
                    "elbowL": (-100, 0, 0), "head": (-5, 0, 0)})
        for j, f in enumerate(range(4, n, 6)):                       # clapping
            z = 40 if j % 2 else 15
            dc.pose(f, {"shoulderR": (-70, 0, -z), "elbowR": (-90, 0, 0), "shoulderL": (-70, 0, z),
                        "elbowL": (-90, 0, 0), "head": (-5, 0, 0)})
        dc.brows_up(1, 0.04, tilt=0.3)
    mi = _w(words, "miracle", n // 2)
    holy = _glow_light("holy", (GPA_STAND[0], GPA_STAND[1], 2.6), (1.0, 0.95, 0.6), 0.0, radius=0.4)
    key_energy(holy, 1, 0.0)
    key_energy(holy, mi - 1, 0.0)
    key_energy(holy, mi + 3, 300.0)
    cam, tgt = camera((-0.35, 0.5, 1.2), offset=(0.9, -3.0, 0.5), lens=22)
    push_in(cam, 1, n, 0.2)


def shot_8(n, words):
    """Grandpa raves next to the heart monitor -> close on the monitor: the trace dances to the beat ->
    'fucking': flatline -> 'dies': he tips over stiff as a plank, X-eyes, party hat flying off. Non-graphic."""
    from kit import camera, cut, ecg_line, grandpa, key, x_eyes_at
    d = _room(n, gpa=None)
    g = grandpa(GPA_STAND)
    ex = _w(words, "excited", n // 3)
    fk = _w(words, "fucking", ex + 25)
    di = _w(words, "dies", fk + 8)
    for k, f in enumerate(range(1, di, 6)):
        g.pose(f, RAVE_A if k % 2 else RAVE_B, root_loc=GPA_STAND)
    g.pose(di, {"shoulderR": (0, 0, -8), "shoulderL": (0, 0, 8)}, root_loc=GPA_STAND)
    key(g.root, di + 1, loc=GPA_STAND, rot=(0, 0, 0))
    key(g.root, di + 10, loc=GPA_STAND, rot=(0, _r(90), 0))                 # timber
    key(g.root, di + 10, loc=(GPA_STAND[0], GPA_STAND[1], 0.2))
    x_eyes_at(g, di)
    dance = ecg_line(d["mon"], 1, n, mode="dance")
    flat = ecg_line(d["mon"], 1, n, mode="flat", color=(1.0, 0.2, 0.2))
    key(dance, 1, scale=1.0)
    key(dance, fk - 1, scale=1.0)
    key(dance, fk, scale=0.001)
    key(flat, 1, scale=0.001)
    key(flat, fk - 1, scale=0.001)
    key(flat, fk, scale=1.0)
    cam, tgt = camera((-1.2, 0.9, 1.1), offset=(1.1, -2.4, 0.4), lens=24)
    mx, my = MON[0], MON[1]
    cut(cam, tgt, ex, (mx + 0.35, my - 0.75, 1.38), (mx, my, 1.35), lens=30)
    cut(cam, tgt, di, (0.45, -1.5, 1.35), (-0.2, 0.8, 0.45), lens=24)


def shot_9(n, words):
    """The stripper panics (hands on cheeks), then holds out a card reader at you: WHO'S PAYING? $300.
    Grandpa lies on the floor behind her, stiff, X-eyes."""
    from kit import box, camera, cut, key, mat, text
    d = _room(n, gpa=None, strip=(STRIP, 0))
    _floor_gpa()
    s = d["strip"]
    pa = _w(words, "panics", 6)
    ask = _w(words, "asks", pa + 15)
    s.pose(pa, {"shoulderR": (-130, 0, -10), "elbowR": (-140, 0, 0), "shoulderL": (-130, 0, 10),
                "elbowL": (-140, 0, 0), "head": (-5, 0, 0)})
    key(s.mouth, pa, scale=(1.2, 1, 5.0))
    s.brows_up(pa, 0.05)
    reader = box((0.12, 0.03, 0.2), (0, -0.04, -0.06), (0.15, 0.15, 0.17), s.hand("R"), bevel=0.01)
    scr = box((0.09, 0.005, 0.07), (0, -0.02, 0.04), (0.2, 0.6, 0.3), reader, bevel=0, emit=1.5)
    t = text("$300", (0, -0.006, -0.01), (0.02, 0.1, 0.03), size=0.03, parent=scr, extrude=0.0)
    t.location = (0, -0.006, -0.01)
    key(reader, 1, scale=0.001)
    key(reader, ask - 1, scale=0.001)
    key(reader, ask, scale=1.0)
    s.pose(ask, {"shoulderR": (-95, 0, -5), "elbowR": (-15, 0, 0), "shoulderL": (-20, 0, 30), "elbowL": (-100, 0, 0),
                 "head": (-5, 0, 10), "torso": (8, 0, 0)})
    s.talk(ask, n - 4, rate=4)
    q = text("WHO'S\nPAYING?", (STRIP[0] + 0.5, STRIP[1] - 0.3, 1.75), (1, 0.85, 0.2), size=0.13, extrude=0.0)
    q.data.materials[0] = mat((1, 0.85, 0.2), emit=2.0)
    key(q, 1, scale=0.001)
    key(q, ask - 1, scale=0.001)
    key(q, ask + 3, scale=1.0)
    cam, tgt = camera((STRIP[0], STRIP[1], 1.45), offset=(0.4, -1.6, 0.05), lens=28)
    cut(cam, tgt, ask, (STRIP[0] + 0.25, STRIP[1] - 2.1, 1.45), (STRIP[0] + 0.05, STRIP[1], 1.3), lens=26)


def shot_10(n, words):
    """Grandma, completely unbothered, pulls fifty bucks out of her purse and waves it: keep dancing.
    The stripper starts up again in the foreground."""
    from kit import box, camera, cash_bill, dance_sexy, key, push_in
    d = _room(n, gpa=None, strip=((0.25, 0.75, 0), 90))
    _floor_gpa()
    gm = d["gma"]
    pu = _w(words, "pulls", 6)
    da = _w(words, "dancing", n - 25)
    box((0.22, 0.12, 0.16), (GMA[0] + 0.32, GMA[1] - 0.05, 0.55), (0.55, 0.15, 0.3), bevel=0.03)       # purse
    bill = cash_bill(gm.hand("R"), (0, -0.04, -0.06), rot=(0, 0, 0), s=1.6)
    key(bill, 1, scale=0.001)
    key(bill, pu, scale=0.001)
    key(bill, pu + 2, scale=1.0)
    gm.pose(pu, dict(SIT, shoulderR=(-30, 0, -20), elbowR=(-40, 0, 0), head=(10, 0, -20)))
    gm.pose(pu + 8, dict(SIT, shoulderR=(-115, 0, -10), elbowR=(-45, 0, 0), head=(-5, 0, 0)))
    for k, f in enumerate(range(pu + 10, n, 5)):
        gm.pose(f, dict(SIT, shoulderR=(-115, 0, -10 - 15 * (k % 2)), elbowR=(-45, 0, 0), head=(-5, 0, 0)))
    s = d["strip"]
    s.pose(1, {"shoulderR": (-20, 0, -10), "shoulderL": (-20, 0, 10)})
    dance_sexy(s, da, n + 10)
    gm.talk(da - 10, da + 8, rate=4)
    cam, tgt = camera((GMA[0], GMA[1], 1.05), offset=(-0.55, -1.75, 0.3), lens=26)
    push_in(cam, 1, n, 0.2)


def shot_11(n, words):
    """Grandma, 63 years of waiting: she slides on shades, grins, and makes it rain bills. Hearts pop."""
    import random
    from kit import camera, cash_bill, float_text, heart_shape, key, push_in, sunglasses
    d = _room(n, gpa=None, strip=((0.6, 0.6, 0), 160))
    from kit import dance_sexy
    dance_sexy(d["strip"], 1, n)
    gm = d["gma"]
    gm.pose(1, dict(SIT, head=(-5, 0, 0)))
    ap = _w(words, "apparently", 4)
    sunglasses(gm, ap)
    key(gm.mouth, 1, scale=(1, 1, 1))
    key(gm.mouth, ap + 8, scale=(2.2, 1, 1.3))
    ye = _w(words, "years", n // 2)
    r = random.Random(3)
    for k in range(16):
        x0, y0 = GMA[0] + r.uniform(-0.8, 0.5), GMA[1] + r.uniform(-1.0, -0.2)
        b = cash_bill(None, (x0, y0, 2.6), rot=(r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1)), s=1.4)
        f0 = ye + k * 2
        key(b, 1, loc=(x0, y0, 2.6))
        key(b, f0, loc=(x0, y0, 2.6))
        key(b, f0 + 30, loc=(x0 + r.uniform(-0.2, 0.2), y0, 0.3), rot=(r.uniform(-3, 3), r.uniform(-3, 3), 0))
    gm.pose(ye, dict(SIT, shoulderR=(-150, 0, -30), elbowR=(-20, 0, 0), shoulderL=(-150, 0, 30), elbowL=(-20, 0, 0),
                     head=(-10, 0, 0)))
    mo = _w(words, "moment", n - 20)
    h = heart_shape(None, (GMA[0], GMA[1] - 0.2, 1.75), s=0.5)
    key(h, 1, scale=0.001)
    key(h, mo - 1, scale=0.001)
    key(h, mo + 3, scale=0.6)
    key(h, mo + 6, scale=0.45)
    float_text("<3", (GMA[0] + 0.3, GMA[1] - 0.2, 1.7), mo, n, color=(1, 0.3, 0.5), size=0.12, rise=0.4)
    cam, tgt = camera((GMA[0], GMA[1], 1.25), offset=(-0.3, -1.25, 0.15), lens=28)
    push_in(cam, 1, n, 0.25)


def _dementia(loc=(2.9, 0.45, 0), rot=-90):
    from kit import box, old_person
    m = old_person("dementia", loc, _r(rot), shirt=(0.55, 0.75, 0.9), pants=(0.55, 0.75, 0.9),
                   hair=(0.9, 0.9, 0.92), bald=True)
    box((0.5, 0.3, 0.75), (0, 0, 0.0), (0.55, 0.75, 0.9), m.torso, bevel=0.06)          # bathrobe skirt
    box((0.08, 0.3, 0.02), (0, 0.0, 0.25), (0.35, 0.5, 0.7), m.torso, bevel=0)            # robe belt
    return m


def shot_12(n, words):
    """'Meanwhile' - an old man in a bathrobe shuffles in through the door, totally lost. Elevator music."""
    from kit import camera, key, push_in, dance_sexy
    d = _room(n, gpa=None, strip=((0.55, 0.55, 0), 160))
    _floor_gpa()
    dance_sexy(d["strip"], 1, n)
    m = _dementia()
    me = _w(words, "wanders", 10)
    f, k = 1, 0
    while f < n:
        t = min(1.0, f / max(1, n - 10))
        m.pose(f, {"shoulderR": (-25, 0, -10), "elbowR": (-40, 0, 0), "shoulderL": (-25, 0, 10),
                   "elbowL": (-40, 0, 0), "head": (-5, 0, 15 * (1 if k % 2 else -1)), "torso": (12, 0, 0),
                   "hipR": (-15 if k % 2 else 0, 0, 0), "hipL": (0 if k % 2 else -15, 0, 0)},
               root_loc=(2.9 - 1.3 * t, 0.45 - 0.2 * t, 0))
        f += 10
        k += 1
    m.brows_up(me, 0.03, tilt=0.4)
    cam, tgt = camera((2.0, 0.4, 1.2), offset=(-1.3, -1.9, 0.35), lens=26)
    push_in(cam, 1, n, 0.15)
    del key


def shot_13(n, words):
    """He thinks he's in Las Vegas: neon LAS VEGAS blazes over the window, the room goes casino-pink, he throws his
    arms up in shades."""
    from kit import _glow_light, camera, key, key_energy, neon, push_in, sunglasses, hide_until
    d = _room(n, gpa=None)
    m = _dementia(loc=(1.55, 0.25, 0), rot=-20)
    ve = _w(words, "vegas", n // 2)
    m.pose(1, {"shoulderR": (-20, 0, -10), "shoulderL": (-20, 0, 10), "head": (-5, 0, 0), "torso": (10, 0, 0)})
    m.pose(ve, {"shoulderR": (-170, 0, -25), "shoulderL": (-170, 0, 25), "elbowR": (-20, 0, 0), "elbowL": (-20, 0, 0),
                "head": (-15, 0, 0)})
    key(m.mouth, ve, scale=(1.5, 1, 4.0))
    sunglasses(m, ve - 6)
    sg = neon("LAS VEGAS", (-0.4, 2.45, 2.25), size=0.32, color=(1.0, 0.2, 0.75))
    st = neon("* JACKPOT *", (-0.4, 2.45, 1.85), size=0.18, color=(1.0, 0.85, 0.2))
    for o in (sg, st):
        hide_until(o, ve, show=True)
    for k, c in enumerate(((1, 0.2, 0.7), (0.2, 0.6, 1), (1, 0.85, 0.2))):
        li = _glow_light(f"vegas{k}", (-1.2 + k * 1.2, 0.5, 2.5), c, 0.0, radius=0.4)
        key_energy(li, ve - 1, 0.0)
        for j, f in enumerate(range(ve, n + 1, 3)):
            key_energy(li, f, 110.0 if (j + k) % 3 == 0 else 15.0)
    key_energy(d["room"]["light"], ve - 1, 260.0)
    key_energy(d["room"]["light"], ve, 40.0)
    cam, tgt = camera((0.6, 0.6, 1.6), offset=(0.6, -2.8, 0.1), lens=20)
    push_in(cam, ve, n, 0.2)


def shot_14(n, words):
    """He slams his PENSION bag on the table for a game of Uno against Grandma. On 'Uno' she slaps down her last card
    and rakes in his pension."""
    import random
    from kit import box, camera, cut, float_text, key, mat, sunglasses, text, uno_card
    d = _room(n, gpa=None, gma=False, table=False)
    from kit import dining_table, grandma, chair
    dining_table((0.0, 1.0, 0), candle=False, r=0.55)
    chair((0.0, 1.75, 0), color=(0.5, 0.4, 0.5))
    gm = grandma((0.0, 1.8, 0), rot_z=0.0)
    gm.pose(1, dict(SIT, shoulderR=(-60, 0, 10), elbowR=(-50, 0, 0), shoulderL=(-60, 0, -10), elbowL=(-50, 0, 0)))
    m = _dementia(loc=(0.0, 0.25, 0), rot=180)
    sunglasses(m, 1, drop=0.0)
    be = _w(words, "bets", 4)
    pe = _w(words, "pension", be + 10)
    un = _w(words, "uno", n - 20)
    bag = box((0.3, 0.22, 0.28), (0.1, 0.75, 0.93), (0.75, 0.62, 0.35), bevel=0.06)
    t = text("PENSION", (0.1, 0.635, 0.95), (0.1, 0.35, 0.1), size=0.06, extrude=0.0)
    t.parent = None
    key(bag, 1, loc=(0.1, 0.45, 1.6))
    key(bag, pe - 2, loc=(0.1, 0.45, 1.6))
    key(bag, pe + 1, loc=(0.1, 0.75, 0.93))
    key(t, 1, loc=(0.1, 0.335, 1.62))
    key(t, pe - 2, loc=(0.1, 0.335, 1.62))
    key(t, pe + 1, loc=(0.1, 0.635, 0.95))
    m.pose(1, {"shoulderR": (-60, 0, 0), "elbowR": (-40, 0, 0), "shoulderL": (-60, 0, 0), "elbowL": (-40, 0, 0)})
    m.pose(pe - 2, {"shoulderR": (-160, 0, 0), "elbowR": (-30, 0, 0), "shoulderL": (-60, 0, 0), "elbowL": (-40, 0, 0)})
    m.pose(pe + 1, {"shoulderR": (-80, 0, 0), "elbowR": (-10, 0, 0), "shoulderL": (-60, 0, 0), "elbowL": (-40, 0, 0)})
    r = random.Random(2)
    cols = [(0.85, 0.15, 0.15), (0.15, 0.4, 0.85), (0.2, 0.65, 0.25), (0.95, 0.8, 0.1)]
    for k in range(9):
        uno_card(None, (r.uniform(-0.3, 0.3), 1.0 + r.uniform(-0.25, 0.2), 0.785), cols[k % 4],
                 rot=(-1.5708, 0, r.uniform(-1, 1)), label="")
    last = uno_card(gm.hand("R"), (0, -0.03, -0.05), (0.85, 0.15, 0.15), rot=(0, 0, 0), s=1.6)
    gm.pose(un - 6, dict(SIT, shoulderR=(-150, 0, 0), elbowR=(-30, 0, 0), shoulderL=(-60, 0, -10), elbowL=(-50, 0, 0)))
    gm.pose(un, dict(SIT, shoulderR=(-70, 0, 0), elbowR=(-10, 0, 0), shoulderL=(-60, 0, -10), elbowL=(-50, 0, 0),
                     torso=(10, 0, 0)))
    del last
    u = float_text("UNO!", (0.0, 1.3, 1.85), un, n, color=(1, 0.2, 0.15), size=0.22, rise=0.2, drift=0.0)
    u.data.materials[0] = mat((1, 0.2, 0.15), emit=2.5)
    key(bag, un + 6, loc=(0.1, 0.75, 0.93))
    key(bag, un + 14, loc=(0.0, 1.45, 0.93))                       # she rakes it in
    key(t, un + 6, loc=(0.1, 0.635, 0.95))
    key(t, un + 14, loc=(0.0, 1.335, 0.95))
    key(m.mouth, un + 4, scale=(1.3, 1, 4.0))
    cam, tgt = camera((0.0, 1.0, 1.0), offset=(1.6, -0.9, 0.75), lens=24)
    cut(cam, tgt, un, (0.05, 0.55, 1.45), (0.0, 1.6, 1.2), lens=28)


def shot_15(n, words):
    """Two paramedics roll a stretcher in through the door, red/blue light washing the room. Grandpa on the floor."""
    from kit import _glow_light, camera, key, key_energy, paramedic, stretcher, dance_sexy, push_in
    d = _room(n, gpa=None, strip=((-0.2, -0.3, 0), 30))
    dance_sexy(d["strip"], 1, n)
    _floor_gpa()
    st = stretcher((3.3, 0.45, 0), rot_z=_r(90))
    m1 = paramedic((2.5, 0.45, 0), rot_z=_r(-90), name="medic1")
    m2 = paramedic((4.3, 0.45, 0), rot_z=_r(-90), name="medic2")
    for p, x0, x1 in ((m1, 3.0, 1.0), (st, 3.9, 1.95), (m2, 4.9, 2.95)):
        key(p.root if hasattr(p, "root") else p, 1, loc=(x0, 0.45, 0))
        key(p.root if hasattr(p, "root") else p, n - 10, loc=(x1, 0.45, 0))
    for p in (m1, m2):
        f, k = 1, 0
        while f < n - 8:
            p.pose(f, dict(__import__("kit").POSES["walk_a" if k % 2 else "walk_b"],
                           shoulderR=(-60, 0, 0), shoulderL=(-60, 0, 0)))
            f += 7
            k += 1
    for k, c in enumerate(((1, 0.1, 0.1), (0.1, 0.3, 1))):
        li = _glow_light(f"siren{k}", (2.2, 0.45 - 0.5 + k, 2.3), c, 0.0, radius=0.3)
        for j, f in enumerate(range(1, n + 1, 5)):
            key_energy(li, f, 260.0 if (j + k) % 2 == 0 else 0.0)
    cam, tgt = camera((1.0, 0.4, 1.0), offset=(-0.6, -2.8, 0.6), lens=22)
    push_in(cam, 1, n, 0.15)


def shot_16(n, words):
    """Paramedic 1 freezes mid-step and stares at the stripper. Snap zoom on his face, eyes bulging."""
    from kit import camera, dumbass_zoom, key, paramedic, stretcher
    _room(n, gpa=None, strip=((0.1, 0.5, 0), 90))
    _floor_gpa()
    stretcher((1.95, 0.45, 0), rot_z=_r(90))
    m = paramedic((1.0, 0.45, 0), rot_z=_r(-90), name="medic1")
    m.pose(1, {"shoulderR": (-60, 0, 0), "shoulderL": (-60, 0, 0)})
    re = _w(words, "recognizes", n // 3)
    m.pose(re, {"shoulderR": (-10, 0, -10), "shoulderL": (-10, 0, 10), "head": (-5, 0, 0)})
    for e in m.eyes:
        key(e, re - 1, scale=1.0)
        key(e, re + 2, scale=2.2)
    m.brows_up(re, 0.06)
    key(m.mouth, re, scale=(1.3, 1, 5.0))
    cam, tgt = camera((0.6, 0.45, 1.5), offset=(-1.1, -0.65, 0.1), lens=26)
    dumbass_zoom(cam, tgt, m.head, re, dist=0.75)


def shot_17(n, words):
    """'It's his wife.' The stripper does a tiny guilty wave. A wedding ring glints. Slow dramatic push."""
    from kit import _glow_light, ball, camera, key, key_energy, push_in
    d = _room(n, gpa=None, strip=((0.1, 0.5, 0), 90))
    s = d["strip"]
    s.pose(1, {"shoulderR": (-20, 0, -10), "shoulderL": (-20, 0, 10)})
    wi = _w(words, "wife", n // 3)
    for k, f in enumerate(range(wi, n, 6)):
        s.pose(f, {"shoulderL": (-150, 0, 30), "elbowL": (-40 - 25 * (k % 2), 0, 0), "shoulderR": (-20, 0, -10),
                   "head": (5, 0, 12)})
    s.brows_up(wi, 0.03, tilt=0.35)
    key(s.mouth, wi, scale=(1.6, 1, 1.2))
    ring = ball(0.025, (0.04, 0, 0.0), (1, 0.85, 0.3), s.hand("L"), emit=2.0, metal=1.0, rough=0.1)
    del ring
    gl = _glow_light("glint", (0.0, 0.0, 0.0), (1, 0.9, 0.5), 0.0, parent=s.hand("L"), radius=0.02)
    key_energy(gl, wi + 6, 0.0)
    key_energy(gl, wi + 10, 25.0)
    key_energy(gl, wi + 16, 0.0)
    cam, tgt = camera((0.1, 0.5, 1.6), offset=(1.5, -0.45, 0.0), lens=34)
    push_in(cam, 1, n, 0.35)


def shot_18(n, words):
    """He lets go: the stretcher (with stiff Grandpa on it) rolls off out of the door on its own."""
    from kit import camera, grandpa, key, paramedic, stretcher, x_eyes
    d = _room(n, gpa=None)
    st = stretcher((1.6, 0.45, 0), rot_z=_r(90))
    g = grandpa((0, 0.9, 0.85))
    g.root.parent = st
    g.root.location = (0, 0.9, 0.83)
    g.root.rotation_euler = (_r(-90), 0, _r(180))
    g.pose(1, {"shoulderR": (0, 0, -8), "shoulderL": (0, 0, 8)})
    x_eyes(g)
    m = paramedic((0.4, 0.45, 0), rot_z=_r(-90), name="medic1")
    dr = _w(words, "drops", n // 3)
    m.pose(1, {"shoulderR": (-70, 0, 0), "shoulderL": (-70, 0, 0)})
    m.pose(dr, {"shoulderR": (-10, 0, -20), "shoulderL": (-10, 0, 20), "head": (-10, 0, 0)})
    key(st, dr, loc=(1.6, 0.45, 0))
    key(st, n, loc=(3.0, 0.45, 0))
    pv = d["room"]["door_pivot"]
    key(pv, 1, rot=(0, 0, _r(100)))
    cam, tgt = camera((1.9, 0.45, 0.9), offset=(-0.6, -2.6, 0.6), lens=22)
    key(cam, n, loc=(2.1, -2.1, 1.5))


def shot_19(n, words):
    """Outside: the stretcher shoots out of the door, Grandpa launches off, cartwheels ragdoll-style down the
    wheelchair ramp and lands face-first in a giant birthday cake. Frosting everywhere."""
    import math
    from kit import camera, cake_explode, giant_cake, grandpa, key, ramp_exterior, stretcher, x_eyes
    r = ramp_exterior()
    top, bot, sl = r["top"], r["bottom"], r["slope"]
    cake = giant_cake((0, bot.y - 0.9, 0), s=1.0)
    st = stretcher((0, 2.6, 0.95), rot_z=0.0)
    g = grandpa((0, 2.4, 1.85))
    x_eyes(g)
    ra = _w(words, "rolls", 6)
    ck = _w(words, "cake", n - 25)
    key(st, 1, loc=(0, 2.6, 1.0))
    key(st, ra + 8, loc=(0, 1.2, 1.0))
    key(st, ra + 9, rot=(0, 0, 0))
    key(st, ra + 18, loc=(0.8, 0.4, 0.4), rot=(0, _r(70), _r(25)))           # tips over the rail
    g.root.location = (0, 2.6, 1.8)
    g.root.rotation_euler = (_r(-90), 0, 0)
    key(g.root, 1, loc=(0, 2.6, 1.8), rot=(_r(-90), 0, 0))
    key(g.root, ra + 8, loc=(0, 1.3, 1.8), rot=(_r(-90), 0, 0))
    # tumble down the ramp
    steps = max(4, (ck - (ra + 8)) // 4)
    for k in range(steps + 1):
        t = k / steps
        y = 1.3 + (bot.y - 0.6 - 1.3) * t
        z_ramp = max(0.0, 1.0 * (y - bot.y) / (top.y - bot.y))
        f = ra + 8 + int(t * (ck - ra - 8))
        key(g.root, f, loc=(0.1 * math.sin(k * 1.7), y, z_ramp + 0.35 + 0.25 * abs(math.sin(k * 1.3))),
            rot=(_r(-90) - k * 1.4, k * 0.9, k * 0.5))
        sw = 1 if k % 2 else -1
        g.pose(f, {"shoulderR": (-150 * sw, 0, -60), "shoulderL": (150 * sw, 0, 60), "elbowR": (-60, 0, 0),
                   "elbowL": (-60, 0, 0), "hipR": (-70 * sw, 0, -20), "hipL": (70 * sw, 0, 20),
                   "kneeR": (60, 0, 0), "kneeL": (60, 0, 0), "head": (20 * sw, 0, 0)})
    key(g.root, ck + 1, loc=(0, cake.location.y + 0.05, 2.35), rot=(_r(170), 0, 0))     # head-first in the cake
    key(g.root, n, loc=(0, cake.location.y + 0.05, 2.3), rot=(_r(170), 0, 0))
    g.pose(ck + 1, {"hipR": (-10, 0, -15), "hipL": (-10, 0, 15), "shoulderR": (0, 0, -40), "shoulderL": (0, 0, 40)})
    cake_explode((0, cake.location.y, 1.0), ck + 1, n=30)
    key(cake, ck, scale=(1, 1, 1))
    key(cake, ck + 2, scale=(1.25, 1.25, 0.75))
    key(cake, ck + 5, scale=(1.0, 1.0, 0.9))
    cam, tgt = camera((0, 0.0, 0.9), offset=(5.2, -1.5, 1.0), lens=24)
    key(cam, 1, loc=(5.0, 0.8, 2.0))
    key(tgt, 1, loc=(0, 1.6, 1.2))
    key(cam, ck, loc=(4.6, -3.6, 1.7))
    key(tgt, ck, loc=(0, -4.8, 0.8))
    key(cam, n, loc=(2.9, -4.9, 1.9))
    key(tgt, n, loc=(0, -5.4, 1.4))


def shot_20(n, words):
    """Back inside, total chaos (Vegas lights, the stripper still going, the dementia guy dancing). Grandma, calm as
    anything, slowly turns her head and looks straight down the lens."""
    from kit import _glow_light, camera, dance_sexy, key, key_energy, neon, push_in, sunglasses
    d = _room(n, gpa=None, strip=((-0.3, 0.6, 0), 30))
    dance_sexy(d["strip"], 1, n)
    m = _dementia(loc=(-1.3, 1.6, 0), rot=10)
    sunglasses(m, 1, drop=0.0)
    for k, f in enumerate(range(1, n, 8)):
        m.pose(f, RAVE_A if k % 2 else RAVE_B)
    neon("LAS VEGAS", (-0.4, 2.45, 2.25), size=0.32, color=(1.0, 0.2, 0.75))
    for k, c in enumerate(((1, 0.2, 0.7), (0.2, 0.6, 1))):
        li = _glow_light(f"vegas{k}", (-1.2 + k * 1.2, 0.5, 2.5), c, 0.0, radius=0.4)
        for j, f in enumerate(range(1, n + 1, 3)):
            key_energy(li, f, 90.0 if (j + k) % 2 == 0 else 15.0)
    gm = d["gma"]
    gm.pose(1, dict(KNIT, head=(18, 0, 40)))
    lo = _w(words, "looks", 8)
    gm.pose(lo, dict(KNIT, head=(18, 0, 40)))
    gm.pose(lo + 14, dict(KNIT, head=(0, 0, 0)))
    cam, tgt = camera((GMA[0], GMA[1], 1.2), offset=(-0.15, -1.6, 0.05), lens=28)
    push_in(cam, 1, n, 0.3)


def shot_21(n, words):
    """'Same time next year?' Extreme close-up on Grandma's sweet smile, a wink, then a hard cut to black."""
    from kit import black_cut, camera, key
    d = _room(n, gpa=None)
    gm = d["gma"]
    gm.pose(1, dict(KNIT, head=(0, 0, 0)))
    sa = _w(words, "same", 3)
    ye = _w(words, "year", n - 20, end=True)
    gm.talk(sa, ye, rate=4)
    key(gm.mouth, ye + 2, scale=(2.2, 1, 1.4))
    e = gm.eyes[0]
    key(e, ye + 2, scale=(1, 1, 1))
    key(e, ye + 5, scale=(1, 1, 0.1))
    key(e, ye + 14, scale=(1, 1, 0.1))
    key(e, ye + 17, scale=(1, 1, 1))
    gm.brows_up(ye + 3, 0.02, tilt=0.2)
    cam, tgt = camera((GMA[0], GMA[1] + 0.05, 1.47), offset=(0, -0.8, 0.0), lens=34)
    black_cut(cam, n - 8)
