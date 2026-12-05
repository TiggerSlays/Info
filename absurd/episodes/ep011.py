"""Episode 011: "Todd" (the witness). Format: the fix that keeps failing, 30-40 s. Script: ep011_script.md
Render: --polish --fast (normal-speed Dan)."""

TITLE = "Send this to the friend who'd show up for you"

# Sounds come from myinstants.com ("mi:" + pinned clip path; see myinstants.py).
SCRATCH = "mi:/media/sounds/record-scratch-clean.mp3"
CRUNCH = "mi:/media/sounds/eating-chips.mp3"

SFX = {
    1: [(CRUNCH, 0.05, 2.0, 0.22)],
    5: [("mi:/media/sounds/creaky-door-opens.mp3", 0.12, 1.0, 0.35)],
    9: [("mi:/media/sounds/dragon-lands.mp3", 0.12, 1.0, 0.4)],
}

WORD_SFX = [
    ("shit", "mi:/media/sounds/a-real-fart.mp3", 1.0, 0.35, "end", 1),
    ("witness", "mi:/media/sounds/gavel.mp3", 0.8, 0.5, "start", 2),
    ("breathe", "mi:/media/sounds/male-heavy-breathing.mp3", 1.6, 0.35, "start", 3),
    ("whale", "mi:/media/sounds/beto-whale-sound-efx.mp3", 2.2, 0.45, "end", 4),
    ("camcorder", "mi:/media/sounds/beep-camera-sound-effect.mp3", 0.6, 0.45, "start", 5),
    ("camcorder", "mi:/media/sounds/crowd-aww.mp3", 1.6, 0.4, "end", 5),
    ("push", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.5, "start", 6),
    ("pushes", "mi:/media/sounds/rumble-sq.mp3", 1.4, 0.4, "start", 7),
    ("launches", "mi:/media/sounds/rocket-launched.mp3", 2.2, 0.5, "start", 7),
    ("nasa", "mi:/media/sounds/1994-nokia-ringtone.mp3", 1.2, 0.35, "start", 8),
    ("boy", "mi:/media/sounds/crowd-cheering-applause.mp3", 1.6, 0.4, "start", 8),
    ("boy", "mi:/media/sounds/asdasd_xyorzJ8.mp3", 1.4, 0.35, "end", 8),
    ("todd", SCRATCH, 0.8, 0.5, "end", 9),
]

LINES = [
    "So you're trying to watch your best friend take a shit.",
    "Todd hasn't gone in three weeks. The doctor says he needs a fucking witness.",
    "So you hold his hand. Breathe, Todd! Breathe!",
    "Nothing. So you play whale sounds. Very calming.",
    "Todd's mom shows up with a camcorder.",
    'Then a pigeon in scrubs walks in and yells "PUSH!"',
    "Todd pushes so hard the toilet launches into fucking space.",
    "NASA calls. Congratulations. It's a boy.",
    "It's a tiny fucking Todd. He's moving in.",
]

GUY = dict(shirt=(0.3, 0.5, 0.78), pants=(0.22, 0.32, 0.58))
TODD_AT = ((0.84, 0.3, 0), -90)                  # on the toilet, facing -X
YOU_AT = ((-0.3, 0.3, 0), 90)                    # on a folding chair, facing +X (at Todd)
TODD_TOILET = {"hipR": (-80, 0, -6), "hipL": (-80, 0, 6), "kneeR": (80, 0, 0), "kneeL": (80, 0, 0),
               "shoulderR": (-50, 0, -15), "elbowR": (-70, 0, 0), "_pelvis_z": 0.6}
STRAIN = dict(TODD_TOILET, torso=(-14, 0, 0), head=(10, 0, 0), shoulderR=(-30, 0, -25), elbowR=(-60, 0, 0))
SIT = {"hipR": (-88, 0, -4), "hipL": (-88, 0, 4), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
       "shoulderR": (-35, 0, -10), "elbowR": (-70, 0, 0), "shoulderL": (-25, 0, 10), "elbowL": (-55, 0, 0),
       "_pelvis_z": 0.62}
