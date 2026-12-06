"""Episode 015: "The boss" (late to work). You panic and start trimming the boss's ball hairs. It works.
Everything stays implied: a pixel-mosaic block over every lap, boxers on everyone else.
Signature on line 4 (STYLE.md rule 10). Script: ep015_script.md
Render: --polish --fast (normal-speed Dan)."""

TITLE = "POV: you're late to work and you panic"

DUMBASS_STING = "mi:/media/sounds/tacobellsound.mp3"      # the signature sting (same as kit.DUMBASS_STING)
SNIP = "mi:/media/sounds/scissors-sound.mp3"
SCRATCH = "mi:/media/sounds/record-scratch-clean.mp3"

SFX = {}

WORD_SFX = [
    ("mad", "mi:/media/sounds/angry-grunt-4.mp3", 1.0, 0.4, "end", 1),
    ("trimming", SNIP, 0.8, 0.45, "start", 2),
    ("hairs", SNIP, 0.8, 0.45, "start", 2),
    ("confused", "mi:/media/sounds/huh-cat-meme.mp3", 1.2, 0.45, "end", 3),
    ("dumbass", DUMBASS_STING, 1.2, 0.55, "start", 4),
    ("trim", "mi:/media/sounds/fast-forward-vhs.mp3", 2.4, 0.35, "start", 5),
    ("promoted", "mi:/media/sounds/levelup.mp3", 1.2, 0.4, "end", 6),
    ("complaint", "mi:/media/sounds/papers-please-stamp.mp3", 0.8, 0.5, "end", 8),
    ("then", SCRATCH, 0.6, 0.4, "start", 8),
    ("sweater", "mi:/media/sounds/studio-audience-awwww-sound-fx.mp3", 1.8, 0.4, "end", 9),
    ("pantsless", SCRATCH, 0.6, 0.4, "start", 10),
    ("pantsless", "mi:/media/sounds/oh-no-no-no-laugh.mp3", 2.6, 0.45, "end", 10),
]

LINES = [
    "You just showed up late to work, and your boss is mad.",
    "So you start trimming his ball hairs.",
    "He's not mad anymore. He's fucking confused.",
    "And you, being a certified dumbass,",
    "don't stop. You trim for six straight hours.",
    "Your boss gets promoted. You get his fucking parking spot.",
    "Now the whole office is lined up at your cubicle.",
    "HR files a complaint. Then HR gets in line.",
    "You collect so much hair you knit a fucking sweater.",
    "Next morning, you're late again. Your boss is already pantsless.",
]

PAUSE_AFTER = {4: 0.7}          # the signature beat after "certified dumbass,"
TAIL = 2.0                      # hold the freeze frame for the "oh no no no"

GUY = dict(shirt=(0.3, 0.5, 0.78), pants=(0.22, 0.32, 0.58))
YOU_KNEEL = (0.0, -0.3, 0.0)
SNIP_AT = (0.0, 0.36, 0.66)                                   # in front of the mosaic


def _hits(words, prefix, end=False):
    import re
    return [(w[2] if end and len(w) > 2 else w[1]) for w in words
            if re.sub(r"[^a-z0-9]", "", w[0].lower()).startswith(prefix)]


def _w(words, prefix, default, end=False, nth=0):
    h = _hits(words, prefix, end)
    return h[nth] if len(h) > nth else default


def _angry(b, frame):
    """Anger: V brows, frown, a red anime vein on the forehead."""
    import math
    from kit import box, key
    b.brows_up(frame, -0.01, tilt=-0.4)
    key(b.mouth, frame, scale=(1.3, 1, 2.2))
    vein = []
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        v = box((0.03, 0.01, 0.012), (0.07 + 0.02 * math.cos(a), -0.16, 0.25 + 0.02 * math.sin(a)), (0.85, 0.05, 0.05),
                b.head, rot=(0, a, 0), bevel=0)
        vein.append(v)
    return vein


