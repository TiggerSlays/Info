"""Episode 016: "Todd ate the sun". You wake up to pitch black: Todd swallowed the sun and is glowing on your roof.
Signature on line 4 (STYLE.md rule 10, no pause after it). Script: ep016_script.md
Render: --polish --fast (normal-speed Dan)."""

TITLE = "POV: you wake up and it's pitch black"

DUMBASS_STING = "mi:/media/sounds/tacobellsound.mp3"      # the signature sting (same as kit.DUMBASS_STING)
CRICKETS = "mi:/media/sounds/awkward-cricket-sound-effect_YK6dDJG.mp3"
GULP = "mi:/media/sounds/nervous-gulp_6ErE5dC.mp3"

SFX = {}

WORD_SFX = [
    ("black", CRICKETS, 2.0, 0.3, "end", 1),
    ("ate", GULP, 0.8, 0.45, "start", 2),
    ("sun", "mi:/media/sounds/vine-boom.mp3", 1.2, 0.45, "start", 2),
    ("cereal", "mi:/media/sounds/chewing-sound.mp3", 1.6, 0.3, "start", 3),
    ("dumbass", DUMBASS_STING, 1.2, 0.55, "start", 4),
    ("stomach", "mi:/media/sounds/punch-gaming-sound-effect-hd_RzlG1GE.mp3", 0.6, 0.5, "start", 5),
    ("burps", "mi:/media/sounds/loud-ass-burp.mp3", 1.2, 0.5, "start", 5),
    ("house", "mi:/media/sounds/fire-whoosh.mp3", 1.4, 0.4, "start", 5),
    ("month", "mi:/media/sounds/cash-register-sound-effect-meme-mp3.mp3", 1.2, 0.4, "end", 6),
    ("religion", "mi:/media/sounds/hallelujahshort.swf.mp3", 1.8, 0.4, "start", 7),
    ("button", "mi:/media/sounds/meme-violin-sad-violin.mp3", 2.0, 0.35, "end", 8),
    ("again", CRICKETS, 1.4, 0.3, "end", 9),
    ("youre", "mi:/media/sounds/record-scratch-clean.mp3", 0.6, 0.4, "start", 10),
    ("mouth", GULP, 1.0, 0.5, "end", 10),
]

LINES = [
    "You wake up, and the whole world is pitch black.",
    "It's not night. Todd fucking ate the sun.",
    "He's on your roof, glowing, eating cereal like nothing happened.",
    "And you, being a certified dumbass,",
    "punch him in the stomach. He burps, and your house catches fire.",
    "NASA shows up. Todd sells them daylight. Nine ninety-nine a month.",
    "The pigeon starts a fucking religion.",
    "You can't afford it, so you read by his fucking belly button.",
    "Next morning, it's pitch black again.",
    "Todd's not on the roof. You're in his fucking mouth.",
]

TAIL = 1.6                      # hold the freeze frame for the gulp

GUY = dict(shirt=(0.3, 0.5, 0.78), pants=(0.22, 0.32, 0.58))
ROOF = 3.32                     # top of the flat roof slab (kit.flat_house h=3.2 + slab)
TODD_EDGE = (0.6, 0.22, ROOF)   # Todd sits on the front edge, legs dangling over the street
EAT_A = {"shoulderR": (-62, 0, -12), "elbowR": (-100, 0, 0)}
EAT_B = {"shoulderR": (-80, 0, -8), "elbowR": (-135, 0, 0), "head": (-6, 0, 0)}


def _hits(words, prefix, end=False):
    import re
    return [(w[2] if end and len(w) > 2 else w[1]) for w in words
            if re.sub(r"[^a-z0-9]", "", w[0].lower()).startswith(prefix)]


def _w(words, prefix, default, end=False, nth=0):
    h = _hits(words, prefix, end)
    return h[nth] if len(h) > nth else default


def _sit(extra=None, z=0.1):
    from kit import POSES
    return dict(POSES["sit"], _pelvis_z=z, **(extra or {}))


