"""Episode 024: "Never Throw a Gender Reveal Party". User-written narration, word for word, Dan at 2x (--tempo 2.0).
Todd (the roommate, tank top, always eating cereal) is the landlord - and the father. He's already in the restaurant
in shot 1, eating cereal at the next table. The DNA results go up on a projector at the party; the brawl is a
generic daytime-talk-show free-for-all (no real show or person is shown). Ends on baby Todd in a toy car in your
parking spot. Signature on line 3. Render: --polish --fast --hd --tempo 2.0. Script: ep024_script.md"""

TITLE = "Never Throw a Gender Reveal Party"

BASS = "mi:/media/sounds/taco-bell-boosted.mp3"
BOING = "mi:/media/sounds/cartoon-boing_7vRWDlc.mp3"
PUNCH = "mi:/media/sounds/punch-gaming-sound-effect-hd_RzlG1GE.mp3"

WORD_SFX = [
    ("pregnant", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.4, "start", 1),
    ("trampoline", BOING, 0.8, 0.4, "start", 2),
    ("accident", "mi:/media/sounds/man-screaming-aaaah.mp3", 1.2, 0.35, "start", 2),
    ("dumbass", BASS, 1.4, 0.5, "start", 3),
    ("dumbass", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.35, "start", 3),
    ("party", "mi:/media/sounds/partyblower.mp3", 1.2, 0.35, "start", 4),
    ("boss", "mi:/media/sounds/dun-dun-dun-sound-effect-brass_8nFBccR.mp3", 1.2, 0.3, "start", 6),
    ("neighbour", "mi:/media/sounds/cartoon-boing_7vRWDlc.mp3", 0.8, 0.3, "start", 7),
    ("uber", "mi:/media/sounds/goofy-ahh-car-horn.mp3", 0.8, 0.35, "start", 8),
    ("dna", "mi:/media/sounds/drum-roll-gaming-sound-effect-hd.mp3", 2.0, 0.3, "start", 9),
    ("landlord", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.45, "start", 10),
    ("punches", PUNCH, 0.8, 0.5, "start", 11),
    ("punches", PUNCH, 0.8, 0.5, "start", 12),
    ("discounted", "mi:/media/sounds/cha-chingg-se.mp3", 1.0, 0.35, "start", 13),
    ("springer", "mi:/media/sounds/censor-beep-1.mp3", 0.8, 0.35, "start", 14),
    ("eviction", "mi:/media/sounds/record-scratch-clean.mp3", 0.6, 0.4, "start", 15),
    ("car", "mi:/media/sounds/meme-violin-sad-violin.mp3", 3.0, 0.3, "start", 16),
    ("parking", "mi:/media/sounds/sadtrombone.swf.mp3", 1.6, 0.35, "start", 18),
]

LINES = [
    "You're at a restaurant when your girlfriend tells you she's pregnant.",
    "Unfortunately, you've been secretly sterile since a horrific trampoline accident in 2019.",
    "But you, being a certified dumbass,",
    "decide to announce a gender reveal party instead of confronting her.",
    "You invite everyone she's ever met.",
    "Her boss shows up.",
    "Your neighbour shows up.",
    "Even your fucking Uber driver shows up.",
    "Instead of revealing the baby's gender, you reveal the DNA results on a massive projector.",
    "Turns out, the father is your landlord.",
    "Your dad punches him.",
    "Your mom punches your dad.",
    "Apparently, she's been getting discounted rent too.",
    "The entire party turns into a fucking episode of Jerry Springer.",
    "Meanwhile, your landlord hands you an eviction notice.",
    "Nine months later, you're living in your car.",
    "And the baby?",
    "The little bastard gets your parking spot.",
]

PAUSE_AFTER = {3: 0.4, 17: 0.15}
TAIL = 0.6

GUY = dict(shirt=(0.25, 0.5, 0.85), pants=(0.22, 0.22, 0.28))
HAIR = (0.2, 0.12, 0.06)
GF = dict(shirt=(0.6, 0.85, 0.35), hair=(0.15, 0.08, 0.05))
PINK, BLUE = (0.98, 0.55, 0.72), (0.45, 0.7, 0.98)
SIT = {"hipR": (-88, 0, -4), "hipL": (-88, 0, 4), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
       "shoulderR": (-10, 6, 0), "shoulderL": (-10, -6, 0), "elbowR": (-30, 0, 0), "elbowL": (-30, 0, 0),
       "_pelvis_z": 0.62}
CHEER = {"shoulderR": (-165, 0, -20), "shoulderL": (-165, 0, 20), "elbowR": (-10, 0, 0), "elbowL": (-10, 0, 0)}
GASP = {"shoulderR": (-40, 0, -30), "elbowR": (-120, 0, 0), "shoulderL": (-40, 0, 30), "elbowL": (-120, 0, 0)}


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


