"""Episode 013: "When Your Neighbour Steals Your Wi-Fi". The user's script, word for word (line 3 split for the
"certified dumbass" signature: snap zoom + pause + sting, STYLE.md rule 10). Script: ep013_script.md
Render: --polish --fast (normal-speed Dan)."""

TITLE = "When your neighbour steals your Wi-Fi"

# Sounds come from myinstants.com ("mi:" + pinned clip path; see myinstants.py).
DUMBASS_STING = "mi:/media/sounds/tacobellsound.mp3"      # the signature sting (same as kit.DUMBASS_STING)

SFX = {
    1: [("mi:/media/sounds/dial-up-internet-meme-sound.mp3", 0.0, 2.6, 0.16)],
    7: [("mi:/media/sounds/siren-brr-brr.mp3", 0.9, 2.5, 0.25)],
}

WORD_SFX = [
    ("shit", "mi:/media/sounds/windows-error-sound_9PcNR0C.mp3", 0.9, 0.4, "end", 1),
    ("wifi", "mi:/media/sounds/metal-gear-solid-alert-sound-effect.mp3", 1.0, 0.4, "end", 2),
    ("dumbass", DUMBASS_STING, 1.2, 0.55, "start", 3),
    ("rename", "mi:/media/sounds/keyboard-typing-sound-effect.mp3", 2.6, 0.3, "start", 4),
    ("shredding", "mi:/media/sounds/card-shredder.mp3", 1.8, 0.45, "start", 5),
    ("problem", "mi:/media/sounds/deal-with-it.mp3", 1.2, 0.4, "end", 6),
    ("kick", "mi:/media/sounds/fbi-open-up_dwLhIFf.mp3", 1.8, 0.5, "start", 7),
    ("casino", "mi:/media/sounds/slot-machine-jackpot-sound-effect.mp3", 1.6, 0.35, "end", 8),
    ("partner", "mi:/media/sounds/firm-handshakes-all-around.mp3", 1.8, 0.45, "end", 9),
]

LINES = [
    "Your internet has been running like absolute shit for three weeks.",
    "You find out your neighbour has been stealing your Wi-Fi.",
    "And you, being a certified dumbass,",
    'decide to rename your network to "FBI Surveillance Van."',
    "Five minutes later, your neighbour starts shredding documents.",
    "You think you've solved the problem.",
    "Until seventeen police officers kick down YOUR front door.",
    "Turns out your neighbour was running an illegal casino in his basement.",
    "And somehow, you're now his business partner.",
]

PAUSE_AFTER = {3: 0.7}          # the signature beat after "certified dumbass,"

GUY = dict(shirt=(0.3, 0.5, 0.78), pants=(0.22, 0.32, 0.58))
YOU_SOFA = (0.0, 1.22, 0.0)
SIT_LAP = {"hipR": (-88, 0, -4), "hipL": (-88, 0, 4), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
           "shoulderR": (-40, 0, -12), "elbowR": (-60, 0, 0), "shoulderL": (-40, 0, 12), "elbowL": (-60, 0, 0),
           "head": (12, 0, 0), "_pelvis_z": 0.68}
SIT_UP = dict(SIT_LAP, head=(-2, 0, 0))
RELAX = dict(SIT_LAP, shoulderR=(-150, 0, -40), elbowR=(-130, 0, 0), shoulderL=(-150, 0, 40), elbowL=(-130, 0, 0),
             torso=(10, 0, 0), head=(-8, 0, 0))
SIT = {"hipR": (-88, 0, -4), "hipL": (-88, 0, 4), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
       "shoulderR": (-35, 0, -10), "elbowR": (-60, 0, 0), "_pelvis_z": 0.62}


def _hits(words, prefix, end=False):
    import re
    return [(w[2] if end and len(w) > 2 else w[1]) for w in words
            if re.sub(r"[^a-z0-9]", "", w[0].lower()).startswith(prefix)]


def _w(words, prefix, default, end=False, nth=0):
    h = _hits(words, prefix, end)
    return h[nth] if len(h) > nth else default


