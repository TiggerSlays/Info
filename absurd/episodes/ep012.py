"""Episode 012: "Todd" (the shower). Format: the fix that keeps failing, 30-40 s. Script: ep012_script.md
Render: --polish --fast (normal-speed Dan)."""

TITLE = "He hasn't showered since 2019"

# Sounds come from myinstants.com ("mi:" + pinned clip path; see myinstants.py).
SCRATCH = "mi:/media/sounds/record-scratch-clean.mp3"
WATER = "mi:/media/sounds/running-water.mp3"

SFX = {
    1: [(WATER, 0.0, 2.8, 0.22)],
    2: [("mi:/media/sounds/500-flies.mp3", 0.0, 2.6, 0.18)],
    4: [(WATER, 0.0, 3.3, 0.16)],
    5: [(WATER, 0.0, 3.3, 0.12)],
    6: [(WATER, 0.0, 4.0, 0.12)],
}

WORD_SFX = [
    ("smell", "mi:/media/sounds/dry-fart.mp3", 0.8, 0.35, "start", 2),
    ("dog", "mi:/media/sounds/dog-whimper-v1.mp3", 0.8, 0.3, "start", 2),
    ("dog", "mi:/media/sounds/meme-violin-sad-violin.mp3", 2.0, 0.4, "end", 2),
    ("down", "mi:/media/sounds/dun-dun-dun-sound-effect-brass_8nFBccR.mp3", 1.8, 0.45, "end", 3),
    ("umbrella", "mi:/media/sounds/vine-boom.mp3", 1.0, 0.5, "end", 4),
    ("raincoat", "mi:/media/sounds/movie_1.mp3", 1.0, 0.45, "end", 5),
    ("wetsuit", "mi:/media/sounds/bubbles.mp3", 1.2, 0.4, "start", 6),
    ("blast", "mi:/media/sounds/jet-engine.mp3", 2.6, 0.35, "start", 7),
    ("crust", "mi:/media/sounds/short-egg-cracking-soundbible.mp3", 0.8, 0.5, "start", 8),
    ("shell", "mi:/media/sounds/thud-sfx.mp3", 0.8, 0.55, "start", 8),
    ("todd", SCRATCH, 0.8, 0.5, "end", 9),
    ("time", "mi:/media/sounds/goofy-ahh-car-horn.mp3", 1.0, 0.4, "end", 9),
]

LINES = [
    "You're trying to watch your brother take a shower.",
    "Todd hasn't showered since 2019. His smell killed the neighbor's fucking dog.",
    "Mom says watch him, or she's having him put down.",
    "Todd gets in fully dressed. With an umbrella.",
    "So you take the umbrella. He brought a raincoat.",
    "So you take the raincoat. He's wearing a fucking wetsuit.",
    "So you blast him with a fucking pressure washer.",
    "Four years of crust falls off like a fucking shell.",
    "Inside is tiny Todd. He's been driving this whole time.",
]

TODD_AT = (-0.95, 0.2, 0.06)                 # standing in the tub (feet sunk in it), facing +X
YOU_AT = (0.3, 0.2, 0.0)                     # in front of the tub, facing -X
YOU_SIDE = (0.1, 0.8, 0.0)                   # beside the tub, out of the camera line
HOODIE, JEANS = (0.45, 0.5, 0.58), (0.25, 0.35, 0.6)
RAIN = (1.0, 0.85, 0.1)
WET = (0.06, 0.06, 0.07)
CLIP = {"shoulderL": (-55, 0, 25), "elbowL": (-75, 0, 0), "shoulderR": (-70, 0, -15), "elbowR": (-80, 0, 0)}
REACH = {"shoulderR": (-88, 0, 0), "elbowR": (-5, 0, 0), "shoulderL": (-55, 0, 25), "elbowL": (-75, 0, 0),
         "torso": (-10, 0, 0)}
UMB = {"shoulderR": (-35, 0, 0), "elbowR": (-105, 0, 0)}


def _hits(words, prefix, end=False):
    import re
    return [(w[2] if end and len(w) > 2 else w[1]) for w in words
            if re.sub(r"[^a-z0-9]", "", w[0].lower()).startswith(prefix)]