def _todd(loc=(0, 0, 0), rot=0, bowl=True):
    from kit import Todd
    t = Todd(loc, rot_z=_r(rot), bowl=bowl)
    t.pose(1, "stand")
    return t


def _dad(loc=(0, 0, 0), rot=0):
    from kit import mustache, old_person
    d = old_person("dad", loc, rot_z=_r(rot), shirt=(0.55, 0.35, 0.25), pants=(0.35, 0.33, 0.3),
                   hair=(0.6, 0.58, 0.55), glasses=False)
    mustache(d)
    return d


def _mom(loc=(0, 0, 0), rot=0):
    from kit import old_person
    return old_person("mom", loc, rot_z=_r(rot), shirt=(0.85, 0.45, 0.6), hair=(0.62, 0.55, 0.5), bun=True)


def _cap(p, color=(0.15, 0.15, 0.18)):
    from kit import box, cyl
    cyl(0.17, 0.08, (0, 0.0, 0.22), color, p.head)
    box((0.2, 0.12, 0.015), (0, -0.2, 0.19), color, p.head, bevel=0.005)


def _driver(loc, rot=0):
    from kit import Person, phone_prop
    d = Person("driver", loc=loc, shirt=(0.2, 0.2, 0.22), pants=(0.3, 0.3, 0.35), hair=(0.1, 0.08, 0.06))
    d.root.rotation_euler = (0, 0, _r(rot))
    _cap(d)
    phone_prop(d.hand("R"), (0.0, 0.0, -0.11))
    d.pose(1, {"shoulderR": (-70, 0, -10), "elbowR": (-60, 0, 0)})
    return d


def _neighbour(loc, rot=0):
    from kit import Person, box
    n = Person("neigh", loc=loc, shirt=(0.6, 0.8, 0.92), pants=(0.6, 0.8, 0.92), hair=(0.85, 0.8, 0.7))
    n.root.rotation_euler = (0, 0, _r(rot))
    box((0.36, 0.26, 0.55), (0, 0, -0.35), (0.6, 0.8, 0.92), n.torso, bevel=0.04)          # bathrobe skirt
    box((0.04, 0.02, 0.5), (0.05, -0.14, 0.25), (0.95, 0.95, 0.95), n.torso, bevel=0.005)   # robe edge
    return n


def _date_room():
    """A dim restaurant: candlelit table at (0, 0.6), back wall y=2.2 with a booth table behind (Todd's)."""
    from kit import _glow_light, box, chair, dining_table, noise_mat, reset_scene
    reset_scene(sky=(0.3, 0.25, 0.25), sky_strength=0.2, sun_energy=0.1)
    fl = box((12, 12, 0.1), (0, 0, -0.05), (0.35, 0.18, 0.12), bevel=0)
    fl.data.materials[0] = noise_mat((0.35, 0.18, 0.12), (0.28, 0.14, 0.1), scale=1.5)
    box((12, 0.2, 4), (0, 2.6, 2), (0.45, 0.12, 0.15), bevel=0)
    for x in (-2.0, 0.0, 2.0):
        box((0.6, 0.04, 0.8), (x, 2.48, 1.7), (0.85, 0.7, 0.35), bevel=0.01, metal=0.6)    # gold frames
        box((0.5, 0.05, 0.7), (x, 2.47, 1.7), (0.25, 0.35, 0.3), bevel=0)
    dining_table((0, 0.6, 0))
    chair((-0.72, 0.6, 0), rot_z=_r(90))
    chair((0.72, 0.6, 0), rot_z=_r(-90))
    dining_table((1.3, 1.9, 0), candle=True, r=0.4)
    _glow_light("date_key", (0, -1.8, 2.2), (1.0, 0.85, 0.65), 90, radius=1.2)
    _glow_light("date_fill", (0, -3.0, 1.5), (1.0, 0.95, 0.9), 50, radius=1.5)
    _glow_light("date_back", (0.5, 1.8, 2.4), (1.0, 0.7, 0.45), 50, radius=0.8)


def _at_table(gf_test=False):
    """You (left, facing +X) and her (right, facing -X) seated; Todd at the back table eating cereal."""
    you = _you((-0.62, 0.6, 0), rot=90)
    you.pose(1, dict(SIT, shoulderR=(-50, 0, 0), elbowR=(-50, 0, 0), shoulderL=(-50, 0, 0), elbowL=(-50, 0, 0)))
    gf = _gf((0.62, 0.6, 0), rot=-90)
    gf.pose(1, dict(SIT, shoulderR=(-50, 0, 0), elbowR=(-50, 0, 0), shoulderL=(-50, 0, 0), elbowL=(-50, 0, 0)))
    from kit import Todd, chair
    chair((1.3, 2.35, 0))
    todd = Todd((1.3, 2.25, 0), bowl=True)
    todd.pose(1, SIT)
    return you, gf, todd