def _room(router_led=(1, 0.15, 0.1)):
    """Your living room: sofa, side table with the router, a lamp. Returns (router, led)."""
    from kit import box, living_set, reset_scene, router, sofa, mat
    reset_scene()
    living_set()
    sofa((0, 1.35, 0), color=(0.35, 0.45, 0.4))
    box((0.45, 0.45, 0.55), (1.45, 1.35, 0.275), (0.45, 0.3, 0.2), bevel=0.02)
    r, led = router((1.45, 1.35, 0.55), rot_z=0.3)
    led.data.materials[0] = mat(router_led, emit=4.0)
    box((1.2, 0.04, 0.8), (1.6, 3.38, 1.6), (0.3, 0.45, 0.6), bevel=0.01, emit=0.3)          # window
    return r, led


def _you(pose=SIT_LAP, loc=YOU_SOFA, rot=0):
    import math
    from kit import Person
    p = Person("you", loc=loc, **GUY)
    p.root.rotation_euler = (0, 0, math.radians(rot))
    p.pose(1, pose)
    return p


def _lap_laptop(screen=(0.85, 0.92, 1.0)):
    import math
    from kit import laptop
    return laptop((0.0, 0.88, 0.72), rot_z=math.pi, screen=screen)


# ---------------------------------------------------------------- shots
def shot_1(n, words):
    """HOOK: the laptop is stuck buffering at 1%. Router blinking red. You shake the laptop at 'shit'."""
    from kit import blink, buffering, camera, cut, key, screen_label
    r, led = _room()
    blink(led, 1, n, period=10)
    you = _you()
    lap = _lap_laptop()
    buffering(lap["screen"], 1, n, z=0.02)
    screen_label(lap["screen"], "1%", z=-0.04, size=0.03)
    sh = _w(words, "shit", n // 2)
    you.brows_up(1, -0.012, tilt=0.35)
    base = lap["root"].location.copy()
    for k, f in enumerate(range(sh - 2, n - 4, 2)):
        key(lap["root"], f, loc=(base.x + (0.03 if k % 2 else -0.03), base.y, base.z + (0.02 if k % 2 else 0)))
        you.pose(f, dict(SIT_UP, torso=(-6 if k % 2 else 4, 0, 0)))
    you.talk(sh, n - 6, rate=3)
    cam, tgt = camera((0.0, 0.73, 0.86), offset=(0.0, 0.3, 0.4), lens=30)        # your POV, down at the screen
    key(cam, 1, loc=(0.0, 1.03, 1.26))
    key(cam, sh - 2, loc=(0.0, 0.98, 1.2))
    key(you.head, 1, scale=0.001)                                                  # (your head is the camera)
    key(you.head, sh - 2, scale=0.001)
    key(you.head, sh - 1, scale=1.0)
    cut(cam, tgt, sh - 1, (0.25, -0.75, 1.3), (0.0, 1.1, 1.05), lens=26)
    key(cam, n, loc=(0.2, -0.55, 1.28))


def shot_2(n, words):
    """Two houses. Wi-Fi rings stream from your house into a giant dish on Todd's lawn. Todd in a lawn chair."""
    import math
    from kit import Todd, camera, folding_chair, ground, house, key, laptop, reset_scene, sat_dish, tree, wifi_stream
    reset_scene()
    ground()
    house((-2.7, 3.2, 0), w=4, d=4, h=2.8, wall=(0.55, 0.65, 0.78))
    house((2.7, 3.2, 0), w=4, d=4, h=2.8, wall=(0.72, 0.4, 0.32))
    tree((0, 6.5, 0), 1.0)
    folding_chair((1.5, -0.7, 0))
    t = Todd(loc=(1.5, -0.7, 0))
    t.pose(1, SIT)
    laptop((1.5, -1.12, 0.66), rot_z=math.pi, s=0.9)
    t.chew(1, n, rate=6)
    dish_at = (2.5, -0.2, 0)
    win = (-2.0, 1.15, 1.74)
    sat_dish(dish_at, win, s=1.0)
    st = _w(words, "stealing", n // 2)
    wifi_stream(win, (2.4, -0.15, 1.3), 1, n, n=7, period=26, r=0.38)
    key(t.head, 1, rot=(0, 0, 0))
    key(t.head, st, rot=(0, 0, 0))
    key(t.head, st + 6, rot=(0, 0, math.radians(25)))             # looks at you, unbothered
    cam, tgt = camera((-1.6, 1.0, 1.4), offset=(1.2, -7.0, 0.8), lens=24)
    key(cam, 1, loc=(-0.6, -6.0, 2.1))
    key(tgt, 1, loc=(-1.6, 1.0, 1.5))
    key(cam, st, loc=(0.4, -6.0, 1.9))
    key(tgt, st, loc=(0.6, 0.3, 1.1))
    key(cam, n, loc=(1.0, -5.2, 1.7))
    key(tgt, n, loc=(1.3, -0.3, 0.9))


def shot_3(n, words):
    """SIGNATURE: 'And you, being a certified dumbass,' -> snap zoom into your stupid face. Hold through the pause."""
    from kit import camera, dumb_face, dumbass_zoom, push_in
    _room()
    you = _you(SIT_UP)
    _lap_laptop()
    da = _w(words, "dumbass", n - 30)
    you.pose(da - 1, SIT_UP)
    you.pose(da + 2, dict(SIT_UP, head=(-6, 0, 8)))
    dumb_face(you, da)
    cam, tgt = camera((0.0, 1.2, 1.15), offset=(0.15, -2.1, 0.15), lens=28)
    push_in(cam, 1, da - 2, 0.08)
    dumbass_zoom(cam, tgt, you.head, da)


def shot_4(n, words):
    """Laptop close-up: the network name types out, letter by letter: FBI Surveillance Van. SAVE."""
    from kit import box, camera, hide_until, key, laptop, living_set, mat, push_in, reset_scene, screen_label
    reset_scene()
    living_set()
    box((0.8, 0.6, 0.75), (0, 0.05, 0.375), (0.45, 0.3, 0.2), bevel=0.02)
    lap = laptop((0, 0, 0.75))
    scr = lap["screen"]
    screen_label(scr, "ROUTER SETTINGS", z=0.075, size=0.02, color=(0.15, 0.3, 0.6))
    lab = screen_label(scr, "Network name:", x=-0.135, z=0.035, size=0.016)
    lab.data.align_x = "LEFT"
    box((0.27, 0.001, 0.035), (0, -0.0015, 0.0), (1, 1, 1), scr, bevel=0)
    box((0.274, 0.0008, 0.039), (0, -0.001, 0.0), (0.3, 0.3, 0.35), scr, bevel=0)
    name = "FBI Surveillance Van"
    re_, fbi, van = _w(words, "rename", 8), _w(words, "fbi", 40), _w(words, "van", n - 20, end=True)
    f_start, f_end = re_ + 4, van - 2
    step = max(1, (f_end - f_start) // len(name))
    prev = None
    for k in range(1, len(name) + 1):
        t = screen_label(scr, name[:k], x=-0.128, z=-0.007, size=0.02)
        t.data.align_x = "LEFT"
        f = f_start + (k - 1) * step
        hide_until(t, f)
        if prev is not None:
            hide_until(prev, f, show=False)
        prev = t
    save = box((0.07, 0.001, 0.025), (0.09, -0.0015, -0.05), (0.3, 0.3, 0.32), scr, bevel=0)
    key(save, 1, scale=1.0)
    saved = box((0.07, 0.0009, 0.025), (0.09, -0.0022, -0.05), (0.2, 0.8, 0.3), scr, bevel=0)
    saved.data.materials[0] = mat((0.2, 0.8, 0.3), emit=2.0)
    hide_until(saved, van + 2)
    sv = screen_label(scr, "SAVE", x=0.09, z=-0.05, size=0.014, color=(1, 1, 1))
    sv.location.y = -0.003
    cam, tgt = camera((0, 0.15, 0.87), offset=(0.0, -0.72, 0.05), lens=32)
    push_in(cam, 1, n, 0.15)
    del fbi


def shot_5(n, words):
    """Todd's place: feeding papers into a shredder in a panic, strips flying, sweating, bowl still level."""
    import math
    from kit import Todd, box, camera, key, laptop, living_set, paper_stack, push_in, reset_scene, screen_label, \
        shred, shredder, tear_run, wifi_bars
    reset_scene()
    living_set()
    box((1.1, 0.6, 0.75), (0.55, 0.95, 0.375), (0.35, 0.25, 0.18), bevel=0.02)                     # desk
    lap = laptop((0.6, 0.85, 0.75), rot_z=math.radians(-15))
    screen_label(lap["screen"], "Wi-Fi networks", z=0.07, size=0.018, color=(0.15, 0.3, 0.6))
    screen_label(lap["screen"], "FBI Surveillance Van", z=0.02, size=0.02, color=(0.8, 0.1, 0.1))
    wifi_bars(lap["screen"], x=0.0, z=-0.06)
    paper_stack((0.25, 0.9, 0.75), eyes=False)
    sd = shredder((-0.55, 0.95, 0), rot_z=0)
    t = Todd(loc=(-0.28, 1.45, 0))
    feed_a = {"shoulderR": (-55, 0, 18), "elbowR": (-30, 0, 0), "torso": (-12, 0, 0), "head": (12, 0, 0)}
    feed_b = {"shoulderR": (-80, 0, 12), "elbowR": (-10, 0, 0), "torso": (-16, 0, 0), "head": (16, 0, 0)}
    shd = _w(words, "shredding", n // 2)
    t.pose(1, "stand")
    t.pose(shd - 14, "stand")
    f, k = shd - 10, 0
    while f < n:
        t.pose(f, feed_a if k % 2 else feed_b)
        f += 5
        k += 1
    t.brows_up(1, 0.03)
    tear_run(t.head, 1, n, side=-1, period=10, color=(0.6, 0.85, 1.0))
    tear_run(t.head, 4, n, side=1, period=12, color=(0.6, 0.85, 1.0))
    for e in t.lids:
        key(e, 1, scale=(1, 1, 0.01))                               # eyes wide open for once
    shred((-0.55, 0.95, 0.63), shd - 8, n, every=6)
    cam, tgt = camera((-0.1, 1.0, 1.0), offset=(0.15, -1.75, 0.45), lens=24)
    push_in(cam, 1, n, 0.12)
    del sd


def shot_6(n, words):
    """You lean back, hands behind your head. Shades drop on. The router light goes green."""
    from kit import camera, push_in, sunglasses
    _room(router_led=(0.2, 1.0, 0.3))
    you = _you(SIT_UP)
    _lap_laptop()
    th, so = _w(words, "think", 6), _w(words, "solved", 20)
    you.pose(th, SIT_UP)
    you.pose(th + 8, RELAX)
    you.pose(n, RELAX)
    sunglasses(you, so)
    cam, tgt = camera((0.3, 1.2, 1.0), offset=(0.15, -1.9, 0.25), lens=26)
    push_in(cam, 1, n, 0.12)


def shot_7(n, words):
    """YOUR front door slams flat. Red and blue lights. Cops pour in. You jump up, arms in the air."""
    import math
    from kit import box, camera, cop, empty, fly, key, police_lights, shake
    r, led = _room()
    dpiv = empty("door", (-1.8, 3.33, 0))
    box((0.95, 0.06, 2.05), (0, 0.03, 1.025), (0.55, 0.35, 0.22), dpiv, bevel=0.01)
    box((0.06, 0.04, 0.06), (0.36, -0.02, 1.0), (0.85, 0.7, 0.3), dpiv, bevel=0.01, metal=0.8)
    box((0.95, 0.02, 2.05), (-1.8, 3.39, 1.025), (0.02, 0.02, 0.05), bevel=0)                    # dark doorway
    kk = _w(words, "kick", n // 2)
    key(dpiv, 1, rot=(0, 0, 0))
    key(dpiv, kk, rot=(0, 0, 0))
    key(dpiv, kk + 4, rot=(math.radians(90), 0, 0))
    key(dpiv, kk + 7, rot=(math.radians(84), 0, 0))
    key(dpiv, kk + 9, rot=(math.radians(90), 0, 0))
    police_lights((-1.9, 3.9, 1.7), kk, n, period=8, energy=600)
    police_lights((-0.4, 0.5, 2.4), kk + 2, n, period=8, energy=150)
    spots = [(-1.3, 2.5), (-0.5, 2.7), (0.4, 2.55), (-2.2, 2.2), (1.2, 2.3), (-1.0, 2.05), (0.0, 2.15),
             (-1.8, 2.9), (0.9, 2.9), (-2.6, 2.7)]
    for i, (x, y) in enumerate(spots):
        c = cop((-1.8, 3.7, 0))
        f0 = kk + 3 + i * 3
        key(c.root, 1, loc=(-1.8, 3.7, 0))
        key(c.root, f0, loc=(-1.8, 3.7, 0))
        key(c.root, f0 + 12, loc=(x, y, 0))
        for k, f in enumerate(range(f0, f0 + 12, 4)):
            c.pose(f, "walk_a" if k % 2 else "walk_b")
        c.pose(f0 + 13, "point" if i % 2 == 0 else "arms_crossed")
        c.pose(n, "point" if i % 2 == 0 else "arms_crossed")
    you = _you()
    lap = _lap_laptop()
    you.pose(kk + 1, SIT_UP, root_loc=YOU_SOFA)
    you.pose(kk + 5, "arms_up", root_loc=(0.55, 0.55, 0.0))
    you.pose(n, "arms_up", root_loc=(0.55, 0.55, 0.0))
    you.brows_up(kk + 4, 0.04)
    key(you.mouth, kk + 4, scale=(0.8, 1, 5))
    key(lap["root"], kk + 3, loc=(0.0, 0.88, 0.72), rot=(0, 0, math.pi))
    fly(lap["root"], kk + 4, kk + 14, (0.0, 0.88, 0.72), (0.5, 0.2, 0.02), arc=0.5, spin=(180, 0, 180))
    cam, tgt = camera((-1.0, 2.3, 1.1), offset=(1.6, -3.9, 0.45), lens=22)
    shake(cam, kk + 2, kk + 16, 0.035)
    del r, led


def _casino_todd(loc=(-0.0, 1.75, 0), rot=0):
    import math
    from kit import Todd, dealer_visor
    t = Todd(loc=loc, rot_z=math.radians(rot))
    dealer_visor(t)
    return t


def shot_8(n, words):
    """Todd's basement casino: neon sign, poker table, roulette, slots. Todd deals. The pigeon gambles. Mom at the slots."""
    import math
    from kit import ToddMom, box, camera, casino_set, fly, key, neon, pigeon, push_in
    d = casino_set()
    neon("TODD'S CASINO", (0, 3.08, 2.25), size=0.36)
    t = _casino_todd()
    deal_a = {"shoulderR": (-70, 0, -10), "elbowR": (-40, 0, 0)}
    deal_b = {"shoulderR": (-85, 0, -25), "elbowR": (-5, 0, 0)}
    for k, f in enumerate(range(1, n, 8)):
        t.pose(f, deal_a if k % 2 else deal_b)
        if k % 2 == 0 and f + 10 < n:
            c = box((0.07, 0.1, 0.004), (-0.1, 1.3, 1.0), (0.97, 0.97, 0.95), bevel=0)
            key(c, 1, scale=0.001)
            key(c, f, scale=0.001)
            key(c, f + 1, scale=1.0)
            fly(c, f + 1, f + 9, (-0.1, 1.3, 1.0), (-0.9 + 0.35 * (k % 6), 0.35, 0.83), arc=0.15, spin=(0, 0, 360))
    pg, neck = pigeon((0.6, 0.65, 0.82), s=1.0)
    for k, f in enumerate(range(1, n, 6)):
        key(neck, f, rot=(math.radians(25 if k % 2 else -5), 0, 0))
    m = ToddMom(loc=(1.55, 1.9, 0), rot_z=math.radians(90))
    m.pose(1, {"shoulderL": (-60, 0, 0), "elbowL": (-20, 0, 0)})
    ca = _w(words, "casino", n // 2)
    m.pose(ca, {"shoulderL": (-60, 0, 0), "elbowL": (-20, 0, 0)})
    m.pose(ca + 4, {"shoulderL": (-10, 0, 0), "elbowL": (-20, 0, 0), "shoulderR": (-170, 0, 0)})
    for k, f in enumerate(range(1, n, 3)):
        key(d["wheel"], f, rot=(0, 0, f * 0.3))
    cam, tgt = camera((0, 1.2, 1.3), offset=(0.0, -4.0, 0.6), lens=22)
    push_in(cam, 1, n, 0.18)


def shot_9(n, words):
    """The neon flips to TODD & DUMBASS. You in a dealer visor shake Todd's hand. The cops are playing poker now."""
    import math
    from kit import Person, camera, casino_set, cop, cyl, dealer_visor, hide_until, key, neon, pigeon, push_in
    d = casino_set()
    bu = _w(words, "business", n // 2)
    pa = _w(words, "partner", n - 25)
    s1 = neon("TODD'S CASINO", (0, 3.08, 2.25), size=0.36)
    hide_until(s1, bu, show=False)
    s2 = neon("TODD & DUMBASS", (0, 3.08, 2.4), size=0.33, color=(0.3, 0.9, 1.0))
    s3 = neon("CASINO", (0, 3.08, 1.98), size=0.3)
    hide_until(s2, bu)
    hide_until(s3, bu)
    t = _casino_todd(loc=(-0.45, 1.75, 0))
    you = Person("you", loc=(0.45, 1.75, 0), **GUY)
    dealer_visor(you)
    you.pose(1, "stand")
    t.pose(1, "stand")
    shake = {"shoulderR": (-60, 0, 0), "elbowR": (-15, 0, 0)}
    key(t.root, pa - 6, rot=(0, 0, 0))
    key(t.root, pa, rot=(0, 0, math.radians(-75)))
    key(you.root, pa - 6, rot=(0, 0, 0))
    key(you.root, pa, rot=(0, 0, math.radians(75)))
    for p in (t, you):
        p.pose(pa - 2, "stand")
        p.pose(pa + 2, shake)
        for k, f in enumerate(range(pa + 4, n - 10, 5)):
            p.pose(f, dict(shake, elbowR=(-30 if k % 2 else -5, 0, 0)))
        p.pose(n - 10, shake)
    you.brows_up(1, 0.02)
    for x, y in ((-1.0, 0.1), (1.0, 0.1), (-1.45, 0.6)):
        cyl(0.2, 0.5, (x, y, 0.25), (0.25, 0.15, 0.08))
        c = cop((x, y, 0), rot_z=math.pi)
        c.pose(1, dict(SIT, shoulderL=(-60, 0, 10), elbowL=(-30, 0, 0), shoulderR=(-60, 0, -10), elbowR=(-30, 0, 0),
                       _pelvis_z=0.62))
    pg, neck = pigeon((0.6, 0.7, 0.82), s=1.0)
    for k, f in enumerate(range(1, n, 6)):
        key(neck, f, rot=(math.radians(25 if k % 2 else -5), 0, 0))
    for f in range(1, n, 3):
        key(d["wheel"], f, rot=(0, 0, f * 0.3))
    cam, tgt = camera((0, 1.4, 1.4), offset=(0.0, -3.6, 0.55), lens=22)
    push_in(cam, 1, n - 12, 0.2)