def _w(words, prefix, default, end=False, nth=0):
    h = _hits(words, prefix, end)
    return h[nth] if len(h) > nth else default


def _bath(curtain=True, todd=True):
    import math
    from kit import bathroom_set, key, shower_curtain, showerhead
    d = bathroom_set()
    key(d["pivot"], 1, rot=(0, 0, 0))
    showerhead((-1.17, 0.2, 2.3))
    d["folds"] = shower_curtain() if curtain else None
    del math, todd
    return d


def _you(loc=YOU_AT, rot=-90, pose=CLIP, board=True):
    import math
    from kit import HAZMAT, Person, clipboard, cyl, hazmat
    p = Person("you", shirt=HAZMAT, pants=HAZMAT, loc=loc)
    p.root.rotation_euler = (0, 0, math.radians(rot))
    hazmat(p)
    p.pose(1, pose)
    if board:
        clipboard(p.hand("L"), (0.0, -0.06, 0.08), rot=(math.radians(-20), 0, 0))
        sw = cyl(0.04, 0.02, (0, -0.05, 0.02), (0.8, 0.8, 0.82), p.hand("R"), rot=(math.pi / 2, 0, 0), metal=0.7)
        cyl(0.032, 0.004, (0, -0.012, 0), (0.95, 0.98, 0.9), sw, rot=(0, 0, 0), emit=0.6)
    return p


def _todd(loc=TODD_AT, rot=90, pose="stand"):
    import math
    from kit import Todd
    t = Todd(loc=loc, rot_z=math.radians(rot))
    t.pose(1, pose)
    return t


def _water(f0, f1, bottom=None):
    from kit import TUB_TOP, shower_water
    return shower_water(f0, f1, top=(-0.93, 0.2, 2.22), bottom_z=bottom or TUB_TOP, spread=0.1)


def _cam_tub(n, look=(-0.8, 0.2, 1.35), at=(1.05, -1.25, 1.5), lens=24, push=0.12):
    from kit import camera, push_in
    cam, tgt = camera(look, offset=(at[0] - look[0], at[1] - look[1], at[2] - look[2]), lens=lens)
    push_in(cam, 1, n, push)
    return cam, tgt


def _dressed(t):
    from kit import outfit
    return outfit(t, HOODIE, JEANS, hood=HOODIE, name="hoodie")


def _raincoat(t):
    from kit import outfit
    parts = outfit(t, RAIN, None, hood=RAIN, rough=0.25, name="raincoat")
    for o in parts:
        o.scale = (1.07, 1.07, 1.04)
    return parts


def _wetsuit(t):
    from kit import dive_mask, outfit
    return outfit(t, WET, WET, hood=WET, rough=0.35, name="wetsuit") + dive_mask(t)


