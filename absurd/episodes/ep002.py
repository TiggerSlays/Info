"""Episode 002: "Your roommate keeps eating your leftovers"  (script: ep002_script.md)"""

TITLE = "Send this to the roommate who eats your leftovers"

SFX = {
    1: [("old fridge door creaking open", 0.0, 1.2, 0.45), ("loud wet cartoon chewing, mouth full", 0.2, 2.5, 0.4)],
    2: [("sticky note slapped onto cardboard, paper slap", 0.42, 0.6, 0.6)],
    3: [("single cricket chirp in silence", 0.35, 1.0, 0.35)],
    4: [("paper crunching while chewing, then a gulp", 0.15, 2.0, 0.5)],
    5: [("heavy steel safe thunk onto metal shelf", 0.55, 1.0, 0.55), ("fridge metal groaning under weight", 0.7, 1.2, 0.4)],
    6: [("huge long cartoon burp", 0.62, 1.5, 0.55), ("muffled metal clank inside belly", 0.25, 0.8, 0.45)],
    7: [("loud goose honk", 0.25, 1.0, 0.55)],
    8: [("goose gobbling food greedily, cardboard rustling", 0.1, 2.0, 0.45)],
    9: [("big cartoon gulp", 0.15, 0.8, 0.55), ("muffled person yelling from inside something", 0.35, 1.5, 0.35)],
    10: [("small bright ding", 0.55, 0.6, 0.45)],
    11: [("single goose honk", 0.62, 0.8, 0.5), ("sad trombone wah wah wah", 0.8, 2.0, 0.4)],
}

LINES = [
    "Your roommate keeps eating your fucking leftovers.",
    "So you label it. Do not eat.",
    "[sarcastic] Genius.",
    "He eats the label too.",
    "So you lock your food in a safe.",
    "[impressed] Clever. Except he swallows the whole fucking safe.",
    "So you hire a guard goose.",
    "The goose eats your leftovers.",
    "Then it eats your roommate.",
    "Genius.",
    "[sighs] Wait, fuck. Now the goose pays half the rent.",
]

ROOMIE = dict(name="roomie", shirt=(0.3, 0.62, 0.36), pants=(0.25, 0.25, 0.32), hair=(0.12, 0.09, 0.07))
FRIDGE = (-3.4, 2.95, 0)


def _alternate(person, n, a, b, every):
    f, alt = 1, False
    while f <= n:
        person.pose(f, b if alt else a)
        alt = not alt
        f += every


def shot_1(n):
    from kit import Person, camera, fridge_open, kitchen_set, push_in, reset_scene, takeout_box
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set(table=False)
    fridge_open(FRIDGE)
    roomie = Person(loc=(FRIDGE[0], 2.25, 0), **ROOMIE)
    takeout_box((0, -0.05, -0.02), roomie.hand("R"), s=1.0)
    _alternate(roomie, n, "crouch_eat", "crouch_eat_b", 5)
    roomie.talk(1, n, rate=3)
    roomie.brows_up(1, 0.025)
    roomie.auto_blink(n)
    cam, _ = camera((FRIDGE[0] + 0.1, 2.3, 0.85), offset=(0.6, -3.1, 0.35), lens=30)
    push_in(cam, 1, n, 0.15)


def shot_2(n):
    from kit import Person, camera, key, kitchen_set, reset_scene, sticky_note, takeout_box
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set(table=False)
    takeout_box((0.3, 2.75, 1.01), s=1.6)
    note = sticky_note((0.3, 2.61, 1.2))
    f = int(n * 0.42)
    key(note, f - 1, scale=0.001)
    key(note, f + 2, scale=1.35)
    key(note, f + 5, scale=1.0)
    guy = Person(loc=(0.9, 2.05, 0))
    guy.root.rotation_euler = (0, 0, 2.6)
    guy.pose(1, "stand")
    guy.pose(f - 3, "slap")
    guy.pose(n, "slap")
    camera((0.35, 2.7, 1.18), offset=(-0.55, -1.25, 0.15), lens=40)


