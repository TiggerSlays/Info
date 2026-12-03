"""Episode 008: "Todd" (the bathroom). Format: the fix that keeps failing. Script: ep008_script.md"""

TITLE = "Send this to your roommate who doesn't knock"

CRUNCH = "loud crunchy cereal chewing with mouth open, close up"
DING = "bright cheerful cartoon ding"
PIN = "small metal hinge pin popping out, light metallic clink"

SFX = {
    1: [("wooden door flung open hard, slamming against the wall", 0.0, 0.8, 0.55), (CRUNCH, 0.3, 3.0, 0.35)],
    5: [(CRUNCH, 0.75, 2.0, 0.3)],
    6: [("cordless power drill whirring in short bursts", 0.0, 1.2, 0.4)],
    9: [("old wooden window sliding open, creak", 0.0, 1.0, 0.4)],
    11: [("soft gentle nature documentary orchestral music, wonder and awe", 0.0, 5.0, 0.22)],
    13: [(CRUNCH, 0.82, 1.5, 0.4)],
}

WORD_SFX = [
    ("lock", "small door lock push button click", 0.4, 0.6, "end", 2),
    ("genius", DING, 0.6, 0.4, "start", 2),
    ("pops", "small metal latch click release", 0.4, 0.55, "end", 3),
    ("open", "old wooden door creaking open", 1.2, 0.45, "end", 3),
    ("knife", CRUNCH, 1.5, 0.35, "end", 3),
    ("deadbolt", "heavy metal deadbolt sliding shut, solid clunk", 0.6, 0.6, "end", 4),
    ("takes", PIN, 0.4, 0.5, "start", 5),
    ("whole", PIN, 0.4, 0.5, "start", 5),
    ("fucking", PIN, 0.4, 0.5, "start", 5),
    ("door", "heavy wooden door lifted off, wood scraping", 1.2, 0.45, "start", 5),
    ("clever", DING, 0.6, 0.4, "start", 6),
    ("slides", "phone sliding across a tile floor", 0.8, 0.45, "start", 7),
    ("facetimes", "smartphone video call ringtone, upbeat marimba ringing", 1.5, 0.45, "start", 7),
    ("sweep", "rubber squeak, rubber strip sliding into place", 0.6, 0.5, "start", 8),
    ("gets", "muffled soft bump against a door, thud", 0.5, 0.45, "start", 8),
    ("window", "man grunting while squeezing through a tight space", 1.2, 0.4, "start", 9),
    ("bars", "heavy iron bars slamming into place, metal clang", 0.8, 0.55, "start", 10),
    ("perfect", "face squishing against glass, squeaky rub", 0.8, 0.4, "end", 10),
    ("narrating", "man whispering softly like a nature documentary narrator, unintelligible", 2.0, 0.22, "start", 11),
    ("soundproof", "deep muffled whoomp, then the room goes dead silent", 1.0, 0.5, "start", 12),
    ("every", "soft foam panels slapping onto walls, several quick thuds", 1.0, 0.4, "start", 12),
    ("vent", "metal vent cover clattering down onto a tile floor", 1.2, 0.6, "start", 13),
    ("todd", "record scratch", 0.8, 0.5, "end", 13),
]

LINES = [
    'You just want to take a shit in peace. But your bitch-ass roommate Todd keeps walking in to "talk."',
    "So you put a lock on the door. Genius!",
    "But Todd just pops it open with a fucking butter knife.",
    "So you install a deadbolt. Much better!",
    "Except Todd takes the whole fucking door off the hinges.",
    "So you flip the hinges to the inside. No pins to pull. Clever!",
    "But Todd slides his phone under the door... and FaceTimes you. With his mom.",
    "So you add a rubber sweep. No gap. Nothing gets in.",
    "Except Todd climbs in through the fucking window.",
    "So you get frosted glass with bars. Perfect!",
    "Now he just stands outside narrating. Like a fucking nature documentary.",
    "So you soundproof the whole room. Foam on every wall.",
    "Now you can finally shit in peace... Then the vent opens. It's fucking Todd.",
]

GUY = dict(shirt=(0.3, 0.5, 0.78), pants=(0.93, 0.74, 0.6))      # bare legs: the jeans are round the ankles
YOU = ((0.84, 0.3, 0), -90)                                       # on the toilet, facing -X (toward the tub)
TOILET_SIT = {"hipR": (-80, 0, -6), "hipL": (-80, 0, 6), "kneeR": (80, 0, 0), "kneeL": (80, 0, 0),
              "shoulderR": (-50, 0, -15), "elbowR": (-70, 0, 0), "shoulderL": (-20, 0, 8), "elbowL": (-45, 0, 0),
              "_pelvis_z": 0.6}
