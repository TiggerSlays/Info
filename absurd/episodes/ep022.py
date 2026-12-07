"""Episode 022: "Never Buy a Secondhand Sex Doll". User-written narration (kept word for word), unimpressed Dan.
The dolls stay fully clothed: cheap shiny plastic, a fixed cross-eyed stare, a painted smile, one eyebrow, a price tag.
Signature on line 2 with a short sarcastic beat. Horror-lit bedroom reveal; ends mid-haggle over his resale value,
hard cut to black. No intro, outro or subscribe ask. Render: --polish --fast --hd. Script: ep022_script.md"""

TITLE = "Never Buy a Secondhand Sex Doll"

BASS = "mi:/media/sounds/taco-bell-boosted.mp3"
KNOCK = "mi:/media/sounds/crazy-realistic-knocking-sound-troll-twitch-streamers_small.mp3"
DING = "mi:/media/sounds/ding-sound-effect_1.mp3"

WORD_SFX = [
    ("unavailable", "mi:/media/sounds/door-slam.mp3", 0.9, 0.45, "end", 1),
    ("dumbass", BASS, 1.4, 0.5, "start", 2),
    ("dumbass", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.35, "start", 2),
    ("marketplace", DING, 0.9, 0.4, "end", 3),
    ("lightly", "mi:/media/sounds/cartoon-boing_7vRWDlc.mp3", 1.0, 0.4, "start", 4),
    ("eyebrow", "mi:/media/sounds/record-scratch-clean.mp3", 0.6, 0.4, "start", 5),
    ("smells", "mi:/media/sounds/dry-fart.mp3", 0.8, 0.3, "start", 5),
    ("bowling", "mi:/media/sounds/bowling-pins-strike-sound.mp3", 1.4, 0.4, "start", 5),
    ("forty", "mi:/media/sounds/cha-chingg-se.mp3", 1.0, 0.35, "start", 6),
    ("dinner", "mi:/media/sounds/romantic-sound.mp3", 4.0, 0.25, "start", 7),
    ("knocks", KNOCK, 1.2, 0.5, "start", 8),
    ("detective", "mi:/media/sounds/dun-dun-dun-sound-effect-brass_8nFBccR.mp3", 1.6, 0.4, "start", 9),
    ("fourteen", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.35, "start", 10),
    ("confiscate", "mi:/media/sounds/zipper-sound-effect-in-high-quality-mp3cut.mp3", 1.0, 0.45, "start", 11),
    ("devastated", "mi:/media/sounds/meme-violin-sad-violin.mp3", 5.5, 0.3, "start", 12),
    ("speed", "mi:/media/sounds/service-bell-scr.mp3", 0.8, 0.45, "start", 15),
    ("beautiful", "mi:/media/sounds/love-impact.mp3", 1.2, 0.35, "start", 16),
    ("apartment", "mi:/media/sounds/1-xxx-chicka-bow-bow.mp3", 1.6, 0.3, "end", 17),
    ("opens", "mi:/media/sounds/door-creaking-sound.mp3", 2.0, 0.45, "start", 18),
    ("door", "mi:/media/sounds/thunder-sound-effect.mp3", 2.0, 0.35, "end", 18),
    ("sitting", "mi:/media/sounds/horrormememusic.mp3", 4.0, 0.3, "start", 19),
    ("you", BASS, 1.2, 0.45, "start", 19),
    ("eyebrow", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.4, "start", 20),
    ("marketplace", DING, 0.9, 0.4, "end", 21),
    ("thirty", "mi:/media/sounds/sadtrombone.swf.mp3", 1.6, 0.35, "end", 22),
    ("arguing", "mi:/media/sounds/rage2.mp3", 4.0, 0.25, "start", 23),
]

LINES = [
    "Your girlfriend dumps you because you're apparently emotionally unavailable.",
    "But you, being a certified dumbass,",
    "decide to buy a secondhand sex doll off Facebook Marketplace.",
    'The seller describes her as "lightly used."',
    "She's missing an eyebrow and smells like a fucking bowling alley.",
    "Whatever. She's only forty bucks.",
    "Three weeks later, you're eating dinner together, watching Netflix and genuinely enjoying life.",
    "Then someone knocks on your door.",
    "It's a police detective.",
    "Apparently, your new girlfriend is evidence in fourteen separate criminal investigations.",
    "They confiscate her.",
    "You're fucking devastated.",
    "You visit her every Wednesday at the police station.",
    "Eventually, the detective tells you to move on.",
    "Six months later, you attend speed dating.",
    "You finally meet a beautiful woman who shares all your interests.",
    "You go back to her apartment.",
    "She opens her bedroom door.",
    "And sitting in the corner is a life-sized replica of YOU.",
    "Missing an eyebrow.",
    "She bought you off Facebook Marketplace.",
    "For thirty bucks.",
    "You spend the rest of the evening arguing about why you're worth ten dollars less.",
]

PAUSE_AFTER = {2: 0.45, 18: 0.6, 19: 0.35, 22: 0.3}
TAIL = 0.8

GUY = dict(shirt=(0.2, 0.55, 0.6), pants=(0.25, 0.25, 0.3))
HAIR = (0.2, 0.12, 0.06)
REPLICA_SKIN = (0.98, 0.8, 0.68)
SOFA = (-0.6, 1.9, 0)
SIT = {"hipR": (-88, 0, -4), "hipL": (-88, 0, 4), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
       "shoulderR": (-10, 6, 0), "shoulderL": (-10, -6, 0), "elbowR": (-30, 0, 0), "elbowL": (-30, 0, 0),
       "_pelvis_z": 0.62}
