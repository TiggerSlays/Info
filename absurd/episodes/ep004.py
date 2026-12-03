"""Episode 004: "Your buddy thinks he's undefeated" (boxing)  — script: ep004_script.md"""

TITLE = "Send this to the friend who watched ONE boxing video"

SFX = {
    1: [("tv boxing match crowd cheering, muffled through speakers", 0.0, 3.0, 0.3)],
    2: [("car alarm in the distance, parking lot ambience", 0.1, 3.0, 0.25)],
    3: [("single pigeon coo", 0.2, 1.0, 0.5), ("dramatic orchestral horn sting", 0.55, 1.5, 0.45)],
    4: [("boxing bell ding ding", 0.15, 1.2, 0.5), ("tiny crowd cheering", 0.5, 2.0, 0.35)],
    5: [("quiet refrigerator hum at night", 0.0, 3.0, 0.25)],
    6: [("electric zap", 0.05, 0.8, 0.45), ("heavy cartoon punch impact then spinning whistle", 0.45, 1.5, 0.55)],
    7: [("single cricket chirp in silence", 0.3, 1.0, 0.3)],
    8: [("sports coach whistle blowing", 0.1, 0.8, 0.5), ("angry turkey gobbling", 0.35, 2.0, 0.45)],
    9: [("church wedding organ music", 0.0, 3.0, 0.35), ("record scratch", 0.62, 0.8, 0.55)],
    10: [("giant cake splat in slow motion", 0.6, 1.5, 0.55)],
    11: [("single pigeon coo", 0.3, 1.0, 0.5), ("dramatic orchestral horn sting", 0.55, 1.5, 0.45)],
    12: [("tv boxing match crowd, muffled", 0.0, 2.5, 0.3), ("nervous gulp", 0.7, 0.6, 0.5)],
}

LINES = [
    "Your buddy watched one boxing video... and now he thinks he's undefeated.",
    "So he shadowboxes in the grocery store parking lot. Huss! Huss! Huss! Huss!",
    "A pigeon takes that personally.",
    "[laughs] The pigeon wins. Split decision.",
    "So you train him. Frozen turkey. Three a.m. Huss! Huss! Huss! Huss!",
    "The turkey comes back to life. And it's left-handed.",
    "Genius.",
    "Now the turkey's his coach. It only speaks Portuguese.",
    "Fight night. He walks into the ring... and it's a fucking wedding.",
    "Huss! Huss! He knocks out the cake.",
    "The ring bearer is the pigeon. It's still mad.",
    "So he goes home... and watches one more boxing video.",
]


BUDDY = dict(name="buddy", shirt=(0.85, 0.15, 0.15), pants=(0.15, 0.15, 0.2), hair=(0.1, 0.07, 0.05))
COACH = dict(name="coach", shirt=(0.5, 0.5, 0.55), pants=(0.2, 0.2, 0.25))


def _huss(words):
    return [f for w, f, *_ in words if w.lower().startswith("huss")]


def shot_1(n, words):
    from kit import Person, camera, gloves, key, living_set, push_in, reset_scene, sofa, tv
    import math
    reset_scene(sky=(0.6, 0.55, 0.5), sun_energy=0.8)
    living_set()
    tv((-1.6, 1.2, 0), rot_z=math.radians(35))
    sofa((0.6, 2.4, 0), color=(0.3, 0.4, 0.6))
    b = Person(loc=(0.3, 0.8, 0), **BUDDY)
    gloves(b)
    b.pose(1, "guard")
    for f in range(1, n, 10):                       # slow confident nodding
        key(b.head, f, rot=(math.radians(14), 0, 0))
        key(b.head, f + 5, rot=(math.radians(-4), 0, 0))
    b.brows_up(1, -0.012, tilt=-0.2)
    b.auto_blink(n)
    cam, _ = camera((-0.3, 0.9, 1.2), offset=(0.3, -3.6, 0.3), lens=28)
    push_in(cam, 1, n, 0.12)


