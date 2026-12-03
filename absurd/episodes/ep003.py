"""Episode 003: "Your neighbor's dog won't stop barking at 3 a.m." """

TITLE = "Send this to the neighbor whose dog barks at 3am"

SFX = {
    1: [("dog barking repeatedly at night, distant, suburban", 0.0, 3.0, 0.45), ("single cricket at night", 0.6, 1.0, 0.25)],
    2: [("small foam earplugs squished into ears, soft squeak", 0.4, 0.8, 0.5)],
    3: [("short awkward silence, one cricket chirp", 0.2, 1.0, 0.3)],
    4: [("old alarm clock ringing loudly", 0.0, 2.5, 0.35), ("person snoring loudly", 0.25, 2.5, 0.35)],
    5: [("package box opening, plastic packaging rustle", 0.2, 1.2, 0.45)],
    6: [("very loud angry dog bark, echoing", 0.45, 1.5, 0.6)],
    7: [("piano single key note, then dog howl", 0.3, 2.0, 0.45)],
    8: [("dog singing a beautiful operatic howl, crowd cheering", 0.1, 4.0, 0.4)],
    9: [("huge stadium crowd cheering and screaming", 0.0, 3.0, 0.4)],
    10: [("big tour bus air brakes hissing and stopping", 0.25, 1.5, 0.5), ("rock band warming up outside, muffled", 0.55, 2.5, 0.35)],
}

# Written the way people talk: rhythm, pauses, small reactions. eleven_v3 performs [tags].
LINES = [
    "Your neighbor's dog won't stop barking. At three a.m. Every... single... night.",
    "So you buy earplugs.",
    "[chuckles] Genius.",
    "Except now you can't hear your alarm, and you sleep through your whole fucking shift.",
    "So you buy the dog noise-cancelling headphones.",
    "Now it can't hear itself... so it barks even louder.",
    "So, okay, you teach it to sing instead.",
    "[laughs] And it's good. Like... really fucking good.",
    "Now it's on a world tour.",
    "And the tour bus parks outside your house. At three a.m. Every... single... night.",
]


def _yard_night():
    from kit import backyard_set, box, moon, night
    night()
    backyard_set()
    moon((-8, 45, 16), r=3)
    for x in (-2, 2):
        box((0.92, 0.1, 0.92), (x, 6.42, 1.98), (1.0, 0.8, 0.45), emit=2.0, bevel=0)   # lit windows


def _bedroom(night_time=True):
    from kit import alarm_clock, bed, bedroom_set, night, nightstand, reset_scene
    if night_time:
        night()
    else:
        reset_scene(sky=(0.75, 0.75, 0.7), sun_energy=2.2)
    bedroom_set(night=night_time)
    bed((0, 2.1, 0))
    nightstand((1.3, 2.9, 0))
    return alarm_clock((1.3, 2.85, 0.6), label="3:00" if night_time else "9:47")


def shot_1(n):
    from kit import bark, camera, dog, push_in
    _yard_night()
    d, neck, jaw = dog((0.4, 2.6, 0), s=1.3, rot_z=0.3)
    bark(neck, jaw, 1, n, rate=6)
    cam, _ = camera((0.4, 2.8, 0.9), offset=(0.9, -4.6, 0.35), lens=28)
    push_in(cam, 1, n, 0.15)


def shot_2(n):
    from kit import Person, camera, earplugs, hide_until
    _bedroom()
    guy = Person(loc=(0.15, 1.25, 0))
    guy.pose(1, "sit")
    put = int(n * 0.45)
    guy.pose(put - 6, "sit_ears")
    guy.pose(n, "sit_ears")
    earplugs(guy)
    for ob in guy.head.children:
        if ob.name.startswith("Cylinder") and abs(abs(ob.location.x) - 0.19) < 0.01:
            hide_until(ob, put, show=True)
    guy.brows_up(1, -0.01, tilt=-0.2)
    guy.auto_blink(n)
    camera((0.15, 1.25, 1.05), offset=(0.3, -3.0, 0.25), lens=30)