def _test_stick(parent, loc=(0, 0, -0.11)):
    from kit import box, empty
    root = empty("ptest", loc, parent)
    box((0.03, 0.02, 0.16), (0, 0, 0), (0.97, 0.97, 0.97), root, bevel=0.006)
    box((0.018, 0.022, 0.03), (0, 0, 0.02), (0.95, 0.3, 0.55), root, bevel=0, emit=1.5)
    return root


def _party(screen=True):
    """Backyard party: GENDER REVEAL banner over the lawn, pink and blue balloons, a projector screen on legs at
    (0, 3.6) facing -Y (front face y=3.57). Returns the screen face object (or None)."""
    from kit import _glow_light, backyard_set, balloon, banner, box, cyl, reset_scene
    reset_scene(sky=(0.45, 0.65, 0.95), sky_strength=0.9, sun_energy=2.2, sun_angle=(55, 0, 25))
    backyard_set()
    banner("GENDER REVEAL!", (0, 5.6, 2.9), w=4.4, color=(0.98, 0.85, 0.3))
    for k, x in enumerate((-3.2, -2.6, 2.6, 3.2, -3.6, 3.6)):
        balloon((x, 4.8 - 0.2 * k, 1.9 + 0.2 * (k % 2)), PINK if k % 2 else BLUE)
    _glow_light("party_fill", (0, -3.0, 1.8), (1.0, 0.95, 0.9), 60, radius=1.5)
    face = None
    if screen:
        for x in (-1.65, 1.65):
            cyl(0.03, 2.9, (x, 3.62, 1.45), (0.2, 0.2, 0.22), metal=0.6)
        box((3.4, 0.06, 1.95), (0, 3.62, 1.9), (0.15, 0.15, 0.17), bevel=0.02)
        face = box((3.25, 0.02, 1.8), (0, 3.585, 1.9), (0.97, 0.97, 0.97), bevel=0, emit=1.2)
    return face


def _screen_text(body, z, size, color=(0.1, 0.1, 0.15), f_show=None, f_hide=None):
    from kit import hide_until, mat, text
    t = text(body, (0, 3.57, z), color, size=size, extrude=0.0)
    t.data.align_y = "CENTER"
    t.data.materials[0] = mat(color, emit=0.4)
    if f_show:
        hide_until(t, f_show, show=True)
    if f_hide:
        hide_until(t, f_hide, show=False)
    return t


def _crowd_backs(seed=3, n=10):
    """Mini clones on the lawn in front of the screen, facing it (+Y)."""
    from kit import mini_clone
    import random
    r = random.Random(seed)
    cols = [(0.85, 0.3, 0.3), (0.3, 0.6, 0.85), (0.4, 0.75, 0.35), (0.9, 0.7, 0.2), (0.6, 0.4, 0.75)]
    for k in range(n):
        x = -2.4 + 4.8 * k / max(1, n - 1) + r.uniform(-0.15, 0.15)
        y = 1.6 + r.uniform(-0.4, 0.5)
        mini_clone((x, y, 0), rot_z=_r(180 + r.uniform(-15, 15)), shirt=cols[k % len(cols)], seed=seed + k)


