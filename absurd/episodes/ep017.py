"""Episode 017: "The cow's date". Todd pulls a condom over a cow's HEAD before her date with the neighbor's bull.
Cartoon-safe: the pink sleeve only ever goes on heads; the romance is cow + bull (dinner, proposal, wedding).
Signature on line 4 (STYLE.md rule 10, no pause after it). Script: ep017_script.md
Render: --polish --fast (normal-speed Dan)."""

TITLE = "POV: you walk into the bathroom at the wrong time"

DUMBASS_STING = "mi:/media/sounds/tacobellsound.mp3"      # the signature sting (same as kit.DUMBASS_STING)
SCRATCH = "mi:/media/sounds/record-scratch-clean.mp3"

SFX = {}

WORD_SFX = [
    ("cow", "mi:/media/sounds/cow-moo.mp3", 1.6, 0.45, "end", 1),
    ("head", "mi:/media/sounds/stretching-rubber.mp3", 1.0, 0.45, "start", 2),
    ("shes", "mi:/media/sounds/door-bell-sound-effect.mp3", 1.2, 0.35, "start", 3),
    ("bull", "mi:/media/sounds/love-impact.mp3", 1.5, 0.4, "end", 3),
    ("dumbass", DUMBASS_STING, 1.2, 0.55, "start", 4),
    ("todd", SCRATCH, 0.6, 0.4, "start", 5),
    ("yes", "mi:/media/sounds/studio-audience-awwww-sound-fx.mp3", 1.8, 0.4, "end", 6),
    ("wedding", "mi:/media/sounds/wedding-march.mp3", 3.2, 0.28, "start", 7),
    ("objects", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.4, "start", 7),
    ("calf", "mi:/media/sounds/moo_kCyigI8.mp3", 1.2, 0.45, "end", 8),
    ("confused", "mi:/media/sounds/huh-cat-meme.mp3", 1.2, 0.45, "end", 9),
    ("hat", SCRATCH, 0.6, 0.4, "start", 10),
    ("hat", "mi:/media/sounds/oh-no-no-no-laugh.mp3", 2.4, 0.45, "end", 10),
]

LINES = [
    "You walk into the bathroom, and Todd is putting a condom on a cow.",
    "Over its fucking head.",
    "She's got a date with the neighbor's bull.",
    "And you, being a certified dumbass,",
    "drive them to dinner. Todd sits between them the whole fucking night.",
    "The bull proposes. Todd says no. The cow says yes.",
    "At the wedding, Todd objects. The pigeon marries them anyway.",
    "Nine months later, she has a calf.",
    "Todd's confused. The condom was on her head the whole time.",
    "And the calf comes out wearing it like a fucking hat.",
]

TAIL = 1.8                      # hold the freeze frame for the "oh no"

GUY = dict(shirt=(0.3, 0.5, 0.78), pants=(0.22, 0.32, 0.58))
COW_TUB = (-0.35, 0.75, 0.12)   # the cow standing IN the tub (legs hidden by the tub walls), facing -X
TODD_BACK = (-1.2, 1.6, 0)      # Todd behind the tub, facing us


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


# ---------------------------------------------------------------- sets
def _bathroom(n, sleeve=True, calf=False):
    from kit import Cow, big_bathroom, sheath
    big_bathroom()
    cow = Cow(COW_TUB, rot_z=_rz(-90), name="cow")
    cow.auto_blink(n)
    cow.wag(1, n, rate=10)
    sh = sheath(cow.head, (0, 0.1, 0.0)) if sleeve else None
    c = Cow((-0.75, -0.15, 0), rot_z=_rz(-90), kind="calf", name="calf") if calf else None
    return cow, sh, c


def _todd(loc, rot, n, pose=None):
    from kit import Todd
    t = Todd(loc=loc, rot_z=_rz(rot))
    t.pose(1, pose or "stand")
    t.chew(1, n, rate=6)
    return t


def _front_yard():
    from kit import ground, house, reset_scene, tree
    reset_scene()
    ground()
    house((0, 5, 0), w=7, d=5, h=3, wall=(0.85, 0.82, 0.7))
    box_drive()
    tree((-4.5, 1.5, 0), 1.0)
    tree((5.5, 3.0, 0), 0.9)