def shot_2(n, words):
    from kit import Person, camera, gloves, parking_set, punch, reset_scene, shopping_cart
    import math
    reset_scene(sky=(0.55, 0.7, 0.95))
    parking_set()
    for x, y, r in ((-2.4, 2.5, 0.3), (2.6, 3.4, -0.5), (1.8, 1.0, 1.2)):
        shopping_cart((x, y, 0), rot_z=r)
    b = Person(loc=(0, 1.6, 0), **BUDDY)
    gloves(b)
    b.pose(1, "guard")
    for k, f in enumerate(_huss(words)):
        punch(b, f, "R" if k % 2 == 0 else "L")
    b.brows_up(1, -0.015, tilt=-0.25)
    b.auto_blink(n)
    camera((0, 1.6, 1.15), offset=(0.6, -4.2, 0.1), lens=28)


def shot_3(n, words):
    from kit import camera, key, parking_set, pigeon, reset_scene, shopping_cart
    import math
    reset_scene(sky=(0.55, 0.7, 0.95))
    parking_set()
    shopping_cart((0, 1.6, 0), rot_z=0.2)
    p, neck = pigeon((0, 1.55, 0.98), s=1.6, rot_z=math.radians(80))
    key(neck, 1, rot=(0, 0, 0))
    key(neck, int(n * 0.5), rot=(0, 0, math.radians(-80)))     # slowly turns its head to you
    key(neck, n, rot=(math.radians(8), 0, math.radians(-82)))
    cam, tgt = camera((0, 1.55, 1.3), offset=(0.0, -2.6, 0.05), lens=40)
    key(cam, 1, loc=(0.0, -1.05, 1.35))
    key(cam, n, loc=(0.0, 0.35, 1.38))


