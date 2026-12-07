"""Episode 018: "Browser history". You die mid-wank with the history open, and it was cast to the family TV.
The user chose the "gay porn" reveal. The joke is getting CAUGHT, never being gay: no slurs, nothing shown.
Every screen is a pixel-mosaic censor block and you are fully clothed throughout.
Signature on line 3 (STYLE.md rule 10, no pause after it). Script: ep018_script.md
Render: --polish --fast (normal-speed Dan)."""

TITLE = "POV: you die with your browser history open"

DUMBASS_STING = "mi:/media/sounds/tacobellsound.mp3"      # the signature sting (same as kit.DUMBASS_STING)
SCRATCH = "mi:/media/sounds/record-scratch-clean.mp3"

SFX = {}

WORD_SFX = [
    ("wank", "mi:/media/sounds/flatline.mp3", 2.2, 0.3, "end", 1),
    ("porn", "mi:/media/sounds/vine-boom.mp3", 1.2, 0.45, "start", 2),
    ("dumbass", DUMBASS_STING, 1.2, 0.55, "start", 3),
    ("cast", "mi:/media/sounds/ding-sound-effect_1.mp3", 0.9, 0.4, "start", 4),
    ("dinner", SCRATCH, 0.6, 0.4, "end", 5),
    ("remote", "mi:/media/sounds/awkward-cricket-sound-effect_YK6dDJG.mp3", 1.2, 0.25, "end", 5),
    ("unplugs", "mi:/media/sounds/unplug.mp3", 0.8, 0.5, "start", 6),
    ("playing", "mi:/media/sounds/omg-bruh-oh-hell-nah.mp3", 1.6, 0.4, "end", 6),
    ("funeral", "mi:/media/sounds/funeral-march.mp3", 3.6, 0.22, "start", 7),
    ("search", "mi:/media/sounds/gasp_SJHmiqB.mp3", 1.2, 0.45, "start", 8),
    ("ghost", "mi:/media/sounds/ghostly-sound.mp3", 1.8, 0.4, "start", 9),
    ("changed", "mi:/media/sounds/windows-error-sound_9PcNR0C.mp3", 0.8, 0.4, "start", 10),
    ("password", SCRATCH, 0.6, 0.4, "start", 10),
    ("password", "mi:/media/sounds/oh-no-no-no-laugh.mp3", 2.4, 0.45, "end", 10),
]

LINES = [
    "Imagine dying while having a wank.",
    "It was gay porn.",
    "And you, being a certified dumbass,",
    "had it cast to the living room TV.",
    "Your whole family's at Sunday dinner. Nobody can find the fucking remote.",
    "Todd unplugs the TV. It keeps playing.",
    "At your funeral, the priest asks if anyone has a few words.",
    "Todd stands up and reads your entire fucking search history.",
    "Your ghost comes back to clear it.",
    "The Wi-Fi's down. Todd changed the fucking password.",
]

TAIL = 1.8                      # hold the freeze frame for the "oh no"

GUY = dict(shirt=(0.3, 0.5, 0.78), pants=(0.22, 0.32, 0.58))
DESK = (0.8, 2.95, 0.0)         # desk against the bedroom back wall, top at z 0.76
LAP = (0.8, 2.85, 0.76)
SEAT = (0.8, 2.15, 0.0)         # your chair, facing the desk (+Y)
SCREEN_C = (0.8, 3.0, 0.89)     # laptop screen centre (world)
WIN_X = 60.0                    # the window set (shot 10) is built far from the bedroom
SIT = {"hipR": (-88, 0, -4), "hipL": (-88, 0, 4), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
       "shoulderR": (-10, 6, 0), "shoulderL": (-10, -6, 0), "elbowR": (-30, 0, 0), "elbowL": (-30, 0, 0),
       "_pelvis_z": 0.62}
DEAD = dict(SIT, torso=(-10, 0, 0), head=(-30, 0, -80), shoulderR=(6, 8, 0), shoulderL=(6, -8, 0),
            elbowR=(-4, 0, 0), elbowL=(-4, 0, 0))
TYPE = dict(SIT, shoulderR=(-42, 0, -6), elbowR=(-58, 0, 0), shoulderL=(-10, -6, 0), elbowL=(-30, 0, 0),
            head=(14, 0, 0), torso=(6, 0, 0))