SIT_EAT = dict(SIT, shoulderR=(-55, 0, -30), elbowR=(-120, 0, 0))


def _hits(words, prefix, end=False):
    import re
    return [(w[2] if end and len(w) > 2 else w[1]) for w in words
            if re.sub(r"[^a-z]", "", w[0].lower()).startswith(prefix)]


def _w(words, prefix, default, end=False, nth=0):
    h = _hits(words, prefix, end)
    return h[nth] if len(h) > nth else default


def _todd(pose=TODD_TOILET, parent=None):
    import math
    from kit import Todd, ball, box
    if parent is None:
        t = Todd(loc=TODD_AT[0], rot_z=math.radians(TODD_AT[1]))
        box((0.2, 0.46, 0.12), (TODD_AT[0][0] - 0.47, TODD_AT[0][1], 0.07), (0.48, 0.5, 0.56), bevel=0.04)
    else:
        t = Todd(loc=(0, -0.08, 0))
        t.root.parent = parent
        box((0.46, 0.2, 0.12), (0, -0.55, 0.07), (0.48, 0.5, 0.56), parent, bevel=0.04)
    t.pose(1, pose)
    t.cheeks = [ball(0.04, (s * 0.1, -0.15, 0.08), (0.95, 0.3, 0.3), t.head, scale=(1, 0.4, 0.7)) for s in (-1, 1)]
    return t