TOILET_THUMB = dict(TOILET_SIT, shoulderL=(-45, 0, 18), elbowL=(-75, 0, 0), head=(0, 0, 28))
TOILET_RELAX = dict(TOILET_SIT, shoulderR=(5, 8, 0), elbowR=(-8, 0, 0), shoulderL=(5, -8, 0),
                    elbowL=(-8, 0, 0), torso=(14, 0, 0), head=(-22, 0, 10))
TOILET_ZEN = dict(TOILET_SIT, shoulderR=(-25, 0, -25), elbowR=(-40, 0, 0), shoulderL=(-25, 0, 25),
                  elbowL=(-40, 0, 0), head=(-6, 0, -30))
TODD_SIT = {"hipR": (-88, 0, -8), "hipL": (-88, 0, 8), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
            "shoulderR": (-60, 0, -20), "elbowR": (-80, 0, 0), "_pelvis_z": 0.66}
TODD_SPOON = dict(TODD_SIT, shoulderR=(-75, 0, 30), elbowR=(-110, 0, 0), head=(-8, 0, 0))
WIDE = ((0.0, -2.6, 1.4), (0.0, 0.45, 1.0), 24)
MED = ((0.05, -1.35, 1.35), (0.78, 0.3, 1.0))      # you on the toilet


def _hits(words, prefix, end=False):
    import re
    return [(w[2] if end and len(w) > 2 else w[1]) for w in words
            if re.sub(r"[^a-z]", "", w[0].lower()).startswith(prefix)]


def _w(words, prefix, default, end=False, nth=0):
    h = _hits(words, prefix, end)
    return h[nth] if len(h) > nth else default


def _you(pose=TOILET_SIT, phone=True):
    import math
    from kit import Person, box
    p = Person("you", loc=YOU[0], **GUY)
    p.root.rotation_euler = (0, 0, math.radians(YOU[1]))
    p.pose(1, pose)
    box((0.2, 0.46, 0.12), (YOU[0][0] - 0.47, YOU[0][1], 0.07), (0.22, 0.32, 0.58), bevel=0.04)   # jeans at ankles
    if phone:
        ph = box((0.07, 0.012, 0.14), (0, -0.04, -0.02), (0.08, 0.08, 0.09), p.hand("R"), bevel=0.006)
        box((0.06, 0.004, 0.12), (0, -0.048, -0.02), (0.5, 0.75, 0.95), p.hand("R"), bevel=0, emit=1.2)
        del ph
    return p


def _hold(p, f0, f1, pose):
    p.pose(f0, pose)
    p.pose(f1, pose)


def _eyes_closed(p, f0=1, f1=None):
    from kit import key
    for e in p.eyes:
        key(e, f0, scale=(1, 1, 0.12))
        if f1 is not None:
            key(e, f1 - 1, scale=(1, 1, 0.12))
            key(e, f1 + 2, scale=(1.3, 1.3, 1.3))


def _wide(n, push=0.12):
    from kit import camera, push_in
    cam, tgt = camera(WIDE[1], offset=tuple(a - b for a, b in zip(WIDE[0], WIDE[1])), lens=WIDE[2])
    push_in(cam, 1, n, push)
    return cam, tgt