# ---------------------------------------------------------------- sets
def _bedroom():
    """Your bedroom with no sun: black, lit only by the clock. Returns (you, clock)."""
    import bpy
    from kit import Person, _glow_light, bed, bedroom_set, digital_clock, glow_eyes, lying_in_bed, nightstand, \
        pitch_dark
    pitch_dark()
    bedroom_set(night=True)
    bpy.data.objects["Lamp"].data.energy = 0.0
    bed((0, 2.1, 0))
    nightstand((1.3, 2.9, 0))
    clock = digital_clock((1.3, 2.82, 0.6), rot_z=0.35)
    _glow_light("dark_fill", (0.35, 2.2, 1.9), (1.0, 0.95, 0.9), 30.0, radius=0.8)  # just enough to read faces
    you = Person("you", **GUY)
    lying_in_bed(you)
    return you, clock


def _street(fire=False):
    """The dark street and your flat-roofed house (front face at y=0)."""
    from kit import dark_street, flat_house, pitch_dark
    pitch_dark()
    dark_street()
    flat_house((0, 3, 0))


def _todd_on_edge(n, eat=True, glow=True, loc=TODD_EDGE, rot_z=0.0):
    from kit import Todd, sun_belly
    t = Todd(loc=loc, rot_z=rot_z)
    t.pose(1, _sit(EAT_A))
    if eat:
        for k, f in enumerate(range(1, n, 14)):
            t.pose(f, _sit(EAT_B if k % 2 else EAT_A))
    t.chew(1, n, rate=6)
    belly = sun_belly(t) if glow else None
    return t, belly


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: pitch black. Your eyes snap open in bed; the clock glows 9:00 AM. Eyes dart around."""
    from kit import camera, glow_eyes, key, push_in
    you, clock = _bedroom()
    wk = _w(words, "wake", 9)
    glow_eyes(you, open_at=wk)
    wh, bl = _w(words, "whole", 45), _w(words, "black", 92)
    for side, e in zip((-1, 1), you.eyes):                       # look left, look right
        x0 = side * 0.062
        key(e, wh, loc=(x0, -0.172, 0.148))
        key(e, wh + 4, loc=(x0 - 0.018, -0.172, 0.148))
        key(e, wh + 14, loc=(x0 - 0.018, -0.172, 0.148))
        key(e, wh + 18, loc=(x0 + 0.018, -0.172, 0.148))
        key(e, bl - 2, loc=(x0 + 0.018, -0.172, 0.148))
        key(e, bl + 2, loc=(x0, -0.172, 0.148))
    you.brows_up(bl, 0.04)
    cam, tgt = camera((0.2, 2.6, 0.82), offset=(0.8, -1.15, 1.6), lens=28)
    push_in(cam, 1, n, 0.15)


def shot_2(n, words):
    """Close on the clock: 9:00 AM. Cut on "Todd": Todd on the roof edge, his belly a glowing sun. Gulp."""
    from kit import camera, cut, glow_eyes, key, push_in
    import math
    you, clock = _bedroom()
    glow_eyes(you)
    td = _w(words, "todd", 44)
    at = _w(words, "ate", 71)
    cam, tgt = camera((1.3, 2.82, 0.67), offset=(-0.35, -0.75, 0.12), lens=40)
    push_in(cam, 1, td - 1, 0.25)
    # the roof, far from the bedroom (same scene, different place)
    import kit
    ox = 60.0
    kit.ground((0.16, 0.22, 0.14), size=40).location = (ox, 0, 0)
    kit.flat_house((ox, 3, 0))
    kit.streetlamp((ox - 8.0, -3.4, 0))
    kit.tree((ox + 5.4, 0.5, 0), 0.9)
    t, belly = _todd_on_edge(n, loc=(ox + TODD_EDGE[0], TODD_EDGE[1], ROOF))
    key(t.head, at - 2, rot=(0, 0, 0))
    key(t.head, at + 3, rot=(math.radians(-25), 0, 0))           # gulp: head tips back
    key(t.head, at + 12, rot=(0, 0, 0))
    cut(cam, tgt, td, (ox + 0.05, -2.0, 4.35), (ox + 0.55, 0.12, 3.95), lens=26)
    key(cam, n, loc=(ox + 0.15, -1.55, 4.3))


def shot_3(n, words):
    """Wide on the dark street: your house is the only lit thing. Todd glows on the roof edge, eating. Neighbors stare."""
    from kit import Person, camera, glow_eyes, push_in
    import math
    _street()
    t, belly = _todd_on_edge(n)
    for x, sh in ((-3.2, (0.75, 0.35, 0.35)), (3.4, (0.4, 0.6, 0.4))):
        p = Person(f"nb{x}", shirt=sh, pants=(0.25, 0.25, 0.3), loc=(x, -2.6, 0))
        p.root.rotation_euler = (0, 0, math.radians(180 - 20 * (1 if x > 0 else -1)))
        p.pose(1, {"head": (-28, 0, 0), "shoulderR": (0, 4, 0), "shoulderL": (0, -4, 0)})
        glow_eyes(p, 0.8)
    cam, tgt = camera((0.4, 0.4, 3.4), offset=(2.6, -10.0, -1.2), lens=22)
    push_in(cam, 1, n, 0.4)


def _you_on_roof(loc=(-0.45, 0.5, ROOF), rot=90):
    import math
    from kit import Person
    you = Person("you", loc=loc, **GUY)
    you.root.rotation_euler = (0, 0, math.radians(rot))
    return you


def shot_4(n, words):
    """SIGNATURE: you on the roof next to glowing Todd, fist cocked; turn to us -> snap zoom on your dumb face."""
    import math
    from kit import _glow_light, camera, dumb_face, dumbass_zoom, key, push_in
    _street()
    t, belly = _todd_on_edge(n)
    you = _you_on_roof(loc=(-0.55, 0.45, ROOF), rot=90)
    yo, da = _w(words, "you", 14), _w(words, "dumbass", n - 30)
    cock = {"shoulderR": (-150, 0, -30), "elbowR": (-110, 0, 0), "shoulderL": (-60, 0, 20), "elbowL": (-90, 0, 0),
            "torso": (0, 0, -15), "head": (-4, 0, 0)}
    you.pose(1, "stand")
    you.pose(yo, "stand")
    you.pose(yo + 6, cock)
    you.pose(da + 2, dict(cock, head=(-8, 0, 6)))
    key(you.root, yo, rot=(0, 0, math.radians(90)))
    key(you.root, yo + 6, rot=(0, 0, math.radians(20)))
    dumb_face(you, da)
    _glow_light("face_fill", (-1.2, -1.8, 5.2), (0.75, 0.82, 1.0), 60.0, radius=0.5)
    cam, tgt = camera((-0.4, 0.4, 4.85), offset=(-0.9, -2.3, 0.05), lens=30)
    push_in(cam, 1, da - 2, 0.1)
    dumbass_zoom(cam, tgt, you.head, da)


def shot_5(n, words):
    """You kneel and punch his glowing belly. He burps a jet of sun-fire. Cut: the roof's on fire. Todd keeps eating."""
    import math
    from kit import KNEEL, camera, cone, cut, flames, glow_eyes, grow, hide_until, key, smoke_puffs, \
        unique_emit_mat, SUNGLOW
    _street()
    t, belly = _todd_on_edge(n)
    st, bu, ho = _w(words, "stomach", 23), _w(words, "burps", 57), _w(words, "house", 88)
    you = _you_on_roof(loc=(-0.35, 0.36, ROOF), rot=90)
    glow_eyes(you, 0.3)
    jab = dict(KNEEL, shoulderR=(-60, 0, 0), elbowR=(-5, 0, 0), torso=(30, 0, 8))
    wind = dict(KNEEL, shoulderR=(-20, 0, -20), elbowR=(-110, 0, 0), torso=(22, 0, -12))
    you.pose(1, KNEEL)
    you.pose(st - 6, wind)
    you.pose(st - 1, jab)
    you.pose(st + 6, jab)
    you.pose(st + 14, KNEEL)
    key(belly[0], st - 1, scale=(1, 0.85, 0.92))
    key(belly[0], st + 1, scale=(1.15, 0.7, 0.85))
    key(belly[0], st + 5, scale=(1, 0.85, 0.92))
    # the burp: head back, a cone of sun-fire out of his mouth
    t.pose(bu - 3, _sit(EAT_A))
    t.pose(bu + 2, _sit(dict(EAT_A, head=(-25, 0, 0))))
    t.pose(ho - 4, _sit(dict(EAT_A, head=(-25, 0, 0))))
    t.pose(ho + 2, _sit(EAT_A))
    jet = cone(0.32, 0.03, 2.4, (0, -1.3, 0.04), SUNGLOW, t.head, rot=(math.radians(-90), 0, 0))
    jet.data.materials[0] = unique_emit_mat((1.0, 0.55, 0.12), 10.0, "burpfire")
    grow(jet, bu, dur=5)
    hide_until(jet, bu)
    hide_until(jet, ho, show=False)
    fire = flames((-0.8, 3.4, ROOF), 26, n, spread=(2.6, 2.0), height=1.6, seed=3, light=3500)
    hide_until(fire, ho)
    smoke_puffs((-0.8, 3.4, ROOF + 1.5), n, n=8, rise=5.0, seed=4)
    cam, tgt = camera((0.25, 0.25, 3.85), offset=(-1.6, -2.4, 0.35), lens=26)
    cut(cam, tgt, ho, (2.6, -10.5, 2.2), (-0.1, 1.5, 3.6), lens=24)
    key(cam, n, loc=(2.3, -9.3, 2.3))