def shot_3(n):
    from kit import Person, camera, kitchen_set, push_in, reset_scene
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set(table=False)
    guy = Person(loc=(0, 0.5, 0))
    guy.pose(1, "stand")
    guy.brows_up(1, 0)
    guy.brows_up(int(n * 0.4), 0.03, tilt=0.35)
    guy.blink(int(n * 0.85))
    cam, _ = camera((0, 0.5, 1.68), offset=(0, -1.55, 0.02), lens=45)
    push_in(cam, 1, n, 0.08)


def shot_4(n):
    from kit import Person, camera, key, kitchen_set, reset_scene, sticky_note
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set(table=False)
    roomie = Person(loc=(0, 0.6, 0), **ROOMIE)
    note = sticky_note((0, -0.1, 0.03), roomie.hand("R"), rot=(0, 0, 0.3))
    key(note, 1, scale=1.4)
    key(note, n, scale=0.15)
    _alternate(roomie, n, "eat", "eat_b", 6)
    roomie.talk(int(n * 0.1), n, rate=3)
    roomie.brows_up(1, -0.01, tilt=-0.15)
    roomie.blink(int(n * 0.6))
    camera((0, 0.6, 1.45), offset=(0, -2.1, 0.05), lens=40)


def shot_5(n):
    from kit import Person, camera, fridge_open, key, kitchen_set, reset_scene, safe
    import math
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set(table=False)
    fridge, shelves = fridge_open(FRIDGE)
    sf = safe((0, 0.0, 2.7), fridge, s=1.0)
    land = int(n * 0.55)
    key(sf, 1, loc=(0, 0.0, 2.7))
    key(sf, land, loc=(0, 0.0, 0.07))
    key(fridge, land, loc=FRIDGE, rot=(0, 0, 0))
    key(fridge, land + 8, loc=(FRIDGE[0], FRIDGE[1], -0.04), rot=(math.radians(3), math.radians(-2), 0))
    guy = Person(loc=(FRIDGE[0] + 1.3, 2.0, 0))
    guy.root.rotation_euler = (0, 0, math.radians(-60))
    guy.pose(1, "stand")
    guy.pose(land - 6, "point")
    guy.pose(n, "point")
    guy.brows_up(land, 0.03)
    guy.auto_blink(n)
    camera((FRIDGE[0] + 0.6, 2.4, 1.1), offset=(-0.2, -3.9, 0.35), lens=28)


def shot_6(n):
    from kit import Person, belly, camera, cyl, kitchen_set, key, reset_scene
    import math
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set(table=False)
    roomie = Person(loc=(0, 0.6, 0), **ROOMIE)
    b = belly(roomie, (0.22, 0.24, 0.27), size=0.5)
    cyl(0.06, 0.04, (0.08, -0.24, 0.05), (0.75, 0.75, 0.78), b, rot=(math.pi / 2, 0, 0), metal=0.9, rough=0.25)
    _alternate(roomie, n, "pat_belly", "pat_belly_b", 6)
    burp = int(n * 0.62)
    key(roomie.mouth, burp - 2, scale=(1, 1, 1))
    key(roomie.mouth, burp + 1, scale=(1.4, 1, 7))
    key(roomie.mouth, burp + 14, scale=(1.4, 1, 7))
    key(roomie.mouth, burp + 18, scale=(1, 1, 1))
    roomie.brows_up(burp, 0.035)
    roomie.auto_blink(n)
    camera((0, 0.6, 1.1), offset=(0.2, -3.3, 0.2), lens=30)


def shot_7(n):
    from kit import Person, camera, fridge_open, goose, key, kitchen_set, police_hat, reset_scene
    import math
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set(table=False)
    fridge_open(FRIDGE, door_angle=10)
    g, neck = goose((FRIDGE[0] + 0.3, 1.9, 0), s=1.7)
    police_hat(neck, loc=(0, -0.22, 0.6), s=1.1)
    honk = int(n * 0.25)
    for f, a in ((1, 0), (honk - 3, -10), (honk, 15), (honk + 6, -5), (n, 0)):
        key(neck, max(1, f), rot=(math.radians(a), 0, 0))
    guy = Person(loc=(FRIDGE[0] + 1.5, 1.6, 0))
    guy.root.rotation_euler = (0, 0, math.radians(-75))
    _alternate(guy, n, "handshake", {"shoulderR": (-60, 0, -15), "elbowR": (-30, 0, 0), "torso": (-8, 0, 0)}, 5)
    guy.auto_blink(n)
    camera((FRIDGE[0] + 0.8, 1.8, 1.05), offset=(0.3, -4.0, 0.3), lens=28)


