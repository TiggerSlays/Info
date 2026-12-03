"""Episode 006: "Unexpected item in the bagging area" (rotisserie)  — script: ep006_script.md

Lines 3 and 8 are THE MACHINE (premade voice + robot filter), everything else is Dan."""

TITLE = "Send this to someone who's lost a fight to a self-checkout"

# Sounds come from myinstants.com ("mi:" + pinned clip path; see myinstants.py).
SIZZLE = "mi:/media/sounds/sizzle-cooking.mp3"
BEEP = "mi:/media/sounds/barcode.mp3"

SFX = {
    1: [(BEEP, 0.0, 0.6, 0.5), (SIZZLE, 0.0, 3.0, 0.25), ("mi:/media/sounds/record-scratch-clean.mp3", 0.94, 0.8, 0.5)],
    2: [("mi:/media/sounds/y2mate_S1LPbpU.mp3", 0.0, 0.8, 0.45), ("mi:/media/sounds/elevator-music.mp3", 0.15, 3.0, 0.15)],
    3: [("mi:/media/sounds/windows-error-sound_9PcNR0C.mp3", 0.0, 0.8, 0.4)],
    5: [("mi:/media/sounds/meme-violin-sad-violin.mp3", 0.3, 2.5, 0.3)],
    7: [("mi:/media/sounds/paper-ripping.mp3", 0.62, 1.0, 0.35)],
    9: [("mi:/media/sounds/clock-ticking-fast.mp3", 0.0, 3.0, 0.35)],
    10: [("mi:/media/sounds/prison-door-closing-sound-effect.mp3", 0.0, 1.5, 0.45)],
    12: [(SIZZLE, 0.0, 3.0, 0.25)],
    13: [(SIZZLE, 0.0, 3.0, 0.2), ("mi:/media/sounds/fork-16.mp3", 0.6, 1.0, 0.25)],
}

WORD_SFX = [
    ("eat", "mi:/media/sounds/chomp-chomp.mp3", 1.0, 0.5, "start", 4),
    ("dad", "mi:/media/sounds/aaaaaaaa-bird.mp3", 1.5, 0.4, "end", 4),
    ("self", "mi:/media/sounds/dramatic-boomer.mp3", 1.5, 0.45, "start", 6),
    ("guilty", "mi:/media/sounds/gavel.mp3", 0.8, 0.55, "start", 8),
    ("receipt", "mi:/media/sounds/cashier-receipt-servo-sound-effect.mp3", 1.5, 0.4, "start", 8),
    ("once", BEEP, 0.6, 0.6, "start", 11, 0),
    ("buys", "mi:/media/sounds/cash-register-sound-effect-meme-mp3.mp3", 1.0, 0.5, "start", 12),
    ("kids", "mi:/media/sounds/ominous-bell.mp3", 2.0, 0.45, "start", 13),
]

CAPTION_COLORS = {3: "0x5CE1FF", 8: "0x5CE1FF"}          # the machine talks in cyan

LINES = [
    "You're a fucking rotisserie chicken now. Seven ninety-nine. And honestly? Never been fucking happier.",
    "This morning, you just wanted one fucking banana.",
    "Unexpected item in the bagging area.",
    "So you eat the banana... It was a dad.",
    "His widow sues you. For everything. Even the fucking peel.",
    "The judge? A fucking self-checkout. In a wig.",
    "Your lawyer is a pigeon. He's not even fucking licensed. He's eating the evidence.",
    "Guilty. Would you like a receipt?",
    "Sentence? Life in the bagging area. Your one phone call? A fucking price check.",
    "Eleven years later you get out... with a fucking barcode on your face.",
    "The deli guy scans you. Once. Just once.",
    "So now you're a rotisserie chicken. And guess who buys you.",
    "[whispers] The banana's widow... She brings the kids.",
]

GUY = dict(shirt=(0.3, 0.5, 0.78), pants=(0.2, 0.22, 0.3))
KIOSK = ((0.3, 1.6, 0), -25)            # store self-checkout position, rotation
ME = ((-0.6, 0.95, 0), 70)              # where you stand at the checkout
BAG = (1.07, 1.24, 0.88)                # bagging-area shelf (world)