def _label(body, loc, f0, n, color=(1, 1, 1)):
    from kit import float_text
    return float_text(body, loc, f0, n, color=color, size=0.13, rise=0.08, drift=0.0)


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: candlelit dinner. She holds up a positive pregnancy test; your eyes pop and you spit your drink.
    Behind her, Todd eats cereal at the next table and gives a little wave."""
    from kit import camera, float_text, key, push_in
    _date_room()
    you, gf, todd = _at_table()
    pr = _w(words, "pregnant", n // 2)
    st = _test_stick(gf.hand("R"))
    gf.pose(3, dict(SIT, shoulderR=(-100, 0, -10), elbowR=(-60, 0, 0), shoulderL=(-50, 0, 0), elbowL=(-50, 0, 0)))
    gf.talk(2, pr + 4, rate=3)
    for e in you.eyes:
        key(e, pr - 1, scale=1.0)
        key(e, pr + 3, scale=1.6)
    you.brows_up(pr + 3, 0.04)
    key(you.mouth, pr, scale=1.0)
    key(you.mouth, pr + 3, scale=(1.6, 1, 4.0))
    float_text("PREGNANT?!", (0, 0.5, 1.9), pr, n, color=(1.0, 0.4, 0.65), size=0.17, rise=0.1, drift=0.0)
    todd.chew(1, n)
    todd.pose(pr + 2, dict(SIT, shoulderR=(-150, 0, -10), elbowR=(-30, 0, 0)))
    cam, tgt = camera((0.2, 0.8, 1.25), offset=(0.0, -3.0, 0.3), lens=26)
    push_in(cam, 1, n, 0.12)
    del st


def shot_2(n, words):
    """Flashback 2019 (sepia-tinted card): you bounce on a backyard trampoline, higher each time, then land
    straddling the metal frame. Eyes cross, stars orbit, 'STERILE' stamps in."""
    from kit import (_glow_light, backyard_set, cam_text, camera, cyl, float_text, key, push_in, reset_scene,
                     stars_orbit, torus, x_eyes_at)
    reset_scene(sky=(0.8, 0.65, 0.45), sky_strength=0.8, sun_energy=1.6, sun_angle=(50, 0, 20))
    backyard_set()
    T = (0, 1.0, 0)
    cyl(1.2, 0.03, (T[0], T[1], 0.75), (0.05, 0.05, 0.06))                                      # mat
    torus(1.25, 0.07, (T[0], T[1], 0.76), (0.2, 0.45, 0.9))                                     # padded frame
    for k in range(6):
        import math
        a = k * math.pi / 3
        cyl(0.03, 0.75, (T[0] + 1.25 * math.cos(a), T[1] + 1.25 * math.sin(a), 0.375), (0.6, 0.6, 0.62), metal=0.7)
    _glow_light("tr_fill", (0, -2.5, 1.8), (1.0, 0.9, 0.8), 50, radius=1.2)
    you = _you((0, 1.0, 0.75))
    tr = _w(words, "trampoline", n // 3)
    ac = _w(words, "accident", n // 2)
    hops = [(1, 0.75), (8, 1.4), (15, 0.75), (23, 1.9), (31, 0.75), (40, 2.5)]
    f_land = max(46, ac)
    for f, z in hops:
        if f < f_land:
            key(you.root, f, loc=(0, 1.0, z))
            you.pose(f, CHEER if z > 1 else "stand")
    key(you.root, f_land - 4, loc=(0.6, 1.0, 1.6))
    key(you.root, f_land, loc=(1.2, 1.0, 0.0))                       # straddling the frame (pelvis at rim height)
    you.pose(f_land, {"hipR": (0, 0, -55), "hipL": (0, 0, 55), "kneeR": (0, 0, 0), "kneeL": (0, 0, 0),
                      "shoulderR": (-20, 0, -60), "shoulderL": (-20, 0, 60), "head": (10, 0, 0)}, pelvis_z=0.86)
    x_eyes_at(you, f_land + 1)
    key(you.mouth, f_land, scale=1.0)
    key(you.mouth, f_land + 2, scale=(1.4, 1, 4.5))
    stars_orbit((1.2, 1.0, 1.95), f_land + 2, n, r=0.25)
    float_text("STERILE", (0.9, 0.6, 2.2), f_land + 4, n, color=(0.9, 0.1, 0.1), size=0.2, rise=0.05, drift=0.0)
    cam, tgt = camera((0.5, 1.0, 1.4), offset=(0.2, -3.4, 0.3), lens=24)
    cam_text(cam, "2019", (0, 0.36, -1.0), size=0.07, color=(1, 1, 1))
    push_in(cam, 1, n, 0.1)
    del tr


def shot_3(n, words):
    """SIGNATURE at the dinner table."""
    from kit import camera, signature
    _date_room()
    you, gf, todd = _at_table()
    you.root.rotation_euler = (0, 0, _r(20))
    head = (-0.62, 0.6, 0.62 + 0.84)
    cam, tgt = camera(head, offset=(0.25, -1.5, 0.05), lens=30)
    signature(cam, tgt, you, _w(words, "dumbass", n // 2))


def shot_4(n, words):
    """You leap up from the table, arms in the air: 'GENDER REVEAL PARTY!' bursts out with pink and blue
    confetti. She stares, deadpan, test still in hand."""
    from kit import ball, camera, float_text, fly, key, push_in
    import random
    _date_room()
    you, gf, todd = _at_table()
    _test_stick(gf.hand("R"))
    gf.pose(1, dict(SIT, shoulderR=(-80, 0, -10), elbowR=(-60, 0, 0)))
    pa = _w(words, "party", n // 3)
    de = _w(words, "decide", 3)
    you.pose(de, dict(SIT, shoulderR=(-50, 0, 0), elbowR=(-50, 0, 0)))
    you.pose(de + 6, dict(CHEER, head=(-10, 0, 0)), pelvis_z=0.95)
    key(you.root, de + 6, rot=(0, 0, _r(40)))
    key(you.mouth, de + 6, scale=(1.6, 1, 3.5))
    float_text("GENDER REVEAL\nPARTY!", (-0.3, 0.4, 2.1), pa - 4, n, color=(1.0, 0.85, 0.2), size=0.15, rise=0.1,
               drift=0.0)
    r = random.Random(5)
    for k in range(16):
        c = ball(0.025, (-0.6, 0.6, 1.9), PINK if k % 2 else BLUE, emit=0.5)
        fly(c, pa - 4, n, (-0.6, 0.6, 1.9), (-0.6 + r.uniform(-1.2, 1.2), 0.6 + r.uniform(-0.6, 0.4), r.uniform(0.3, 1.6)),
            arc=0.8, spin=(0, 0, 0))
        key(c, 1, scale=0.001)
        key(c, pa - 5, scale=0.001)
        key(c, pa - 4, scale=1.0)
    todd.chew(1, n)
    cam, tgt = camera((0.0, 0.8, 1.35), offset=(0.0, -3.0, 0.25), lens=26)
    push_in(cam, 1, n, 0.12)


def shot_5(n, words):
    """'Everyone she's ever met': the backyard fills up - a stream of party guests pours in through the side,
    you at the front waving them in."""
    from kit import camera, key, mini_clone, push_in
    _party(screen=False)
    you = _you((-0.4, 0.2, 0), rot=30)
    you.pose(1, {"shoulderR": (-150, 0, -30), "elbowR": (-20, 0, 0)})
    cols = [(0.85, 0.3, 0.3), (0.3, 0.6, 0.85), (0.4, 0.75, 0.35), (0.9, 0.7, 0.2), (0.6, 0.4, 0.75)]
    import random
    r = random.Random(9)
    for k in range(16):
        tgt_loc = (-2.2 + 4.6 * (k % 8) / 7 + r.uniform(-0.1, 0.1), 2.4 + 0.9 * (k // 8) + r.uniform(-0.2, 0.2), 0)
        c = mini_clone((4.5, 1.5, 0), rot_z=_r(90), shirt=cols[k % 5], seed=k)
        f0 = 1 + 2 * k
        key(c, 1, loc=(4.5 + 0.4 * k, 1.5, 0))
        key(c, f0 + 10, loc=tgt_loc)
    _todd((1.4, 1.7, 0), rot=-20).chew(1, n)
    cam, tgt = camera((0.4, 1.8, 1.2), offset=(0.0, -4.4, 0.6), lens=24)
    push_in(cam, 1, n, 0.1)


def _arrival(n, words, make, label, word, color=(1, 1, 1)):
    """Shared: someone walks in from the right; label pops over their head."""
    from kit import camera, push_in, walk
    _party(screen=False)
    person = make()
    you = _you((-0.75, 0.6, 0), rot=40)
    you.pose(1, {"shoulderL": (-150, 0, 30), "elbowL": (-20, 0, 0)})
    _todd((-0.1, 1.9, 0), rot=10).chew(1, n)
    f = _w(words, word, 3)
    walk(person, 1, max(8, min(n - 4, int(n * 0.6))), (1.6, 0.4, 0), (0.45, 0.5, 0), step_frames=6)
    _label(label, (0.45, 0.4, 2.15), max(2, f - 2), n, color)
    cam, tgt = camera((-0.05, 0.6, 1.3), offset=(0.0, -3.5, 0.25), lens=26)
    push_in(cam, 1, n, 0.1)


def shot_6(n, words):
    """Her boss strides in: bald, mustache, grey suit, red tie."""
    from kit import boss
    _arrival(n, words, lambda: boss((2.2, 0.4, 0), rot_z=_r(-90), pants_down_=False), "HER BOSS", "boss")


def shot_7(n, words):
    """Your neighbour shuffles in wearing a bathrobe."""
    _arrival(n, words, lambda: _neighbour((2.2, 0.4, 0), rot=-90), "YOUR NEIGHBOUR", "neighbour")


def shot_8(n, words):
    """Your driver walks in, cap on, phone out: '5 STARS'."""
    _arrival(n, words, lambda: _driver((2.2, 0.4, 0), rot=-90), "YOUR DRIVER\n5 STARS", "driver", color=(1.0, 0.85, 0.2))


def shot_9(n, words):
    """The projector: the crowd faces the big screen, you beside it with a clicker. The screen reads 'IT'S A...'
    then flips to 'DNA TEST RESULTS' with a loading bar filling."""
    from kit import box, camera, key, push_in
    _party()
    _crowd_backs()
    you = _you((2.05, 3.0, 0), rot=-30)
    you.pose(1, {"shoulderR": (-80, 0, -10), "elbowR": (-30, 0, 0)})
    _todd((-1.2, 1.2, 0), rot=170)
    dn = _w(words, "dna", n // 2)
    _screen_text("IT'S A...", 2.25, 0.32, color=(0.85, 0.3, 0.55), f_hide=dn)
    _screen_text("DNA TEST RESULTS", 2.5, 0.22, f_show=dn)
    box((2.4, 0.01, 0.16), (0, 3.57, 2.1), (0.75, 0.75, 0.78), bevel=0)
    bar = box((2.36, 0.012, 0.12), (-1.18, 3.565, 2.1), (0.2, 0.75, 0.35), bevel=0, emit=1.0)
    bar.data.vertices.foreach_set("co", [c for v in bar.data.vertices for c in (v.co.x + 1.18, v.co.y, v.co.z)])
    key(bar, 1, scale=(0.001, 1, 1))
    key(bar, dn, scale=(0.001, 1, 1))
    key(bar, n, scale=(1, 1, 1))
    cam, tgt = camera((0.3, 2.6, 1.6), offset=(0.0, -4.6, 1.2), lens=24)
    push_in(cam, 1, n, 0.12)


def shot_10(n, words):
    """'The father is your landlord': the screen reads FATHER: TODD (YOUR LANDLORD) 99.9% MATCH - snap to Todd in
    the crowd, cereal mid-spoon, who shrugs."""
    from kit import camera, cut, key, mini_clone, push_in
    _party()
    mini_clone((-0.4, 0.9, 0), rot_z=_r(150), shirt=(0.85, 0.3, 0.3), seed=4)
    mini_clone((1.4, 0.9, 0), rot_z=_r(-160), shirt=(0.4, 0.75, 0.35), seed=7)
    _screen_text("FATHER:", 2.45, 0.2)
    _screen_text("TODD", 1.95, 0.42, color=(0.85, 0.15, 0.15))
    _screen_text("(YOUR LANDLORD)\n99.9% MATCH", 1.35, 0.13)
    todd = _todd((0.5, 0.6, 0), rot=-10)
    la = _w(words, "landlord", n // 2)
    todd.chew(1, n)
    todd.pose(la + 2, {"shoulderR": (-30, 0, -50), "elbowR": (-80, 0, 0), "head": (0, 0, 10)})
    for e in todd.eyes:
        key(e, la, scale=1.0)
    cam, tgt = camera((0, 3.6, 1.9), offset=(0.0, -3.0, 0.0), lens=26)
    cut(cam, tgt, la, (0.6, -1.0, 1.75), (0.5, 0.6, 1.65), lens=30)
    push_in(cam, la, n, 0.12)


def shot_11(n, words):
    """Your dad marches up and decks Todd - Todd flies back, the cereal bowl spins away, stars."""
    from kit import camera, fly, key, punch, push_in, stars_orbit
    _party()
    dad = _dad((-0.35, 0.5, 0), rot=90)
    todd = _todd((0.35, 0.5, 0), rot=-90)
    pu = _w(words, "punches", n // 2)
    punch(dad, pu, "R", hold=4)
    key(todd.root, pu, loc=(0.35, 0.5, 0), rot=(0, 0, _r(-90)))
    key(todd.root, pu + 6, loc=(1.1, 0.6, 0.15), rot=(0, _r(-60), _r(-90)))
    key(todd.root, pu + 10, loc=(1.3, 0.6, 0.0), rot=(0, _r(-85), _r(-90)))
    stars_orbit((1.3, 0.6, 0.6), pu + 8, n, r=0.25)
    if todd.bowl is not None:
        b = todd.bowl
        b.parent = None
        fly(b, pu, pu + 14, (0.5, 0.4, 1.0), (1.8, 0.2, 0.05), arc=0.8, spin=(720, 0, 0))
    cam, tgt = camera((0.4, 0.5, 1.2), offset=(0.0, -3.0, 0.2), lens=26)
    push_in(cam, 1, n, 0.12)


def shot_12(n, words):
    """Your mom winds up and punches your dad. He topples."""
    from kit import camera, key, punch, push_in, stars_orbit
    _party()
    mom = _mom((-0.35, 0.5, 0), rot=90)
    dad = _dad((0.35, 0.5, 0), rot=-90)
    pu = _w(words, "punches", n // 2)
    punch(mom, pu, "R", hold=4)
    key(dad.root, pu, loc=(0.35, 0.5, 0), rot=(0, 0, _r(-90)))
    key(dad.root, pu + 6, loc=(0.9, 0.55, 0.1), rot=(0, _r(-55), _r(-90)))
    key(dad.root, pu + 10, loc=(1.1, 0.55, 0.0), rot=(0, _r(-85), _r(-90)))
    stars_orbit((1.1, 0.55, 0.55), pu + 6, n, r=0.22)
    cam, tgt = camera((0.35, 0.5, 1.2), offset=(0.0, -2.8, 0.2), lens=26)
    push_in(cam, 1, n, 0.12)


def shot_13(n, words):
    """'Discounted rent too': your mom and Todd exchange a wink; 'RENT -50%' floats up with a heart."""
    from kit import camera, float_text, heart_shape, key, push_in
    _party()
    mom = _mom((-0.4, 0.6, 0), rot=50)
    todd = _todd((0.4, 0.6, 0), rot=-50)
    todd.chew(1, n)
    di = _w(words, "discounted", n // 3)
    for p, f in ((mom, di), (todd, di + 6)):
        e = p.eyes[0]
        key(e, f - 1, scale=1.0)
        key(e, f + 2, scale=(1, 1, 0.1))
        key(e, f + 8, scale=(1, 1, 0.1))
        key(e, f + 11, scale=1.0)
    mom.brows_up(di, 0.03, tilt=0.4)
    float_text("RENT -50%", (0, 0.4, 2.1), di, n, color=(0.3, 1.0, 0.4), size=0.15, rise=0.1, drift=0.0)
    h = heart_shape(None, (0, 0.5, 1.75), s=0.3)
    key(h, 1, scale=0.001)
    key(h, di + 4, scale=0.001)
    key(h, di + 9, scale=0.3)
    cam, tgt = camera((0.0, 0.6, 1.5), offset=(0.0, -2.4, 0.1), lens=28)
    push_in(cam, 1, n, 0.15)


def shot_14(n, words):
    """Talk-show chaos: everyone brawling on the lawn, folding chairs flying across the frame, 'BLEEP!' bursts,
    the camera shaking."""
    from kit import boss, camera, float_text, fly, folding_chair, key, punch, push_in, shake
    _party()
    pairs = [(_neighbour((-1.0, 0.6, 0), rot=90), _driver((-0.35, 0.6, 0), rot=-90)),
             (boss((0.45, 1.0, 0), rot_z=_r(90), pants_down_=False), _mom((1.1, 1.0, 0), rot=-90))]
    for k, (a, b) in enumerate(pairs):
        for j, f in enumerate(range(3 + 3 * k, n - 4, 9)):
            punch(a if j % 2 == 0 else b, f, "R" if j % 2 else "L", hold=2)
    td = _todd((0.0, 1.9, 0))
    td.chew(1, n)
    for k in range(3):
        ch = folding_chair((-2.5, 0.0 + 0.4 * k, 1.0))
        f0 = 4 + 7 * k
        fly(ch, f0, f0 + 14, (-2.5, 0.0 + 0.4 * k, 1.0), (2.5, 0.3 + 0.4 * k, 1.4), arc=0.9, spin=(360, 180, 0))
    sp = _w(words, "springer", n * 2 // 3)
    for k, (x, z) in enumerate([(-0.6, 2.0), (0.7, 2.25), (0.0, 1.7)]):
        float_text("BLEEP!", (x, 0.2, z), 4 + 6 * k if k < 2 else sp, n, color=(1.0, 0.25, 0.25), size=0.22,
                   rise=0.1, drift=0.0)
    cam, tgt = camera((0.0, 0.9, 1.3), offset=(0.0, -3.4, 0.35), lens=24)
    shake(cam, 1, n, strength=0.025)
    push_in(cam, 1, n, 0.1)


def shot_15(n, words):
    """Amid the chaos Todd, still chewing, hands you an EVICTION NOTICE. You take it."""
    from kit import box, camera, empty, key, mat, push_in, text
    _party()
    todd = _todd((0.4, 0.5, 0), rot=-60)
    you = _you((-0.4, 0.5, 0), rot=60)
    todd.chew(1, n)
    ev = _w(words, "eviction", n // 2)
    todd.pose(2, {"shoulderR": (-80, 0, -10), "elbowR": (-10, 0, 0)})
    note = empty("evict", (0, 0, -0.12), todd.hand("R"))
    box((0.24, 0.004, 0.32), (0, -0.01, 0), (0.98, 0.98, 0.96), note, bevel=0)
    t = text("EVICTION\nNOTICE", (0, -0.015, 0.06), (0.85, 0.1, 0.1), size=0.04, parent=note, extrude=0.0)
    t.data.materials[0] = mat((0.85, 0.1, 0.1))
    note.rotation_euler = (_r(90), 0, 0)
    you.pose(ev, {"shoulderR": (-75, 0, 10), "elbowR": (-10, 0, 0), "head": (15, 0, 0)})
    for e in you.eyes:
        key(e, ev, scale=1.0)
        key(e, ev + 5, scale=1.35)
    cam, tgt = camera((0.0, 0.5, 1.45), offset=(0.0, -2.3, 0.1), lens=28)
    push_in(cam, 1, n, 0.15)


def shot_16(n, words):
    """Nine months later: a parking lot. Your car in its spot is now your home - pillow and blanket on the roof,
    socks drying on the mirror - and you sit on the hood eating instant noodles."""
    from kit import ball, box, cam_text, camera, car, cyl, hide_until, parking_set, push_in
    parking_set(sign="RESERVED")
    car((0, 0.0, 0), color=(0.3, 0.45, 0.6))
    box((0.8, 0.5, 0.12), (0.0, 0.9, 1.4), (0.95, 0.95, 0.95), bevel=0.05)              # pillow on the roof
    box((1.4, 1.6, 0.06), (0.0, 0.1, 1.36), (0.75, 0.25, 0.3), bevel=0.02)               # blanket
    for k, c in enumerate([(0.9, 0.9, 0.3), (0.3, 0.7, 0.9)]):
        box((0.08, 0.02, 0.18), (0.95, -0.55 - 0.15 * k, 0.95), c, bevel=0.01)          # socks
    you = _you((0.0, -1.55, 0.55))
    you.pose(1, dict(SIT, shoulderR=(-60, 0, -5), elbowR=(-70, 0, 0), shoulderL=(-60, 0, 5), elbowL=(-70, 0, 0),
                     _pelvis_z=0.5))
    cup = cyl(0.06, 0.12, (0.0, -1.95, 1.25), (0.95, 0.9, 0.8))
    ball(0.05, (0.0, -1.95, 1.3), (0.95, 0.8, 0.4), scale=(1, 1, 0.4))
    for e in you.eyes:
        from kit import key
        key(e, 1, scale=(1, 1, 0.6))
    cam, tgt = camera((0.0, -1.2, 1.25), offset=(0.6, -3.3, 0.35), lens=24)
    t = cam_text(cam, "9 MONTHS LATER", (0, 0.36, -1.0), size=0.05, color=(1, 1, 1))
    hide_until(t, max(2, n * 2 // 3), show=False)
    push_in(cam, 1, n, 0.12)
    del cup


def shot_17(n, words):
    """'And the baby?' - close on you on the hood, looking around; a big '?' pops."""
    from kit import box, camera, car, float_text, parking_set, push_in
    parking_set(sign="RESERVED")
    car((0, 0.0, 0), color=(0.3, 0.45, 0.6))
    box((1.4, 1.6, 0.06), (0.0, 0.1, 1.36), (0.75, 0.25, 0.3), bevel=0.02)
    you = _you((0.0, -1.55, 0.55))
    you.pose(1, dict(SIT, _pelvis_z=0.5, head=(0, 0, 25)))
    you.pose(max(2, n // 2), dict(SIT, _pelvis_z=0.5, head=(0, 0, -25)))
    float_text("?", (0.35, -1.7, 2.2), 1, n, color=(1.0, 0.85, 0.2), size=0.35, rise=0.05, drift=0.0)
    cam, tgt = camera((0.0, -1.55, 1.6), offset=(0.1, -1.8, 0.0), lens=28)
    push_in(cam, 1, n, 0.15)


def shot_18(n, words):
    """The payoff: your car is shoved out to the street; in your spot sits baby Todd (messy hair, tank top, tiny
    cereal bowl) in a toy car under a RESERVED - BABY sign. You stare from the street. Cut to black."""
    from kit import Todd, black_cut, camera, car, key, parking_set, push_in
    parking_set(sign="RESERVED\nBABY")
    toy = car((0, 0.4, 0), color=(0.98, 0.6, 0.75))
    toy.scale = (0.38, 0.38, 0.38)
    baby = Todd((0, 0.45, 0.2), bowl=True)
    baby.root.scale = (0.45, 0.45, 0.45)
    baby.pose(1, SIT)
    baby.chew(1, n)
    you = _you((0.95, 0.35, 0), rot=-75)
    pa = _w(words, "parking", n // 2)
    for e in you.eyes:
        key(e, pa - 1, scale=1.0)
        key(e, pa + 3, scale=1.4)
    key(you.mouth, pa + 3, scale=(1.4, 1, 3.0))
    cam, tgt = camera((0.3, 0.3, 0.7), offset=(-0.6, -2.6, 0.45), lens=26)
    push_in(cam, 1, n, 0.15)
    black_cut(cam, n - 1)