def shot_6(n, words):
    """NASA on the lawn. Todd opens his mouth: a beam of daylight hits them. DAYLIGHT $9.99/mo."""
    import math
    from kit import _spot, agent, beam, camera, float_text, grow, hide_until, key, push_in, smoke_puffs, van
    _street()
    t, belly = _todd_on_edge(n, eat=False)
    se, ni = _w(words, "sells", 48), _w(words, "nine", 89)
    hand = {"shoulderR": (-120, 0, -20), "elbowR": (-40, 0, 0)}
    t.pose(1, _sit(EAT_A))
    t.pose(ni - 4, _sit(EAT_A))
    t.pose(ni + 2, _sit(hand))
    from kit import box
    box((0.08, 0.03, 0.13), (0, -0.05, -0.07), (0.15, 0.15, 0.17), t.hand("R"), bevel=0.01)      # card reader
    key(t.mouth, se - 1, scale=(1, 1, 1))
    key(t.mouth, se + 2, scale=(1.6, 1, 6.0))
    van((-4.2, -6.0, 0), rot_z=0.0)
    a1 = agent((-1.0, -2.7, 0), rot_z=math.radians(170))
    a2 = agent((0.6, -3.0, 0), rot_z=math.radians(190), name="agent2")
    for a in (a1, a2):
        a.pose(1, {"head": (-25, 0, 0), "shoulderR": (0, 4, 0), "shoulderL": (0, -4, 0)})
        a.pose(se, {"head": (-25, 0, 0), "shoulderR": (0, 4, 0), "shoulderL": (0, -4, 0)})
        a.pose(se + 5, {"head": (-25, 0, 0), "shoulderR": (-150, 0, 20), "elbowR": (-70, 0, 0),
                        "shoulderL": (0, -4, 0)})                                       # shielding their eyes
    mouth = (TODD_EDGE[0], TODD_EDGE[1] - 0.17, ROOF + 0.1 + 0.72 + 0.05)
    b = beam(mouth, (-0.2, -2.85, 1.0), r=0.11, strength=10.0)
    hide_until(b, se + 1)
    sp = _spot("daylight", mouth, 0.0, size_deg=35, soft=0.3, color=(1.0, 0.9, 0.6))
    sp.rotation_euler = (math.radians(58), 0, math.radians(15))
    from kit import key_energy
    for ld in (sp,):
        key_energy(ld, se, 0.0)
        key_energy(ld, se + 2, 4000.0)
    float_text("DAYLIGHT\n$9.99/mo", (TODD_EDGE[0] - 0.2, -0.4, ROOF + 1.6), ni, n + 10, color=(1.0, 0.85, 0.2),
               size=0.3, rise=0.15, drift=0.0)
    smoke_puffs((-0.8, 3.4, ROOF + 0.5), n, n=6, rise=5.0, seed=6)
    cam, tgt = camera((0.0, -0.6, 3.0), offset=(2.2, -6.8, -1.3), lens=22)
    push_in(cam, 1, n, 0.12)