def _strain(t, f0, f1, amount=0.012):
    from kit import key
    base = t.root.location.copy()
    for f in range(f0, f1, 2):
        key(t.root, f, loc=(base.x + (amount if (f // 2) % 2 else -amount), base.y, base.z))
    key(t.root, f1, loc=base)
    t.brows_up(f0, -0.012, tilt=0.35)


def _you(pose=SIT, popcorn=True):
    import math
    from kit import Person, folding_chair, popcorn_bucket
    folding_chair(YOU_AT[0], rot_z=math.radians(YOU_AT[1]))
    p = Person("you", loc=YOU_AT[0], **GUY)
    p.root.rotation_euler = (0, 0, math.radians(YOU_AT[1]))
    p.pose(1, pose)
    if popcorn:
        popcorn_bucket(p.pelvis, (0.0, -0.3, 0.12), s=1.1)
    for e in p.eyes:                                          # locked in: wide, unblinking
        e.scale = (1.25, 1.25, 1.25)
    return p


def _munch(p, f0, f1, period=16):
    f = f0
    while f < f1:
        p.pose(f, SIT)
        p.pose(f + period // 2, SIT_EAT)
        f += period
    p.talk(f0, f1, rate=4)


def _bath(**kw):
    import math
    from kit import bathroom_set, key
    d = bathroom_set(**kw)
    key(d["pivot"], 1, rot=(0, 0, 0))
    del math
    return d


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: you on a folding chair, popcorn, inches from Todd on the toilet. Unblinking. Todd strains."""
    from kit import camera, push_in
    _bath()
    t = _todd(STRAIN)
    _strain(t, 1, n)
    you = _you()
    _munch(you, 1, n)
    cam, tgt = camera((0.28, 0.3, 1.0), offset=(0.0, -1.75, 0.2), lens=20)
    push_in(cam, 1, n, 0.12)


def shot_2(n, words):
    """The calendar: 21 red X's. Pan to the doctor's note taped above the toilet."""
    import math
    from kit import calendar_x, camera, key, wall_note
    _bath()
    t = _todd(STRAIN)
    _strain(t, 1, n)
    calendar_x((1.175, -0.5, 1.55), rot_z=-math.pi / 2)
    wall_note((1.175, 0.32, 1.9), "DOCTOR'S ORDERS\n\nPATIENT REQUIRES\nA WITNESS.\n\nDO NOT\nLOOK AWAY.",
              rot_z=-math.pi / 2, size=(0.46, 0.5), font=0.042)
    doc = _w(words, "doctor", n // 2)
    cam, tgt = camera((1.17, -0.5, 1.55), offset=(-0.95, 0.15, 0.02), lens=30)
    key(cam, 1, loc=(0.22, -0.35, 1.57))
    key(tgt, 1, loc=(1.17, -0.5, 1.55))
    key(cam, doc - 6, loc=(0.25, -0.3, 1.58))
    key(tgt, doc - 6, loc=(1.17, -0.5, 1.55))
    key(cam, doc + 4, loc=(0.4, 0.22, 1.95))
    key(tgt, doc + 4, loc=(1.17, 0.32, 1.88))
    key(cam, n, loc=(0.48, 0.24, 1.95))
    del t


def shot_3(n, words):
    """You hold Todd's hand like a birthing coach. Both doing the breathing."""
    from kit import camera, key, push_in
    _bath()
    t = _todd(TODD_TOILET)
    you = _you(SIT)
    hold = _w(words, "hold", 10)
    reach = dict(SIT, shoulderL=(-80, 0, 0), elbowL=(-12, 0, 0), torso=(-14, 0, 0))
    t_reach = dict(STRAIN, shoulderR=(-78, 0, 0), elbowR=(-12, 0, 0))
    you.pose(hold, SIT)
    you.pose(hold + 6, reach)
    you.pose(n, reach)
    t.pose(hold, STRAIN)
    t.pose(hold + 6, t_reach)
    t.pose(n, t_reach)
    br = _w(words, "breathe", n // 2)
    f, op = br, True
    while f < n:                                             # hee-hee-hoo
        for p in (you, t):
            key(p.mouth, f, scale=(0.7, 1, 3.5) if op else (1, 1, 1))
        op = not op
        f += 6
    _strain(t, br, n, 0.008)
    cam, tgt = camera((0.27, 0.45, 1.12), offset=(0.0, -1.65, 0.2), lens=21)
    push_in(cam, 1, n, 0.15)


def shot_4(n, words):
    """Nothing. A boombox appears on the tank: whale song. Todd sways, eyes closed. A single tear."""
    import math
    from kit import boombox, camera, float_text, grow, key, push_in, tear_run
    _bath()
    t = _todd(STRAIN)
    pl = _w(words, "play", n // 3)
    _strain(t, 1, pl)
    bb, cones = boombox((1.1, 0.3, 0.97), rot_z=-math.pi / 2, s=0.8)
    grow(bb, pl, dur=6)
    wh = _w(words, "whale", pl + 8)
    for c in cones:
        f = wh
        while f < n:
            key(c, f, scale=(1, 1, 1))
            key(c, f + 3, scale=(1.3, 1.3, 1.6))
            f += 6
    for i, f in enumerate(range(wh, n - 10, 12)):
        float_text("♪", (1.0, 0.3 + (0.15 if i % 2 else -0.15), 1.25), f, f + 30, color=(0.3, 0.6, 1.0), size=0.12,
                   rise=0.5, drift=-0.25, rot=(math.pi / 2, 0, -math.pi / 2))
    t.pose(wh, TODD_TOILET)
    for e in t.eyes:
        key(e, wh - 1, scale=(1, 1, 1))
        key(e, wh + 2, scale=(1, 1, 0.1))
    f, sgn = wh, 1
    while f < n:
        key(t.head, f, rot=(0, math.radians(8 * sgn), math.radians(6 * sgn)))
        sgn = -sgn
        f += 18
    tear_run(t.head, wh + 6, n, side=-1, period=22)
    cam, tgt = camera((0.9, 0.3, 1.25), offset=(-0.6, -0.8, 0.08), lens=32)
    push_in(cam, 1, n, 0.15)


def _mom(loc=(0.05, 2.2, 0)):
    from kit import ToddMom, camcorder, tear_run
    m = ToddMom(loc=loc)
    film = {"shoulderR": (-80, 0, -28), "elbowR": (-75, 0, 0), "shoulderL": (-80, 0, 28), "elbowL": (-75, 0, 0)}
    m.pose(1, film)
    camcorder(m.head, (0.02, -0.3, 0.1), s=1.1)
    tear_run(m.head, 1, 400, side=-1, period=16)
    return m, film


def shot_5(n, words):
    """The door swings open: Todd's mom, filming, crying with pride."""
    import math
    from kit import camera, key, push_in
    d = _bath()
    t = _todd(STRAIN)
    _strain(t, 1, n)
    you = _you()
    _munch(you, 1, n)
    sh = _w(words, "shows", 12)
    key(d["pivot"], sh - 2, rot=(0, 0, 0))
    key(d["pivot"], sh + 8, rot=(0, 0, math.radians(-95)))
    m, film = _mom((0.05, 2.3, 0))
    key(m.root, 1, loc=(0.05, 2.3, 0))
    key(m.root, sh + 4, loc=(0.05, 2.3, 0))
    key(m.root, sh + 22, loc=(0.05, 1.15, 0))
    for i, f in enumerate(range(sh + 4, sh + 22, 6)):
        m.pose(f, dict(film, **({"hipR": (25, 0, 0), "hipL": (-25, 0, 0)} if i % 2 else
                                {"hipR": (-25, 0, 0), "hipL": (25, 0, 0)})))
    m.pose(sh + 24, film)
    key(t.head, sh + 4, rot=(0, 0, 0))
    key(t.head, sh + 10, rot=(0, 0, math.radians(-50)))
    cam, tgt = camera((0.1, 1.2, 1.35), offset=(0.5, -2.25, 0.05), lens=26)
    push_in(cam, 1, n, 0.12)


def shot_6(n, words):
    """A pigeon in scrubs struts in past Todd's mom and yells PUSH."""
    import math
    from kit import camera, key, pigeon, scrubs_on_pigeon
    d = _bath()
    key(d["pivot"], 1, rot=(0, 0, math.radians(-95)))
    t = _todd(STRAIN)
    _strain(t, 1, n)
    you = _you()
    m, film = _mom((0.05, 1.25, 0))
    pg, neck = pigeon((0.15, 1.7, 0), s=1.7)
    scrubs_on_pigeon(pg, neck)
    ye = _w(words, "yells", n - 30)
    pu = _w(words, "push", n - 20)
    p0, p1 = (0.15, 1.7), (0.32, -0.3)
    for i, f in enumerate(range(1, ye, 4)):                  # strut
        k = min(1.0, f / max(1, ye - 4))
        key(pg, f, loc=(p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k, 0.04 if i % 2 else 0.0),
            rot=(0, 0, 0))
        key(neck, f, rot=(math.radians(18 if i % 2 else -10), 0, 0))
    key(pg, ye + 4, loc=(p1[0], p1[1], 0), rot=(0, 0, math.radians(140)))   # turns to Todd
    key(neck, pu - 2, rot=(math.radians(-10), 0, 0))
    key(neck, pu + 1, rot=(math.radians(45), 0, 0))
    key(neck, pu + 10, rot=(math.radians(40), 0, 0))
    key(neck, pu + 16, rot=(0, 0, 0))
    you.pose(pu, SIT)
    t.pose(pu, STRAIN)
    t.pose(pu + 4, dict(STRAIN, torso=(-24, 0, 0), head=(20, 0, 0)))
    cam, tgt = camera((0.3, 0.1, 0.5), offset=(-0.35, -1.5, 0.15), lens=24)
    key(cam, 1, loc=(-0.05, -1.4, 0.65))
    key(cam, n, loc=(0.0, -1.2, 0.6))
    del film


def shot_7(n, words):
    """Todd pushes. Rocket flame under the toilet. It blasts up through the roof. You keep eating popcorn."""
    import math
    from kit import camera, cyl, key, rocket_flame, shake, splat, toilet
    d = _bath(with_toilet=False)
    key(d["pivot"], 1, rot=(0, 0, math.radians(-95)))
    tr = toilet((0.92, 0.3, 0), rot_z=-math.pi / 2)
    t = _todd(STRAIN, parent=tr)
    ph, la = _w(words, "pushes", 8), _w(words, "launches", n // 2)
    fl = rocket_flame(tr, (0, -0.02, 0.05), s=1.0)
    key(fl, 1, scale=0.001)
    key(fl, ph + 4, scale=0.001)
    key(fl, la, scale=0.8)
    key(fl, la + 4, scale=1.6)
    base = tr.location.copy()
    for f in range(ph + 4, la, 2):
        key(tr, f, loc=(base.x + (0.015 if (f // 2) % 2 else -0.015), base.y, base.z))
    key(tr, la, loc=base)
    key(tr, la + 6, loc=(base.x, base.y, 0.35))
    key(tr, la + 12, loc=(base.x, base.y, 1.6))
    key(tr, la + 18, loc=(base.x, base.y, 4.5))
    key(tr, la + 30, loc=(base.x, base.y, 12.0))
    t.pose(ph, STRAIN)
    t.pose(ph + 4, dict(STRAIN, torso=(-24, 0, 0), head=(20, 0, 0), shoulderR=(-100, 0, -40)))
    splat((0.92, 0.3, 2.45), 14, la + 14, color=(0.9, 0.9, 0.88), spread=0.7, seed=3, size=0.07)
    splat((0.92, 0.3, 0.02), 10, la + 2, color=(0.35, 0.35, 0.38), spread=0.5, seed=5, size=0.08)
    cyl(0.32, 0.01, (0.92, 0.3, 0.005), (0.08, 0.07, 0.06), bevel=0)                 # scorch mark
    you = _you()
    _munch(you, 1, la)
    you.pose(la + 6, dict(SIT, head=(-38, 0, 0)))
    you.pose(n, dict(SIT, head=(-42, 0, 0)))
    key(you.mouth, la + 6, scale=(0.7, 1, 3.5))
    m, film = _mom((0.05, 1.25, 0))
    m.pose(la + 8, dict(film, head=(-40, 0, 0)))
    m.pose(n, dict(film, head=(-40, 0, 0)))
    cam, tgt = camera((0.45, 0.3, 1.25), offset=(-0.25, -1.75, -0.1), lens=22)
    shake(cam, la, la + 24, 0.03)


def shot_8(n, words):
    """Mission control. INCOMING CALL... CONGRATULATIONS... IT'S A BOY! Everyone loses their minds."""
    from kit import camera, hide_until, key, mission_control_set, push_in, screen_text, splat
    d = mission_control_set()
    co, its, boy = _w(words, "congratulations", 35), _w(words, "its", 70), _w(words, "boy", 80)
    t1 = screen_text("CALLING: YOU", size=0.42)
    hide_until(t1, co, show=False)
    t2 = screen_text("CONGRATULATIONS", size=0.42, color=(1.0, 0.85, 0.3))
    hide_until(t2, co)
    hide_until(t2, boy, show=False)
    t3 = screen_text("IT'S A BOY!", size=0.62, color=(0.55, 0.8, 1.0))
    hide_until(t3, boy)
    for i, p in enumerate(d["staff"]):
        p.pose(1, "stand")
        p.pose(boy - 1, "stand")
        p.pose(boy + 3 + i % 3, "arms_up")
        z0 = p.root.location.z
        for k, f in enumerate(range(boy + 3 + i % 3, n, 7)):
            key(p.root, f, loc=(p.root.location.x, p.root.location.y, z0 + (0.15 if k % 2 == 0 else 0)))
    for k, c in enumerate([(0.95, 0.3, 0.4), (0.3, 0.6, 1.0), (1.0, 0.85, 0.2), (0.4, 0.85, 0.4)]):
        splat((-1.5 + k, 1.0, 2.6), 10, boy + 2, color=c, spread=1.2, seed=20 + k, size=0.05)
    cam, tgt = camera((0, 4.0, 2.3), offset=(0, -8.0, 0.9), lens=30)
    push_in(cam, 1, n, 0.15)
    del its


def shot_9(n, words):
    """A capsule parachutes into your yard. Out walks a tiny Todd with a level cereal bowl and a suitcase."""
    import math
    from kit import Todd, backyard_set, camera, capsule, key, reset_scene, splat, suitcase
    reset_scene()
    backyard_set()
    c = capsule((1.2, 3.2, 7.0))
    rz = 0.5
    c["root"].rotation_euler = (0, 0, rz)
    land = 16
    key(c["root"], 1, loc=(1.2, 3.2, 6.0))
    key(c["root"], land - 4, loc=(1.2, 3.2, 0.6))
    key(c["root"], land, loc=(1.2, 3.2, 0.0))
    splat((1.2, 3.2, 0.05), 12, land, color=(0.45, 0.35, 0.22), spread=0.9, seed=7, size=0.07)
    key(c["chute"], land, scale=1.0)
    key(c["chute"], land + 10, scale=(1.2, 1.2, 0.05))
    hatch_f = land + 8
    key(c["hatch"], hatch_f, rot=(0, 0, 0))
    key(c["hatch"], hatch_f + 8, rot=(0, 0, math.radians(-110)))
    td, mv = _w(words, "todd", 45), _w(words, "moving", n - 30)
    fx, fy = math.sin(rz), -math.cos(rz)
    p0 = (1.2 + 0.45 * fx, 3.2 + 0.45 * fy, 0.0)
    p1 = (1.2 + 1.05 * fx, 3.2 + 1.05 * fy, 0.0)
    t = Todd(loc=p0, rot_z=rz, scale=0.4)
    suitcase(t.hand("R"), (0, 0, -0.05), color=(0.95, 0.45, 0.6))
    t.root.hide_render = True
    t.root.keyframe_insert("hide_render", frame=1)
    for ch in t.root.children_recursive:
        ch.hide_render = True
        ch.keyframe_insert("hide_render", frame=1)
        ch.hide_render = False
        ch.keyframe_insert("hide_render", frame=hatch_f + 6)
    t.root.hide_render = False
    t.root.keyframe_insert("hide_render", frame=hatch_f + 6)
    key(t.root, hatch_f + 6, loc=p0, rot=(0, 0, rz))
    key(t.root, td - 2, loc=p1, rot=(0, 0, rz))
    for i, f in enumerate(range(hatch_f + 6, td - 2, 5)):
        t.pose(f, "walk_a" if i % 2 else "walk_b")
    t.pose(td, "stand")
    t.chew(td, mv, rate=5)
    end = (p1[0] - 0.9, p1[1] + 0.35, 0.0)                    # off toward your house
    ang = math.atan2(-(end[0] - p1[0]), end[1] - p1[1])
    key(t.root, mv, loc=p1, rot=(0, 0, rz))
    key(t.root, mv + 5, loc=p1, rot=(0, 0, ang))
    key(t.root, n - 8, loc=end, rot=(0, 0, ang))
    for i, f in enumerate(range(mv + 5, n - 8, 5)):
        t.pose(f, "walk_a" if i % 2 else "walk_b")
    t.pose(n - 8, "stand")
    cam, tgt = camera((1.3, 2.6, 0.55), offset=(1.6, -3.2, 0.9), lens=30)
    key(cam, 1, loc=(3.1, -0.9, 1.5))
    key(tgt, 1, loc=(1.25, 3.0, 1.6))
    key(tgt, land, loc=(1.3, 2.9, 0.6))
    key(cam, td - 4, loc=(2.6, -0.3, 1.2))
    key(tgt, td - 4, loc=(1.5, 2.6, 0.35))
    key(cam, n - 8, loc=(2.5, -0.1, 1.15))