EAT_A = {"shoulderR": (-62, 0, -12), "elbowR": (-100, 0, 0)}
EAT_B = {"shoulderR": (-80, 0, -8), "elbowR": (-135, 0, 0), "head": (-6, 0, 0)}
FAMILY = {        # name: (shirt, pants, hair)
    "dad": ((0.35, 0.42, 0.3), (0.25, 0.22, 0.2), (0.25, 0.18, 0.12)),
    "grandma": ((0.62, 0.32, 0.48), (0.4, 0.35, 0.45), (0.88, 0.88, 0.9)),
    "sis": ((0.92, 0.62, 0.2), (0.2, 0.25, 0.45), (0.45, 0.25, 0.1)),
    "uncle": ((0.72, 0.2, 0.2), (0.2, 0.2, 0.25), (0.12, 0.1, 0.08)),
    "mom": ((0.42, 0.62, 0.85), (0.3, 0.3, 0.38), (0.5, 0.32, 0.15)),
}


def _hits(words, prefix, end=False):
    import re
    return [(w[2] if end and len(w) > 2 else w[1]) for w in words
            if re.sub(r"[^a-z0-9]", "", w[0].lower()).startswith(prefix)]


def _w(words, prefix, default, end=False, nth=0):
    h = _hits(words, prefix, end)
    return h[nth] if len(h) > nth else default


def _rz(deg):
    import math
    return math.radians(deg)


# ---------------------------------------------------------------- people
def _member(name, loc, rot=180, pose=None, black=False):
    """A family member (grandma gets glasses, dad a mustache). black=True dresses them for the funeral."""
    from kit import Person, mustache, torus
    import math
    shirt, pants, hair = FAMILY[name]
    if black:
        shirt, pants = (0.08, 0.08, 0.1), (0.08, 0.08, 0.1)
    p = Person(name, shirt=shirt, pants=pants, hair=hair, loc=loc, scale=0.78 if name == "sis" else 1.0)
    p.root.rotation_euler = (0, 0, _rz(rot))
    if name == "dad":
        mustache(p)
    if name == "grandma":
        for side in (-1, 1):
            torus(0.035, 0.006, (side * 0.062, -0.185, 0.15), (0.75, 0.6, 0.3), p.head, rot=(math.pi / 2, 0, 0))
    p.pose(1, pose or SIT)
    return p


def _shock(p, frame, amount=1.0):
    from kit import key
    p.brows_up(frame, 0.04 * amount)
    key(p.mouth, max(1, frame - 1), scale=(1, 1, 1))
    key(p.mouth, frame + 2, scale=(1.0, 1, 4.5 * amount))
    for e in p.eyes:
        key(e, max(1, frame - 1), scale=(1, 1, 1))
        key(e, frame + 2, scale=(1.35, 1.35, 1.35))


# ---------------------------------------------------------------- sets
def _screen(lap, seed=2):
    """The laptop screen: dark video player, a censor block, 'Incognito: OFF' on top."""
    from kit import censor, mat, screen_label, unique_emit_mat
    scr = lap["screen"]
    scr.data.materials[0] = unique_emit_mat((0.08, 0.08, 0.1), 1.0, "player")
    c = censor(scr, 0.25, 0.14, 9, 5, seed=seed, emit=0.9)
    c.location.z = -0.015
    t = screen_label(scr, "Incognito: OFF", z=0.078, size=0.014, color=(1, 0.35, 0.3))
    t.data.materials[0] = mat((1, 0.35, 0.3), emit=2.0)
    return c


def _bedroom(lamp=40.0, with_screen=True):
    """Your bedroom at night: desk with the laptop, lotion and tissues on it, chair. Returns the laptop dict."""
    import bpy
    import math
    from kit import _glow_light, bed, bedroom_set, chair, desk, laptop, lotion, reset_scene, tissue_box
    reset_scene(sky=(0.05, 0.06, 0.12), sky_strength=0.4, sun_energy=0.05)
    bedroom_set(night=True)
    bpy.data.objects["Lamp"].data.energy = lamp
    bpy.data.objects["Lamp"].location = (1.9, 1.4, 2.2)
    bed((-2.3, 2.2, 0))
    desk(DESK)
    chair(SEAT, rot_z=math.pi)
    lap = laptop(LAP)
    if with_screen:
        _screen(lap)
    lotion((0.3, 2.85, 0.76))
    tissue_box((1.3, 2.92, 0.76), rot_z=0.2)
    _glow_light("screen_glow", (0.8, 2.3, 1.25), (1.0, 0.86, 0.82), 5.0, radius=0.3)
    _glow_light("room_fill", (1.6, 0.6, 1.8), (0.85, 0.88, 1.0), 45.0, radius=1.0)
    return lap