SIT_SOFA = dict(SIT, _pelvis_z=0.7)
DOLL_SIT = dict(SIT, shoulderR=(-20, 0, -14), shoulderL=(-20, 0, 14), elbowR=(-6, 0, 0), elbowL=(-6, 0, 0))
DOLL_SIT_SOFA = dict(DOLL_SIT, _pelvis_z=0.7)
CRY = {"shoulderR": (-60, 0, -20), "elbowR": (-120, 0, 0), "shoulderL": (-60, 0, 20), "elbowL": (-120, 0, 0),
       "head": (25, 0, 0), "torso": (12, 0, 0)}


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


def _doll(loc=(0, 0, 0), rot=0, sit=None, name="doll", tag="$40"):
    from kit import doll
    d = doll(name, loc, rot_z=_r(rot), tag=tag)
    if sit:
        d.pose(1, sit)
    return d


def _replica(loc=(0, 0, 0), rot=0, sit=True):
    from kit import doll
    d = doll("replica", loc, rot_z=_r(rot), shirt=GUY["shirt"], pants=GUY["pants"], hair=HAIR, skin=REPLICA_SKIN,
             wig=False, skirt=False, tag="$30")
    if sit:
        d.pose(1, dict(DOLL_SIT, head=(0, 0, 12)))
    return d


def _flat(dark=False):
    """Your flat. Back wall y=2.6 with the front door (hole x 0.9..1.8, pivot (0.9, 2.6)). Sofa at SOFA facing -Y."""
    from kit import _glow_light, _wall, ball, box, empty, noise_mat, reset_scene, sofa, wall_note
    reset_scene(sky=(0.5, 0.55, 0.65), sky_strength=0.3, sun_energy=0.2)
    fl = box((10, 10, 0.1), (0, 0, -0.05), (0.5, 0.38, 0.28), bevel=0)
    fl.data.materials[0] = noise_mat((0.5, 0.38, 0.28), (0.42, 0.31, 0.22), scale=1.5)
    _wall("x", 2.6, (-3, 3.2), 2.8, hole=(0.9, 1.8, 0.0, 2.1), color=(0.72, 0.78, 0.7))
    _wall("y", -2.6, (-3, 2.7), 2.8, color=(0.68, 0.74, 0.66))
    pv = empty("door", (0.9, 2.6, 0))
    box((0.9, 0.05, 2.1), (0.45, 0, 1.05), (0.4, 0.26, 0.18), pv, bevel=0.01)
    ball(0.035, (0.82, -0.05, 1.0), (0.85, 0.75, 0.3), pv, metal=0.8)
    box((3, 0.1, 3), (1.35, 3.4, 1.5), (0.55, 0.5, 0.45), bevel=0)                    # corridor outside
    sofa(SOFA, color=(0.45, 0.3, 0.5))
    wall_note((-2.0, 2.53, 1.6), "LIVE\nLAUGH\nLOVE", size=(0.5, 0.45), font=0.07)
    _glow_light("flat_main", (0, 0.6, 2.6), (1.0, 0.9, 0.75), 30 if dark else 150, radius=0.8)
    _glow_light("flat_fill", (0, -2.8, 1.7), (1.0, 0.95, 0.9), 45 if dark else 70, radius=1.2)
    _glow_light("hall_out", (1.35, 3.2, 2.4), (1.0, 0.95, 0.85), 60, radius=0.5)
    return dict(door=pv)