def _hits(words, prefix, end=False):
    import re
    return [(w[2] if end and len(w) > 2 else w[1]) for w in words
            if re.sub(r"[^a-z]", "", w[0].lower()).startswith(prefix)]


def _first(words, prefix, default, end=False):
    h = _hits(words, prefix, end)
    return h[0] if h else default


def _store():
    import math
    from kit import self_checkout, supermarket_set
    supermarket_set()
    return self_checkout(KIOSK[0], rot_z=math.radians(KIOSK[1]))


def _me(**kw):
    import math
    from kit import Person
    p = Person("you", loc=ME[0], **GUY, **kw)
    p.root.rotation_euler = (0, 0, math.radians(ME[1]))
    return p


def _paper_bag(loc):
    from kit import box, empty
    root = empty("bag", loc)
    tan = (0.78, 0.6, 0.38)
    box((0.34, 0.24, 0.02), (0, 0, 0.01), tan, root, bevel=0)
    for (sx, sy, x, y) in ((0.34, 0.02, 0, -0.11), (0.34, 0.02, 0, 0.11), (0.02, 0.24, -0.16, 0), (0.02, 0.24, 0.16, 0)):
        box((sx, sy, 0.36), (x, y, 0.18), tan, root, bevel=0)
    return root


def _hot_case_scene():
    from kit import Person, box, camera, reset_scene, rotisserie_case, supermarket_set
    supermarket_set()
    rotisserie_case((0, 1.0, 0))
    box((3.6, 0.5, 0.06), (0, 0.15, 0.93), (0.85, 0.85, 0.86), bevel=0.01, metal=0.4, rough=0.3)  # counter lip


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """COLD OPEN: you on the rotisserie spit, thumbs up, winking at a kid."""
    import math
    from kit import Person, camera, key, spit_person
    _hot_case_scene()
    spit, you = spit_person((0, 1.0, 0), n, period=150)
    you.pose(1, "thumbs_up")
    you.brows_up(1, 0.025)
    key(you.mouth, 1, scale=(1.6, 1, 2.2))                 # big happy grin
    wink_f = min(n - 8, 146)
    key(you.eyes[1], wink_f - 2, scale=(1, 1, 1))
    key(you.eyes[1], wink_f + 1, scale=(1, 1, 0.1))
    key(you.eyes[1], wink_f + 8, scale=(1, 1, 0.1))
    key(you.eyes[1], wink_f + 11, scale=(1, 1, 1))
    kid = Person("kid", shirt=(0.95, 0.5, 0.2), pants=(0.2, 0.3, 0.6), hair=(0.85, 0.65, 0.3),
                 loc=(0.6, -0.3, 0), scale=0.55)
    kid.root.rotation_euler = (0, 0, math.radians(180))
    kid.pose(1, {"shoulderR": (-150, 0, 10), "shoulderL": (-150, 0, -10), "elbowR": (-20, 0, 0), "elbowL": (-20, 0, 0)})
    cam, tgt = camera((0.72, 1.0, 1.38), offset=(0.0, -0.95, 0.05), lens=35)
    key(cam, 1, loc=(0.42, -0.6, 1.42))
    key(cam, 4, loc=(0.42, -0.55, 1.42))
    key(cam, 12, loc=(0.2, -2.6, 1.45))                    # snap out: reveal the hot case + the kid
    key(cam, n, loc=(0.25, -2.3, 1.45))
    key(tgt, 1, loc=(0.42, 1.0, 1.38))
    key(tgt, 4, loc=(0.42, 1.0, 1.38))
    key(tgt, 12, loc=(0.15, 1.0, 1.3))
    key(tgt, n, loc=(0.2, 1.0, 1.32))


def shot_2(n, words):
    """Rewind: fluorescent supermarket, you at the self-checkout with one banana (it has a mustache)."""
    from kit import banana, camera, push_in, shake
    k = _store()
    me = _me()
    hold = {"shoulderR": (-45, 0, -10), "elbowR": (-65, 0, 0)}
    me.pose(1, hold)
    banana((0, -0.02, 0.02), s=1.8, kind="dad")["root"].parent = me.hand("R")
    me.brows_up(1, 0.01)
    me.auto_blink(n)
    cam, _ = camera((-0.15, 1.2, 1.35), offset=(0.05, -2.6, 0.15), lens=26)
    shake(cam, 1, 8, 0.05)
    push_in(cam, 10, n, 0.08)