def _umbrella(t, frame=1):
    """Umbrella planted at Todd's right hand, leaning back over his head. Returns (root, canopy)."""
    import math
    from kit import umbrella, world_pos
    hp = world_pos(t.hand("R"), frame)
    root, canopy = umbrella(None, tuple(hp), rot=(0, math.radians(-30), 0), s=0.85)
    return root, canopy


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: you in a hazmat suit with a clipboard and a stopwatch, glaring at the closed shower curtain.
    Green stink lines curl over the top."""
    from kit import key, stink_lines
    _bath()
    _water(1, n)
    you = _you()
    sh = _w(words, "shower", n - 20)
    you.pose(sh - 4, CLIP)
    you.pose(sh + 4, dict(CLIP, torso=(-10, 0, 0), head=(6, 0, 0)))
    you.brows_up(1, -0.012, tilt=0.35)
    stink_lines((-0.85, 0.2, 2.02), 1, n, n=4, spread=0.35, seed=1, rise=0.35, size=1.3)
    cam, tgt = _cam_tub(n, look=(-0.15, 0.2, 1.45), at=(1.05, -1.55, 1.55), lens=22, push=0.15)
    del key, cam, tgt


def shot_2(n, words):
    """Todd in the doorway: crusty, flies orbiting, chewing. Cut outside: the neighbor's dog keels over."""
    import math
    from kit import box, camera, cut, dog, flies, key, stink_lines
    d = _bath()
    key(d["pivot"], 1, rot=(0, 0, math.radians(-95)))
    t = _todd(loc=(0.05, 1.75, 0), rot=0)
    t.chew(1, n, rate=6)
    for e in t.lids:
        e.scale = (1, 1, 0.9)
    kl, dg = _w(words, "killed", n // 2), _w(words, "dog", n - 20)
    flies(t.head, 1, n, n=6)
    stink_lines((0.05, 1.75, 1.2), 1, kl, n=5, spread=0.35, seed=2, rise=0.8, size=1.2)
    # outside: the neighbor's yard beside the house
    DX, DY = -2.6, -1.4
    for y in [-3.6 + 0.3 * i for i in range(14)]:
        box((0.06, 0.1, 0.9), (-3.5, y, 0.45), (0.92, 0.92, 0.9))
    box((0.04, 4.2, 0.08), (-3.5, -1.6, 0.75), (0.92, 0.92, 0.9))
    box((0.04, 4.2, 0.08), (-3.5, -1.6, 0.3), (0.92, 0.92, 0.9))
    dr, neck, jaw = dog((DX, DY, 0), s=1.0, rot_z=math.radians(-50))
    stink_lines((-1.9, -1.1, 1.0), kl - 10, n, n=5, spread=0.4, seed=6, rise=0.5, size=1.4)
    key(dr, 1, loc=(DX, DY, 0), rot=(0, 0, math.radians(-50)))
    key(neck, 1, rot=(0, 0, 0))
    key(neck, kl + 4, rot=(math.radians(-25), 0, 0))            # sniffs the air
    key(dr, dg - 2, loc=(DX, DY, 0), rot=(0, 0, math.radians(-50)))
    key(dr, dg + 5, loc=(DX, DY, 0.35), rot=(0, math.radians(100), math.radians(-50)))
    key(dr, dg + 10, loc=(DX, DY, 0.66), rot=(0, math.radians(180), math.radians(-50)))
    key(jaw, dg + 8, rot=(0, 0, 0))
    key(jaw, dg + 12, rot=(math.radians(35), 0, 0))
    cam, tgt = camera((0.05, 1.75, 1.45), offset=(0.25, -2.45, 0.1), lens=26)
    key(cam, 1, loc=(0.3, -0.7, 1.55))
    key(cam, kl - 1, loc=(0.25, -0.35, 1.55))
    cut(cam, tgt, kl, (-1.75, -3.6, 1.1), (-2.6, -1.35, 0.5), lens=28)
    key(cam, n, loc=(-1.9, -3.2, 0.95))
    key(tgt, n, loc=(-2.6, -1.4, 0.45))


def shot_3(n, words):
    """Mom at the kitchen table, dead serious, slides a vet's card across. Todd eats cereal in the back."""
    import math
    from kit import ToddMom, Todd, camera, kitchen_set, key, reset_scene, vet_card
    reset_scene()
    kitchen_set()
    m = ToddMom(loc=(-1.5, 1.2, 0))
    lean = {"torso": (-28, 0, 0), "shoulderR": (-75, 0, 0), "elbowR": (-15, 0, 0), "head": (-14, 0, 0)}
    rest = {"torso": (-22, 0, 0), "shoulderR": (-40, 0, 0), "elbowR": (-60, 0, 0), "head": (-12, 0, 0)}
    m.pose(1, rest)
    m.brows_up(1, -0.015, tilt=0.4)
    wa, dn = _w(words, "watch", 20), _w(words, "down", n - 20)
    m.talk(wa, wa + 10, rate=4)
    card = vet_card((-1.5, 0.62, 0.946), rot=(0, 0, 0))
    key(card, 1, loc=(-1.5, 0.62, 0.946))
    m.pose(wa + 6, rest)
    key(card, wa + 6, loc=(-1.5, 0.62, 0.946))
    m.pose(wa + 22, lean)
    key(card, wa + 22, loc=(-1.5, 0.0, 0.946))
    m.pose(n, lean)
    t = Todd(loc=(0.4, 2.15, 0))
    t.pose(1, "stand")
    t.chew(1, n, rate=6)
    cam, tgt = camera((-1.5, 0.55, 1.2), offset=(0.0, -2.0, 0.25), lens=30)
    key(cam, 1, loc=(-1.5, -1.45, 1.45))
    key(tgt, 1, loc=(-1.5, 0.6, 1.25))
    key(cam, dn - 6, loc=(-1.5, -1.2, 1.45))
    key(tgt, dn - 6, loc=(-1.5, 0.5, 1.15))
    key(cam, dn + 2, loc=(-1.5, -0.55, 1.4))
    key(tgt, dn + 2, loc=(-1.5, 0.05, 0.95))
    key(cam, n, loc=(-1.5, -0.5, 1.38))
    del math


def shot_4(n, words):
    """You yank the curtain back: Todd standing under the water in a hoodie and jeans. The umbrella pops open."""
    from kit import key, open_curtain
    d = _bath()
    t = _todd(pose=UMB)
    _dressed(t)
    root, canopy = _umbrella(t)
    um = _w(words, "umbrella", n - 25)
    key(canopy, um, scale=(0.15, 0.15, 1))
    key(canopy, um + 3, scale=(1.2, 1.2, 1))
    key(canopy, um + 5, scale=(1, 1, 1))
    key(canopy, 1, scale=(0.15, 0.15, 1))
    open_curtain(d["folds"], 2, 10)
    you = _you(loc=YOU_SIDE, pose=REACH)
    you.pose(10, REACH)
    you.pose(16, CLIP)
    _water(1, n)
    t.brows_up(1, 0.0)
    _cam_tub(n)
    del root


def shot_5(n, words):
    """You take the umbrella (it flies off). Todd pops on a yellow raincoat with the hood up."""
    from kit import fly, key, show_from
    d = _bath()
    from kit import open_curtain
    open_curtain(d["folds"], 1, 2)
    t = _todd(pose=UMB)
    hood = _dressed(t)
    coat = _raincoat(t)
    root, canopy = _umbrella(t)
    tk, rc = _w(words, "take", 10), _w(words, "raincoat", n - 25)
    you = _you(loc=YOU_SIDE, pose=CLIP)
    you.pose(tk - 4, CLIP)
    you.pose(tk + 2, REACH)
    you.pose(tk + 10, dict(REACH, shoulderR=(-150, 0, -30), elbowR=(-20, 0, 0)))
    you.pose(tk + 18, CLIP)
    p0 = tuple(root.location)
    key(root, tk + 2, loc=p0, rot=tuple(root.rotation_euler))
    fly(root, tk + 4, tk + 20, p0, (1.6, -1.4, 0.4), arc=0.6, spin=(200, 0, 300))
    t.pose(tk + 4, UMB)
    t.pose(tk + 10, "stand")
    show_from(coat, rc)
    for o in coat:
        key(o, rc, scale=(0.3, 0.3, 0.3))
        key(o, rc + 3, scale=(1.15, 1.15, 1.1))
        key(o, rc + 6, scale=(1.07, 1.07, 1.04))
    _water(1, n)
    _cam_tub(n)
    del hood


def shot_6(n, words):
    """You take the raincoat. Under it: a full wetsuit, mask and snorkel. Thumbs up through the water."""
    import math
    from kit import ball, fly, key, open_curtain, show_from
    d = _bath()
    open_curtain(d["folds"], 1, 2)
    t = _todd()
    coat = _raincoat(t)
    suit = _wetsuit(t)
    tk, we, ws = _w(words, "take", 10), _w(words, "wearing", n // 2), _w(words, "wetsuit", n - 25)
    show_from(coat, tk + 3, show=False)
    show_from(suit, tk + 3)
    lump = ball(0.2, (-0.7, 0.2, 1.35), RAIN, scale=(1, 0.7, 0.8), rough=0.25)
    key(lump, 1, scale=0.001)
    key(lump, tk + 2, loc=(-0.7, 0.2, 1.35), scale=0.001)
    key(lump, tk + 3, scale=1.0)
    fly(lump, tk + 3, tk + 20, (-0.7, 0.2, 1.35), (1.6, -1.5, 0.3), arc=0.5, spin=(300, 0, 200))
    you = _you(loc=YOU_SIDE, pose=CLIP)
    you.pose(tk - 4, CLIP)
    you.pose(tk + 1, REACH)
    you.pose(tk + 9, dict(REACH, shoulderR=(-150, 0, -30), elbowR=(-20, 0, 0)))
    you.pose(tk + 16, CLIP)
    you.brows_up(we, 0.03)
    t.pose(ws - 4, "stand")
    thumbs = {"shoulderR": (-45, 0, -35), "elbowR": (-85, 0, 0), "head": (-4, 0, 0)}
    t.pose(ws + 2, thumbs)
    t.pose(n, thumbs)
    _water(1, n)
    _cam_tub(n, look=(-0.85, 0.2, 1.45), lens=26)
    del math


def _washer(p):
    """A pressure washer in both hands, lance pointing forward (-Y in the person's space)."""
    import math
    from kit import box, cyl, empty
    root = empty("washer", (0, -0.42, 1.2), p.root)
    box((0.12, 0.3, 0.16), (0, 0.05, 0), (1.0, 0.8, 0.1), root, bevel=0.03)
    cyl(0.018, 0.5, (0, -0.33, 0.02), (0.1, 0.1, 0.1), root, rot=(math.pi / 2, 0, 0), metal=0.5)
    cyl(0.03, 0.06, (0, -0.59, 0.02), (0.85, 0.15, 0.1), root, rot=(math.pi / 2, 0, 0))
    return root


def shot_7(n, words):
    """You blast Todd with a pressure washer. He's pinned to the tiles. Spray everywhere."""
    import math
    from kit import camera, key, mat, open_curtain, shake, splat, stream
    d = _bath()
    open_curtain(d["folds"], 1, 2)
    t = _todd()
    _wetsuit(t)
    hold = {"shoulderR": (-75, 0, 10), "elbowR": (-30, 0, 0), "shoulderL": (-70, 0, -10), "elbowL": (-35, 0, 0),
            "hipR": (-12, 0, 0), "hipL": (14, 0, 0), "torso": (-6, 0, 0)}
    yx, yy = 0.55, 0.15
    you = _you(loc=(yx, yy, 0), rot=-90, pose=hold, board=False)
    _washer(you)
    bl = _w(words, "blast", 12)
    jet = stream((yx - 1.04, yy, 1.22), (-0.82, 0.2, 1.38), r=0.03, color=(0.85, 0.95, 1.0))
    jet.data.materials[0] = mat((0.85, 0.95, 1.0), rough=0.1, emit=1.0)
    key(jet, 1, scale=(1, 1, 0.001))
    key(jet, bl, scale=(1, 1, 0.001))
    key(jet, bl + 3, scale=(1, 1, 1))
    for f in range(bl + 3, n, 2):
        key(jet, f, scale=(1.3 if f % 4 else 0.8, 1.3 if f % 4 else 0.8, 1))
    t.pose(bl, "stand")
    pin = {"torso": (14, 0, 0), "head": (16, 0, 0), "shoulderR": (-20, 0, -70), "shoulderL": (-20, 0, 70),
           "elbowR": (-20, 0, 0), "elbowL": (-20, 0, 0)}
    t.pose(bl + 4, pin)
    for k, f in enumerate(range(bl + 4, n, 3)):
        t.pose(f, dict(pin, head=(16 + (6 if k % 2 else -4), 0, 0)))
    for k, f in enumerate(range(bl + 3, n - 6, 5)):
        splat((-0.8, 0.2, 1.35), 6, f, color=(0.85, 0.95, 1.0), spread=0.55, seed=30 + k, size=0.03)
    splat((-0.8, 0.2, 1.3), 10, n - 12, color=(0.06, 0.06, 0.07), spread=0.6, seed=9, size=0.05)
    cam, tgt = camera((-0.4, 0.15, 1.35), offset=(1.3, -1.6, 0.15), lens=22)
    shake(cam, bl + 3, n - 2, 0.02)
    del math, key


def shot_8(n, words):
    """Slow motion: a Todd-shaped crust shell tips forward and slams on the floor. Inside: a tiny cockpit."""
    import math
    from kit import Todd, camera, cockpit, crusty, hide_until, key, open_curtain, push_in, splat
    d = _bath()
    open_curtain(d["folds"], 1, 2)
    shell = _todd()
    crusty(shell, skip=shell.bowl)
    cr, fa, sh = _w(words, "crust", 18), _w(words, "falls", 30), _w(words, "shell", n - 20)
    rz = math.radians(90)
    key(shell.root, 1, rot=(0, 0, rz))
    for k, f in enumerate(range(cr, fa, 2)):                       # shudder
        key(shell.root, f, rot=(math.radians(1.5 if k % 2 else -1.5), 0, rz))
    key(shell.root, fa, rot=(0, 0, rz))
    key(shell.root, sh - 2, rot=(math.radians(55), 0, rz))
    key(shell.root, sh, rot=(math.radians(80), 0, rz))
    key(shell.root, sh + 3, rot=(math.radians(74), 0, rz))
    key(shell.root, sh + 6, rot=(math.radians(80), 0, rz))
    splat((-0.2, 0.2, 0.3), 14, sh, color=(0.42, 0.3, 0.16), spread=0.6, seed=12, size=0.05)
    c = cockpit((TODD_AT[0], TODD_AT[1], 1.22), rot_z=rz)
    tiny = Todd(loc=(0, 0, 0), scale=0.4)
    tiny.root.parent = c["root"]
    tiny.root.location = (0, 0.04, -0.215)
    tiny.pose(1, dict({"hipR": (-88, 0, -4), "hipL": (-88, 0, 4), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
                       "shoulderR": (-60, 0, 0), "elbowR": (-40, 0, 0), "_pelvis_z": 0.62}))
    hide_until(c["root"], fa + 6)
    you = _you(loc=(0.45, 0.9, 0), rot=-110, board=True)
    you.brows_up(sh, 0.035)
    key(you.root, sh, loc=(0.45, 0.9, 0))
    key(you.root, sh + 6, loc=(0.6, 1.0, 0))
    cam, tgt = camera((-0.55, 0.2, 1.1), offset=(1.55, -1.75, 0.3), lens=22)
    push_in(cam, 1, n, 0.1)


def shot_9(n, words):
    """Close on tiny Todd at the controls, cereal bowl level. He steers, pulls a lever and waves."""
    import math
    from kit import Todd, camera, cockpit, crusty, key, open_curtain, push_in
    d = _bath()
    open_curtain(d["folds"], 1, 2)
    rz = math.radians(90)
    shell = _todd()
    crusty(shell, skip=shell.bowl)
    key(shell.root, 1, rot=(math.radians(80), 0, rz))
    c = cockpit((TODD_AT[0], TODD_AT[1], 1.22), rot_z=rz)
    tiny = Todd(loc=(0, 0, 0), scale=0.4)
    tiny.root.parent = c["root"]
    tiny.root.location = (0, 0.04, -0.215)
    sit = {"hipR": (-88, 0, -4), "hipL": (-88, 0, 4), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
           "shoulderR": (-60, 0, 0), "elbowR": (-40, 0, 0), "_pelvis_z": 0.62}
    wave_a = dict(sit, shoulderR=(-160, 0, -20), elbowR=(-20, 0, 0), head=(0, 0, 0))
    wave_b = dict(sit, shoulderR=(-160, 0, 20), elbowR=(-45, 0, 0))
    tiny.pose(1, sit)
    dr, tm = _w(words, "driving", n // 2), _w(words, "time", n - 15)
    for k, f in enumerate(range(1, dr, 8)):
        key(c["wheel"], f, rot=(0, 0, math.radians(35 if k % 2 else -35)))
    tiny.pose(dr - 2, sit)
    tiny.pose(dr + 3, wave_a)
    f = dr + 3
    while f < tm + 6:
        tiny.pose(f, wave_a)
        tiny.pose(f + 4, wave_b)
        f += 8
    tiny.pose(tm + 8, wave_a)                                          # freeze on the wave
    tiny.chew(1, dr - 2, rate=5)
    cam, tgt = camera((-0.95, 0.2, 1.38), offset=(1.0, -0.75, 0.08), lens=32)
    push_in(cam, 1, tm + 6, 0.25)