def box_drive():
    from kit import box
    box((3.0, 9.0, 0.03), (2.6, -1.0, 0.015), (0.5, 0.5, 0.52), bevel=0)
    box((1.2, 2.6, 0.03), (0.0, 1.2, 0.016), (0.62, 0.6, 0.58), bevel=0)


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: a cow standing in your bathtub; Todd, bowl level, stretches a giant pink condom over her head."""
    from kit import camera, key, push_in
    cow, sh, _ = _bathroom(n)
    co = _w(words, "condom", 90)
    key(sh, 1, loc=(0, -0.42, 0.0))
    key(sh, co, loc=(0, 0.1, 0.0))
    for k, f in enumerate(range(1, co, 10)):                       # the sleeve fights back
        key(sh, f, scale=(1.0, 1.0, 1.0) if k % 2 else (1.08, 0.92, 1.08))
    key(sh, co + 4, scale=(1, 1, 1))
    reach = {"shoulderR": (-75, 0, 0), "elbowR": (-15, 0, 0), "torso": (12, 0, 0), "head": (-6, 0, 0)}
    tug = dict(reach, shoulderR=(-96, 0, 0), elbowR=(-30, 0, 0), torso=(0, 0, 0))
    t = _todd(TODD_BACK, 0, n, pose=reach)
    for k, f in enumerate(range(1, co, 10)):
        t.pose(f, reach if k % 2 else tug)
    t.pose(co + 6, "stand")
    cam, tgt = camera((-0.6, 1.0, 1.25), offset=(0.95, -2.5, 0.45), lens=20)
    push_in(cam, 1, n, 0.12)


def shot_2(n, words):
    """Close on the cow's face inside the pink sleeve, blinking. The nub wobbles."""
    from kit import camera, key, push_in
    cow, sh, _ = _bathroom(n)
    for f in range(1, n, 8):
        key(sh, f, scale=(1, 1, 1))
        key(sh, f + 4, scale=(1.04, 0.97, 1.04))
    he = _w(words, "head", 46)
    cow.blink(he + 2)
    for e in cow.eyes:                                             # eyes slide to the camera on "head"
        x = e.location.x
        key(e, he - 1, loc=(x, -0.315, 0.105))
        key(e, he + 2, loc=(x * 0.75, -0.32, 0.1))
    t = _todd(TODD_BACK, 0, n)
    del t
    cam, tgt = camera((-1.3, 0.75, 1.3), offset=(-0.95, -0.75, 0.08), lens=28)
    push_in(cam, 1, n, 0.12)


def shot_3(n, words):
    """The front door: the neighbor's bull in a bow tie, a rose in his mouth. He looks over at us on "bull"."""
    import math
    from kit import Cow, camera, key, push_in, rose
    _front_yard()
    b = Cow((0.15, 1.35, 0), rot_z=math.pi, kind="bull", name="bull")
    rose(b.head, (-0.16, -0.45, -0.16))
    b.auto_blink(n, seed=7)
    b.wag(1, n, rate=7)
    bu = _w(words, "bull", 52)
    key(b.head, bu - 4, rot=(0, 0, 0))
    key(b.head, bu + 2, rot=(0, 0, _rz(-55)))                       # looks back at the camera
    for e in b.eyes:
        x = e.location.x
        key(e, bu + 2, scale=(1, 1, 1))
        key(e, bu + 5, scale=(1.3, 1.3, 1.3))
    cam, tgt = camera((0.15, 1.2, 1.25), offset=(2.3, -2.1, 0.3), lens=26)
    push_in(cam, 1, n, 0.15)


def shot_4(n, words):
    """SIGNATURE: you in the driveway with the car keys, the cow (sleeve on) and the bull waiting. Snap zoom."""
    import math
    from kit import Cow, Person, box, camera, car, dumb_face, dumbass_zoom, key, push_in, sheath
    _front_yard()
    car((2.6, -0.6, 0), rot_z=0.0, color=(0.2, 0.45, 0.75))
    cow = Cow((-0.9, 0.6, 0), rot_z=_rz(-15), name="cow")
    sheath(cow.head, (0, 0.1, 0.0))
    bull = Cow((-2.4, 0.4, 0), rot_z=_rz(15), kind="bull", name="bull")
    cow.auto_blink(n)
    bull.auto_blink(n, seed=9)
    you = Person("you", loc=(1.1, -0.9, 0), **GUY)
    box((0.05, 0.02, 0.09), (0, -0.02, -0.08), (0.75, 0.75, 0.78), you.hand("R"), bevel=0.01, metal=0.8)  # keys
    yo, da = _w(words, "you", 12), _w(words, "dumbass", n - 28)
    up = {"shoulderR": (-150, 0, -15), "elbowR": (-40, 0, 0), "head": (-4, 0, 0)}
    you.pose(1, "stand")
    you.pose(yo, "stand")
    you.pose(yo + 6, up)
    you.pose(da + 2, dict(up, head=(-8, 0, 6)))
    key(you.root, yo, rot=(0, 0, _rz(90)))
    key(you.root, yo + 6, rot=(0, 0, _rz(0)))
    dumb_face(you, da)
    cam, tgt = camera((0.9, -0.9, 1.6), offset=(-0.5, -2.7, 0.0), lens=28)
    push_in(cam, 1, da - 2, 0.1)
    dumbass_zoom(cam, tgt, you.head, da)
    del math