def _on_sofa(name="you"):
    you = _you((SOFA[0] - 0.45, SOFA[1] - 0.05, 0), name=name)
    you.pose(1, SIT_SOFA)
    return you


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: your girlfriend jabs a finger at you, EMOTIONALLY UNAVAILABLE flashes up, she storms out (door slam).
    You stay on the sofa with zero expression, eating cereal."""
    from kit import cam_text, camera, cereal_bowl, hide_until, key, push_in, walk, woman
    d = _flat()
    you = _on_sofa()
    you.pose(1, dict(SIT_SOFA, shoulderR=(-50, 0, -10), elbowR=(-80, 0, 0), shoulderL=(-40, 0, 10), elbowL=(-70, 0, 0)))
    cereal_bowl(you.hand("L"), (0.05, -0.05, 0.0), s=1.0)
    ex = woman("ex", (0.6, 1.0, 0), rot_z=_r(-130), shirt=(0.55, 0.3, 0.7), hair=(0.55, 0.3, 0.12))
    ap = _w(words, "apparently", n // 3)
    un = _w(words, "unavailable", n - 20, end=True)
    ex.talk(3, un, rate=3)
    for k, f in enumerate(range(3, un, 8)):
        ex.pose(f, {"shoulderR": (-90 + 10 * (k % 2), 0, -10), "elbowR": (-10, 0, 0), "head": (5 * (k % 2), 0, 0),
                    "shoulderL": (-30, 0, 60), "elbowL": (-90, 0, 0)})
    ex.brows_up(3, -0.02, tilt=-0.4)
    key(ex.root, un, loc=(0.6, 1.0, 0), rot=(0, 0, _r(-130)))
    key(ex.root, un + 3, rot=(0, 0, _r(160)))
    walk(ex, un + 3, n, (0.6, 1.0, 0), (1.35, 3.2, 0))
    key(d["door"], 1, rot=(0, 0, _r(-95)))
    key(d["door"], n - 2, rot=(0, 0, _r(-95)))
    key(d["door"], n, rot=(0, 0, 0))
    from kit import Todd
    todd = Todd((SOFA[0] + 0.45, SOFA[1] - 0.05, 0))                  # Todd on the sofa, eating cereal, watching
    todd.pose(1, SIT_SOFA)
    todd.chew(1, n, rate=5)
    cam, tgt = camera((-0.2, 1.6, 1.1), offset=(0.3, -3.2, 0.35), lens=24)
    push_in(cam, 1, n, 0.15)
    t = cam_text(cam, "EMOTIONALLY\nUNAVAILABLE", (0, 0.32, -1.0), size=0.07, color=(1, 0.2, 0.2))
    hide_until(t, ap, show=True)


def shot_2(n, words):
    """SIGNATURE."""
    from kit import camera, cereal_bowl, signature
    _flat()
    you = _on_sofa()
    you.pose(1, dict(SIT_SOFA, shoulderL=(-40, 0, 10), elbowL=(-70, 0, 0)))
    cereal_bowl(you.hand("L"), (0.05, -0.05, 0.0), s=1.0)
    head = (SOFA[0] - 0.45, SOFA[1] - 0.05, 0.7 + 0.72 + 0.12)
    cam, tgt = camera(head, offset=(0.25, -1.6, 0.1), lens=30)
    signature(cam, tgt, you, _w(words, "dumbass", n // 2))


def shot_3(n, words):
    """Laptop close-up: a generic second-hand listing - COMPANION DOLL (USED) $40. Your face lit by the screen."""
    from kit import camera, cut, key, laptop, marketplace_screen, push_in
    _flat(dark=True)
    you = _on_sofa()
    you.pose(1, dict(SIT_SOFA, shoulderR=(-40, 0, -5), elbowR=(-60, 0, 0), shoulderL=(-40, 0, 5), elbowL=(-60, 0, 0)))
    lp = laptop((SOFA[0] - 0.45, SOFA[1] - 0.5, 0.73), rot_z=_r(180), s=1.0)
    marketplace_screen(lp["screen"], "COMPANION DOLL\n(USED)", "$40", cond="see description")
    de = _w(words, "decide", 3)
    for e in you.eyes:
        key(e, de, scale=1.0)
        key(e, de + 6, scale=1.35)
    you.brows_up(de + 6, 0.03)
    cam, tgt = camera((SOFA[0] - 0.45, SOFA[1] - 0.65, 0.86), offset=(0.0, 0.33, 0.44), lens=30)
    se = _w(words, "secondhand", n // 2)
    cut(cam, tgt, se, (SOFA[0] - 0.4, SOFA[1] - 1.25, 1.35), (SOFA[0] - 0.45, SOFA[1] - 0.05, 1.3), lens=30)
    push_in(cam, se, n, 0.15)


def shot_4(n, words):
    """'Lightly used': a cardboard box (FRAGILE (ISH)) in the flat - the doll springs up out of it, stiff, tag swinging."""
    from kit import camera, cardboard_box, float_text, key, push_in
    _flat()
    cardboard_box((0.2, 0.9, 0), size=(0.75, 0.55, 0.9))
    d = _doll((0.2, 0.9, 0), rot=-5)
    li = _w(words, "lightly", n // 2)
    key(d.root, 1, loc=(0.2, 0.9, -1.25))
    key(d.root, li - 1, loc=(0.2, 0.9, -1.25))
    key(d.root, li + 4, loc=(0.2, 0.9, 0.25))
    key(d.root, li + 8, loc=(0.2, 0.9, 0.05))
    key(d.root, li + 11, loc=(0.2, 0.9, 0.12))
    for f in range(li, n, 6):
        key(d.head, f, rot=(0, _r(8 * (1 if (f // 6) % 2 else -1)), 0))
    you = _you((-0.9, 0.6, 0), rot=-60)
    you.pose(li + 6, {"shoulderR": (-20, 0, -30), "shoulderL": (-20, 0, 30), "head": (0, 0, 0)})
    for e in you.eyes:
        key(e, li + 4, scale=1.0)
        key(e, li + 8, scale=1.4)
    float_text('"LIGHTLY USED"', (0.2, 0.6, 2.25), li, n, color=(1, 0.85, 0.2), size=0.16, rise=0.1, drift=0.0)
    cam, tgt = camera((-0.3, 0.8, 1.3), offset=(0.1, -3.0, 0.3), lens=24)
    push_in(cam, 1, n, 0.15)


def shot_5(n, words):
    """Doll close-up: a red circle around the missing eyebrow. Then green stink lines, flies, and bowling pins
    scatter across the frame on 'bowling alley'."""
    from kit import _glow_light, ball, camera, cyl, fly, flies, key, push_in, stink_lines, torus
    _flat(dark=True)
    _glow_light("face_key", (-0.6, 0.2, 1.9), (1.0, 0.95, 0.9), 45, radius=1.0)
    d = _doll((0, 1.0, 0))
    hz = 0.95 + 0.72
    ring = torus(0.06, 0.007, (0.065, -0.2, 0.215), (0.95, 0.1, 0.1), d.head, rot=(_r(90), 0, 0))
    ey = _w(words, "eyebrow", n // 4)
    key(ring, 1, scale=0.001)
    key(ring, ey - 1, scale=0.001)
    key(ring, ey + 3, scale=1.3)
    key(ring, ey + 6, scale=1.0)
    sm = _w(words, "smells", n // 2)
    stink_lines((0, 1.05, hz + 0.3), sm, n, n=3, spread=0.45, size=0.5)
    flies(d.head, sm, n, n=4, r=0.3)
    bo = _w(words, "bowling", n - 30)
    for k in range(5):
        pin = ball(0.05, (0, 0, 0), (0.97, 0.97, 0.97), scale=(1, 1, 2.6))
        cyl(0.051, 0.03, (0, 0, 0.06), (0.85, 0.1, 0.1), pin)
        y = 0.55 + 0.05 * k
        fly(pin, bo + k, bo + 14 + k, (-0.8, y, hz - 0.3 + 0.08 * k), (0.9, y - 0.1, hz + 0.25 - 0.05 * k),
            arc=0.3, spin=(0, 720, 0))
        key(pin, 1, scale=0.001)
        key(pin, bo + k - 1, scale=0.001)
        key(pin, bo + k, scale=(1, 1, 2.6))
    cam, tgt = camera((0, 1.0, hz + 0.12), offset=(0.05, -0.95, 0.02), lens=30)
    push_in(cam, 1, n, 0.2)


def shot_6(n, words):
    """'Whatever.' You shrug beside the doll. The $40 tag swings in the foreground."""
    from kit import camera, float_text, key, push_in
    _flat()
    d = _doll((0.35, 1.0, 0), rot=-10)
    you = _you((-0.4, 1.0, 0), rot=10)
    wh = _w(words, "whatever", 3)
    shrug = {"shoulderR": (-25, 0, -45), "elbowR": (-95, 0, 0), "shoulderL": (-25, 0, 45), "elbowL": (-95, 0, 0),
             "head": (0, 0, 12)}
    you.pose(wh + 4, shrug)
    key(you.mouth, wh + 4, scale=(1.5, 1, 0.6))
    for f in range(1, n, 8):
        key(d.tag, f, rot=(0, _r(25 if (f // 8) % 2 else -25), 0))
    fo = _w(words, "forty", n // 2)
    float_text("$40", (0.0, 0.7, 2.1), fo, n, color=(0.3, 1, 0.4), size=0.22, rise=0.15, drift=0.0)
    from kit import Todd, cash_bill                                    # the seller was Todd: he pockets the $40
    todd = Todd((1.0, 0.95, 0), rot_z=_r(-35), bowl=False)
    cash_bill(todd.hand("R"), (0, -0.03, -0.1), rot=(_r(90), 0, 0), label="$40", s=1.3)
    for k, f in enumerate(range(fo, n, 5)):
        todd.pose(f, {"shoulderR": (-70 + 15 * (k % 2), 0, -10), "elbowR": (-60, 0, 0), "head": (10, 0, 0)})
    key(todd.mouth, 1, scale=(1.6, 1, 1.0))
    cam, tgt = camera((0.3, 1.0, 1.3), offset=(0.1, -2.8, 0.2), lens=26)
    push_in(cam, 1, n, 0.15)


def shot_7(n, words):
    """Three weeks later: candlelit dinner, you feed her spaghetti. Then - watching TV on the sofa together, your arm
    round her, laughing, both lit by the screen."""
    from kit import camera, chair, cut, dining_table, fork_noodle, heart_shape, key, spaghetti_plate, tv
    _flat(dark=True)
    TB = (1.3, 0.1, 0)
    dining_table(TB)
    chair((TB[0] - 0.72, TB[1], 0), rot_z=_r(90))
    chair((TB[0] + 0.72, TB[1], 0), rot_z=_r(-90))
    you = _you((TB[0] - 0.62, TB[1], 0), rot=90)
    d = _doll((TB[0] + 0.62, TB[1], 0), rot=-90, sit=DOLL_SIT)
    spaghetti_plate((TB[0] + 0.25, TB[1], 0.78))
    spaghetti_plate((TB[0] - 0.25, TB[1], 0.78))
    fork_noodle(you.hand("R"), (0, 0, -0.04))
    feed = dict(SIT, shoulderR=(-85, 0, 5), elbowR=(-25, 0, 0), head=(0, 0, -5))
    you.pose(1, dict(SIT, shoulderR=(-55, 0, -10), elbowR=(-60, 0, 0)))
    di = _w(words, "dinner", 6)
    you.pose(di + 6, feed)
    you.pose(di + 16, dict(SIT, shoulderR=(-55, 0, -10), elbowR=(-60, 0, 0)))
    you.pose(di + 26, feed)
    key(you.mouth, 1, scale=(1.5, 1, 1.2))
    for k in range(3):
        h = heart_shape(None, (TB[0] + 0.0, TB[1], 1.35 + 0.1 * k), s=0.25)
        key(h, 1, scale=0.001)
        key(h, di + 4 + 6 * k, scale=0.001)
        key(h, di + 8 + 6 * k, scale=0.3, loc=(TB[0] + 0.05 * k, TB[1], 1.35 + 0.1 * k))
        key(h, n, loc=(TB[0] - 0.1 + 0.1 * k, TB[1], 1.7 + 0.15 * k))
    wa = _w(words, "watching", n // 2)
    # the sofa half (sofa is behind the table in the same room)
    you2 = _on_sofa("you2")
    you2.pose(1, dict(SIT_SOFA, shoulderL=(-20, 0, 100), elbowL=(-30, 0, 0)))
    d2 = _doll((SOFA[0] + 0.35, SOFA[1] - 0.05, 0), sit=DOLL_SIT_SOFA, name="doll2")
    d2.pose(1, dict(DOLL_SIT_SOFA, head=(0, 12, 0)))
    for k, f in enumerate(range(wa, n, 6)):
        key(you2.mouth, f, scale=(1.8, 1, 3.0) if k % 2 else (1.6, 1, 1.5))
        key(you2.torso, f, rot=(_r(-6 if k % 2 else 4), 0, 0))
    tv((SOFA[0], -1.6, 0), rot_z=_r(180), label=" ")
    from kit import _glow_light, key_energy
    glow = _glow_light("tvglow", (SOFA[0], 0.4, 1.1), (0.6, 0.75, 1.0), 0, radius=0.6)
    key_energy(glow, wa - 1, 0)
    for k, f in enumerate(range(wa, n, 5)):
        key_energy(glow, f, 50 + 30 * (k % 3))
    cam, tgt = camera((TB[0], TB[1], 1.05), offset=(0.0, -2.4, 0.3), lens=26)
    cut(cam, tgt, wa, (SOFA[0], SOFA[1] - 2.2, 1.25), (SOFA[0], SOFA[1], 1.1), lens=26)
    del d


def shot_8(n, words):
    """Knock: on the sofa together, you both turn... well, YOU turn to the door. She keeps staring."""
    from kit import camera, key, push_in
    _flat(dark=True)
    you = _on_sofa()
    d = _doll((SOFA[0] + 0.35, SOFA[1] - 0.05, 0), sit=DOLL_SIT_SOFA)
    kn = _w(words, "knocks", n // 2)
    you.pose(kn, SIT_SOFA)
    you.pose(kn + 5, dict(SIT_SOFA, head=(0, 0, -60)))
    you.brows_up(kn + 5, 0.03)
    cam, tgt = camera((SOFA[0], SOFA[1], 1.2), offset=(0.0, -1.9, 0.15), lens=26)
    push_in(cam, 1, n, 0.2)
    del key, d


def shot_9(n, words):
    """The door opens on a trench-coated detective holding up a badge. Dun dun DUN."""
    from kit import camera, detective, key, push_in
    dd = _flat(dark=True)
    key(dd["door"], 1, rot=(0, 0, _r(-100)))
    det = detective((1.35, 3.0, 0), rot_z=_r(0))
    det.pose(1, {"shoulderR": (-95, 0, 0), "elbowR": (-15, 0, 0), "head": (-5, 0, 0)})
    det.brows_up(1, -0.02, tilt=-0.3)
    cam, tgt = camera((1.35, 3.0, 1.55), offset=(-0.3, -2.0, 0.0), lens=28)
    push_in(cam, 1, n, 0.35)


def shot_10(n, words):
    """'Evidence in fourteen separate criminal investigations': a cork board of 14 photos of her, red string everywhere.
    The detective taps it with a pen."""
    from kit import _glow_light, box, camera, detective, evidence_board, key, reset_scene
    reset_scene(sky=(0.2, 0.2, 0.25), sky_strength=0.3, sun_energy=0.0)
    box((10, 10, 0.1), (0, 0, -0.05), (0.3, 0.3, 0.32), bevel=0)
    box((10, 0.1, 3.0), (0, 1.6, 1.5), (0.45, 0.5, 0.48), bevel=0)
    evidence_board((0, 1.53, 1.6))
    det = detective((1.55, 1.0, 0), rot_z=_r(-60))
    fo = _w(words, "fourteen", n // 2)
    det.pose(1, {"shoulderR": (-70, 0, 30), "elbowR": (-30, 0, 0), "head": (0, 0, 20)})
    for f in range(fo, n, 8):
        det.pose(f, {"shoulderR": (-80, 0, 35), "elbowR": (-20, 0, 0), "head": (0, 0, 20)})
        det.pose(f + 4, {"shoulderR": (-70, 0, 35), "elbowR": (-35, 0, 0), "head": (0, 0, 20)})
    _glow_light("desk", (0.0, 0.2, 2.6), (1.0, 0.9, 0.7), 120, radius=0.6)
    _glow_light("fill", (0, -2.5, 1.7), (0.9, 0.9, 1.0), 60, radius=1.2)
    cam, tgt = camera((-0.8, 1.5, 1.7), offset=(0.0, -1.6, 0.0), lens=28)
    key(cam, 1, loc=(-0.8, -0.1, 1.7))
    key(tgt, 1, loc=(-0.8, 1.5, 1.7))
    key(cam, n, loc=(0.6, -0.6, 1.6))
    key(tgt, n, loc=(0.6, 1.5, 1.5))


def shot_11(n, words):
    """'They confiscate her.' An oversized EVIDENCE bag rises up around the doll and zips shut. You lunge, reaching."""
    from kit import camera, detective, evidence_bag, key, push_in
    _flat(dark=True)
    d = _doll((0.4, 1.3, 0), rot=-15)
    bag = evidence_bag((0.4, 1.3, 0))
    co = _w(words, "confiscate", 4)
    key(bag, 1, scale=(1, 1, 0.01))
    key(bag, co, scale=(1, 1, 0.01))
    key(bag, co + 8, scale=(1, 1, 1.0))
    det = detective((1.3, 1.6, 0), rot_z=_r(-120))
    det.pose(co, {"shoulderR": (-90, 0, 20), "elbowR": (-20, 0, 0), "shoulderL": (-90, 0, -20), "elbowL": (-20, 0, 0)})
    det.pose(co + 8, {"shoulderR": (-150, 0, 20), "elbowR": (-20, 0, 0), "shoulderL": (-150, 0, -20),
                      "elbowL": (-20, 0, 0)})
    you = _you((-0.7, 0.8, 0), rot=55)
    you.pose(co + 6, {"shoulderR": (-95, 0, 0), "elbowR": (-5, 0, 0), "shoulderL": (-95, 0, 0), "elbowL": (-5, 0, 0),
                      "torso": (15, 0, 0), "head": (-10, 0, 0)})
    key(you.mouth, co + 6, scale=(1.4, 1, 5.0))
    you.brows_up(co + 6, 0.03, tilt=0.4)
    cam, tgt = camera((0.1, 1.1, 1.2), offset=(0.0, -2.8, 0.3), lens=24)
    push_in(cam, 1, n, 0.15)
    del d


def shot_12(n, words):
    """'You're fucking devastated.' On your knees in a single cold spotlight, both eyes streaming."""
    from kit import _glow_light, _spot, box, camera, key, push_in, reset_scene, tear_run
    reset_scene(sky=(0.01, 0.01, 0.02), sky_strength=0.2, sun_energy=0.0)
    box((10, 10, 0.1), (0, 0, -0.05), (0.3, 0.3, 0.32), bevel=0)
    you = _you((0, 0.5, 0))
    you.pose(1, {"hipR": (0, 0, -5), "hipL": (0, 0, 5), "kneeR": (95, 0, 0), "kneeL": (95, 0, 0), "_pelvis_z": 0.52,
                 "shoulderR": (-8, 0, -8), "shoulderL": (-8, 0, 8), "elbowR": (-15, 0, 0), "elbowL": (-15, 0, 0),
                 "head": (12, 0, 0), "torso": (10, 0, 0)})
    tear_run(you.head, 1, n, side=1, period=10)
    tear_run(you.head, 3, n, side=-1, period=10)
    key(you.mouth, 1, scale=(1.3, 1, 3.0))
    you.brows_up(1, 0.02, tilt=0.5)
    sp = _spot("cry", (0, -0.3, 3.2), 700, size_deg=35, soft=0.4, color=(0.75, 0.85, 1.0))
    sp.rotation_euler = (_r(-14), 0, 0)
    _glow_light("fill", (0, -1.4, 1.5), (0.8, 0.85, 1.0), 110, radius=0.8)
    cam, tgt = camera((0, 0.5, 1.0), offset=(0.0, -2.6, 0.6), lens=26)
    push_in(cam, 1, n, 0.3)