def _office_scene(n, boss_kw=None, clock=(9, 47)):
    import math
    from kit import SIT_SPREAD, boss, office_set
    d = office_set()
    h, m = d["clock"]
    h.rotation_euler = (0, math.radians((clock[0] % 12 + clock[1] / 60) * 30), 0)
    m.rotation_euler = (0, math.radians(clock[1] * 6), 0)
    b = boss(**(boss_kw or {}))
    b.pose(1, SIT_SPREAD)
    return d, b


def _you_kneel():
    import math
    from kit import KNEEL, Person, tiny_scissors
    p = Person("you", loc=YOU_KNEEL, **GUY)
    p.root.rotation_euler = (0, 0, math.pi)
    p.pose(1, KNEEL)
    sc = tiny_scissors(p.hand("R"), (0, -0.01, -0.06), rot=(math.pi, 0, 0), s=1.3)
    return p, sc


def _kneel_snipping(you, sc, f0, f1):
    from kit import KNEEL, snip
    snip(sc, f0, f1, rate=4)
    for k, f in enumerate(range(f0, f1, 6)):
        you.pose(f, dict(KNEEL, elbowR=(-35 + (8 if k % 2 else -4), 0, 0), head=(-10, 0, 4 if k % 2 else -4)))


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: pants round his ankles, a mosaic in his lap, a vein on his forehead; you kneel and snip. 9:47."""
    from kit import camera, hair_bits, push_in
    d, b = _office_scene(n)
    _angry(b, 1)
    b.talk(1, n - 10, rate=5)
    you, sc = _you_kneel()
    _kneel_snipping(you, sc, 1, n)
    hair_bits(SNIP_AT, 2, n, every=3, seed=1)
    cam, tgt = camera((0.0, 0.25, 0.95), offset=(1.95, -1.15, 0.5), lens=24)
    push_in(cam, 1, n, 0.12)


def shot_2(n, words):
    """Close on the tiny scissors at the mosaic, hair flying."""
    from kit import camera, hair_bits, push_in
    d, b = _office_scene(n)
    _angry(b, 1)
    you, sc = _you_kneel()
    _kneel_snipping(you, sc, 1, n)
    tr = _w(words, "trimming", 20)
    hair_bits(SNIP_AT, 2, n, every=2, seed=2, spread=0.3)
    hair_bits(SNIP_AT, tr, n, every=2, seed=3, spread=0.45)
    from kit import SIT_SPREAD
    b.pose(1, dict(SIT_SPREAD, shoulderR=(-150, 0, -40), elbowR=(-130, 0, 0), shoulderL=(-150, 0, 40),
                   elbowL=(-130, 0, 0)))                                  # hands behind his head now
    cam, tgt = camera((0.0, 0.32, 0.68), offset=(0.72, -0.08, 0.32), lens=26)
    push_in(cam, 1, n, 0.1)


def shot_3(n, words):
    """The boss's face: the anger drains away, the brows go crooked, question marks float up."""
    import math
    from kit import camera, float_text, hide_until, key, push_in
    d, b = _office_scene(n)
    vein = _angry(b, 1)
    an = _w(words, "anymore", 20)
    co = _w(words, "confused", n // 2)
    b.brows_up(an - 2, -0.01, tilt=-0.4)
    b.brows_up(an + 3, 0.0, tilt=0.0)
    key(b.mouth, an - 2, scale=(1.3, 1, 2.2))
    key(b.mouth, an + 3, scale=(0.6, 1, 1.0))
    for v in vein:
        hide_until(v, an + 2, show=False)
    b.brows_up(co, 0.03, tilt=0.45)
    key(b.head, co - 2, rot=(0, 0, 0))
    key(b.head, co + 4, rot=(0, math.radians(14), 0))
    hp = (0.0, 0.62, 1.75)
    float_text("?", (hp[0] + 0.25, hp[1] - 0.1, hp[2]), co, co + 40, color=(1, 0.85, 0.2), size=0.18, rise=0.3)
    float_text("?", (hp[0] - 0.22, hp[1] - 0.1, hp[2] + 0.05), co + 6, co + 46, color=(1, 0.85, 0.2), size=0.13,
               rise=0.25, drift=-0.15)
    you, sc = _you_kneel()
    _kneel_snipping(you, sc, 1, n)
    cam, tgt = camera((0.0, 0.66, 1.48), offset=(0.3, -1.05, 0.35), lens=30)
    push_in(cam, 1, n, 0.1)


def shot_4(n, words):
    """SIGNATURE: you turn to camera, scissors up -> snap zoom into your stupid face. Hold the pause."""
    import math
    from kit import KNEEL, camera, dumb_face, dumbass_zoom, key, push_in
    d, b = _office_scene(n)
    b.brows_up(1, 0.03, tilt=0.45)
    you, sc = _you_kneel()
    yo, da = _w(words, "you", 8), _w(words, "dumbass", n - 30)
    you.pose(1, KNEEL)
    key(you.root, yo, rot=(0, 0, math.pi))
    key(you.root, yo + 8, rot=(0, 0, math.radians(90)))
    up = dict(KNEEL, torso=(8, 0, 0), head=(-4, 0, 0), shoulderR=(-130, 0, -10), elbowR=(-60, 0, 0))
    you.pose(yo + 8, up)
    you.pose(da - 1, up)
    you.pose(da + 2, dict(up, head=(-8, 0, 4)))
    dumb_face(you, da)
    cam, tgt = camera((0.0, -0.3, 1.25), offset=(1.5, -0.05, 0.12), lens=28)
    push_in(cam, 1, da - 2, 0.08)
    dumbass_zoom(cam, tgt, you.head, da)


def shot_5(n, words):
    """Time-lapse: the clock whips round, day -> dusk -> night, the hair pile grows, the boss nods off."""
    from kit import SIT_SPREAD, camera, float_text, hair_bits, hair_pile, hide_until, key, push_in, spin_clock
    d, b = _office_scene(n)
    you, sc = _you_kneel()
    tr = _w(words, "trim", 30)
    _kneel_snipping(you, sc, 1, n)
    spin_clock(d["clock"], tr, n - 4, hours=6)
    w = d["windows"]
    t1, t2 = tr + (n - tr) // 3, tr + 2 * (n - tr) // 3
    hide_until(w["day"], t1, show=False)
    for k, (a, z) in (("dusk", (t1, t2)), ("night", (t2, 10 ** 6))):
        hide_until(w[k], a)
        if z < 10 ** 6:
            hide_until(w[k], z, show=False)
    hair_pile((0.0, 0.25, 0.0), tr, n - 4, top=0.42, r=0.5)
    hair_bits(SNIP_AT, 2, n, every=2, seed=5, spread=0.4)
    b.brows_up(1, 0.03, tilt=0.45)
    b.pose(t1, SIT_SPREAD)
    b.pose(t1 + 10, dict(SIT_SPREAD, head=(30, 0, 12)))                     # nods off
    for e in b.eyes:
        key(e, t1 + 9, scale=(1, 1, 1))
        key(e, t1 + 10, scale=(1, 1, 0.1))
    for k in range(3):
        float_text("Z", (0.2 + 0.1 * k, 0.5, 1.75 + 0.1 * k), t1 + 12 + k * 10, n, color=(0.9, 0.9, 1.0), size=0.12,
                   rise=0.4)
    cam, tgt = camera((0.0, 0.5, 1.0), offset=(1.7, -2.4, 0.75), lens=22)
    push_in(cam, 1, n, 0.1)


def shot_6(n, words):
    """The parking lot: the boss whoops by his new gold car. Pan: you in a lawn chair in YOUR spot. No car."""
    import math
    from kit import Person, boss, camera, cut, float_text, folding_chair, key, parking_set
    parking_set()
    b = boss(loc=(-1.45, -2.3, 0), rot_z=math.radians(-20), pants_down_=False)
    pr = _w(words, "promoted", 20, end=True)
    yo = _w(words, "you", pr + 8, nth=1)
    sp = _w(words, "spot", n - 20)
    b.pose(1, "stand")
    b.pose(pr - 6, "stand")
    b.pose(pr, "arms_up")
    for k, f in enumerate(range(pr + 4, n, 6)):
        b.pose(f, dict(__import__("kit").POSES["arms_up"], head=(-15, 0, 10 if k % 2 else -10)))
    b.talk(pr, n - 6, rate=4)
    float_text("PROMOTED!", (-1.45, -2.6, 1.95), pr - 2, n, color=(1.0, 0.82, 0.2), size=0.3, rise=0.2, drift=0.0)
    folding_chair((0.0, 0.7, 0), rot_z=0)
    you = Person("you", loc=(0.0, 0.72, 0), **GUY)
    sit = __import__("kit").POSES["sit"]
    you.pose(1, dict(sit, _pelvis_z=0.6))
    you.pose(sp - 2, dict(sit, _pelvis_z=0.6))
    you.pose(sp + 4, dict(sit, shoulderR=(-70, 0, -10), elbowR=(-95, 0, 0), _pelvis_z=0.6))     # thumbs up
    you.brows_up(sp, 0.02)
    cam, tgt = camera((-1.6, -1.6, 1.5), offset=(0.5, -3.4, 0.1), lens=24)
    key(cam, yo - 1, loc=(-1.1, -5.0, 1.55))
    cut(cam, tgt, yo, (0.05, -2.7, 1.3), (0.0, 1.4, 1.55), lens=24)
    key(cam, n, loc=(0.05, -2.3, 1.32))
    del b


QUEUE_Y = -0.35


def _queue(skip_hr=False):
    """The line of pantsless coworkers (+X toward your cubicle), with Todd and the pigeon. Returns the HR lady."""
    import math
    from kit import Person, Todd, coworker, cubicles, pigeon, tiny_scissors
    cubicles((-2.0, 0.6, 0), n=4)
    you = Person("you", loc=(4.3, 0.5, 0), **GUY)
    you.root.rotation_euler = (0, 0, math.radians(-60))
    you.pose(1, dict(__import__("kit").POSES["sit"], shoulderR=(-70, 0, -10), elbowR=(-40, 0, 0), _pelvis_z=0.62))
    tiny_scissors(you.hand("R"), (0, -0.01, -0.06), rot=(math.pi, 0, 0), s=1.3)
    from kit import chair
    chair((4.3, 0.55, 0), rot_z=math.radians(-60))
    people = [
        ((0.55, 0.75, 0.9), (0.95, 0.35, 0.4), None), ((0.85, 0.85, 0.88), (0.3, 0.55, 0.9), (1, 1, 1)),
        ((0.95, 0.75, 0.3), (0.3, 0.75, 0.4), None), ("todd", None, None),
        ((0.6, 0.45, 0.7), (0.95, 0.8, 0.2), (0.9, 0.3, 0.2)), ((0.7, 0.85, 0.75), (0.2, 0.2, 0.25), None),
    ]
    xs = [3.35, 2.65, 1.95, 1.25, 0.55, -0.15]
    out = []
    for i, ((shirt, bx, dots), x) in enumerate(zip(people, xs)):
        if shirt == "todd":
            t = Todd(loc=(x, QUEUE_Y, 0), rot_z=math.radians(90))
            t.pose(1, "stand")
            t.chew(1, 400, rate=6)
            out.append(t)
            continue
        c = coworker((x, QUEUE_Y, 0), rot_z=math.radians(90), shirt=shirt, boxers=bx, dots=dots, name=f"cow{i}",
                     hair=[(0.25, 0.15, 0.08), (0.1, 0.08, 0.06), (0.75, 0.6, 0.3), (0.5, 0.5, 0.52)][i % 4])
        out.append(c)
    pigeon((-0.75, QUEUE_Y, 0), s=1.2, rot_z=math.radians(90))
    hr = None
    if not skip_hr:
        hr = _hr_lady((-1.4, QUEUE_Y, 0), rot=90, boxers=True)
    return out, hr


def _hr_lady(loc, rot=0, boxers=False):
    import math
    from kit import Person, ball, coworker, torus
    if boxers:
        p = coworker(loc, rot_z=math.radians(rot), shirt=(0.8, 0.2, 0.25), boxers=(0.98, 0.98, 0.98),
                     dots=(0.9, 0.2, 0.25), hair=(0.45, 0.3, 0.2), name="hr")
    else:
        p = Person("hr", shirt=(0.8, 0.2, 0.25), pants=(0.2, 0.2, 0.25), hair=(0.45, 0.3, 0.2), loc=loc)
        p.root.rotation_euler = (0, 0, math.radians(rot))
    ball(0.08, (0, 0.13, 0.3), (0.45, 0.3, 0.2), p.head)                                     # bun
    for side in (-1, 1):
        torus(0.036, 0.006, (side * 0.062, -0.185, 0.15), (0.1, 0.1, 0.12), p.head, rot=(math.pi / 2, 0, 0))
    return p


def shot_7(n, words):
    """The line at your cubicle: everyone's trousers round their ankles. Todd in line with cereal. The pigeon too."""
    from kit import camera, open_office_set, push_in
    open_office_set()
    _queue(skip_hr=True)
    cam, tgt = camera((1.6, 0.0, 1.15), offset=(-0.4, -4.7, 0.75), lens=18)
    push_in(cam, 1, n, 0.12)


def shot_8(n, words):
    """HR stamps COMPLAINT. Cut: HR at the back of the line in polka-dot boxers, glancing back at us."""
    import math
    from kit import box, camera, cut, hide_until, key, open_office_set, stamp, text, unique_emit_mat
    open_office_set()
    out, hr_q = _queue()
    th = _w(words, "then", n // 2)
    cp = _w(words, "complaint", th - 10, end=True)
    hide_until(hr_q.root, th)
    key(hr_q.head, 1, rot=(0, 0, math.radians(-70)))                         # looks back over her shoulder
    hr_q.brows_up(1, 0.02)
    # HR's desk, way off to the left
    hx = -8.0
    box((1.5, 0.75, 0.06), (hx, 0.0, 0.76), (0.5, 0.36, 0.25), bevel=0.01)
    box((1.45, 0.7, 0.72), (hx, 0.02, 0.37), (0.42, 0.3, 0.2), bevel=0.01)
    box((0.5, 0.06, 0.18), (hx + 0.45, -0.3, 0.88), (0.95, 0.95, 0.95), bevel=0.01)
    text("HR", (hx + 0.45, -0.335, 0.88), (0.8, 0.1, 0.15), size=0.12, extrude=0.0)
    box((0.3, 0.42, 0.005), (hx - 0.05, -0.1, 0.795), (0.98, 0.98, 0.95), bevel=0)               # the form
    stamp_txt = text("COMPLAINT", (hx - 0.05, -0.12, 0.8), (0.85, 0.05, 0.05), size=0.06, extrude=0.0,
                     rot=(0, 0, math.radians(80)))
    stamp_txt.data.materials[0] = unique_emit_mat((0.85, 0.05, 0.05), 0.6, "stamp")
    hide_until(stamp_txt, cp)
    hr = _hr_lady((hx, 0.55, 0), rot=0)
    sit = dict(__import__("kit").POSES["sit"], _pelvis_z=0.62)
    st = stamp(hr.hand("R"), (0, 0, -0.08), rot=(math.pi, 0, 0))
    del st
    up = dict(sit, shoulderR=(-120, 0, 10), elbowR=(-60, 0, 0), head=(15, 0, 0))
    down = dict(sit, shoulderR=(-55, 0, 15), elbowR=(-40, 0, 0), head=(20, 0, 0))
    hr.pose(1, up)
    hr.pose(cp - 4, up)
    hr.pose(cp, down)
    hr.pose(th, down)
    hr.brows_up(1, -0.01, tilt=-0.3)
    hide_until(hr.root, th, show=False)
    cam, tgt = camera((hx - 0.05, 0.1, 0.95), offset=(0.25, -1.55, 0.75), lens=26)
    cut(cam, tgt, th, (-1.75, -2.6, 1.35), (-0.9, QUEUE_Y, 1.0), lens=24)
    key(cam, n, loc=(-1.65, -2.3, 1.33))
    del out


def shot_9(n, words):
    """You in a rocking chair by the window, knitting a hairy sweater from a giant ball of hair."""
    import math
    from kit import Person, ball, camera, hair_sweater_wip, key, living_set, noise_mat, push_in, reset_scene, \
        rocking_chair, stream, FUZZ
    reset_scene()
    living_set()
    rk = rocking_chair((0.0, 0.9, 0), rot_z=math.radians(-15))
    you = Person("you", loc=(0, 0.02, 0), **GUY)
    you.root.parent = rk
    knit_a = dict(__import__("kit").POSES["sit"], shoulderR=(-55, 0, 22), elbowR=(-70, 0, 0), shoulderL=(-55, 0, -22),
                  elbowL=(-70, 0, 0), head=(18, 0, 0), _pelvis_z=0.6)
    knit_b = dict(knit_a, elbowR=(-80, 0, 0), elbowL=(-62, 0, 0))
    for k, f in enumerate(range(1, n, 5)):
        you.pose(f, knit_a if k % 2 else knit_b)
    hair_sweater_wip(you.torso, (0, -0.42, 0.25))
    yarn = ball(0.32, (0.6, 0.3, 0.3), FUZZ[0], seg=24)
    yarn.data.materials[0] = noise_mat(FUZZ[0], FUZZ[1], scale=40.0, rough=1.0)
    stream((0.45, 0.2, 0.45), (0.05, 0.4, 0.75), r=0.008, color=FUZZ[1])
    for f in range(1, n, 24):                                                 # rock
        key(rk, f, rot=(math.radians(-5), 0, math.radians(-15)))
        key(rk, f + 12, rot=(math.radians(5), 0, math.radians(-15)))
    cam, tgt = camera((0.1, 0.6, 0.95), offset=(0.6, -2.2, 0.35), lens=26)
    push_in(cam, 1, n, 0.12)


def shot_10(n, words):
    """Loop: 9:48 next morning. The boss already pantsless, mosaic on, in the hair sweater, offering the scissors."""
    import math
    from kit import Person, camera, key, push_in, tiny_scissors
    d, b = _office_scene(n, boss_kw=dict(sweater=True), clock=(9, 48))
    offer = {"hipR": (-88, 0, -20), "hipL": (-88, 0, 20), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
             "shoulderR": (-80, 0, -15), "elbowR": (-15, 0, 0), "shoulderL": (-20, -20, 0), "elbowL": (-40, 0, 0),
             "_pelvis_z": 0.62}
    pl = _w(words, "pantsless", n - 40)
    b.pose(1, offer)
    tiny_scissors(b.hand("R"), (0, -0.01, -0.06), rot=(math.pi, 0, 0), s=1.3)
    b.brows_up(1, 0.03)
    key(b.mouth, 1, scale=(1.7, 1, 1.4))                                          # big smile
    you = Person("you", loc=(1.6, -1.3, 0), **GUY)
    you.root.rotation_euler = (0, 0, math.radians(-125))
    lt = _w(words, "late", 30)
    for k, f in enumerate(range(1, lt + 10, 7)):
        you.pose(f, "walk_a" if k % 2 else "walk_b")
    key(you.root, 1, loc=(1.6, -1.3, 0))
    key(you.root, lt + 10, loc=(0.75, -0.65, 0))
    you.pose(lt + 11, "stand")
    you.pose(pl, "stand")
    you.pose(pl + 4, dict(__import__("kit").POSES["shrug"], head=(-10, 0, 0)))
    you.brows_up(pl, 0.045)
    key(you.mouth, pl + 2, scale=(0.8, 1, 4.5))
    cam, tgt = camera((0.3, 0.3, 1.1), offset=(-0.4, -2.75, 0.35), lens=24)
    push_in(cam, 1, pl + 6, 0.12)