def shot_7(n, words):
    """Rows of pigeons on the roof bowing to Todd on his throne; our pigeon in a robe leads. A halo on "religion"."""
    import math
    from kit import box, camera, glow_eyes, hide_until, key, pigeon, push_in, robe_on_pigeon, torus, unique_emit_mat, \
        SUNGLOW
    _street()
    box((0.9, 0.7, 0.5), (0.6, 2.5, ROOF + 0.25), (0.55, 0.55, 0.58), bevel=0.03)                # AC-unit throne
    t, belly = _todd_on_edge(n, loc=(0.6, 2.62, ROOF + 0.5))
    re_ = _w(words, "religion", 52)
    halo = torus(0.16, 0.025, (0, 0.02, 0.42), SUNGLOW, t.head)
    halo.data.materials[0] = unique_emit_mat(SUNGLOW, 8.0, "halo")
    hide_until(halo, re_)
    lead, lneck = pigeon((0.6, 1.75, ROOF), s=1.5, rot_z=0.0)
    robe_on_pigeon(lead)
    k = 0
    for row, y in enumerate((1.25, 0.8, 0.35)):
        for x in [-0.9 + 0.5 * i for i in range(7)]:
            if abs(x - 0.6) < 0.2 and row == 0:
                continue
            r, neck = pigeon((x + (0.25 if row % 2 else 0), y, ROOF), s=1.2, rot_z=math.pi + (k % 3 - 1) * 0.12)
            ph = (k * 5) % 16
            for f in range(1 + ph, n, 16):
                key(neck, f, rot=(0, 0, 0))
                key(neck, f + 6, rot=(math.radians(55), 0, 0))
                key(r, f, rot=(0, 0, r.rotation_euler.z))
                key(r, f + 6, rot=(math.radians(20), 0, r.rotation_euler.z))
            k += 1
    for f in range(1, n, 20):
        key(lneck, f, rot=(math.radians(-15), 0, math.radians(20)))
        key(lneck, f + 10, rot=(math.radians(-15), 0, math.radians(-20)))
    from kit import _glow_light
    _glow_light("flock_fill", (2.6, -1.2, 5.0), (0.85, 0.85, 1.0), 120.0, radius=1.0)
    cam, tgt = camera((0.55, 1.6, 3.95), offset=(2.4, -3.0, 0.95), lens=24)
    push_in(cam, 1, n, 0.12)