def shot_13(n, words):
    """Wednesday at the police station: you on the bench out front, flowers in hand, still crying. A sign: WED."""
    from kit import camera, flowers, police_station, push_in, tear_run, wall_note
    police_station()
    you = _you((-1.6, 0.85, 0))
    you.pose(1, dict(SIT, _pelvis_z=0.66, shoulderR=(-60, 0, -10), elbowR=(-70, 0, 0), head=(10, 0, 0)))
    flowers((0, -0.02, 0.0), you.hand("R"))
    tear_run(you.head, 1, n, side=1, period=10)
    tear_run(you.head, 4, n, side=-1, period=10)
    wall_note((-2.7, 1.96, 1.5), "VISITING\nHOURS:\nWEDNESDAY", size=(0.6, 0.5), font=0.065)
    cam, tgt = camera((-1.6, 1.0, 1.15), offset=(0.6, -3.0, 0.35), lens=26)
    push_in(cam, 1, n, 0.2)


def shot_14(n, words):
    """The detective comes out, puts a hand on your shoulder and shakes his head. MOVE ON, PAL."""
    from kit import camera, detective, flowers, float_text, police_station, push_in, tear_run
    police_station()
    you = _you((-1.6, 0.85, 0))
    you.pose(1, dict(SIT, _pelvis_z=0.66, shoulderR=(-60, 0, -10), elbowR=(-70, 0, 0), head=(10, 0, 0)))
    flowers((0, -0.02, 0.0), you.hand("R"))
    tear_run(you.head, 1, n, side=1, period=10)
    det = detective((-0.95, 0.55, 0), rot_z=_r(-70))
    det.pose(1, {"shoulderR": (-75, 0, 40), "elbowR": (-15, 0, 0)})
    mo = _w(words, "move", n // 2)
    for k, f in enumerate(range(4, n, 8)):
        det.pose(f, {"shoulderR": (-75, 0, 40), "elbowR": (-15, 0, 0), "head": (0, 0, 15 if k % 2 else -15)})
    det.talk(mo - 6, mo + 12, rate=3)
    float_text("MOVE ON, PAL.", (-1.2, 0.5, 2.25), mo, n, color=(1, 1, 1), size=0.12, rise=0.1, drift=0.0)
    cam, tgt = camera((-1.3, 0.8, 1.3), offset=(0.3, -2.8, 0.3), lens=26)
    push_in(cam, 1, n, 0.15)


def shot_15(n, words):
    """Six months later: speed dating. A bell dings, chairs rotate, everyone shuffles one seat."""
    from kit import camera, key, push_in, speed_dating_set
    speed_dating_set()
    you = _you((0.0, 1.25, 0), rot=0)
    you.pose(1, SIT)
    sp = _w(words, "speed", n // 2)
    key(you.root, 1, loc=(0.6, 1.45, 0))
    key(you.root, sp, loc=(0.6, 1.45, 0))
    key(you.root, sp + 8, loc=(0.0, 1.25, 0))
    from kit import chair
    chair((0.0, 1.25, 0))
    cam, tgt = camera((0.0, 0.8, 1.2), offset=(0.0, -3.4, 0.6), lens=24)
    push_in(cam, 1, n, 0.15)


def shot_16(n, words):
    """She's gorgeous. You both pull out a plate of spaghetti at the same time. Hearts everywhere. 'ME TOO!'"""
    from kit import camera, chair, cut, float_text, heart_shape, key, spaghetti_plate, speed_dating_set, woman
    speed_dating_set()
    chair((0.0, -0.05, 0), rot_z=_r(180))
    chair((0.0, 1.25, 0))
    you = _you((0.0, 1.25, 0), rot=0)
    you.pose(1, SIT)
    her = woman("her", (0.0, -0.05, 0), rot_z=_r(180))
    her.pose(1, SIT)
    be = _w(words, "beautiful", 6)
    sh = _w(words, "shares", n // 2)
    for p in (you, her):
        for e in p.eyes:
            key(e, be, scale=1.0)
            key(e, be + 5, scale=1.4)
    lift = dict(SIT, shoulderR=(-100, 0, 0), elbowR=(-40, 0, 0))
    for p, plate_parent in ((you, you.hand("R")), (her, her.hand("R"))):
        pl = spaghetti_plate((0, 0, 0.02), plate_parent, s=0.8)
        key(pl, 1, scale=0.001)
        key(pl, sh - 1, scale=0.001)
        key(pl, sh + 2, scale=0.8)
        p.pose(sh - 1, SIT)
        p.pose(sh + 4, lift)
        key(p.mouth, sh + 4, scale=(1.8, 1, 2.0))
    for k in range(4):
        h = heart_shape(None, (-0.3 + 0.2 * k, 0.6, 1.6), s=0.25)
        key(h, 1, scale=0.001)
        key(h, sh + 3 + 2 * k, scale=0.001)
        key(h, sh + 6 + 2 * k, scale=0.3)
        key(h, n, loc=(-0.35 + 0.23 * k, 0.6, 2.0))
    float_text("ME TOO!", (0.0, 0.5, 2.0), sh + 5, n, color=(1, 0.4, 0.6), size=0.15, rise=0.1, drift=0.0)
    cam, tgt = camera((0.0, -0.05, 1.5), offset=(0.6, 1.05, 0.05), lens=28)
    cut(cam, tgt, be + 10, (0.0, -0.4, 1.5), (0.0, 1.25, 1.45), lens=28)
    cut(cam, tgt, sh - 2, (1.7, 0.6, 1.45), (0.0, 0.6, 1.25), lens=22)


def shot_17(n, words):
    """Her apartment: she leads you down the hallway by the hand. You wiggle your eyebrows at the camera."""
    from kit import camera, horror_bedroom, key, walk, woman
    horror_bedroom(n)
    her = woman("her", (0.3, -4.3, 0), rot_z=_r(180))
    you = _you((0.95, -4.6, 0), rot=180)
    walk(her, 1, n, (0.3, -4.3, 0), (0.3, -3.0, 0))
    walk(you, 1, n, (0.95, -4.6, 0), (0.95, -3.3, 0))
    for k, f in enumerate(range(n // 2, n, 6)):
        you.brows_up(f, 0.04 if k % 2 == 0 else 0.0)
    key(you.mouth, n // 2, scale=(1.8, 1, 1.0))
    cam, tgt = camera((0.6, -3.6, 1.4), offset=(0.45, 1.85, 0.15), lens=22)
    key(tgt, n, loc=(0.6, -3.2, 1.45))


def shot_18(n, words):
    """She opens her bedroom door. Seen from INSIDE the dark room: the door creaks open on the two of you, lightning."""
    from kit import camera, horror_bedroom, key, key_energy, woman
    hb = horror_bedroom(n)
    her = woman("her", (0.25, -2.0, 0), rot_z=_r(180))
    you = _you((0.85, -2.25, 0), rot=180)
    op = _w(words, "opens", 4)
    dr = _w(words, "door", n - 12, end=True)
    her.pose(op, {"shoulderL": (-80, 0, 0), "elbowL": (-10, 0, 0)})
    key(hb["door"], 1, rot=(0, 0, 0))
    key(hb["door"], op, rot=(0, 0, 0))
    key(hb["door"], dr + 4, rot=(0, 0, _r(105)))
    her.pose(dr + 4, {"shoulderL": (-30, 0, 0), "head": (0, 0, 0)})
    key(her.mouth, dr, scale=(1.6, 1, 1.0))
    for e in you.eyes:
        key(e, dr + 2, scale=1.0)
        key(e, dr + 6, scale=1.5)
    key_energy(hb["flash"], 1, 0)
    for f, e in ((dr, 0), (dr + 1, 1500), (dr + 3, 0), (dr + 5, 1200), (dr + 7, 0)):
        key_energy(hb["flash"], f, e)
    cam, tgt = camera((0.5, -1.7, 1.45), offset=(0.15, 2.4, 0.0), lens=26)


def shot_19(n, words):
    """The reveal: from the doorway the camera creeps toward the corner - a spotlight bangs on - a life-size replica of
    YOU on a folding chair, staring. Snap zoom on 'YOU'."""
    from kit import camera, cut, horror_bedroom, key, key_energy
    hb = horror_bedroom(n)
    key(hb["door"], 1, rot=(0, 0, _r(105)))
    _replica((-1.55, 2.3, 0), rot=35)
    si = _w(words, "sitting", 4)
    yo = _w(words, "you", n - 15)
    key_energy(hb["spot"], 1, 0)
    key_energy(hb["spot"], si + 6, 0)
    key_energy(hb["spot"], si + 7, 1100)
    for f, e in ((si + 20, 0), (si + 21, 1400), (si + 23, 0), (yo, 0), (yo + 1, 1500), (yo + 3, 0)):
        key_energy(hb["flash"], f, e)
    cam, tgt = camera((-1.0, 1.6, 1.0), offset=(1.5, -3.4, 0.4), lens=24)
    key(cam, n, loc=(-0.2, -0.5, 1.3))
    cut(cam, tgt, yo, (-1.25, 1.8, 1.52), (-1.55, 2.3, 1.5), lens=30)


def shot_20(n, words):
    """'Missing an eyebrow.' Extreme close-up of the replica: one brow gone, red circle."""
    from kit import camera, horror_bedroom, key, key_energy, push_in, torus
    hb = horror_bedroom(n)
    key(hb["door"], 1, rot=(0, 0, _r(105)))
    key_energy(hb["spot"], 1, 650)
    r = _replica((-1.55, 2.3, 0), rot=35)
    ring = torus(0.06, 0.007, (0.065, -0.2, 0.215), (0.95, 0.1, 0.1), r.head, rot=(_r(90), 0, 0), emit=0.3)
    ey = _w(words, "eyebrow", n // 2)
    key(ring, 1, scale=0.001)
    key(ring, ey - 1, scale=0.001)
    key(ring, ey + 3, scale=1.3)
    key(ring, ey + 6, scale=1.0)
    cam, tgt = camera((-1.52, 2.25, 1.53), offset=(0.45, -0.75, 0.0), lens=30)
    push_in(cam, 1, n, 0.2)


def _lit_bedroom(n):
    """Lights on: same room, now just awkward."""
    from kit import _glow_light, horror_bedroom, key, key_energy
    hb = horror_bedroom(n)
    key(hb["door"], 1, rot=(0, 0, _r(105)))
    key_energy(hb["spot"], 1, 500)
    _glow_light("ceiling", (0.0, 0.8, 1.9), (1.0, 0.92, 0.8), 90, radius=2.0)
    _glow_light("fill2", (0.0, -1.0, 1.7), (1.0, 0.95, 0.9), 70, radius=1.0)
    return hb


def shot_21(n, words):
    """She proudly shows you her laptop: MAN DOLL (USED) $30, condition: emotionally unavailable."""
    from kit import camera, cut, key, laptop, marketplace_screen, woman
    _lit_bedroom(n)
    _replica((-1.55, 2.3, 0), rot=35)
    her = woman("her", (-0.3, 1.0, 0), rot_z=_r(-20))
    her.pose(1, {"shoulderR": (-60, 0, 10), "elbowR": (-50, 0, 0), "shoulderL": (-60, 0, -10), "elbowL": (-50, 0, 0)})
    lp = laptop((0, -0.25, 0.0), parent=her.torso, s=1.3)
    lp["root"].location = (0, -0.38, 0.12)
    marketplace_screen(lp["screen"], "MAN DOLL\n(USED)", "$30", cond="EMOTIONALLY\nUNAVAILABLE")
    key(her.mouth, 1, scale=(1.8, 1, 1.0))
    her.brows_up(1, 0.02)
    you = _you((0.6, 0.7, 0), rot=-60)
    bo = _w(words, "bought", 3)
    for e in you.eyes:
        key(e, bo, scale=1.0)
        key(e, bo + 5, scale=1.4)
    cam, tgt = camera((-0.1, 0.9, 1.35), offset=(0.2, -2.0, 0.1), lens=26)
    ma = _w(words, "marketplace", n // 2)
    cut(cam, tgt, ma - 4, (-0.25, 0.05, 1.32), (-0.3, 0.62, 1.22), lens=30)


def shot_22(n, words):
    """'For thirty bucks.' The $30 tag on the replica's wrist; cut to your face: deeply offended."""
    from kit import camera, cut, key
    _lit_bedroom(n)
    r = _replica((-1.55, 2.3, 0), rot=35)
    key(r.tag, 1, rot=(0, 0, 0))
    you = _you((-0.7, 1.2, 0), rot=-140)
    th = _w(words, "bucks", n // 2)
    key(you.mouth, th + 6, scale=(0.6, 1, 0.6))
    you.brows_up(th + 6, -0.02, tilt=-0.5)
    for e in you.eyes:
        key(e, th + 6, scale=(1, 1, 0.6))
    import math
    a = math.radians(35)
    hand_w = (-1.55 + 0.29 * math.cos(a) + 0.25 * math.sin(a), 2.3 + 0.29 * math.sin(a) - 0.25 * math.cos(a), 0.62)
    cam, tgt = camera(hand_w, offset=(0.25, -0.75, 0.15), lens=30)
    cut(cam, tgt, th + 2, (-1.12, 1.72, 1.66), (-0.7, 1.2, 1.64), lens=30)
    from kit import _glow_light, key_energy
    fl = _glow_light("face22", (-1.4, 2.1, 2.1), (1.0, 0.95, 0.9), 0, radius=0.8)
    key_energy(fl, th + 1, 0)
    key_energy(fl, th + 2, 14)


def shot_23(n, words):
    """The rest of the evening: you and her on either side of the replica, hammering laptops, yelling prices.
    $40! $30! $25! ... black."""
    from kit import black_cut, camera, float_text, key, laptop, push_in, woman
    _lit_bedroom(n)
    _replica((-1.55, 2.3, 0), rot=35)
    her = woman("her", (-0.55, 1.5, 0), rot_z=_r(-60))
    you = _you((-2.15, 1.35, 0), rot=60)
    for p in (her, you):
        lp = laptop((0, 0, 0), rot_z=_r(180), parent=p.torso, s=1.0)
        lp["root"].location = (0, -0.33, 0.15)
        p.pose(1, {"shoulderR": (-50, 0, 10), "elbowR": (-50, 0, 0), "shoulderL": (-50, 0, -10), "elbowL": (-50, 0, 0)})
    ar = _w(words, "arguing", 6)
    for k, f in enumerate(range(ar, n, 4)):
        for p, ph in ((her, 0), (you, 1)):
            p.pose(f, {"shoulderR": (-50 - 12 * ((k + ph) % 2), 0, 10), "elbowR": (-50, 0, 0),
                       "shoulderL": (-50 - 12 * ((k + ph + 1) % 2), 0, -10), "elbowL": (-50, 0, 0),
                       "head": (0, 0, (-25 if p is her else 25) * ((k // 4) % 2))})
    her.talk(ar, n - 6, rate=3)
    you.talk(ar + 6, n - 6, rate=3)
    her.brows_up(ar, -0.02, tilt=-0.5)
    you.brows_up(ar, -0.02, tilt=-0.5)
    offers = ["$40!", "$30!", "$35?", "$25!", "$32.50", "NO!", "$20!!"]
    step = max(8, (n - ar - 10) // len(offers))
    for k, o in enumerate(offers):
        x = -0.45 if k % 2 else -1.95
        float_text(o, (x, 1.25, 2.15), ar + k * step, ar + k * step + step + 6,
                   color=(1, 0.3, 0.3) if k % 2 else (0.4, 1, 0.5), size=0.15, rise=0.25, drift=0.0)
    cam, tgt = camera((-1.35, 1.8, 1.25), offset=(0.1, -3.4, 0.3), lens=24)
    push_in(cam, 1, n, 0.15)
    black_cut(cam, n - 2)
    del key