def _you(pose, rot=180):
    from kit import Person
    p = Person("you", loc=SEAT, **GUY)
    p.root.rotation_euler = (0, 0, _rz(rot))
    p.pose(1, pose)
    return p


def _living(todd_sofa=True, mom_dig=True, seeds=(3, 4, 5)):
    """Sunday dinner: the family at the table facing a giant wall TV. Returns dict."""
    import math
    from kit import Todd, box, cyl, living_set, reset_scene, sofa, turkey
    reset_scene(sky=(0.85, 0.85, 0.9), sky_strength=0.5, sun_energy=0.4)
    living_set()
    from kit import big_tv
    tv = big_tv((0.4, 3.36, 1.75), seeds=seeds)
    cloth = (0.96, 0.95, 0.92)
    box((2.6, 0.9, 0.05), (0.4, 0.75, 0.765), cloth, bevel=0.01)
    box((2.62, 0.92, 0.2), (0.4, 0.75, 0.66), cloth, bevel=0.01)
    for x in (-0.8, 1.6):
        for y in (0.4, 1.1):
            box((0.06, 0.06, 0.6), (x, y, 0.3), (0.35, 0.22, 0.12), bevel=0.005)
    turkey((0.4, 0.8, 0.79), s=0.55, frozen=False)
    spots = {"dad": -0.55, "grandma": 0.05, "sis": 0.75, "uncle": 1.35}
    for x in spots.values():
        cyl(0.13, 0.015, (x, 0.48, 0.8), (1, 1, 1))
        cyl(0.035, 0.12, (x + 0.2, 0.55, 0.85), (0.8, 0.88, 0.95), rough=0.1)
    from kit import chair
    fam = {}
    for name, x in spots.items():
        chair((x, 0.02, 0), rot_z=math.pi)
        pose = dict(SIT, shoulderR=(-55, 0, -8), elbowR=(-55, 0, 0), shoulderL=(-38, 0, 8), elbowL=(-60, 0, 0),
                    head=(-6, 0, 0))
        p = _member(name, (x, 0.05, 0), pose=pose)
        cyl(0.008, 0.16, (0, -0.04, -0.02), (0.8, 0.8, 0.82), p.hand("R"), rot=(math.radians(70), 0, 0),
            metal=0.8, rough=0.3)                                                              # fork
        fam[name] = p
    sofa((-2.6, 1.4, 0), color=(0.35, 0.45, 0.4), rot_z=math.pi / 2)
    out = dict(tv=tv, fam=fam)
    if todd_sofa:
        t = Todd(loc=(-2.45, 2.0, 0), rot_z=math.pi / 2)
        t.pose(1, dict(SIT, _pelvis_z=0.68, **EAT_A))
        out["todd"] = t
    if mom_dig:
        m = _member("mom", (-1.72, 0.85, 0), rot=-90, pose=DIG_A)
        out["mom"] = m
    return out


DIG_A = {"torso": (62, 0, 0), "shoulderR": (-100, 0, 0), "shoulderL": (-70, 0, 0), "elbowR": (-15, 0, 0),
         "elbowL": (-40, 0, 0), "hipR": (0, 0, -4), "hipL": (0, 0, 4), "head": (-30, 0, 0), "_pelvis_z": 0.95}
DIG_B = dict(DIG_A, shoulderR=(-70, 0, 0), elbowR=(-40, 0, 0), shoulderL=(-100, 0, 0), elbowL=(-15, 0, 0),
             torso=(66, 0, 8))