def shot_3(n, words):
    """MACHINE: the screen goes yellow and stares at you."""
    import math
    from kit import SCREEN_BLUE, SCREEN_YELLOW, camera, key, kiosk_glare, push_in, screen_state
    k = _store()
    screen_state(k, 1, SCREEN_BLUE)
    screen_state(k, 3, SCREEN_YELLOW, 2.2)
    kiosk_glare(k, _first(words, "area", int(n * 0.6)))
    sx, sy = 0.3 - 0.1 * math.sin(math.radians(25)), 1.6 + 0.1 * math.cos(math.radians(25))
    cam, _ = camera((sx + 0.03, sy - 0.12, 1.6), offset=(-0.42, -1.0, 0.0), lens=40)
    push_in(cam, 1, n, 0.25)


def shot_4(n, words):
    """You eat the banana, dead-eyed. Its widow and kids pop out of the bag screaming."""
    from kit import banana, camera, hide_until, key, scream
    import math
    k = _store()
    me = _me()
    me.root.location = (0.15, 0.7, 0)
    me.root.rotation_euler = (0, 0, math.radians(55))
    hold = {"shoulderR": (-45, 0, -10), "elbowR": (-65, 0, 0)}
    bite = {"shoulderR": (-62, 0, 34), "elbowR": (-100, 0, 0), "head": (-4, 0, 0)}
    dad = banana((0, -0.02, 0.02), s=1.8, kind="dad")
    dad["root"].parent = me.hand("R")
    eat = _first(words, "eat", int(n * 0.2))
    reveal = _first(words, "dad", int(n * 0.8))
    me.pose(1, hold)
    me.pose(eat, bite)
    me.pose(eat + 6, dict(bite, head=(4, 0, 0)))
    me.pose(eat + 12, bite)
    me.pose(eat + 20, hold)
    key(dad["body"], eat + 2, scale=(1, 1, 1))
    key(dad["body"], eat + 4, scale=(1, 1, 0.55))
    key(dad["body"], eat + 13, scale=(1, 1, 0.55))
    key(dad["body"], eat + 15, scale=(1, 1, 0.01))
    hide_until(dad["root"], eat + 16, show=False)
    for f in range(eat, eat + 16, 3):
        key(me.mouth, f, scale=(1.2, 1, 3.5) if (f // 3) % 2 else (1, 1, 1))
    me.brows_up(1, -0.012)
    _paper_bag(BAG)
    fam = [banana((BAG[0] - 0.06, BAG[1] - 0.02, BAG[2] - 0.3), s=1.5, kind="widow", rot_z=-0.5)]
    for i, dx in enumerate((-0.12, 0.03, 0.12)):
        fam.append(banana((BAG[0] + dx, BAG[1] - 0.06, BAG[2] - 0.3), s=0.85, kind="kid", rot_z=-0.5))
    for i, b in enumerate(fam):
        z0 = BAG[2] - 0.3
        hide_until(b["root"], reveal - 1, show=True)
        key(b["root"], reveal - 1, loc=(b["root"].location[0], b["root"].location[1], z0))
        key(b["root"], reveal + 3 + i, loc=(b["root"].location[0], b["root"].location[1], BAG[2] + 0.36 + 0.02 * i))
        key(b["root"], reveal + 7 + i, loc=(b["root"].location[0], b["root"].location[1], BAG[2] + 0.3))
        scream(b, reveal, n)
        key(b["armL"], reveal, rot=(0, 2.6, 0))
        key(b["armR"], reveal, rot=(0, -2.6, 0))
    key(me.head, reveal, rot=(0, 0, 0))
    key(me.head, reveal + 6, rot=(0, 0, -0.5))
    me.blink(min(n - 4, reveal + 14))
    cam, _ = camera((0.62, 1.0, 1.35), offset=(-0.25, -2.2, 0.15), lens=28)


def shot_5(n, words):
    """Court. The banana widow on the stand, dabbing her eyes."""
    from kit import banana, camera, courtroom_set, key, push_in
    courtroom_set()
    w = banana((-2.0, 2.3, 1.05), s=1.6, kind="widow")
    for f in range(1, n, 16):
        key(w["armL"], f, rot=(0, 0.35, 0))
        key(w["armL"], f + 8, rot=(-0.6, 2.3, 0))
    key(w["mouth"], 1, scale=(0.8, 1, 2.5))
    cam, _ = camera((-2.0, 2.3, 1.32), offset=(0.25, -1.45, 0.05), lens=35)
    push_in(cam, 1, n, 0.12)


def shot_6(n, words):
    """The judge is a self-checkout in a powdered wig."""
    from kit import SCREEN_RED, camera, courtroom_set, key, kiosk_glare, screen_state, self_checkout
    courtroom_set()
    j = self_checkout((0, 3.4, 0.7), wig=True)
    screen_state(j, 1, SCREEN_RED, 1.8)
    hit = _first(words, "self", int(n * 0.6))
    kiosk_glare(j, hit)
    cam, tgt = camera((0, 3.3, 2.0), offset=(0.2, -4.6, -1.0), lens=28)
    key(cam, 1, loc=(0.2, -1.3, 1.0))
    key(cam, hit - 1, loc=(0.15, -0.9, 1.1))
    key(cam, hit + 3, loc=(0.05, 1.3, 1.85))               # crash zoom on the wig
    key(cam, n, loc=(0.05, 1.45, 1.88))


def shot_7(n, words):
    """Your lawyer: a pigeon in a suit, eating your case files."""
    import math
    from kit import Person, camera, chair, courtroom_set, key, papers, pigeon, push_in, tux_on_pigeon
    courtroom_set()
    p, neck = pigeon((1.0, 0.2, 0.82), s=1.6, rot_z=math.radians(-35))
    tux_on_pigeon(p)
    papers((1.45, 0.15, 0.83), n=7)
    chair((2.0, 0.85, 0), rot_z=math.radians(180))
    me = Person("you", loc=(2.0, 0.85, 0), **GUY)
    me.pose(1, "sit")
    key(me.head, 1, rot=(0, 0, 0.45))
    me.brows_up(1, 0.03, tilt=0.2)
    me.auto_blink(n)
    for f in range(4, n, 9):                               # peck peck peck
        key(neck, f, rot=(0, 0, 0.6))
        key(neck, f + 4, rot=(0.8, 0, 0.6))
        key(neck, f + 8, rot=(0, 0, 0.6))
    cam, _ = camera((1.5, 0.4, 1.0), offset=(-0.2, -2.6, 0.35), lens=28)
    push_in(cam, 1, n, 0.1)


def shot_8(n, words):
    """MACHINE: Guilty. Bang. A receipt three feet long."""
    from kit import SCREEN_RED, box, camera, courtroom_set, empty, key, screen_state, self_checkout
    courtroom_set()
    j = self_checkout((0, 3.4, 0.7), wig=True)
    screen_state(j, 1, SCREEN_RED, 2.2)
    g = _first(words, "guilty", 2)
    r = _first(words, "receipt", int(n * 0.6))
    arm = j["arm"]
    key(arm, max(1, g - 4), rot=(-0.9, 0, 0))
    key(arm, g, rot=(0.5, 0, 0))
    key(arm, g + 5, rot=(-0.5, 0, 0))
    roll = empty("receipt", (-0.25, 2.03, 1.53))          # spills over the bench and down to the floor
    box((0.14, 0.05, 0.004), (0, 0.02, 0.0), (1, 1, 0.97), roll, bevel=0, emit=0.3)
    box((0.14, 0.004, 1.5), (0, 0, -0.75), (1, 1, 0.97), roll, bevel=0, emit=0.3)
    key(roll, 1, scale=(1, 1, 0.01))
    key(roll, r - 1, scale=(1, 1, 0.01))
    key(roll, n, scale=(1, 1, 1.0))
    cam, _ = camera((0, 2.6, 1.6), offset=(0.6, -3.0, -0.2), lens=28)


def shot_9(n, words):
    """Life in the bagging area: time-lapse. Beard to the floor, cobwebs, a plant grows on your head."""
    import math
    from kit import (Person, ball, camera, cone, cyl, hide_until, key, key_energy, self_checkout, supermarket_set,
                     text, torus)
    import bpy
    supermarket_set()
    k = self_checkout((0, 1.6, 0))
    me = Person("you", loc=(0.85, 1.6, 0.36), **GUY)
    me.pose(1, "tuck")
    me.brows_up(1, -0.015)
    beard = cone(0.12, 0.02, 1.0, (0, 0, -0.5), (0.35, 0.22, 0.1))
    from kit import empty
    bp = empty("beard", (0, -0.12, 0.06), me.head)
    beard.parent = bp
    key(bp, 1, scale=(1, 1, 0.02))
    key(bp, n, scale=(1.3, 1.3, 1.0))
    plant = empty("plant", (0, 0, 0.32), me.head)
    cyl(0.01, 0.2, (0, 0, 0.1), (0.25, 0.55, 0.2), plant)
    for a in range(5):
        ball(0.05, (0.06 * math.cos(a * 1.25), 0.06 * math.sin(a * 1.25), 0.2), (0.3, 0.7, 0.25), plant,
             scale=(1, 0.5, 0.3))
    key(plant, 1, scale=0.01)
    key(plant, int(n * 0.35), scale=0.01)
    key(plant, n, scale=1.6)
    for i in range(6):                                     # cobwebs appear over time
        w = torus(0.25 + 0.05 * i, 0.003, (0.5 + 0.1 * i, 1.35, 1.0 + 0.15 * i), (0.95, 0.95, 0.95),
                  rot=(math.pi / 2, 0, 0.3 * i))
        hide_until(w, int(n * (0.2 + 0.12 * i)), show=True)
    years = 11
    for y in range(1, years + 1):                          # YEAR counter
        t = text(f"YEAR {y}", (0.6, 0.9, 2.15), (1, 0.88, 0.3), size=0.2)
        f0, f1 = 1 + int((y - 1) * n / years), int(y * n / years)
        if y > 1:
            hide_until(t, f0, show=True)
        if y < years:
            hide_until(t, f1 + 1, show=False)
    for o in bpy.data.objects:                             # day/night flicker
        if o.type == "LIGHT" and o.name.startswith("fluo"):
            for f in range(1, n, 4):
                key_energy(o, f, 450 if (f // 4) % 2 else 120)
    cam, _ = camera((0.6, 1.5, 1.2), offset=(0.0, -2.8, 0.2), lens=28)


def shot_10(n, words):
    """Eleven years later: out of prison, squinting, a barcode on your forehead."""
    from kit import Person, barcode, camera, key, prison_set, walk
    import math
    prison_set()
    me = Person("you", loc=(0, 2.6, 0), **GUY)
    barcode(me)
    out = _first(words, "out", int(n * 0.35))
    bc = _first(words, "barcode", int(n * 0.8))
    walk(me, 1, out + 10, (0, 2.6, 0), (0, 0.8, 0), step_frames=9)
    me.pose(out + 16, "stand", root_loc=(0, 0.8, 0))
    for e in me.eyes:
        key(e, 1, scale=(1, 1, 0.35))
    me.brows_up(1, -0.02)
    cam, tgt = camera((0, 1.2, 1.5), offset=(0.15, -4.4, 0.0), lens=28)
    key(cam, 1, loc=(0.15, -3.2, 1.5))
    key(cam, bc - 1, loc=(0.12, -2.6, 1.6))
    key(cam, bc + 4, loc=(0.02, 0.1, 1.9))                 # zoom on the barcode
    key(cam, n, loc=(0.02, 0.2, 1.9))
    key(tgt, 1, loc=(0, 1.2, 1.5))
    key(tgt, bc - 1, loc=(0, 0.9, 1.7))
    key(tgt, bc + 4, loc=(0, 0.8, 1.9))
    key(tgt, n, loc=(0, 0.8, 1.9))


def shot_11(n, words):
    """The deli guy scans you. Once. BEEP. Black."""
    import math
    from kit import Person, ball, barcode, box, camera, deli_set, hide_until, key, price_gun
    deli_set()
    me = Person("you", loc=(0.35, 0.0, 0), **GUY)
    barcode(me)
    me.pose(1, "stand")
    me.brows_up(1, -0.015)
    deli = Person("deli", shirt=(0.97, 0.97, 0.97), pants=(0.2, 0.2, 0.22), loc=(-1.0, 1.55, 0))
    deli.root.rotation_euler = (0, 0, math.radians(45))
    ball(0.19, (0, 0.02, 0.2), (0.95, 0.95, 0.95), deli.head, scale=(1.05, 1.05, 0.8), rough=0.9)   # hairnet
    box((0.4, 0.02, 0.55), (0, -0.14, 0.25), (1, 1, 1), deli.torso, bevel=0.01)                     # apron
    deli.pose(1, {"shoulderR": (-95, 0, 0), "elbowR": (-5, 0, 0), "head": (-5, 0, 0)})
    gun, laser = price_gun(deli.hand("R"), loc=(0, -0.02, 0), rot=(math.radians(90), 0, 0))
    once = _first(words, "once", int(n * 0.5))
    hide_until(laser, once - 3, show=True)
    for e in me.eyes:
        key(e, once - 1, scale=(1, 1, 1))
        key(e, once + 1, scale=(1.3, 1.3, 1.3))
    cam, tgt = camera((-0.3, 0.6, 1.5), offset=(1.0, -2.7, 0.1), lens=30)
    black = box((3, 0.05, 3), (0.5, -1.7, 1.6), (0, 0, 0), rot=(0, 0, 0.35), bevel=0)
    black.parent = None
    hide_until(black, once + 3, show=True)


def _case_with_you(n, period, still=False):
    from kit import spit_person
    _hot_case_scene()
    spit, you = spit_person((0, 1.0, 0), n, period=period if not still else 10 ** 6)
    you.pose(1, "thumbs_up")
    you.brows_up(1, 0.025)
    return spit, you


def shot_12(n, words):
    """Back in the hot case, spinning. Money slaps on the counter."""
    from kit import box, camera, empty, key, push_in
    spit, you = _case_with_you(n, 150)
    from kit import key as k_
    k_(you.mouth, 1, scale=(1.6, 1, 2.2))
    buy = _first(words, "buys", int(n * 0.8))
    cash = empty("cash", (0.9, -0.6, 1.4))
    for i in range(3):
        box((0.16, 0.07, 0.006), (0.0, 0.0, i * 0.008), (0.45, 0.7, 0.4), cash, rot=(0, 0, 0.2 * i), bevel=0)
    key(cash, 1, loc=(0.9, -0.6, 2.6))
    key(cash, buy - 4, loc=(0.9, -0.6, 2.6))
    key(cash, buy, loc=(0.9, 0.12, 0.97))
    cam, _ = camera((0.2, 1.0, 1.25), offset=(0.15, -3.2, 0.25), lens=28)
    push_in(cam, 1, n, 0.08)


def shot_13(n, words):
    """The banana widow and her kids at the counter. Bibs. Forks. Your thumbs up slowly lowers."""
    import math
    from kit import banana, camera, key
    spit, you = _case_with_you(n, 0, still=True)
    key(you.mouth, 1, scale=(1.6, 1, 2.2))
    key(you.mouth, int(n * 0.55), scale=(1.6, 1, 2.2))
    key(you.mouth, int(n * 0.75), scale=(1.0, 1, 1.0))
    you.pose(1, "thumbs_up")
    you.pose(int(n * 0.5), "thumbs_up")
    you.pose(n, {"shoulderR": (-15, 0, -10), "elbowR": (-60, 0, 0)})
    w = banana((0.55, -0.02, 0.96), s=1.4, kind="widow", rot_z=math.radians(160))
    kids = [banana((0.9 + 0.17 * i, -0.0 - 0.04 * i, 0.96), s=0.8, kind="kid", rot_z=math.radians(150))
            for i in range(3)]
    lick = kids[1]
    for f in range(int(n * 0.6), n, 6):
        key(lick["mouth"], f, scale=(1.4, 1, 4.0) if (f // 6) % 2 else (1, 1, 1))
    for kd in kids:
        key(kd["armL"], 1, rot=(0, 0.35, 0))
        key(kd["armL"], int(n * 0.55), rot=(0, 0.35, 0))
        key(kd["armL"], int(n * 0.65), rot=(-0.4, 2.4, 0))       # forks up
    cam, tgt = camera((0.7, 0.4, 1.2), offset=(1.0, -1.5, 0.15), lens=30)
    key(cam, 1, loc=(1.0, 0.2, 1.38))
    key(cam, n, loc=(1.9, -1.4, 1.35))
    key(tgt, 1, loc=(0.72, 1.0, 1.38))
    key(tgt, n, loc=(0.7, 0.35, 1.15))