def shot_3(n):
    from kit import Person, camera, earplugs, key, push_in
    _bedroom()
    guy = Person(loc=(0.1, 1.2, 0))
    earplugs(guy)
    guy.pose(1, "stand")
    guy.brows_up(1, 0)
    guy.brows_up(int(n * 0.35), 0.03, tilt=0.3)
    for f in range(int(n * 0.2), int(n * 0.7), 4):          # little chuckle
        key(guy.mouth, f, scale=(1.3, 1, 2.5) if (f // 4) % 2 else (1.2, 1, 1))
    key(guy.mouth, int(n * 0.7) + 2, scale=(1, 1, 1))
    guy.blink(int(n * 0.85))
    cam, _ = camera((0.1, 1.2, 1.68), offset=(0, -1.55, 0.02), lens=45)
    push_in(cam, 1, n, 0.08)


def shot_4(n):
    from kit import Person, blanket, camera, float_text, jiggle, key
    import math
    clock = _bedroom(night_time=False)
    guy = Person(loc=(0, 0.95, 0.72))
    guy.root.rotation_euler = (math.radians(-90), 0, 0)
    guy.pose(1, "stand")
    for e in guy.eyes:
        key(e, 1, scale=(1, 1, 0.1))
    blanket((0, 1.6, 0.8), size=(1.66, 1.6, 0.12))
    jiggle(clock, 1, n, amount=0.3)
    for k, f in enumerate(range(4, n - 10, 14)):
        float_text("Z", (0.2, 2.8, 1.15), f, min(n, f + 30), color=(0.95, 0.95, 1.0), size=0.22 + 0.04 * (k % 3))
    guy.talk(1, n, rate=10)   # snoring mouth
    camera((0.05, 2.65, 0.95), offset=(1.25, -1.55, 0.7), lens=30)


def shot_5(n):
    from kit import Person, camera, dog, headphones, hide_until
    import math
    _yard_night()
    d, neck, jaw = dog((-0.5, 2.4, 0), s=1.2, rot_z=math.radians(-20))
    hp = headphones(neck)
    hide_until(hp, int(n * 0.4), show=True)
    guy = Person(loc=(0.9, 2.0, 0))
    guy.root.rotation_euler = (0, 0, math.radians(50))
    guy.pose(1, "stand")
    guy.pose(int(n * 0.35), "present")
    guy.pose(n, "present")
    guy.auto_blink(n)
    camera((0.2, 2.3, 0.9), offset=(0.3, -4.2, 0.4), lens=28)


def shot_6(n):
    from kit import bark, camera, dog, headphones, shake
    _yard_night()
    d, neck, jaw = dog((0, 2.4, 0), s=1.6)
    headphones(neck)
    bark(neck, jaw, 1, n, rate=4, wide=55)
    cam, _ = camera((0, 1.85, 1.15), offset=(0.25, -2.4, -0.05), lens=34)
    shake(cam, int(n * 0.4), n - 3, strength=0.05)


def shot_7(n):
    from kit import Person, camera, dog, float_text, key
    import math
    _yard_night()
    d, neck, jaw = dog((-0.6, 2.5, 0), s=1.2, rot_z=math.radians(-15))
    key(neck, 1, rot=(math.radians(-38), 0, 0))
    for f in range(1, n, 10):
        key(jaw, f, rot=(math.radians(35), 0, 0))
        key(jaw, f + 5, rot=(math.radians(20), 0, 0))
    for k, f in enumerate(range(int(n * 0.3), n - 6, 9)):
        float_text("♪", (-0.7 + 0.15 * (k % 2), 1.9, 1.5), f, min(n, f + 24), color=(1.0, 0.9, 0.4), size=0.45)
    guy = Person(loc=(1.0, 1.9, 0))
    guy.root.rotation_euler = (0, 0, math.radians(55))
    f, alt = 1, False
    while f <= n:
        guy.pose(f, "conduct_b" if alt else "conduct_a")
        alt = not alt
        f += 8
    guy.auto_blink(n)
    camera((0.2, 2.2, 1.0), offset=(0.3, -4.4, 0.4), lens=28)


def shot_8(n):
    from kit import camera, crowd_bounce, dog, float_text, key, mic_stand, stage_set
    import math
    from kit import reset_scene
    reset_scene(sky=(0.02, 0.02, 0.05), sky_strength=0.3, sun_energy=0.2)
    stage_set(crowd=True, banner="")
    d, neck, jaw = dog((0, 2.0, 1.0), s=1.3)
    mic_stand((0, 1.45, 1.0), h=0.85)
    key(neck, 1, rot=(math.radians(-40), 0, 0))
    for f in range(1, n, 12):
        key(jaw, f, rot=(math.radians(38), 0, 0))
        key(jaw, f + 6, rot=(math.radians(22), 0, 0))
    for k, f in enumerate(range(6, n - 6, 10)):
        float_text("♪", (0.2 * (1 if k % 2 else -1), 1.7, 2.3), f, min(n, f + 26), color=(1.0, 0.9, 0.4), size=0.5)
    crowd_bounce(1, n)
    camera((0, 1.8, 1.8), offset=(0.6, -6.5, 0.6), lens=30)


def shot_9(n):
    from kit import camera, crowd_bounce, dog, key, mic_stand, push_in, stage_set
    import math
    from kit import reset_scene
    reset_scene(sky=(0.02, 0.02, 0.05), sky_strength=0.3, sun_energy=0.2)
    stage_set(crowd=True, banner="WORLD TOUR")
    d, neck, jaw = dog((0, 2.0, 1.0), s=1.3)
    mic_stand((0, 1.45, 1.0), h=0.85)
    key(neck, 1, rot=(math.radians(-40), 0, 0))
    for f in range(1, n, 12):
        key(jaw, f, rot=(math.radians(38), 0, 0))
        key(jaw, f + 6, rot=(math.radians(22), 0, 0))
    crowd_bounce(1, n)
    cam, _ = camera((0, 2.2, 2.8), offset=(0, -12.5, 2.2), lens=26)
    push_in(cam, 1, n, 0.12)


def shot_10(n):
    from kit import Person, bark, camera, dog, moon, night, street_set, tour_bus
    night()
    street_set()
    moon((10, 60, 20), r=3)
    tour_bus((-2.0, 4.3, 0))
    d, neck, jaw = dog((-3.6, 3.0, 2.1), s=0.7)
    bark(neck, jaw, int(n * 0.45), n, rate=6)
    guy = Person(loc=(3.3, 1.0, 0))
    guy.pose(1, "stand")
    guy.pose(int(n * 0.6), "arms_crossed")
    guy.pose(n, "arms_crossed")
    guy.brows_up(int(n * 0.6), -0.012, tilt=-0.2)
    guy.auto_blink(n)
    camera((-0.3, 3.6, 1.9), offset=(0.6, -12.5, 0.3), lens=24)