def _church():
    """Your funeral. Family in the front pews, Todd in the front-left pew with his cereal. Returns dict."""
    import math
    from kit import Person, Priest, Todd, corpse, tear_run
    d = __import__("kit").church_set()
    body = corpse((0.88, 4.6, 1.1), scale=0.92, **GUY)
    fam = {}
    for name, (x, y) in {"dad": (1.2, 2.68), "grandma": (1.8, 2.68), "sis": (2.4, 2.68), "mom": (-1.55, 2.68),
                         "uncle": (1.5, 1.58)}.items():
        fam[name] = _member(name, (x, y, 0), black=True,
                            pose=dict(SIT, shoulderR=(-30, 0, -8), elbowR=(-50, 0, 0), shoulderL=(-30, 0, 8),
                                      elbowL=(-50, 0, 0)))
    m = fam["mom"]
    m.pose(1, dict(SIT, shoulderR=(-120, 0, -15), elbowR=(-120, 0, 0)))                     # hanky to her eye
    tear_run(m.head, 1, 400, side=-1, period=12)
    tear_run(m.head, 5, 400, side=1, period=14)
    mourners = [(-2.4, 1.58), (-1.3, 1.58), (2.5, 1.58), (-1.8, 0.48), (1.2, 0.48), (2.3, 0.48), (-2.2, -0.62),
                (1.7, -0.62), (-1.1, -0.62)]
    crowd = []
    for k, (x, y) in enumerate(mourners):
        p = Person(f"mourner{k}", shirt=(0.08, 0.08, 0.1), pants=(0.08, 0.08, 0.1),
                   hair=[(0.1, 0.08, 0.06), (0.5, 0.35, 0.15), (0.8, 0.8, 0.82)][k % 3], loc=(x, y, 0))
        p.root.rotation_euler = (0, 0, math.pi)
        p.pose(1, dict(SIT, head=(10, 0, 0)))
        crowd.append(p)
    pr = Priest(loc=(1.75, 4.95, 0.3))
    pr.pose(1, {"shoulderR": (-40, 0, -10), "elbowR": (-50, 0, 0), "shoulderL": (-45, 0, 10), "elbowL": (-60, 0, 0)})
    t = Todd(loc=(-0.85, 2.68, 0), rot_z=math.pi)
    t.pose(1, dict(SIT, **EAT_A))
    return dict(set=d, body=body, fam=fam, crowd=crowd, priest=pr, todd=t)