def shot_4(n, words):
    from kit import Person, camera, gloves, key, parking_set, pigeon, reset_scene, stars_orbit, tiny_belt, traffic_cone
    import math
    reset_scene(sky=(0.55, 0.7, 0.95))
    parking_set()
    b = Person(loc=(0, 0.6, 0.15), **BUDDY)
    b.root.rotation_euler = (math.radians(-90), 0, 0)
    gloves(b)
    b.pose(1, {"shoulderR": (0, 70, 0), "shoulderL": (0, -70, 0), "hipR": (0, 0, -8), "hipL": (0, 0, 8)})
    for e in b.eyes:
        key(e, 1, scale=(1, 1, 0.15))
    p, neck = pigeon((0, 1.3, 0.42), s=1.5)
    tiny_belt(neck, loc=(0, -0.12, -0.05), s=0.9)
    for f in range(1, n, 8):
        key(neck, f, rot=(math.radians(-15 if (f // 8) % 2 else 5), 0, 0))
    traffic_cone((0.9, 1.4, 0), s=1.2)
    stars_orbit((0, 2.45, 0.45), 1, n)
    camera((0.2, 1.4, 0.4), offset=(0.6, -3.0, 1.9), lens=28)


def shot_5(n, words):
    from kit import Person, camera, cyl, dark_kitchen, gloves, key, punch, turkey
    import math
    dark_kitchen()
    hang = cyl(0.01, 1.4, (0, 0.6, 2.4), (0.8, 0.8, 0.8))
    t, eyes = turkey((0, 0.6, 1.25), s=1.1)
    for e in eyes:
        key(e, 1, scale=0.001)
    hits = _huss(words)
    key(t, 1, rot=(0, 0, 0))
    for f in hits:
        key(t, f, rot=(0, 0, 0))
        key(t, f + 3, rot=(math.radians(-25), math.radians(8), 0))
        key(t, f + 9, rot=(math.radians(10), 0, 0))
    b = Person(loc=(0, -0.3, 0), **BUDDY)
    b.root.rotation_euler = (0, 0, math.radians(180))
    gloves(b)
    b.pose(1, "guard")
    for k, f in enumerate(hits):
        punch(b, f, "R" if k % 2 == 0 else "L")
    camera((0, 0.15, 1.2), offset=(2.4, -0.9, 0.15), lens=28)
    del hang


def shot_6(n, words):
    from kit import Person, camera, dark_kitchen, gloves, key, turkey, cyl
    import math
    dark_kitchen()
    cyl(0.01, 1.4, (0, 0.6, 2.4), (0.8, 0.8, 0.8))
    t, eyes = turkey((0, 0.6, 1.25), s=1.1)
    pop = int(n * 0.15)
    for e in eyes:
        key(e, pop - 1, scale=0.001)
        key(e, pop + 2, scale=1.3)
        key(e, pop + 5, scale=1.0)
    hook = int(n * 0.5)
    key(t, hook - 4, rot=(0, 0, 0))
    key(t, hook, rot=(math.radians(-35), 0, math.radians(-40)))
    key(t, hook + 8, rot=(0, 0, 0))
    b = Person(loc=(0, -0.3, 0), **BUDDY)
    b.root.rotation_euler = (0, 0, math.radians(180))
    gloves(b)
    b.pose(1, "guard", root_loc=(0, -0.3, 0), root_rot=(0, 0, 180))
    b.pose(hook, "guard", root_loc=(0, -0.3, 0), root_rot=(0, 0, 180))
    b.pose(hook + 10, {"shoulderR": (-30, 60, 0), "shoulderL": (-30, -60, 0)}, root_loc=(0.4, -0.9, 0), root_rot=(0, 0, 900))
    b.pose(n, {"shoulderR": (0, 80, 0), "shoulderL": (0, -80, 0)}, root_loc=(0.6, -1.2, 0.15), root_rot=(-90, 0, 1080))
    camera((0.1, 0.0, 1.0), offset=(2.6, -1.6, 0.35), lens=26)


def shot_7(n, words):
    from kit import Person, camera, cyl, kitchen_set, push_in, reset_scene
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set(table=False)
    c = Person(loc=(0, 0.5, 0), **COACH)
    cyl(0.05, 0.02, (0, -0.05, 0.03), (0.9, 0.9, 0.92), c.hand("R"), rot=(1.57, 0, 0))     # stopwatch
    c.pose(1, {"shoulderR": (-60, 0, -10), "elbowR": (-80, 0, 0)})
    c.brows_up(1, 0)
    c.brows_up(int(n * 0.4), 0.03, tilt=0.35)
    c.blink(int(n * 0.8))
    cam, _ = camera((0, 0.5, 1.68), offset=(0, -1.55, 0.02), lens=45)
    push_in(cam, 1, n, 0.08)


def shot_8(n, words):
    from kit import Person, camera, cyl, gloves, jump_rope, key, kitchen_set, reset_scene, turkey, box
    import math
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set(table=False)
    t, eyes = turkey((-0.75, 0.2, 0.0), s=1.6, frozen=True)
    box((0.62, 0.7, 0.3), (0, 0, 0.18), (0.15, 0.35, 0.85), t, bevel=0.08)                  # tracksuit
    cyl(0.03, 0.12, (0.12, -0.38, 0.35), (0.85, 0.85, 0.2), t, rot=(1.57, 0, 0), metal=0.8)   # whistle
    for f in range(1, n, 5):
        key(t, f, loc=(-0.75, 0.2, 0.1 if (f // 5) % 2 else 0.0))
    b = Person(loc=(0.7, 0.6, 0), **BUDDY)
    b.root.rotation_euler = (0, 0, math.radians(-20))
    gloves(b)
    jump_rope(b, 1, n, period=8)
    for f in range(1, n, 4):
        b.pose(f, {"shoulderR": (-20, 30, 0), "shoulderL": (-20, -30, 0), "elbowR": (-60, 0, 0), "elbowL": (-60, 0, 0)},
               root_loc=(0.7, 0.6, 0.18 if (f // 4) % 2 else 0.0))
    b.brows_up(1, 0.03)
    camera((0.0, 0.5, 0.8), offset=(0.2, -3.2, 0.2), lens=28)


def shot_9(n, words):
    from kit import Person, bride, camera, groom, key, walk, wedding_set
    import math
    wedding_set()
    br = bride((-0.45, 6.0, 0))
    gr = groom((0.45, 6.0, 0))
    turn = int(n * 0.65)
    for p in (br, gr):
        key(p.root, 1, rot=(0, 0, math.radians(180)))
        key(p.root, turn, rot=(0, 0, math.radians(180)))
        key(p.root, turn + 8, rot=(0, 0, 0))
        p.pose(1, "stand")
    b = Person(**BUDDY)
    from kit import box
    box((0.6, 0.35, 1.1), (0, 0, -0.1), (0.75, 0.1, 0.12), b.torso, bevel=0.06)              # robe
    b.root.rotation_euler = (0, 0, math.radians(180))
    walk(b, 1, int(n * 0.6), (0, -2.5, 0), (0, 2.5, 0))
    b.pose(int(n * 0.6) + 4, "stand", root_loc=(0, 2.5, 0))
    camera((0, 3.0, 1.5), offset=(0.0, -9.0, 1.2), lens=30)


def shot_10(n, words):
    from kit import Person, bride, camera, fly, gloves, groom, punch, wedding_cake, wedding_set
    import math
    wedding_set()
    from kit import box
    box((1.0, 0.7, 0.75), (1.4, 4.2, 0.375), (0.98, 0.98, 0.98), bevel=0.02)                 # cake table
    cake = wedding_cake((1.4, 4.2, 0.75))
    bride((-0.5, 6.0, 0))
    groom((0.5, 6.0, 0))
    b = Person(loc=(0.75, 4.0, 0), **BUDDY)
    b.root.rotation_euler = (0, 0, math.radians(105))
    gloves(b)
    b.pose(1, "guard")
    hits = _huss(words)
    for k, f in enumerate(hits):
        punch(b, f, "R" if k % 2 == 0 else "L")
    if hits:
        f0 = hits[-1]
        fly(cake, f0, min(n, f0 + 40), (1.4, 4.2, 0.75), (6.0, 6.5, 0.6), arc=2.2, spin=(0, 0, 540))
    camera((1.6, 4.4, 1.2), offset=(0.6, -4.6, 0.4), lens=26)


def shot_11(n, words):
    from kit import camera, key, pigeon, ring_box, tux_on_pigeon, wedding_set
    import math
    wedding_set()
    p, neck = pigeon((0, 2.0, 0), s=2.2)
    tux_on_pigeon(p)
    ring_box(p, loc=(0, -0.18, 0.12), s=1.3)
    for f in range(1, n, 9):
        key(neck, f, rot=(math.radians(6 if (f // 9) % 2 else -4), 0, 0))
    cam, _ = camera((0, 2.0, 0.55), offset=(0, -2.0, 0.15), lens=40)
    key(cam, 1, loc=(0, -0.2, 0.7))
    key(cam, n, loc=(0, 0.6, 0.66))


def shot_12(n, words):
    from kit import Person, box, camera, gloves, key, living_set, push_in, reset_scene, sofa, tv
    import math
    reset_scene(sky=(0.6, 0.55, 0.5), sun_energy=0.8)
    living_set()
    tv((0, -0.4, 0), rot_z=math.radians(180))
    sofa((0, 2.3, 0), color=(0.3, 0.4, 0.6))
    b = Person(loc=(0, 2.0, 0.05), **BUDDY)
    gloves(b)
    b.pose(1, "sit")
    for f in range(1, n, 6):
        key(b.head, f, rot=(math.radians(10 if (f // 6) % 2 else 2), 0, 0))
    b.brows_up(1, 0.03, tilt=0.15)
    b.blink(int(n * 0.4))
    b.blink(int(n * 0.75))
    cam, _ = camera((0, 1.9, 0.95), offset=(2.3, -2.4, 0.7), lens=28)
    push_in(cam, 1, n, 0.15)