def shot_5(n, words):
    """Candlelit restaurant: cow and bull across a tiny table, Todd wedged in a chair between them with cereal."""
    from kit import Cow, POSES, camera, chair, dining_table, key, push_in, restaurant_set, sheath
    restaurant_set()
    dining_table((0, 0.2, 0))
    cow = Cow((-1.05, 0.25, 0), rot_z=_rz(90), name="cow")
    sheath(cow.head, (0, 0.1, 0.0))
    bull = Cow((1.12, 0.25, 0), rot_z=_rz(-90), kind="bull", name="bull")
    cow.auto_blink(n)
    bull.auto_blink(n, seed=4)
    chair((0, 0.62, 0), rot_z=0.0)
    t = _todd((0, 0.66, 0), 0, n, pose=dict(POSES["sit"], _pelvis_z=0.62))
    td = _w(words, "todd", 39)
    for k, f in enumerate(range(td, n, 12)):                       # looks from one to the other
        key(t.head, f, rot=(0, 0, _rz(30 if k % 2 else -30)))
    for c in (cow, bull):
        key(c.head, 1, rot=(0, 0, 0))
        key(c.head, td + 4, rot=(_rz(20), 0, 0))                    # heads droop
    cam, tgt = camera((0, 0.35, 1.25), offset=(0.0, -3.3, 0.35), lens=18)
    push_in(cam, 1, td, 0.05)
    key(cam, n, loc=cam.location.lerp(tgt.location, 0.3))


def shot_6(n, words):
    """The bull on his front knees with a ring box. Todd shakes his head NO. The cow nods. YES!"""
    import math
    from kit import Cow, POSES, camera, chair, dining_table, float_text, key, push_in, restaurant_set, ring_box, sheath
    restaurant_set()
    dining_table((0, 1.0, 0))
    bull = Cow((-0.8, -0.35, 0), kind="bull", name="bull")
    bull.root.rotation_euler = (_rz(8), 0, _rz(90))
    bull.root.location.z = -0.06
    for tg in ("FR", "FL"):
        bull.legs[tg].rotation_euler = (_rz(85), 0, 0)
    ring_box(bull.head, (0, -0.5, -0.2), s=2.0)
    cow = Cow((1.0, -0.35, 0), rot_z=_rz(-90), name="cow")
    sheath(cow.head, (0, 0.1, 0.0))
    bull.auto_blink(n, seed=3)
    cow.auto_blink(n)
    chair((0, 1.45, 0))
    cross = dict(POSES["sit"], shoulderR=(-60, 0, 40), elbowR=(-100, 0, 0), _pelvis_z=0.62)
    t = _todd((0, 1.5, 0), 0, n, pose=cross)
    no, ye = _w(words, "no", 68), _w(words, "yes", 112)
    for k, f in enumerate(range(no, no + 20, 4)):
        key(t.head, f, rot=(0, 0, _rz(25 if k % 2 else -25)))
    key(t.head, no + 22, rot=(0, 0, 0))
    cow.nod(ye - 2, ye + 18, rate=6, amt=20)
    float_text("YES!", (0.55, -0.6, 2.05), ye, n + 8, color=(1.0, 0.45, 0.65), size=0.28, rise=0.25, drift=0.0)
    cam, tgt = camera((-0.2, -0.2, 0.95), offset=(1.9, -2.6, 0.4), lens=20)
    push_in(cam, 1, n, 0.12)
    del math


def shot_7(n, words):
    """The wedding: cow in a veil, bull in a top hat, the pigeon officiating in a tux. Todd stands up to object."""
    import math
    from kit import Cow, box, camera, key, pigeon, push_in, sheath, top_hat, tux_on_pigeon, veil, wedding_set
    wedding_set()
    box((0.5, 0.4, 0.95), (0, 6.05, 0.475), (0.55, 0.38, 0.24), bevel=0.02)                     # podium
    pg, neck = pigeon((0, 6.0, 0.95), s=1.4, rot_z=0.0)
    tux_on_pigeon(pg)
    cow = Cow((-0.8, 5.05, 0), rot_z=_rz(-20), name="cow")
    sheath(cow.head, (0, 0.1, 0.0))
    veil(cow.head, (0, 0.12, 0.3))
    bull = Cow((0.85, 5.05, 0), rot_z=_rz(20), kind="bull", name="bull")
    top_hat(bull.head, (0, -0.02, 0.22))
    cow.auto_blink(n)
    bull.auto_blink(n, seed=2)
    ob, ma = _w(words, "objects", 43), _w(words, "marries", 93)
    t = _todd((1.0, 3.3, 0), -35, n)
    obj = {"shoulderR": (-170, 0, -10), "elbowR": (-5, 0, 0), "head": (-10, 0, 0)}
    t.pose(ob - 4, "stand")
    t.pose(ob, obj)
    t.pose(n, obj)
    t.brows_up(ob, 0.03)
    for f in range(ma, n, 8):                                       # the pigeon bobs through the vows anyway
        key(neck, f, rot=(0, 0, 0))
        key(neck, f + 4, rot=(_rz(35), 0, 0))
    key(pg, ob, rot=(0, 0, 0))
    key(pg, ob + 4, rot=(0, 0, _rz(30)))                           # side-eye at Todd
    key(pg, ma - 2, rot=(0, 0, _rz(30)))
    key(pg, ma + 2, rot=(0, 0, 0))
    cam, tgt = camera((0.3, 4.4, 1.2), offset=(-0.75, -5.4, 0.55), lens=22)
    push_in(cam, 1, n, 0.1)
    del math