def _eat(t, f0, f1, base, step=14):
    for k, f in enumerate(range(f0, f1, step)):
        t.pose(f, dict(base, **(EAT_B if k % 2 else EAT_A)))
    t.chew(f0, f1, rate=6)


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: you slumped dead in your desk chair, X-eyes, tongue out, the laptop glowing with a censor block."""
    from kit import camera, push_in, x_eyes
    _bedroom()
    you = _you(DEAD)
    x_eyes(you)
    cam, tgt = camera((0.72, 2.3, 1.12), offset=(1.2, -0.95, 0.5), lens=24)
    push_in(cam, 1, n, 0.2)


def shot_2(n, words):
    """Over your dead shoulder, a slow push into the laptop until the censor block fills the frame."""
    from kit import camera, key, shake, x_eyes
    _bedroom()
    you = _you(DEAD)
    x_eyes(you)
    cam, tgt = camera(SCREEN_C, offset=(0.45, -1.15, 0.56), lens=30)
    po = _w(words, "porn", n // 2)
    key(cam, 1, loc=(1.45, 1.8, 1.62))
    key(cam, po, loc=(0.92, 2.5, 1.06))
    key(cam, po + 3, loc=(0.82, 2.66, 0.95))
    key(cam, n, loc=(0.81, 2.69, 0.93))
    shake(cam, po + 3, po + 9, 0.006)


def shot_3(n, words):
    """SIGNATURE (flashback, alive): hand on the trackpad, then you turn and the camera snaps into your face."""
    from kit import cam_text, camera, dumb_face, dumbass_zoom, key, push_in
    _bedroom(lamp=60.0)
    you = _you(TYPE)
    da = _w(words, "dumbass", n - 30)
    yo = _w(words, "you", 8)
    key(you.head, 1, rot=(_rz(14), 0, 0))
    key(you.head, yo, rot=(_rz(14), 0, 0))
    key(you.head, yo + 6, rot=(_rz(0), 0, _rz(-58)))                       # looks at the camera
    you.pose(da - 1, dict(TYPE, head=(0, 0, -58)))
    you.pose(da + 2, dict(TYPE, head=(-6, 0, -64)))
    dumb_face(you, da)
    cam, tgt = camera((0.8, 2.15, 1.45), offset=(1.1, 0.62, 0.05), lens=28)
    push_in(cam, 1, da - 2, 0.1)
    cam_text(cam, "EARLIER...", (0, 0.36, -1.0), size=0.06, color=(1, 1, 1))
    dumbass_zoom(cam, tgt, you.head, da)


def shot_4(n, words):
    """Laptop close-up: a pop-up drops in, CASTING TO: LIVING ROOM TV, then a green Connected."""
    from kit import box, camera, hide_until, key, mat, push_in, screen_label
    lap = _bedroom()
    scr = lap["screen"]
    ca = _w(words, "cast", 10)
    tv = _w(words, "tv", n - 25)
    pop = box((0.21, 0.001, 0.1), (0, -0.0045, 0.0), (0.97, 0.97, 0.98), scr, bevel=0)
    pop.data.materials[0] = mat((0.97, 0.97, 0.98), emit=1.6)
    bar = box((0.21, 0.0009, 0.02), (0, -0.0052, 0.04), (0.2, 0.45, 0.9), scr, bevel=0)
    bar.data.materials[0] = mat((0.2, 0.45, 0.9), emit=1.6)
    t1 = screen_label(scr, "CASTING TO:", z=0.012, size=0.016, color=(0.15, 0.15, 0.2))
    t2 = screen_label(scr, "LIVING ROOM TV", z=-0.014, size=0.019, color=(0.1, 0.1, 0.15))
    for t in (t1, t2):
        t.location.y = -0.0058
    ok = box((0.1, 0.0009, 0.022), (0, -0.0055, -0.037), (0.2, 0.75, 0.3), scr, bevel=0)
    ok.data.materials[0] = mat((0.2, 0.75, 0.3), emit=2.0)
    okt = screen_label(scr, "CONNECTED", z=-0.037, size=0.012, color=(1, 1, 1))
    okt.location.y = -0.0065
    root = [pop, bar, t1, t2]
    for o in root:
        key(o, 1, scale=0.001)
        key(o, ca - 1, scale=0.001)
        key(o, ca + 3, scale=1.12)
        key(o, ca + 6, scale=1.0)
    for o in (ok, okt):
        hide_until(o, tv)
        key(o, tv, scale=1.25)
        key(o, tv + 4, scale=1.0)
    cam, tgt = camera(SCREEN_C, offset=(0.0, -0.5, 0.04), lens=34)
    push_in(cam, 1, n, 0.15)


def shot_5(n, words):
    """Reverse angle from the TV: the whole family frozen mid-bite, lit by the screen. Cut on "Nobody": wide from
    behind, the giant censored TV, mom digging through the couch while Todd eats cereal on it."""
    import math
    from kit import box, camera, cut, fly, key, playing
    d = _living()
    playing(d["tv"]["blocks"], 1, n)
    di = _w(words, "dinner", 40, end=True)
    nb = _w(words, "nobody", di + 5)
    fk = _w(words, "fucking", nb + 30)
    for k, p in enumerate(d["fam"].values()):
        _shock(p, 6 + k * 3)
    m, t = d["mom"], d["todd"]
    for k, f in enumerate(range(nb, n, 7)):
        m.pose(f, DIG_B if k % 2 else DIG_A)
    _eat(t, 1, n, dict(SIT, _pelvis_z=0.68))
    cush = box((0.5, 0.45, 0.15), (-2.45, 0.9, 0.6), (0.3, 0.4, 0.36), bevel=0.06)
    fly(cush, fk, fk + 14, (-2.45, 0.9, 0.6), (-0.9, -0.2, 0.3), arc=1.0, spin=(300, 0, 200))
    cam, tgt = camera((0.4, 0.1, 1.12), offset=(0.0, 2.75, 0.3), lens=26)
    key(cam, 1, loc=(0.4, 2.85, 1.42))
    key(cam, nb - 1, loc=(0.4, 2.65, 1.38))
    cut(cam, tgt, nb, (-1.9, -1.7, 1.95), (-1.2, 2.0, 1.2), lens=22)
    key(cam, n, loc=(-1.8, -1.45, 1.9))
    _ = math


def shot_6(n, words):
    """Todd unplugs the TV and turns round holding the plug up. The TV keeps playing. Todd looks at it, chews."""
    import math
    from kit import box, camera, cyl, hide_until, key, playing, push_in, wall_plug, Todd
    d = _living(todd_sofa=False, mom_dig=False)
    playing(d["tv"]["blocks"], 1, n)
    for p in d["fam"].values():
        _shock(p, 2)
    box((0.08, 0.012, 0.12), (2.1, 3.395, 0.3), (0.95, 0.95, 0.93), bevel=0.005)          # socket
    cord = (0.1, 0.1, 0.1)
    cyl(0.012, 0.95, (1.5, 3.38, 0.475), cord)
    cyl(0.012, 0.6, (1.8, 3.38, 0.012), cord, rot=(0, math.pi / 2, 0))
    cyl(0.012, 0.3, (2.1, 3.36, 0.15), cord)
    plug_in = wall_plug((2.1, 3.34, 0.3))
    un = _w(words, "unplugs", 12)
    ke = _w(words, "keeps", un + 30)
    pl = _w(words, "playing", ke + 8, end=True)
    t = Todd(loc=(2.05, 2.92, 0), rot_z=math.pi)
    t.pose(1, "stand")
    reach = {"torso": (55, 0, 0), "shoulderR": (-75, 0, 0), "elbowR": (-10, 0, 0), "hipR": (-15, 0, 0),
             "hipL": (-15, 0, 0), "kneeR": (25, 0, 0), "kneeL": (25, 0, 0), "head": (-20, 0, 0), "_pelvis_z": 0.85}
    t.pose(max(2, un - 8), reach)
    t.pose(un + 1, reach)
    hide_until(plug_in, un + 2, show=False)
    hp = wall_plug((0, -0.02, -0.07), parent=t.hand("R"))
    hide_until(hp, un + 2)
    t.pose(un + 6, {"shoulderR": (-165, 0, 0), "elbowR": (-10, 0, 0), "head": (-8, 0, 0)},
           root_loc=(2.05, 2.92, 0), root_rot=(0, 0, 180))
    t.pose(un + 14, {"shoulderR": (-165, 0, 0), "elbowR": (-10, 0, 0), "head": (-8, 0, 0)},
           root_loc=(2.05, 2.92, 0), root_rot=(0, 0, 0))                                  # turns to show us
    t.pose(ke, {"shoulderR": (-150, 0, 0), "elbowR": (-20, 0, 0)})
    key(t.head, ke, rot=(0, 0, 0))
    key(t.head, ke + 6, rot=(0, 0, _rz(-65)))                                             # looks at the TV
    key(t.head, pl, rot=(0, 0, _rz(-65)))
    key(t.head, pl + 6, rot=(_rz(4), 0, 0))                                               # back to us, blank
    t.chew(un + 14, n, rate=6)
    t.brows_up(pl, 0.0)
    cam, tgt = camera((1.25, 3.0, 1.3), offset=(-0.8, -4.6, 0.45), lens=24)
    push_in(cam, 1, n, 0.12)


def shot_7(n, words):
    """The funeral: you in the open coffin, the priest at the podium. Todd in the front pew, eating cereal."""
    from kit import camera, key, push_in
    d = _church()
    pr = d["priest"]
    fu = _w(words, "funeral", 2)
    fw = _w(words, "few", n - 25)
    pr.talk(fu + 4, fw + 18, rate=4)
    key(pr.head, 1, rot=(0, 0, 0))
    key(pr.head, fw - 2, rot=(0, 0, 0))
    key(pr.head, fw + 6, rot=(_rz(-4), 0, _rz(25)))
    key(pr.head, fw + 18, rot=(_rz(-4), 0, _rz(-25)))
    _eat(d["todd"], 1, n, SIT)
    cam, tgt = camera((0.6, 4.4, 1.35), offset=(-0.3, -5.4, 0.75), lens=28)
    push_in(cam, 1, n, 0.18)


READ = {"shoulderR": (-62, 0, -18), "elbowR": (-48, 0, 0), "shoulderL": (-62, 0, 18), "elbowL": (-48, 0, 0),
        "head": (14, 0, 0)}


def shot_8(n, words):
    """Todd stands up in the pew. Cut: at the head of the aisle he reads a scroll (your history). Cut: from behind
    him, the scroll rolls all the way down the aisle while the whole church gasps. Grandma faints."""
    import math
    from kit import Todd, camera, cut, floor_scroll, hide_until, key, scroll_sheet, world_pos
    d = _church()
    st = _w(words, "stands", 6)
    rd = _w(words, "reads", st + 24)
    fk = _w(words, "fucking", rd + 30)
    se = _w(words, "search", fk + 10)
    t1 = d["todd"]
    _eat(t1, 1, st, SIT)
    t1.pose(st + 7, "stand", pelvis_z=0.95)
    hide_until(t1.root, rd, show=False)
    t2 = Todd(loc=(0, 3.45, 0), rot_z=0.0, bowl=False)
    t2.pose(1, READ)
    t2.talk(rd, n - 6, rate=4)
    hide_until(t2.root, rd)
    hr, hl = world_pos(t2.hand("R"), rd), world_pos(t2.hand("L"), rd)
    mid = (hr + hl) / 2
    sheet_len = mid.z - 0.05
    scroll_sheet(None, (mid.x, mid.y - 0.07, mid.z + 0.02), length=sheet_len,
                 lines=("SEARCH HISTORY:", "how to clear history", "does incognito work",
                        "how to stop casting", "how to stop casting", "HOW TO STOP CASTING", "FAST"))
    fs, roll = floor_scroll((0, mid.y - 0.07, 0), length=5.8)
    roll.parent = None
    y0 = mid.y - 0.07
    key(fs, 1, scale=(1, 0.01, 1))
    key(fs, fk, scale=(1, 0.01, 1))
    key(fs, fk + 26, scale=(1, 1.0, 1))
    key(roll, 1, loc=(0, y0, 0.05))
    key(roll, fk, loc=(0, y0, 0.05))
    key(roll, fk + 26, loc=(0, y0 - 5.8, 0.05), rot=(0, math.radians(90), 0))
    roll.rotation_euler = (0, math.pi / 2, 0)
    for k, p in enumerate(list(d["fam"].values()) + d["crowd"]):
        _shock(p, se + (k % 4))
    g = d["fam"]["grandma"]
    g.pose(se + 4, dict(SIT, torso=(-4, 0, 0)))
    g.pose(se + 14, dict(SIT, torso=(-30, 0, 12), head=(-35, 0, 0), shoulderR=(10, 40, 0), shoulderL=(10, -40, 0)))
    for e in g.eyes:
        key(e, se + 13, scale=(1, 1, 1))
        key(e, se + 15, scale=(1, 1, 0.1))
    m = d["fam"]["mom"]
    m.pose(se + 3, dict(SIT, shoulderR=(-150, 0, -30), elbowR=(-110, 0, 0), shoulderL=(-150, 0, 30),
                        elbowL=(-110, 0, 0)))
    pr = d["priest"]
    _shock(pr, se)
    cam, tgt = camera((-0.85, 2.68, 1.2), offset=(0.3, 1.35, 0.35), lens=28)
    key(cam, rd - 1, loc=(-0.6, 4.0, 1.75))
    cut(cam, tgt, rd, (0.0, 2.15, 1.42), (0.0, 3.2, 1.3), lens=30)
    key(cam, fk - 1, loc=(0.0, 2.35, 1.4))
    cut(cam, tgt, fk, (0.9, 4.4, 2.45), (0.0, 0.8, 0.7), lens=22)
    key(cam, n, loc=(0.8, 4.3, 2.35))


def shot_9(n, words):
    """Your translucent ghost floats in past the bed to the laptop (still playing) and reaches for it."""
    import math
    from kit import camera, ghostify, key, Person, push_in
    _bedroom(lamp=30.0)
    g = Person("ghost", loc=(-2.0, 1.6, 0.1), **GUY)
    ghostify(g)
    gh = _w(words, "ghost", 4)
    cl = _w(words, "clear", n - 20)
    arms = {"shoulderR": (-80, 0, -6), "elbowR": (-10, 0, 0), "shoulderL": (-80, 0, 6), "elbowL": (-10, 0, 0),
            "head": (-4, 0, 0)}
    g.pose(1, arms)
    key(g.root, 1, loc=(-2.1, 1.5, 0.12), rot=(0, 0, _rz(90)))
    key(g.root, gh + 6, loc=(-1.2, 1.65, 0.18), rot=(0, 0, _rz(90)))
    key(g.root, cl - 4, loc=(0.4, 2.0, 0.12), rot=(0, 0, _rz(150)))
    key(g.root, cl + 4, loc=(0.78, 2.12, 0.1), rot=(0, 0, _rz(180)))
    g.pose(cl + 4, dict(arms, shoulderR=(-70, 0, -6), head=(14, 0, 0)))
    for k, f in enumerate(range(1, n, 12)):
        key(g.pelvis, f, loc=(0, 0, 0.95 + (0.05 if k % 2 else -0.03)))
    cam, tgt = camera((0.0, 2.0, 1.25), offset=(2.2, -2.9, 0.55), lens=24)
    push_in(cam, 1, n, 0.12)
    _ = math


def shot_10(n, words):
    """Laptop: No internet, the password field, WRONG PASSWORD in red. Cut on "password": Todd outside your
    window holding the router, waving it, grinning. Freeze frame."""
    import math
    from kit import Todd, _glow_light, blink, box, camera, cut, ghost_mat, hide_until, key, mat, router, \
        screen_label, unique_emit_mat, window_wall
    lap = _bedroom(with_screen=False)
    scr = lap["screen"]
    scr.data.materials[0] = unique_emit_mat((0.93, 0.95, 0.98), 1.4, "wifi_screen")
    wi = _w(words, "wifis", 4)
    ch = _w(words, "changed", 60)
    pw = _w(words, "password", 86)
    t = screen_label(scr, "Wi-Fi: No internet", z=0.07, size=0.017, color=(0.85, 0.15, 0.15))
    t.data.materials[0] = mat((0.85, 0.15, 0.15), emit=1.5)
    screen_label(scr, "Enter network password:", z=0.03, size=0.014, color=(0.15, 0.15, 0.2))
    box((0.2, 0.0009, 0.028), (0, -0.0018, 0.0), (1, 1, 1), scr, bevel=0)
    box((0.204, 0.0007, 0.032), (0, -0.0012, 0.0), (0.4, 0.4, 0.45), scr, bevel=0)
    prev = None
    for k in range(1, 9):
        dots = screen_label(scr, "•" * k, x=-0.09 + 0.0, z=-0.001, size=0.02, color=(0.1, 0.1, 0.12))
        dots.data.align_x = "LEFT"
        dots.location = (-0.092, -0.003, -0.006)
        f = wi + 10 + k * 4
        hide_until(dots, f)
        if prev is not None:
            hide_until(prev, f, show=False)
        prev = dots
    bad = box((0.2, 0.0008, 0.03), (0, -0.0035, -0.045), (0.9, 0.12, 0.12), scr, bevel=0)
    bad.data.materials[0] = mat((0.9, 0.12, 0.12), emit=2.0)
    bt = screen_label(scr, "WRONG PASSWORD", z=-0.045, size=0.016, color=(1, 1, 1))
    bt.location.y = -0.0045
    bt.data.materials[0] = mat((1, 1, 1), emit=2.0)
    for o in (bad, bt):
        hide_until(o, ch)
    base = lap["root"].location.copy()
    for k, f in enumerate(range(ch, ch + 10, 2)):                                          # the screen shudders
        key(lap["lid"], f, rot=(math.radians(-15 + (2 if k % 2 else -2)), 0, 0))
    key(lap["lid"], ch + 10, rot=(math.radians(-15), 0, 0))
    gm = ghost_mat(0.45)
    for side in (-1, 1):                                                                   # ghost hands typing
        h = box((0.06, 0.1, 0.03), (base.x + side * 0.07, base.y - 0.08, base.z + 0.05), (0.7, 0.85, 1.0),
                bevel=0.015)
        h.data.materials[0] = gm
        for k, f in enumerate(range(wi + 8, ch, 4)):
            key(h, f, loc=(base.x + side * 0.07, base.y - 0.08, base.z + (0.035 if (k + side) % 2 else 0.06)))
    # ---- the window (built far away from the bedroom)
    from kit import box as _b
    _b((8, 4, 0.1), (WIN_X, 1.5, -0.05), (0.55, 0.4, 0.28), bevel=0)
    window_wall((WIN_X, 3.0, 0))
    td = Todd(loc=(WIN_X - 0.1, 3.75, 0), rot_z=0.0)
    r, led = router((0, 0, 0))
    r.parent = td.hand("R")
    r.location = (0, -0.06, -0.04)
    r.rotation_euler = (math.radians(90), 0, 0)
    blink(led, 1, n, period=8)
    wave_a = {"shoulderR": (-115, 0, 30), "elbowR": (-55, 0, 0), "head": (0, 0, 6)}
    wave_b = {"shoulderR": (-115, 0, -5), "elbowR": (-35, 0, 0), "head": (0, 0, -6)}
    td.pose(1, wave_a)
    for k, f in enumerate(range(pw, pw + 40, 7)):
        td.pose(f, wave_b if k % 2 else wave_a)
    key(td.mouth, pw, scale=(1.6, 1, 3.0))                                                 # big grin
    td.brows_up(pw, 0.03)
    _glow_light("win_fill", (WIN_X + 0.3, 2.4, 1.9), (1.0, 0.92, 0.85), 160.0, radius=0.6)
    _glow_light("win_back", (WIN_X - 0.8, 4.4, 2.4), (0.5, 0.6, 1.0), 60.0, radius=1.0)
    cam, tgt = camera(SCREEN_C, offset=(0.02, -0.5, 0.06), lens=34)
    key(cam, pw - 1, loc=(0.81, 2.56, 0.94))
    cut(cam, tgt, pw, (WIN_X, 0.75, 1.45), (WIN_X, 3.6, 1.45), lens=28)
    key(cam, pw + 30, loc=(WIN_X, 1.05, 1.45))                                             # creep in, then freeze