def _door_swing(d, f0, f1, a0, a1):
    import math
    from kit import key
    key(d["pivot"], f0, rot=(0, 0, math.radians(a0)))
    key(d["pivot"], f1, rot=(0, 0, math.radians(a1)))


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: Todd bursts in with cereal, sits on the tub and chats. You, frozen on the toilet."""
    import math
    from kit import Todd, bathroom_set, key
    d = bathroom_set()
    key(d["pivot"], 1, rot=(0, 0, math.radians(-40)))
    key(d["pivot"], 5, rot=(0, 0, math.radians(-112)))
    key(d["pivot"], 9, rot=(0, 0, math.radians(-100)))
    you = _you()
    you.brows_up(1, 0.04)
    key(you.mouth, 1, scale=(0.6, 1, 3.2))                  # frozen "o" mouth
    for e in you.eyes:
        key(e, 1, scale=(1.35, 1.35, 1.35))
    t = Todd(loc=(0.05, 1.55, 0))
    walk_end = 34
    path = [(1, (0.05, 1.55, 0), 0), (14, (0.0, 0.95, 0), 20), (26, (-0.3, 0.5, 0), 60), (walk_end, (-0.6, 0.38, 0), 90)]
    for i, (f, loc, rz) in enumerate(path):
        key(t.root, f, loc=loc, rot=(0, 0, math.radians(rz)))
        t.pose(f, "walk_a" if i % 2 == 0 else "walk_b")
    for f in range(4, walk_end, 8):
        t.pose(f, "walk_b" if (f // 8) % 2 == 0 else "walk_a")
    t.pose(walk_end + 4, TODD_SIT)
    talk_f = _w(words, "talk", n - 30)
    f = walk_end + 10
    alt = False
    while f < n - 6:                                       # spoon to mouth, chew, gesture, chew
        t.pose(f, TODD_SPOON if alt else TODD_SIT)
        alt = not alt
        f += 16
    t.pose(talk_f, dict(TODD_SIT, shoulderR=(-100, 0, -10), elbowR=(-60, 0, 0), head=(-10, 0, 20)))
    t.chew(walk_end + 6, n - 4, rate=5)
    key(t.head, walk_end + 2, rot=(0, 0, 0))
    key(t.head, walk_end + 12, rot=(math.radians(-6), 0, math.radians(18)))
    cam, tgt = _wide(n, 0.14)


def shot_2(n, words):
    """Close-up: your (very long) arm pushes the lock button. Click. Cut: proud thumbs up."""
    import math
    from kit import bathroom_set, camera, cut, key, prop_arm
    from mathutils import Vector
    d = bathroom_set()
    lock_f = _w(words, "lock", 26)
    gen_f = _w(words, "genius", n - 30)
    btn = Vector((-0.27, 1.163, 0.95))
    arm = prop_arm(btn + Vector((0.05, -0.07, -0.01)), (1.0, -0.55, -0.05), sleeve=GUY["shirt"])
    key(arm, 1, loc=btn + Vector((0.6, -0.4, -0.05)))
    key(arm, lock_f - 6, loc=btn + Vector((0.06, -0.09, -0.01)))
    key(arm, lock_f, loc=btn + Vector((0.05, -0.06, -0.01)))
    key(d["button"], lock_f - 1, loc=d["button"].location.copy())
    b = d["button"].location.copy()
    b.y += 0.012
    key(d["button"], lock_f + 1, loc=b)
    key(arm, lock_f + 8, loc=btn + Vector((0.07, -0.12, -0.01)))
    you = _you(TOILET_SIT)
    you.auto_blink(n)
    _hold(you, gen_f, n, TOILET_THUMB)
    you.pose(gen_f + 8, dict(TOILET_THUMB, head=(12, 0, 28)))       # proud nod
    you.pose(gen_f + 16, TOILET_THUMB)
    key(you.mouth, gen_f, scale=(1.7, 1, 1.6))
    you.brows_up(gen_f, 0.03)
    cam, tgt = camera((-0.27, 1.2, 0.95), offset=(0.25, -0.6, 0.1), lens=40)
    key(cam, 1, loc=(0.08, 0.42, 1.12))
    key(cam, gen_f - 1, loc=(0.03, 0.5, 1.1))
    cam.data.lens = 32
    cut(cam, tgt, gen_f, MED[0], MED[1], lens=30)
    key(cam, n, loc=(0.08, -1.2, 1.33))


def shot_3(n, words):
    """Hallway: Todd slides a butter knife into the release hole, twist, click, door swings open."""
    import math
    from kit import Todd, bathroom_set, butter_knife, camera, key
    from mathutils import Vector
    d = bathroom_set()
    you = _you()
    you.auto_blink(n)
    pops_s, pops_e = _w(words, "pops", 26), _w(words, "pops", 34, end=True)
    open_e = _w(words, "open", 46, end=True)
    knife_e = _w(words, "knife", n - 15, end=True)
    t = Todd(loc=(-0.8, 1.68, 0), rot_z=math.radians(70))
    reach = {"shoulderR": (-48, 0, 6), "elbowR": (-18, 0, 0), "torso": (-6, 0, 0), "head": (10, 0, 0)}
    t.pose(1, reach)
    t.pose(open_e + 2, reach)
    t.pose(open_e + 10, {"shoulderR": (-20, 0, -10), "elbowR": (-30, 0, 0), "head": (0, 0, -60)})
    t.chew(open_e + 10, n - 3, rate=5)
    hole = Vector((-0.27, 1.437, 0.95))
    k = butter_knife(None, hole + Vector((0, 0.25, 0.03)), s=2.0)
    key(k, 1, loc=hole + Vector((-0.08, 0.5, 0.08)), rot=(0, 0, 0))
    key(k, pops_s, loc=hole + Vector((0, 0.2, 0)), rot=(0, 0, 0))
    key(k, pops_e, loc=hole + Vector((0, 0.2, 0)), rot=(0, math.pi / 2, 0))     # twist
    key(k, open_e - 2, loc=hole + Vector((0, 0.2, 0)), rot=(0, math.pi / 2, 0))
    key(k, open_e + 4, loc=hole + Vector((-0.15, 0.5, -0.1)), rot=(0, math.pi / 2, 0.6))
    key(d["pivot"], 1, rot=(0, 0, 0))
    key(d["pivot"], open_e, rot=(0, 0, 0))
    key(d["pivot"], open_e + 14, rot=(0, 0, math.radians(-92)))
    cam, tgt = camera((-0.15, 1.3, 1.0), offset=(-0.2, 1.75, 0.3), lens=30)
    cam.data.lens = 26
    key(cam, 1, loc=(0.25, 3.3, 1.5))
    key(tgt, 1, loc=(-0.45, 1.4, 1.0))
    key(cam, open_e, loc=(0.25, 3.35, 1.5))
    key(tgt, open_e, loc=(-0.4, 1.38, 1.0))
    key(tgt, open_e + 14, loc=(0.15, 1.0, 0.95))           # pan to reveal you on the toilet
    key(cam, n, loc=(0.25, 3.45, 1.52))
    del knife_e


def shot_4(n, words):
    """A brass deadbolt pops onto the door, the thumb-turn spins: CLUNK. Cut: you relax, hands behind head."""
    import math
    from kit import bathroom_set, camera, cut, grow, key, prop_arm
    from mathutils import Vector
    d = bathroom_set()
    inst_f = _w(words, "install", 12)
    db_e = _w(words, "deadbolt", 40, end=True)
    much_f = _w(words, "much", n - 30)
    grow(d["deadbolt"], inst_f, dur=8, axis=1)
    turn_c = Vector((-0.27, 1.25, 1.25))
    arm = prop_arm(turn_c + Vector((0.04, -0.12, 0)), (1.0, -0.6, -0.1), sleeve=GUY["shirt"], finger=False)
    key(arm, 1, loc=turn_c + Vector((0.7, -0.5, -0.1)))
    key(arm, db_e - 10, loc=turn_c + Vector((0.04, -0.12, 0)))
    key(arm, db_e - 2, rot=arm.rotation_euler.copy())
    r = arm.rotation_euler.copy()
    key(d["turn"], db_e - 3, rot=(0, 0, 0))
    key(d["turn"], db_e, rot=(0, math.pi / 2, 0))
    key(d["bolt"], db_e - 3, loc=(-0.04, 0, 0))
    key(d["bolt"], db_e, loc=(-0.1, 0, 0))
    key(arm, db_e + 8, loc=turn_c + Vector((0.6, -0.5, -0.1)))
    del r
    you = _you(TOILET_SIT)
    you.auto_blink(n)
    you.pose(much_f, TOILET_SIT)
    you.pose(much_f + 8, TOILET_RELAX)
    you.pose(n, TOILET_RELAX)
    _eyes_closed(you, much_f + 8)
    key(you.mouth, much_f + 8, scale=(1.6, 1, 1.3))
    cam, tgt = camera((-0.27, 1.25, 1.22), offset=(0.25, -0.55, 0.08), lens=42)
    key(cam, much_f - 1, loc=(-0.05, 0.75, 1.3))
    cut(cam, tgt, much_f, MED[0], MED[1], lens=30)
    key(cam, n, loc=(0.08, -1.2, 1.33))


def shot_5(n, words):
    """Hallway: Todd pops the three hinge pins, lifts the whole door off and balances it on his head."""
    import math
    from kit import Todd, bathroom_set, camera, fly, key, screwdriver
    from mathutils import Vector
    d = bathroom_set()
    pin_fs = [_w(words, "takes", 20), _w(words, "whole", 34), _w(words, "fucking", 48)]
    door_f = _w(words, "door", 62)
    t = Todd(loc=(0.95, 1.7, 0), rot_z=math.radians(-90))
    work = {"shoulderR": (-75, 0, 0), "elbowR": (-45, 0, 0), "torso": (-6, 0, 0), "head": (10, 0, 0)}
    sd = screwdriver(None, (0.0, 0.0, 0.0))
    order = [2, 1, 0]                                      # top pin first, then middle, then bottom
    for i, f in enumerate(pin_fs):
        pin = d["pins"][order[i]]
        z = pin.location.z
        key(sd, max(1, f - 8), loc=(0.5, 1.36, z + 0.25), rot=(0, 0, 0))
        key(sd, f - 1, loc=(0.47, 1.36, z - 0.06 + 0.13), rot=(0, 0, 0))
        key(sd, f + 2, loc=(0.47, 1.36, z - 0.02 + 0.13), rot=(0, 0, 0))
        p0 = pin.location.copy()
        key(pin, f - 1, loc=p0)
        fly(pin, f, f + 14, p0, p0 + Vector((0.5, 0.5, -p0.z + 0.01)), arc=0.35, spin=(500, 200, 0))
        t.pose(f - 6, dict(work, elbowR=(-60, 0, 0)))
        t.pose(f, work)
    key(sd, door_f - 2, loc=(0.6, 1.5, 0.9))
    key(sd, door_f + 4, loc=(0.6, 1.5, -1.0))
    # lift the door: up off the hinges, swing out, onto Todd's head like a waiter's tray
    key(d["pivot"], door_f - 1, loc=(0.45, 1.3, 0), rot=(0, 0, 0))
    key(d["pivot"], door_f + 6, loc=(0.47, 1.36, 0.08), rot=(0, 0, 0))
    key(d["pivot"], door_f + 18, loc=(1.35, 1.48, 2.02), rot=(math.radians(-90), 0, 0))
    key(t.root, door_f + 6, loc=(0.95, 1.7, 0), rot=(0, 0, math.radians(-90)))
    key(t.root, door_f + 18, loc=(0.95, 2.51, 0), rot=(0, 0, math.radians(-124)))
    key(t.root, n, loc=(0.95, 2.51, 0), rot=(0, 0, math.radians(-124)))
    t.pose(door_f + 6, {"shoulderR": (-175, 0, 0), "elbowR": (-20, 0, 0)})
    t.pose(door_f + 18, {"shoulderR": (-170, 0, 10), "elbowR": (-30, 0, 0), "head": (-5, 0, 0)})
    t.pose(n, {"shoulderR": (-170, 0, 10), "elbowR": (-30, 0, 0), "head": (-5, 0, 8)})
    t.chew(door_f + 18, n - 2, rate=5)
    cam, tgt = camera((0.55, 1.45, 1.1), offset=(-0.75, 1.35, 0.35), lens=26)
    key(cam, 1, loc=(-0.25, 2.8, 1.45))
    key(tgt, 1, loc=(0.55, 1.45, 1.1))
    key(cam, door_f + 4, loc=(-0.3, 2.9, 1.45))
    key(tgt, door_f + 4, loc=(0.6, 1.5, 1.1))
    key(cam, door_f + 18, loc=(-0.65, 3.5, 1.65))
    key(tgt, door_f + 18, loc=(0.85, 2.25, 1.6))
    key(cam, n, loc=(-0.7, 3.55, 1.65))


def shot_6(n, words):
    """Inside: the hinges are on YOUR side now (they pop into place). Cut: thumbs up from the toilet."""
    from kit import bathroom_set, camera, cut, grow, key
    d = bathroom_set(hinges_inside=True)
    for h, w in zip(d["hinges"], ("flip", "hinges", "inside")):
        grow(h, _w(words, w, 10), dur=6, axis=2)
    for p, w in zip(d["pins"], ("no", "pins", "pull")):
        grow(p, _w(words, w, 60), dur=6, axis=2)
    clev = _w(words, "clever", n - 30)
    you = _you(TOILET_SIT)
    you.auto_blink(n)
    _hold(you, clev, n, TOILET_THUMB)
    you.pose(clev + 8, dict(TOILET_THUMB, head=(12, 0, 28)))
    you.pose(clev + 16, TOILET_THUMB)
    key(you.mouth, clev, scale=(1.7, 1, 1.6))
    you.brows_up(clev, 0.03)
    cam, tgt = camera((0.45, 1.25, 1.0), offset=(-0.32, -0.6, 0.25), lens=36)
    key(cam, 1, loc=(0.13, 0.65, 1.25))
    key(cam, clev - 1, loc=(0.16, 0.72, 1.22))
    cut(cam, tgt, clev, MED[0], MED[1], lens=30)
    key(cam, n, loc=(0.08, -1.2, 1.33))


def shot_7(n, words):
    """A phone slides in under the door. Top-down: it's FaceTiming you. Todd AND his mom."""
    import math
    from kit import bathroom_set, camera, cut, facetime_phone, key, key_input
    d = bathroom_set(hinges_inside=True)
    _you()
    sl = _w(words, "slides", 10)
    door_e = _w(words, "door", 50, end=True)
    ft = _w(words, "facetimes", 70)
    mom = _w(words, "mom", n - 20)
    ph = facetime_phone((0.05, 1.75, 0.003), rot_z=0.0, s=1.8)
    key(ph["root"], 1, loc=(0.05, 1.75, 0.003), rot=(0, 0, 0))
    key(ph["root"], sl, loc=(0.05, 1.75, 0.003), rot=(0, 0, 0))
    key(ph["root"], door_e, loc=(0.08, 0.72, 0.003), rot=(0, 0, math.radians(380)))
    key(ph["root"], door_e + 4, loc=(0.085, 0.69, 0.003), rot=(0, 0, math.radians(375)))
    key_input(ph["screen_mat"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], ft - 1, 0.0)
    key_input(ph["screen_mat"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], ft, 1.4)
    for f in range(ft, min(n - 2, ft + 30), 4):           # buzzing
        key(ph["root"], f, rot=(0, 0, math.radians(375 + (3 if (f // 4) % 2 else -3))))
    hand = ph["mom_hand"]
    for i, f in enumerate(range(mom - 2, n, 4)):             # mom waving
        key(hand, f, loc=(0.01 + (0.003 if i % 2 else -0.003), -0.006, 0.002))
    cam, tgt = camera((0.05, 1.3, 0.04), offset=(-0.05, -1.0, 0.16), lens=30)
    key(cam, ft - 1, loc=(0.0, 0.25, 0.2))
    cut(cam, tgt, ft, (0.085, 0.52, 0.62), (0.085, 0.69, 0.0), lens=35)
    key(cam, n, loc=(0.085, 0.56, 0.5))
    cam.data.dof.use_dof = False


def shot_8(n, words):
    """A rubber door sweep seals the gap. Cut to the hallway: Todd's phone bumps it... and bounces back."""
    import math
    from kit import bathroom_set, camera, cut, facetime_phone, key
    d = bathroom_set(hinges_inside=True)
    _you()
    sw = _w(words, "sweep", 25)
    noth = _w(words, "nothing", n - 35)
    gets = _w(words, "gets", n - 20)
    s = d["sweep"]
    base = s.location.copy()
    up = base.copy()
    up.z += 0.08
    key(s, 1, loc=up, scale=(1, 1, 0.001))
    key(s, sw - 1, loc=up, scale=(1, 1, 0.001))
    key(s, sw + 4, loc=base, scale=(1, 1, 1))
    ph = facetime_phone((0.05, 1.75, 0.003), s=1.8)
    key_input = __import__("kit").key_input
    key_input(ph["screen_mat"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], 1, 1.4)
    for i, f in enumerate(range(noth, gets + 14, 5)):           # bonk... bonk... bonk
        key(ph["root"], f, loc=(0.05, 1.47 if i % 2 else 1.62, 0.003), rot=(0, 0, math.radians(3 if i % 2 else -3)))
    key(ph["root"], gets + 20, loc=(0.1, 1.95, 0.003), rot=(0, 0, math.radians(25)))     # gives up
    cam, tgt = camera((0.05, 1.28, 0.06), offset=(-0.05, -1.0, 0.16), lens=30)
    key(cam, 1, loc=(0.0, 0.28, 0.22))
    key(cam, noth - 1, loc=(0.02, 0.5, 0.17))
    cut(cam, tgt, noth, (-0.25, 2.35, 0.32), (0.05, 1.45, 0.05), lens=34)
    key(cam, n, loc=(-0.2, 2.2, 0.28))


def shot_9(n, words):
    """Todd squeezes in head-first through the tiny window, cereal held perfectly level."""
    import math
    from kit import Todd, bathroom_set, camera, cereal_bowl, key
    d = bathroom_set(hinges_inside=True, window="open")
    _you()
    win = _w(words, "window", n - 20)
    t = Todd(loc=(-3.7, 0.52, 1.72), bowl=False)
    t.root.rotation_euler = (0, math.pi / 2, 0)
    superman = {"shoulderR": (-178, 0, 0), "shoulderL": (-178, 0, 0), "elbowR": (-5, 0, 0), "elbowL": (-5, 0, 0),
                "hipR": (8, 0, 0), "hipL": (-8, 0, 0), "head": (-30, 0, 0)}
    t.pose(1, superman)
    cereal_bowl(t.root, (0.3, -0.05, 2.25), rot=(0, -math.pi / 2, 0))
    key(t.root, 1, loc=(-3.7, 0.52, 1.72))
    key(t.root, win, loc=(-2.6, 0.52, 1.72))
    key(t.root, n, loc=(-2.25, 0.52, 1.72))
    for i, f in enumerate(range(1, n, 6)):                       # wriggle
        key(t.torso, f, rot=(0, 0, math.radians(6 if i % 2 else -6)))
    t.chew(win, n - 2, rate=5)
    cam, tgt = camera((-1.0, 0.52, 1.6), offset=(1.35, -1.35, -0.15), lens=26)
    key(cam, 1, loc=(0.35, -0.83, 1.45))
    key(cam, n, loc=(0.2, -0.65, 1.47))


def shot_10(n, words):
    """Frosted glass + bars. Then Todd's blurry silhouette smooshes against the glass."""
    from kit import ball, bathroom_set, camera, grow, key
    d = bathroom_set(hinges_inside=True, window="frosted")
    fr = _w(words, "frosted", 15)
    bars_f = _w(words, "bars", 45)
    perf = _w(words, "perfect", n - 25)
    grow(d["sash"], fr, dur=6, axis=1)
    grow(d["bars"], bars_f, dur=5, axis=2)
    key(d["bars"], bars_f - 1, scale=(0.001, 0.001, 0.001))
    key(d["bars"], bars_f + 3, scale=(1, 1, 1.15))
    key(d["bars"], bars_f + 5, scale=(1, 1, 1))
    sil = ball(0.001, (-1.237, 0.52, 1.7), (0.5, 0.55, 0.6))
    grey = (0.3, 0.34, 0.42)
    ball(0.16, (0, 0.0, 0.12), grey, sil, scale=(0.08, 1, 1.15))                 # head
    ball(0.3, (0, 0.0, -0.32), grey, sil, scale=(0.08, 1, 0.55))                 # shoulders
    for sy in (-1, 1):
        ball(0.07, (0, sy * 0.27, 0.1), grey, sil, scale=(0.08, 1, 1.3))         # hands pressed on glass
    key(sil, 1, scale=(1, 0.001, 0.001))
    key(sil, perf - 2, scale=(1, 0.001, 0.001))
    key(sil, perf + 3, scale=(1, 1.1, 1.1))
    key(sil, perf + 8, scale=(1, 1.22, 1.05))                                     # smoosh
    key(sil, n, scale=(1, 1.25, 1.03))
    cam, tgt = camera((-1.25, 0.52, 1.65), offset=(1.2, -0.45, -0.05), lens=30)
    key(cam, 1, loc=(-0.05, 0.07, 1.6))
    key(cam, n, loc=(-0.25, 0.15, 1.62))


def shot_11(n, words):
    """Outside: Todd in a safari hat whispers into a mic at the window. The pigeon watches. Lower-third."""
    import math
    from kit import Todd, bathroom_set, camera, cam_text, handheld_mic, hide_until, key, pigeon, safari_hat
    d = bathroom_set(hinges_inside=True, window="frosted")
    t = Todd(loc=(-1.95, 0.32, 0), rot_z=math.radians(80))
    lean = {"torso": (-14, 0, 0), "head": (-8, 0, -15), "shoulderR": (-55, 0, -25), "elbowR": (-115, 0, 0),
            "hipR": (-6, 0, 0), "hipL": (6, 0, 0)}
    t.pose(1, lean)
    t.pose(n, dict(lean, torso=(-18, 0, 0)))
    safari_hat(t.head, (0, 0.02, 0.3), s=0.95)
    handheld_mic(t.hand("R"), (0, -0.02, 0.05), rot=(math.radians(-60), 0, 0))
    t.talk(1, n - 2, rate=7)
    for lid in t.lids:
        key(lid, 1, scale=(1, 1, 0.35))                                          # wide-eyed wonder
    pg, neck = pigeon((-1.45, 0.94, 1.33), s=1.1, rot_z=math.radians(-120))
    key(neck, 1, rot=(0, 0, 0))
    key(neck, n // 2, rot=(0, 0, math.radians(35)))
    key(neck, n // 2 + 3, rot=(0, 0, math.radians(-10)))
    cam, tgt = camera((-1.6, 0.5, 1.4), offset=(-1.0, -2.6, 0.25), lens=30)
    key(cam, 1, loc=(-2.6, -2.1, 1.65))
    key(cam, n, loc=(-2.5, -1.85, 1.62))
    cam.data.dof.use_dof = False
    like = _w(words, "narrating", 30)
    lt = cam_text(cam, "THE MALE...\nIS PUSHING.", (0, 0.38, -1.0), size=0.075)
    hide_until(lt, like, show=True)


def shot_12(n, words):
    """Black egg-crate foam slams onto every wall. You, eyes closed, finally at peace."""
    from kit import add_foam, bathroom_set, grow
    d = bathroom_set(hinges_inside=True, window="frosted")
    f = add_foam(d)
    sp = _w(words, "soundproof", 10)
    grow(f["back"], sp, dur=6)
    grow(f["door"], sp + 2, dur=6)
    grow(f["left"], _w(words, "foam", 70), dur=6)
    grow(f["right"], _w(words, "every", 90), dur=6)
    you = _you(TOILET_SIT, phone=False)
    you.pose(1, TOILET_SIT)
    you.pose(sp + 10, TOILET_ZEN)
    you.pose(n, TOILET_ZEN)
    _eyes_closed(you, sp + 10)
    _wide(n, 0.16)


def shot_13(n, words):
    """Peace... then the vent cover drops and Todd hangs out of the ceiling, upside down, eating cereal."""
    import math
    from kit import Todd, bathroom_set, camera, cereal_bowl, cyl, ball, fly, key, SKIN
    d = bathroom_set(ceiling=True, hinges_inside=True, window="frosted", foam=True)
    vent_f = _w(words, "vent", 100)
    fk = _w(words, "fucking", n - 40)
    you = _you(TOILET_ZEN, phone=False)
    you.pose(vent_f, TOILET_ZEN)
    you.pose(vent_f + 6, dict(TOILET_SIT, head=(-35, 0, -10), shoulderL=(-30, 0, 30), elbowL=(-60, 0, 0)))
    you.pose(n, dict(TOILET_SIT, head=(-38, 0, -10), shoulderL=(-30, 0, 30), elbowL=(-60, 0, 0)))
    _eyes_closed(you, 1, vent_f + 2)
    key(you.mouth, vent_f + 3, scale=(0.6, 1, 3.0))
    you.brows_up(vent_f + 3, 0.045)
    g = d["grate"]
    p0 = g.location.copy()
    key(g, vent_f - 1, loc=p0, rot=(0, 0, 0))
    fly(g, vent_f, vent_f + 12, p0, (0.15, 0.05, 0.02), arc=0.1, spin=(80, 25, 40))
    vx, vy = 0.3, 0.3
    t = Todd(loc=(vx, vy, 4.6), bowl=False)
    t.root.rotation_euler = (0, math.pi, 0)
    t.pose(1, {"shoulderR": (0, 0, 0), "shoulderL": (0, 0, 0), "head": (0, 0, 0)})
    key(t.root, fk - 1, loc=(vx, vy, 4.6))
    key(t.root, fk + 5, loc=(vx, vy, 4.02))
    key(t.root, fk + 9, loc=(vx, vy, 4.1))
    t.chew(fk + 6, n - 1, rate=5)
    # his arm comes down through the vent holding the cereal, perfectly level
    arm = cyl(0.001, 0.001, (vx + 0.17, vy - 0.1, 3.0), SKIN)
    cyl(0.055, 0.7, (0, 0, 0.0), SKIN, arm)
    ball(0.065, (0, 0, -0.36), SKIN, arm)
    cereal_bowl(arm, (0, 0, -0.42), rot=(0, 0, 0))
    key(arm, fk + 1, loc=(vx + 0.17, vy - 0.1, 3.0))
    key(arm, fk + 8, loc=(vx + 0.17, vy - 0.1, 2.3))
    cam, tgt = camera((0.5, 0.3, 1.3), offset=(-0.75, -1.55, -0.2), lens=24)
    key(cam, 1, loc=(-0.2, -1.2, 1.1))
    key(tgt, 1, loc=(0.6, 0.3, 1.25))
    key(cam, vent_f, loc=(-0.15, -1.05, 1.1))
    key(tgt, vent_f, loc=(0.6, 0.3, 1.25))
    key(tgt, vent_f + 8, loc=(0.45, 0.3, 1.75))
    key(cam, vent_f + 8, loc=(-0.2, -1.15, 1.0))
    key(cam, n, loc=(-0.12, -1.0, 1.05))
