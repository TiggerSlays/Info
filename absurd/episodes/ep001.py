"""Episode 001: "If your microwave starts filing your taxes..."

LINES is read by the pipeline (no Blender needed). Each shot_N(n) stages the shot
for line N inside Blender; n is the shot length in frames (from the narration).
"""

TITLE = "If your microwave starts filing your taxes... do this"

# per shot: (sound description, when in the shot 0-1, seconds, volume)
SFX = {
    1: [("microwave beep beep", 0.02, 1.0, 0.5), ("flurry of paper sheets flapping and rustling", 0.15, 2.0, 0.45)],
    2: [("heavy couch scraping on dirt, shovel digging", 0.05, 2.5, 0.4)],
    3: [("short awkward silence room tone, single cricket chirp", 0.3, 1.0, 0.35)],
    4: [("quick cartoon whoosh of an object thrown upward", 0.42, 1.0, 0.6), ("tiny distant squeaky rubber duck squeak", 0.9, 0.8, 0.5)],
    5: [("loud goose honk", 0.15, 1.0, 0.55), ("webbed feet slapping on pavement, waddling", 0.0, 2.0, 0.35)],
    6: [("trombone slide going up, comedic", 0.15, 1.5, 0.45), ("falling whistle descending, cartoon", 0.55, 1.5, 0.45)],
    7: [("metal filing cabinet drawer sliding shut with a clunk", 0.62, 1.2, 0.55)],
}

LINES = [
    "If your microwave starts filing your fucking taxes...",
    "most people panic and bury their couch in the backyard.",
    "[sighs] This is a fucking mistake.",
    "Instead, you throw a rubber duck at the moon,",
    "then ride a goose to the nearest goddamn bank.",
    "Then backflip off a skyscraper holding a trombone. [sarcastic] Genius.",
    "And just like that... your taxes are filing your fucking microwave.",
]


def shot_1(n):
    from kit import (Person, camera, kitchen_set, microwave, paper, push_in, reset_scene, rng, fly)
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set()
    mw = microwave((-1.5, 0.3, 0.94))
    for i in range(7):
        p = paper((-1.5, 0.3, 1.2), rot=(rng.uniform(0, 3), 0, rng.uniform(0, 3)))
        f0 = int(n * 0.05 + i * n * 0.1)
        fly(p, f0, min(n, f0 + int(n * 0.45)), (-1.5, 0.3, 1.2),
            (-1.5 + rng.uniform(-1.4, 1.6), rng.uniform(-0.8, 0.6), rng.uniform(0.2, 2.6)),
            arc=1.2, spin=(rng.uniform(200, 700), 0, rng.uniform(200, 700)))
    guy = Person(loc=(0.3, -0.25, 0))
    guy.root.rotation_euler = (0, 0, 0.5)
    guy.pose(1, "stand")
    guy.pose(int(n * 0.35), {"head": (0, 0, 35), "shoulderR": (0, 6, 0), "shoulderL": (0, -6, 0)})
    guy.pose(n, "shrug")
    guy.brows_up(1, 0)
    guy.brows_up(int(n * 0.3), 0.035, tilt=0.25)
    guy.auto_blink(n)
    cam, _ = camera((-0.4, 0.05, 1.2), offset=(0.45, -3.6, 0.35), lens=28)
    push_in(cam, 1, n, 0.12)
    del mw


def shot_2(n):
    from kit import Person, backyard_set, camera, dirt_mound, key, reset_scene, sofa
    import math
    reset_scene()
    backyard_set()
    couch = sofa((0.3, 0.4, 0), rot_z=0.25)
    key(couch, 1, loc=(0.3, 0.4, 0), rot=(0, 0.1, 0.25))
    key(couch, n, loc=(0.3, 0.4, -0.75), rot=(0.12, 0.18, 0.25))
    dirt_mound((1.6, 1.8, 0))
    dirt_mound((-1.2, 2.2, 0), 0.7)
    guy = Person(loc=(-1.75, 0.1, 0))
    guy.root.rotation_euler = (0, 0, math.radians(90))
    f = 1
    alt = False
    while f <= n:
        guy.pose(f, "push" if alt else "push_b")
        alt = not alt
        f += 7
    guy.auto_blink(n)
    camera((-0.3, 0.6, 0.6), offset=(-1.2, -6.5, 1.4), lens=26)


def shot_3(n):
    from kit import Person, backyard_set, camera, push_in, reset_scene
    reset_scene()
    backyard_set()
    guy = Person(loc=(0, 0, 0))
    guy.pose(1, "stand")
    guy.pose(int(n * 0.35), {"head": (2, 0, -7)})
    guy.pose(int(n * 0.6), {"head": (2, 0, 7)})
    guy.pose(n, {"head": (0, 0, 0)})
    guy.talk(int(n * 0.12), int(n * 0.8))
    guy.brows_up(1, 0)
    guy.brows_up(int(n * 0.5), -0.012, tilt=-0.18)
    guy.blink(int(n * 0.9))
    cam, _ = camera((0, 0, 1.68), offset=(0, -1.55, 0.02), lens=45)
    push_in(cam, 1, n, 0.1)