def shot_8(n, words):
    """Pitch black. You hunch over a book next to Todd; a thin beam from his belly button lights the page."""
    import math
    from kit import _glow_light, _spot, beam, book, camera, glow_eyes, key, push_in, torus, unique_emit_mat, Todd, \
        SUNGLOW
    _street()
    t = Todd(loc=TODD_EDGE)
    t.pose(1, _sit(EAT_A))
    for k, f in enumerate(range(1, n, 14)):
        t.pose(f, _sit(EAT_B if k % 2 else EAT_A))
    t.chew(1, n, rate=6)
    bb = torus(0.022, 0.009, (0, -0.135, 0.2), SUNGLOW, t.torso, rot=(math.pi / 2, 0, 0))
    bb.data.materials[0] = unique_emit_mat(SUNGLOW, 12.0, "bellybutton")
    _glow_light("bb_glow", (0, -0.2, 0.2), (1.0, 0.75, 0.4), 6.0, t.torso, radius=0.05)
    you = _you_on_roof(loc=(-0.22, 0.22, ROOF), rot=0)
    read = _sit({"shoulderR": (-55, 0, 18), "elbowR": (-70, 0, 0), "shoulderL": (-55, 0, -18), "elbowL": (-70, 0, 0),
                 "torso": (16, 0, -14), "head": (22, 0, -6)})
    you.pose(1, read)
    glow_eyes(you, 0.35)
    you.brows_up(1, 0.01, tilt=0.25)
    bk = book(you.torso, (0.0, -0.42, 0.28), rot=(math.radians(-50), 0, 0))
    del bk
    bb_w = (TODD_EDGE[0], TODD_EDGE[1] - 0.15, ROOF + 0.1 + 0.2)
    page = (-0.2, -0.12, ROOF + 0.45)
    beam(bb_w, page, r=0.012, strength=12.0, name="bb_beam")
    sp = _spot("bb_spot", bb_w, 260.0, size_deg=14, soft=0.05, color=(1.0, 0.85, 0.55))
    import mathutils
    d = mathutils.Vector(page) - mathutils.Vector(bb_w)
    sp.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cam, tgt = camera((0.18, -0.05, 3.8), offset=(-0.15, -2.7, 0.3), lens=28)
    bt = _w(words, "belly", 88)
    push_in(cam, 1, bt, 0.1)
    key(cam, bt + 8, loc=cam.location.lerp(tgt.location, 0.3))