def shot_8(n, words):
    """Back in the bathroom: the cow in the tub, a calf hops into view. Todd's jaw drops."""
    from kit import camera, hide_until, key, push_in
    cow, sh, calf = _bathroom(n, calf=True)
    ca = _w(words, "calf", 57)
    hide_until(calf.root, ca)
    key(calf.root, ca, loc=(-0.75, -0.15, 0.25))
    key(calf.root, ca + 5, loc=(-0.75, -0.15, 0.0))
    calf.auto_blink(n, seed=11)
    t = _todd(TODD_BACK, 0, n)
    key(t.mouth, ca + 2, scale=(1, 1, 1))
    key(t.mouth, ca + 5, scale=(0.9, 1, 5.0))
    t.brows_up(ca + 3, 0.04)
    cam, tgt = camera((-0.7, 0.6, 1.05), offset=(0.85, -2.5, 0.5), lens=20)
    push_in(cam, 1, n, 0.12)


def shot_9(n, words):
    """Todd holds up the pink sleeve, question marks float up, he turns it round to check the other end."""
    from kit import camera, float_text, key, push_in, sheath
    cow, _, calf = _bathroom(n, sleeve=False, calf=True)
    hold = {"shoulderR": (-70, 0, 0), "elbowR": (-85, 0, 0), "head": (6, 0, 0)}
    t = _todd((-0.5, -0.35, 0), 0, n, pose=hold)
    sh = sheath(t.hand("R"), (0, -0.02, -0.06), rot=(0, 0, _rz(90)), r=0.13, length=0.3, alpha=0.7)
    co, he = _w(words, "confused", 16), _w(words, "head", 81)
    t.brows_up(co, 0.03, tilt=0.45)
    key(t.head, co - 2, rot=(0, 0, 0))
    key(t.head, co + 4, rot=(0, _rz(14), 0))
    key(sh, he - 3, rot=(0, 0, _rz(90)))
    key(sh, he + 6, rot=(0, 0, _rz(-90)))                           # checks the other end
    hp = (-0.5, -0.5, 1.95)
    float_text("?", (hp[0] + 0.22, hp[1], hp[2]), co, co + 40, color=(1, 0.85, 0.2), size=0.17, rise=0.3)
    float_text("?", (hp[0] - 0.2, hp[1], hp[2] + 0.05), co + 6, co + 46, color=(1, 0.85, 0.2), size=0.12,
               rise=0.25, drift=-0.15)
    float_text("?", (hp[0], hp[1], hp[2] + 0.1), he, he + 40, color=(1, 0.85, 0.2), size=0.15, rise=0.3)
    cam, tgt = camera((-0.55, -0.4, 1.4), offset=(0.2, -1.35, 0.05), lens=22)
    push_in(cam, 1, n, 0.1)


def shot_10(n, words):
    """The calf turns to the camera wearing a tiny pink condom on its head like a party hat. Freeze."""
    from kit import camera, key, push_in, sheath
    cow, _, calf = _bathroom(n, sleeve=False, calf=True)
    sheath(calf.head, (0, -0.06, 0.2), rot=(_rz(-90), 0, 0), r=0.11, length=0.2, alpha=0.75)
    t = _todd(TODD_BACK, 0, n)
    t.brows_up(1, 0.03, tilt=0.45)
    ca, ha = _w(words, "calf", 11), _w(words, "hat", 76)
    key(calf.root, ca, rot=(0, 0, _rz(-90)))
    key(calf.root, ca + 8, rot=(0, 0, _rz(-20)))                     # turns to us
    calf.blink(ha - 6)
    key(calf.head, ha - 2, rot=(0, 0, 0))
    key(calf.head, ha + 2, rot=(0, _rz(-12), 0))                    # proud little head tilt
    cam, tgt = camera((-0.87, -0.45, 0.68), offset=(0.12, -0.95, 0.12), lens=26)
    push_in(cam, 1, ha + 4, 0.12)