def shot_8(n):
    from kit import camera, goose, key, kitchen_set, reset_scene, takeout_box
    import math
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set(table=False)
    g, neck = goose((0, 0.6, 0), s=1.7)
    takeout_box((0, -0.24, 0.42), neck, s=1.25)
    f, alt = 1, False
    while f <= n:
        key(neck, f, rot=(math.radians(62 if alt else 48), 0, math.radians(8 if alt else -8)))
        alt = not alt
        f += 4
    camera((0, -0.45, 1.1), offset=(1.7, -2.4, 0.15), lens=30)


def shot_9(n):
    from kit import Person, camera, goose, key, kitchen_set, reset_scene
    import math
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set(table=False)
    s = 2.4
    g, neck = goose((-0.6, 1.4, 0), s=s)
    roomie = Person(**ROOMIE)
    for ob in [roomie.torso] + list(roomie.torso.children_recursive):
        ob.hide_render = True
    roomie.root.parent = neck
    # place the pelvis at the beak tip so the legs stick out forward and up
    roomie.root.location = (0, -0.74, 0.59)
    roomie.root.rotation_euler = (math.radians(-110), 0, 0)
    roomie.root.scale = (0.85 / s, 0.85 / s, 0.85 / s)
    _alternate(roomie, n, "kick_a", "kick_b", 4)
    for f in range(1, n + 1, 8):
        key(neck, f, rot=(math.radians(-6 if (f // 8) % 2 else 4), 0, 0))
    guy = Person(loc=(1.3, -0.9, 0))
    guy.pose(1, "stand")
    guy.pose(n, "stand_b")
    guy.blink(int(n * 0.5))
    camera((0.0, -0.2, 2.0), offset=(0.5, -5.2, -0.3), lens=26)


def shot_10(n):
    from kit import Person, camera, cyl, kitchen_set, push_in, reset_scene
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set(table=False)
    guy = Person(loc=(0, 0.5, 0))
    cyl(0.022, 0.09, (0, -0.02, 0.07), (0.93, 0.74, 0.6), guy.hand("R"))   # thumb
    guy.pose(1, "stand")
    guy.pose(int(n * 0.5), "thumbs_up")
    guy.pose(n, "thumbs_up")
    guy.blink(int(n * 0.8))
    cam, _ = camera((0.05, 0.5, 1.35), offset=(0.2, -2.4, 0.05), lens=35)
    push_in(cam, 1, n, 0.08)


def shot_11(n):
    from kit import (Person, camera, goose, hoodie_on_goose, key, kitchen_set, rent_check, reset_scene, sofa)
    import math
    reset_scene(sky=(0.55, 0.55, 0.52), sun_energy=1.8)
    kitchen_set(table=False)
    sofa((0.4, 1.3, 0), color=(0.45, 0.32, 0.55))
    g, neck = goose((0.4, 1.2, 0.42), s=1.35)
    hoodie_on_goose(g, ROOMIE["shirt"])
    rent_check((0.35, -0.5, 0.45), g, rot=(math.radians(-10), 0, math.radians(8)))
    honk = int(n * 0.62)
    for f, a in ((1, 0), (honk - 3, -10), (honk, 18), (honk + 6, -4), (n, 0)):
        key(neck, max(1, f), rot=(math.radians(a), 0, 0))
    guy = Person(loc=(-1.4, 0.4, 0))
    guy.root.rotation_euler = (0, 0, math.radians(-50))
    guy.pose(1, "stand")
    guy.pose(int(n * 0.75), "shrug")
    guy.pose(n, "shrug")
    guy.brows_up(int(n * 0.3), 0.03, tilt=0.2)
    guy.auto_blink(n)
    camera((-0.3, 0.9, 1.0), offset=(0.3, -4.3, 0.35), lens=28)