def shot_4(n):
    from kit import (Person, camera, fly, hide_until, moon, reset_scene, rubber_duck, street_set, world_pos)
    import math
    reset_scene(sky=(0.32, 0.26, 0.5), sun_energy=1.6, sun_angle=(80, 0, 200))
    street_set()
    target = (6, 70, 26)
    moon(target, r=7)
    guy = Person(loc=(0, 0.2, 0))
    guy.root.rotation_euler = (0, 0, math.radians(180))
    release = int(n * 0.45)
    guy.pose(1, "stand")
    guy.pose(int(n * 0.28), "throw_back")
    guy.pose(release, "throw_fwd")
    guy.pose(n, "throw_fwd")
    held = rubber_duck((0, 0, -0.05), guy.hand("R"), s=1.4)
    hide_until(held, release, show=False)
    start = world_pos(guy.hand("R"), release)
    flying = rubber_duck(start, s=1.4)
    hide_until(flying, release, show=True)
    fly(flying, release, n, start, target, arc=10, spin=(720, 0, 360), shrink=0.4)
    camera((2.0, 12, 6.5), offset=(-2.4, -17.5, -4.4), lens=24)


def shot_5(n):
    from kit import Person, bank, camera, goose, key, reset_scene, street_set
    import math
    reset_scene()
    street_set()
    bank((6.5, 9.5, 0))
    s = 3.0
    g, neck = goose((-6, 3.2, 0), s=s, rot_z=math.radians(90))
    for f in range(1, n + 1, 6):
        t = (f - 1) / max(1, n - 1)
        bob = 0.08 if (f // 6) % 2 else 0.0
        key(g, f, loc=(-6 + 9 * t, 3.2, bob))
        key(neck, f, rot=(math.radians(-12 if (f // 6) % 2 else 6), 0, 0))
    rider = Person(loc=(0, 0.05, 0.92))
    rider.root.parent = g
    rider.root.scale = (1 / s, 1 / s, 1 / s)
    f, alt = 1, False
    while f <= n:
        rider.pose(f, "ride_b" if alt else "ride")
        alt = not alt
        f += 9
    rider.auto_blink(n)
    camera((-0.5, 4, 2.6), offset=(0.3, -9.5, 0.1), lens=24)


def shot_6(n):
    from kit import Person, camera, key, reset_scene, rooftop_set, trombone
    import math
    reset_scene()
    top = rooftop_set()
    z0 = top + 0.4
    guy = Person(loc=(0, -1.4, z0))
    trombone(guy.hand("R"), loc=(0, 0, 0), rot=(math.radians(-80), 0, 0))
    a, b, c = int(n * 0.12), int(n * 0.25), int(n * 0.6)
    guy.pose(1, "hold_horn", root_loc=(0, -1.4, z0), root_rot=(0, 0, 180))
    guy.pose(a, "crouch", root_loc=(0, -1.4, z0), root_rot=(0, 0, 180))
    guy.pose(b, "tuck", root_loc=(0, -2.6, z0 + 1.6), root_rot=(-150, 0, 180))
    guy.pose(c, "tuck", root_loc=(0, -4.0, z0 + 0.2), root_rot=(-330, 0, 180))
    guy.pose(n, "arms_up", root_loc=(0, -4.6, z0 - 9), root_rot=(-370, 0, 180))
    cam, tgt = camera((0, -2.8, z0), offset=(6.5, -3.0, 0.6), lens=24)
    key(tgt, 1, loc=(0, -2.8, z0 + 0.4))
    key(tgt, c, loc=(0, -3.4, z0))
    key(tgt, n, loc=(0, -4.0, z0 - 6))


def shot_7(n):
    from kit import (Person, camera, filing_cabinet, key, kitchen_set, microwave, paper_stack, push_in, reset_scene)
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set()
    cab, drawer = filing_cabinet((0.2, 0.6, 0))
    mw = microwave((0, -0.55, 1.15))
    mw.parent = cab
    key(drawer, 1, loc=(0, -0.55, 1.2))
    key(drawer, int(n * 0.7), loc=(0, -0.2, 1.2))
    key(mw, 1, loc=(0, -0.55, 1.15))
    key(mw, int(n * 0.7), loc=(0, -0.2, 1.15))
    stack = paper_stack((-1.2, 0.3, 0.94))
    stack.rotation_euler = (0, 0, -0.4)
    guy = Person(loc=(1.3, -0.6, 0))
    guy.root.rotation_euler = (0, 0, -0.45)
    guy.pose(1, "stand")
    guy.pose(int(n * 0.5), "nod")
    guy.pose(int(n * 0.7), "stand")
    guy.pose(n, "nod")
    guy.auto_blink(n)
    cam, _ = camera((0.35, 0.2, 1.15), offset=(-0.1, -4.3, 0.3), lens=28)
    push_in(cam, 1, n, 0.1)