def shot_9(n, words):
    """Loop: pitch black again. Your eyes snap open. You look around. Same clock."""
    from kit import camera, glow_eyes, push_in
    you, clock = _bedroom()
    glow_eyes(you, open_at=4)
    you.brows_up(_w(words, "black", 54), -0.01, tilt=-0.3)
    cam, tgt = camera((0.0, 2.6, 0.85), offset=(-0.8, -1.25, 1.65), lens=30)
    push_in(cam, 1, n, 0.15)


def shot_10(n, words):
    """The street: an empty roof. Cut on "You're": a GIANT glowing Todd behind your house with your bed in his mouth."""
    import math
    from kit import Person, Todd, _glow_light, bed, box, camera, cut, glow_eyes, hide_until, key, sun_belly
    _street()
    yr, mo = _w(words, "youre", 50), _w(words, "mouth", 81)
    S = 20.0
    g = Todd(loc=(0, 18, 0), scale=S)
    g.pose(1, "stand")
    m = g.mouth
    m.location = (0, -0.17, 0.0)
    m.data.materials[0].diffuse_color = (0.1, 0.02, 0.03, 1)
    from kit import mat
    m.data.materials[0] = mat((0.12, 0.02, 0.03))
    for f in range(1, n, 12):                                       # slow chew around the bed
        key(m, f, scale=(1.9, 1.0, 10.0))
        key(m, f + 6, scale=(1.9, 1.0, 9.3))
    for s_ in (-1, 1):
        for z_ in (0.058, -0.058):                                  # buck teeth top and bottom
            box((0.03, 0.01, 0.018), (s_ * 0.018, -0.186, z_), (0.97, 0.97, 0.94), g.head, bevel=0.003)
    belly, lo = sun_belly(g, emit=1.6)
    m.data.materials[0] = mat((0.1, 0.015, 0.025))                  # a dark open mouth, not a glowing one
    lo.data.energy = 9000.0
    lo.data.shadow_soft_size = 4.0
    hide_until(g.root, yr)
    # your bed sticking out of his mouth, you sitting up in it
    bz = 0.95 * S + 0.72 * S - 0.065 * S + 0.05                 # bed bottom on the lower lip
    by = 18 - 0.18 * S - 0.45                                     # headboard end inside the mouth
    b = bed((0, by, bz))
    you = Person("you", loc=(0, by - 0.25, bz + 0.6), **GUY)
    you.pose(1, {"hipR": (-88, 0, 0), "hipL": (-88, 0, 0), "shoulderR": (-30, 0, -20), "shoulderL": (-30, 0, 20),
                 "elbowR": (-40, 0, 0), "elbowL": (-40, 0, 0), "_pelvis_z": 0.12})
    you.pose(mo - 2, {"hipR": (-88, 0, 0), "hipL": (-88, 0, 0), "shoulderR": (-30, 0, -20),
                      "shoulderL": (-30, 0, 20), "elbowR": (-40, 0, 0), "elbowL": (-40, 0, 0), "_pelvis_z": 0.12})
    you.pose(mo + 3, {"hipR": (-88, 0, 0), "hipL": (-88, 0, 0), "shoulderR": (-170, 0, -25), "shoulderL": (-170, 0, 25),
                      "elbowR": (-15, 0, 0), "elbowL": (-15, 0, 0), "head": (-10, 0, 0), "_pelvis_z": 0.12})
    glow_eyes(you, 0.6)
    you.brows_up(mo, 0.045)
    key(you.mouth, mo + 2, scale=(0.9, 1, 4.5))
    for o in (b, you.root):
        hide_until(o, yr)
    fill = _glow_light("you_fill", (2.5, by - 5.0, bz + 2.5), (1.0, 0.85, 0.7), 900.0, radius=1.0)
    hide_until(fill, yr)
    cam, tgt = camera((0.0, 2.5, 3.0), offset=(3.0, -13.0, -1.0), lens=22)
    key(cam, yr - 1, loc=(2.8, -9.5, 2.0))
    cut(cam, tgt, yr, (7.0, -17.0, 1.8), (0.0, 14.0, 20.0), lens=18)
    key(cam, yr + 12, loc=(7.0, -17.0, 1.8))
    key(tgt, yr + 12, loc=(0.0, 14.0, 20.0))
    end = min(n, mo + 18)
    key(cam, end, loc=(1.1, by - 3.4, bz + 1.25))
    key(tgt, end, loc=(0.0, by + 0.2, bz + 1.2))
