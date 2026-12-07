"""Blender-side 3D kit for absurd-advice shorts. Runs inside Blender (bpy).

Everything is built from primitives in a clean, flat-color style:
  - a reusable character rig (pivot joints, keyframed poses)
  - sets: kitchen, backyard, street, rooftop
  - props: microwave with eyes, sofa, rubber duck, goose, trombone, papers, ...
  - cameras that frame the action in 9:16

Episodes call these helpers to stage each shot (see episodes/*.py).
"""
from __future__ import annotations

import math
import random

import bpy
from mathutils import Vector

FPS = 30
rng = random.Random(3)


# ---------------------------------------------------------------- basics
def reset_scene(sky=(0.42, 0.64, 0.98), sky_strength=0.75, sun_energy=2.6, sun_angle=(50, 0, 35)):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear()
    s = bpy.context.scene
    s.render.engine = "BLENDER_EEVEE"
    s.render.fps = FPS
    s.eevee.taa_render_samples = 24
    s.eevee.use_gtao = True
    s.eevee.gtao_distance = 1.5
    s.eevee.use_soft_shadows = True
    s.eevee.shadow_cube_size = "1024"
    s.eevee.shadow_cascade_size = "2048"
    s.view_settings.view_transform = "Standard"
    s.view_settings.exposure = -0.35
    try:
        s.view_settings.look = "Medium High Contrast"
    except TypeError:
        pass
    world = bpy.data.worlds.new("World")
    s.world = world
    world.use_nodes = True
    nt = world.node_tree
    bg = nt.nodes["Background"]
    bg.inputs[1].default_value = sky_strength
    # vertical gradient: pale near the horizon, deeper colour overhead
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    rng_ = nt.nodes.new("ShaderNodeMapRange")
    rng_.inputs["From Min"].default_value, rng_.inputs["From Max"].default_value = -0.05, 0.6
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (*[min(1.0, c * 1.35 + 0.12) for c in sky], 1)
    ramp.color_ramp.elements[1].color = (*[c * 0.8 for c in sky], 1)
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], rng_.inputs["Value"])
    nt.links.new(rng_.outputs["Result"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bg.inputs[0])
    s.eevee.use_bloom = True
    s.eevee.bloom_intensity = 0.03
    sun = bpy.data.lights.new("Sun", "SUN")
    sun.energy = sun_energy
    sun.angle = math.radians(8)
    sun_obj = bpy.data.objects.new("Sun", sun)
    sun_obj.rotation_euler = [math.radians(a) for a in sun_angle]
    s.collection.objects.link(sun_obj)
    return s


_mats: dict = {}


def mat(rgb, rough=0.65, emit=0.0, metal=0.0):
    key = (tuple(round(c, 3) for c in rgb), rough, emit, metal)
    if key in _mats:
        return _mats[key]
    m = bpy.data.materials.new(f"m{len(_mats)}")
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    if emit:
        p.inputs["Emission Color"].default_value = (*rgb, 1)
        p.inputs["Emission Strength"].default_value = emit
    _mats[key] = m
    return m


def _finish(obj, color, parent=None, smooth=False, bevel=0.0, rough=0.65, metal=0.0, emit=0.0):
    obj.data.materials.append(mat(color, rough, emit, metal))
    if smooth:
        for poly in obj.data.polygons:
            poly.use_smooth = True
    if bevel:
        mod = obj.modifiers.new("bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 3
    if parent is not None:
        obj.parent = parent
    return obj


def box(size, loc, color, parent=None, rot=(0, 0, 0), bevel=0.02, **kw):
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.active_object
    o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    o.location, o.rotation_euler = loc, rot
    return _finish(o, color, parent, bevel=bevel, **kw)


def ball(r, loc, color, parent=None, scale=(1, 1, 1), seg=24, **kw):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=seg, ring_count=seg // 2)
    o = bpy.context.active_object
    o.scale = scale
    bpy.ops.object.transform_apply(scale=True)
    o.location = loc
    return _finish(o, color, parent, smooth=True, **kw)


def cyl(r, depth, loc, color, parent=None, rot=(0, 0, 0), verts=24, **kw):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, vertices=verts)
    o = bpy.context.active_object
    o.location, o.rotation_euler = loc, rot
    return _finish(o, color, parent, smooth=True, **kw)


def cone(r1, r2, depth, loc, color, parent=None, rot=(0, 0, 0), **kw):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=depth, vertices=24)
    o = bpy.context.active_object
    o.location, o.rotation_euler = loc, rot
    return _finish(o, color, parent, smooth=True, **kw)


def torus(R, r, loc, color, parent=None, rot=(0, 0, 0), **kw):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=32, minor_segments=12)
    o = bpy.context.active_object
    o.location, o.rotation_euler = loc, rot
    return _finish(o, color, parent, smooth=True, **kw)


def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(o)
    o.parent = parent
    o.location = loc
    return o


def text(body, loc, color, size=0.5, parent=None, rot=(math.pi / 2, 0, 0), extrude=0.03):
    bpy.ops.object.text_add(location=loc, rotation=rot)
    o = bpy.context.active_object
    o.data.body = body
    o.data.size = size
    o.data.extrude = extrude
    o.data.align_x = "CENTER"
    o.data.align_y = "CENTER"
    try:
        o.data.font = bpy.data.fonts.load("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    except RuntimeError:
        pass
    o.data.materials.append(mat(color))
    o.parent = parent
    return o


def key(obj, frame, loc=None, rot=None, scale=None):
    if loc is not None:
        obj.location = loc
        obj.keyframe_insert("location", frame=frame)
    if rot is not None:
        obj.rotation_euler = rot
        obj.keyframe_insert("rotation_euler", frame=frame)
    if scale is not None:
        obj.scale = scale if hasattr(scale, "__len__") else (scale, scale, scale)
        obj.keyframe_insert("scale", frame=frame)


def googly_eyes(parent, at, spacing=0.09, r=0.05, forward=(0, -1, 0)):
    """Two cartoon eyes looking out along `forward` (default: toward the camera, -Y)."""
    fx, fy, fz = forward
    for side in (-1, 1):
        x = at[0] + side * spacing
        ball(r, (x, at[1], at[2]), (1, 1, 1), parent, rough=0.3)
        ball(r * 0.45, (x + fx * r * 0.7, at[1] + fy * r * 0.7, at[2] + fz * r * 0.7 - r * 0.15),
             (0.02, 0.02, 0.02), parent, rough=0.2)


# ---------------------------------------------------------------- character
SKIN = (0.93, 0.74, 0.6)


class Person:
    """A simple rig: root > pelvis > torso > head, with shoulder/elbow/hip/knee pivots.
    Faces -Y. Joint rotations are in radians; arm/leg forward swing = negative X."""

    def __init__(self, name="guy", shirt=(0.25, 0.45, 0.75), pants=(0.18, 0.2, 0.28),
                 skin=SKIN, hair=(0.25, 0.15, 0.08), loc=(0, 0, 0), frank=False, scale=1.0):
        self.root = empty(name, loc)
        self.root.scale = (scale, scale, scale)
        self.pelvis = empty(name + "_pelvis", (0, 0, 0.95), self.root)
        self.torso = empty(name + "_torso", (0, 0, 0.0), self.pelvis)
        box((0.46, 0.26, 0.62), (0, 0, 0.31), shirt, self.torso, bevel=0.08)
        box((0.44, 0.25, 0.14), (0, 0, -0.02), pants, self.torso, bevel=0.05)
        self.head = empty(name + "_head", (0, 0, 0.72), self.torso)
        cyl(0.07, 0.12, (0, 0, -0.06), skin, self.head)
        hd = ball(0.17, (0, 0, 0.12), skin if not frank else (0.45, 0.7, 0.4), self.head, scale=(1, 0.95, 1.08))
        if frank:
            box((0.32, 0.3, 0.1), (0, 0, 0.28), (0.08, 0.08, 0.08), self.head, bevel=0.01)
            for side in (-1, 1):
                cyl(0.025, 0.08, (side * 0.18, 0, 0.06), (0.6, 0.6, 0.6), self.head, rot=(0, math.pi / 2, 0))
        else:
            ball(0.178, (0, 0.025, 0.185), hair, self.head, scale=(1.03, 1.02, 0.82))
        self.eyes, self.brows = [], []
        face_skin = skin if not frank else (0.45, 0.7, 0.4)
        for side in (-1, 1):
            ball(0.042, (side * 0.062, -0.135, 0.15), (0.98, 0.98, 0.98), self.head, rough=0.3)
            eye = ball(0.024, (side * 0.062, -0.172, 0.148), (0.04, 0.04, 0.05), self.head, rough=0.15)
            ball(0.007, (side * 0.062 + 0.008, -0.193, 0.158), (1, 1, 1), eye, rough=0.1)  # catchlight
            self.eyes.append(eye)
            brow = box((0.075, 0.025, 0.02), (side * 0.065, -0.162, 0.215), (0.2, 0.12, 0.06), self.head, bevel=0.006)
            self.brows.append(brow)
            ball(0.045, (side * 0.172, -0.0, 0.12), face_skin, self.head, scale=(0.5, 1, 1.2))  # ear
        ball(0.03, (0, -0.178, 0.105), tuple(c * 0.94 for c in face_skin), self.head, scale=(0.9, 1, 1.1))  # nose
        self.mouth = box((0.075, 0.02, 0.014), (0, -0.162, 0.045), (0.5, 0.25, 0.25), self.head, bevel=0.005)
        del hd
        self.joints = {}
        for side, tag in ((-1, "R"), (1, "L")):
            sh = empty(f"{name}_shoulder{tag}", (side * 0.29, 0, 0.56), self.torso)
            cyl(0.065, 0.34, (0, 0, -0.17), shirt, sh)
            el = empty(f"{name}_elbow{tag}", (0, 0, -0.34), sh)
            cyl(0.055, 0.3, (0, 0, -0.15), skin, el)
            hand = empty(f"{name}_hand{tag}", (0, 0, -0.33), el)
            ball(0.065, (0, 0, 0), skin, hand)
            hip = empty(f"{name}_hip{tag}", (side * 0.11, 0, 0.0), self.pelvis)
            cyl(0.085, 0.46, (0, 0, -0.23), pants, hip)
            kn = empty(f"{name}_knee{tag}", (0, 0, -0.46), hip)
            cyl(0.075, 0.44, (0, 0, -0.22), pants, kn)
            box((0.13, 0.26, 0.09), (0, -0.06, -0.47), (0.12, 0.1, 0.1), kn, bevel=0.03)
            self.joints.update({f"shoulder{tag}": sh, f"elbow{tag}": el, f"hand{tag}": hand,
                                f"hip{tag}": hip, f"knee{tag}": kn})
        self.joints.update({"torso": self.torso, "head": self.head, "pelvis": self.pelvis})

    def blink(self, frame):
        for e in self.eyes:
            key(e, frame - 2, scale=(1, 1, 1))
            key(e, frame, scale=(1, 1, 0.1))
            key(e, frame + 3, scale=(1, 1, 1))

    def auto_blink(self, n, every=(45, 80)):
        f = rng.randint(10, 30)
        while f < n - 4:
            self.blink(f)
            f += rng.randint(*every)

    def brows_up(self, frame, amount=0.03, tilt=0.0):
        """Raise eyebrows (surprise/confusion). amount=0 returns them to rest."""
        for side, b in zip((-1, 1), self.brows):
            key(b, frame, loc=(side * 0.065, -0.162, 0.215 + amount), rot=(0, side * tilt, 0))

    def talk(self, f0, f1, rate=4):
        """Flap the mouth open/closed between f0 and f1."""
        f, open_ = f0, True
        while f <= f1:
            key(self.mouth, f, scale=(0.8, 1, 4.5) if open_ else (1, 1, 1))
            open_ = not open_
            f += rate
        key(self.mouth, f1 + 1, scale=(1, 1, 1))

    def hand(self, side="R"):
        return self.joints["hand" + side]

    def pose(self, frame, name_or_dict, root_loc=None, root_rot=None, pelvis_z=None):
        p = POSES[name_or_dict] if isinstance(name_or_dict, str) else name_or_dict
        for j, obj in self.joints.items():
            if j.startswith("hand"):
                continue
            r = p.get(j, (0, 0, 0))
            key(obj, frame, rot=[math.radians(a) for a in r])
        if root_loc is not None or root_rot is not None:
            key(self.root, frame, loc=root_loc, rot=None if root_rot is None else [math.radians(a) for a in root_rot])
        z = pelvis_z if pelvis_z is not None else p.get("_pelvis_z", 0.95)
        key(self.pelvis, frame, loc=(0, 0, z))


# poses: joint -> (rx, ry, rz) degrees. Forward swing of arms/legs is negative X.
POSES = {
    "stand": {"shoulderR": (0, 4, 0), "shoulderL": (0, -4, 0), "elbowR": (-8, 0, 0), "elbowL": (-8, 0, 0)},
    "stand_b": {"shoulderR": (0, 6, 0), "shoulderL": (0, -6, 0), "elbowR": (-12, 0, 0), "elbowL": (-12, 0, 0),
                "head": (4, 0, 3), "torso": (2, 0, 0)},
    "walk_a": {"shoulderR": (-30, 4, 0), "shoulderL": (30, -4, 0), "elbowR": (-20, 0, 0), "elbowL": (-10, 0, 0),
               "hipR": (25, 0, 0), "hipL": (-28, 0, 0), "kneeR": (25, 0, 0), "kneeL": (5, 0, 0)},
    "walk_b": {"shoulderR": (30, 4, 0), "shoulderL": (-30, -4, 0), "elbowR": (-10, 0, 0), "elbowL": (-20, 0, 0),
               "hipR": (-28, 0, 0), "hipL": (25, 0, 0), "kneeR": (5, 0, 0), "kneeL": (25, 0, 0)},
    "arms_up": {"shoulderR": (-175, 10, 0), "shoulderL": (-175, -10, 0), "elbowR": (-10, 0, 0), "elbowL": (-10, 0, 0),
                "head": (-15, 0, 0)},
    "throw_back": {"shoulderR": (-150, 0, 20), "elbowR": (-60, 0, 0), "shoulderL": (-40, -10, 0),
                   "torso": (8, 0, -25), "hipR": (15, 0, 0), "hipL": (-15, 0, 0), "head": (-10, 0, 0)},
    "throw_fwd": {"shoulderR": (-120, 0, -10), "elbowR": (-5, 0, 0), "shoulderL": (20, -10, 0),
                  "torso": (-12, 0, 15), "hipR": (-10, 0, 0), "hipL": (20, 0, 0), "head": (-20, 0, 0)},
    "push": {"shoulderR": (-80, 0, 0), "shoulderL": (-80, 0, 0), "elbowR": (-25, 0, 0), "elbowL": (-25, 0, 0),
             "torso": (-25, 0, 0), "hipR": (-35, 0, 0), "hipL": (30, 0, 0), "kneeR": (40, 0, 0), "kneeL": (10, 0, 0),
             "_pelvis_z": 0.85},
    "push_b": {"shoulderR": (-85, 0, 0), "shoulderL": (-85, 0, 0), "elbowR": (-10, 0, 0), "elbowL": (-10, 0, 0),
               "torso": (-30, 0, 0), "hipR": (-20, 0, 0), "hipL": (40, 0, 0), "kneeR": (25, 0, 0), "kneeL": (15, 0, 0),
               "_pelvis_z": 0.82},
    "ride": {"hipR": (-80, 0, -25), "hipL": (-80, 0, 25), "kneeR": (70, 0, 0), "kneeL": (70, 0, 0),
             "shoulderR": (-45, 0, 0), "shoulderL": (-45, 0, 0), "elbowR": (-40, 0, 0), "elbowL": (-40, 0, 0),
             "_pelvis_z": 0.0},
    "ride_b": {"hipR": (-80, 0, -25), "hipL": (-80, 0, 25), "kneeR": (70, 0, 0), "kneeL": (70, 0, 0),
               "shoulderR": (-150, 20, 0), "shoulderL": (-45, 0, 0), "elbowR": (-10, 0, 0), "elbowL": (-40, 0, 0),
               "torso": (-5, 0, 0), "_pelvis_z": 0.0},
    "crouch": {"hipR": (-70, 0, 0), "hipL": (-70, 0, 0), "kneeR": (110, 0, 0), "kneeL": (110, 0, 0),
               "torso": (-20, 0, 0), "shoulderR": (30, 0, 0), "shoulderL": (30, 0, 0), "_pelvis_z": 0.62},
    "tuck": {"hipR": (-120, 0, 0), "hipL": (-120, 0, 0), "kneeR": (130, 0, 0), "kneeL": (130, 0, 0),
             "torso": (-30, 0, 0), "shoulderR": (-60, 0, 0), "shoulderL": (-60, 0, 0), "elbowL": (-90, 0, 0),
             "_pelvis_z": 0.7},
    "hold_horn": {"shoulderR": (-60, 0, -20), "elbowR": (-70, 0, 0), "shoulderL": (-40, 0, 25), "elbowL": (-80, 0, 0)},
    "shrug": {"shoulderR": (-20, 35, 0), "shoulderL": (-20, -35, 0), "elbowR": (-90, 0, 30), "elbowL": (-90, 0, -30),
              "head": (0, 10, 0)},
    "point": {"shoulderR": (-90, 0, 0), "elbowR": (0, 0, 0), "head": (-5, 0, 10)},
    "nod": {"head": (15, 0, 0), "shoulderR": (0, 4, 0), "shoulderL": (0, -4, 0)},
    "eat": {"shoulderR": (-70, 0, 34), "elbowR": (-88, 0, 0), "shoulderL": (-62, 0, -34), "elbowL": (-85, 0, 0),
            "head": (-5, 0, 0)},
    "eat_b": {"shoulderR": (-62, 0, 34), "elbowR": (-96, 0, 0), "shoulderL": (-70, 0, -34), "elbowL": (-80, 0, 0),
              "head": (6, 0, 0)},
    "crouch_eat": {"hipR": (-80, 0, -10), "hipL": (-80, 0, 10), "kneeR": (120, 0, 0), "kneeL": (120, 0, 0),
                   "torso": (-10, 0, 0), "shoulderR": (-70, 0, 34), "elbowR": (-88, 0, 0),
                   "shoulderL": (-62, 0, -34), "elbowL": (-85, 0, 0), "_pelvis_z": 0.55},
    "crouch_eat_b": {"hipR": (-80, 0, -10), "hipL": (-80, 0, 10), "kneeR": (120, 0, 0), "kneeL": (120, 0, 0),
                     "torso": (-6, 0, 0), "shoulderR": (-62, 0, 34), "elbowR": (-96, 0, 0),
                     "shoulderL": (-70, 0, -34), "elbowL": (-80, 0, 0), "head": (6, 0, 0), "_pelvis_z": 0.55},
    "slap": {"shoulderR": (-95, 0, 10), "elbowR": (-10, 0, 0), "torso": (-10, 0, 10), "head": (10, 0, 0)},
    "thumbs_up": {"shoulderR": (-70, 0, -10), "elbowR": (-95, 0, 0), "head": (0, 0, 0)},
    "pat_belly": {"shoulderR": (-35, 0, -20), "elbowR": (-70, 0, 0), "shoulderL": (-35, 0, 20), "elbowL": (-70, 0, 0),
                  "torso": (8, 0, 0), "head": (-12, 0, 0)},
    "pat_belly_b": {"shoulderR": (-25, 0, -20), "elbowR": (-60, 0, 0), "shoulderL": (-45, 0, 20), "elbowL": (-80, 0, 0),
                    "torso": (10, 0, 0), "head": (-14, 0, 0)},
    "handshake": {"shoulderR": (-70, 0, -15), "elbowR": (-20, 0, 0), "torso": (-8, 0, 0)},
    "kick_a": {"hipR": (-40, 0, 0), "hipL": (30, 0, 0), "kneeR": (30, 0, 0), "kneeL": (60, 0, 0)},
    "kick_b": {"hipR": (30, 0, 0), "hipL": (-40, 0, 0), "kneeR": (60, 0, 0), "kneeL": (30, 0, 0)},
    "sit": {"hipR": (-88, 0, -4), "hipL": (-88, 0, 4), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
            "shoulderR": (-10, 6, 0), "shoulderL": (-10, -6, 0), "elbowR": (-30, 0, 0), "elbowL": (-30, 0, 0),
            "_pelvis_z": 0.62},
    "sit_ears": {"hipR": (-88, 0, -4), "hipL": (-88, 0, 4), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
                 "shoulderR": (-125, 0, -18), "shoulderL": (-125, 0, 18), "elbowR": (-118, 0, 0), "elbowL": (-118, 0, 0),
                 "_pelvis_z": 0.62},
    "present": {"shoulderR": (-65, 0, -20), "elbowR": (-25, 0, 0), "shoulderL": (-65, 0, 20), "elbowL": (-25, 0, 0),
                "torso": (-6, 0, 0), "head": (6, 0, 0)},
    "conduct_a": {"shoulderR": (-150, 20, 0), "elbowR": (-30, 0, 0), "shoulderL": (-60, -20, 0), "elbowL": (-60, 0, 0),
                  "head": (-10, 0, 8)},
    "conduct_b": {"shoulderR": (-60, 20, 0), "elbowR": (-60, 0, 0), "shoulderL": (-150, -20, 0), "elbowL": (-30, 0, 0),
                  "head": (-10, 0, -8)},
    "guard": {"shoulderR": (-75, 0, -20), "elbowR": (-120, 0, 0), "shoulderL": (-75, 0, 20), "elbowL": (-120, 0, 0),
              "hipR": (-10, 0, 0), "hipL": (12, 0, 0), "torso": (-6, 0, 0), "head": (6, 0, 0)},
    "jab_R": {"shoulderR": (-92, 0, 6), "elbowR": (-4, 0, 0), "shoulderL": (-75, 0, 20), "elbowL": (-120, 0, 0),
              "hipR": (-10, 0, 0), "hipL": (12, 0, 0), "torso": (-10, 0, 18), "head": (8, 0, 0)},
    "jab_L": {"shoulderL": (-92, 0, -6), "elbowL": (-4, 0, 0), "shoulderR": (-75, 0, -20), "elbowR": (-120, 0, 0),
              "hipR": (-10, 0, 0), "hipL": (12, 0, 0), "torso": (-10, 0, -18), "head": (8, 0, 0)},
    "uppercut": {"shoulderR": (-160, 0, 0), "elbowR": (-30, 0, 0), "shoulderL": (-60, 0, 20), "elbowL": (-120, 0, 0),
                 "torso": (-18, 0, 20), "hipR": (-20, 0, 0), "hipL": (10, 0, 0), "head": (-15, 0, 0)},
    "arms_crossed": {"shoulderR": (-55, 0, -35), "elbowR": (-110, 0, 0), "shoulderL": (-50, 0, 35), "elbowL": (-110, 0, 0),
                     "head": (5, 0, 0)},
}


def blink_idle(person, f0, f1, base="stand"):
    """Stand still with tiny breathing/sway between f0 and f1 (deadpan)."""
    f = f0
    alt = False
    while f <= f1:
        person.pose(f, base if not alt else "stand_b")
        alt = not alt
        f += 18


def walk(person, f0, f1, start, end, step_frames=8):
    f = f0
    alt = False
    while f <= f1:
        t = (f - f0) / max(1, (f1 - f0))
        loc = [start[i] + (end[i] - start[i]) * t for i in range(3)]
        person.pose(f, "walk_a" if alt else "walk_b", root_loc=loc)
        alt = not alt
        f += step_frames


def world_pos(obj, frame):
    bpy.context.scene.frame_set(frame)
    return obj.matrix_world.translation.copy()


def fly(obj, f0, f1, p0, p1, arc=1.0, spin=(0, 0, 720), shrink=None):
    """Move obj along a parabolic arc from p0 to p1, spinning, optionally shrinking."""
    n = 8
    for i in range(n + 1):
        t = i / n
        p = Vector(p0).lerp(Vector(p1), t)
        p.z += arc * 4 * t * (1 - t)
        rot = [math.radians(s * t) for s in spin]
        sc = None if shrink is None else (1 - t) + shrink * t
        key(obj, int(f0 + (f1 - f0) * t), loc=p, rot=rot, scale=sc)


def hide_until(obj, frame, show=True):
    """Visibility switch at a frame (hide before if show=True, hide after if show=False)."""
    for f, hidden in ((frame - 1, show), (frame, not show)):
        obj.hide_render = hidden
        obj.keyframe_insert("hide_render", frame=f)
        obj.hide_viewport = hidden
        obj.keyframe_insert("hide_viewport", frame=f)
    for ch in obj.children_recursive:
        for f, hidden in ((frame - 1, show), (frame, not show)):
            ch.hide_render = hidden
            ch.keyframe_insert("hide_render", frame=f)


# ---------------------------------------------------------------- camera
def camera(target, offset=(0, -6, 1.6), lens=30, look_offset=(0, 0, 0)):
    cam_data = bpy.data.cameras.new("Cam")
    cam_data.lens = lens
    cam = bpy.data.objects.new("Cam", cam_data)
    bpy.context.scene.collection.objects.link(cam)
    tgt = empty("CamTarget", Vector(target) + Vector(look_offset))
    cam.location = Vector(target) + Vector(offset)
    cam_data.dof.use_dof = True
    cam_data.dof.focus_object = tgt
    cam_data.dof.aperture_fstop = 2.2 if lens >= 40 else 4.0
    c = cam.constraints.new("TRACK_TO")
    c.target = tgt
    c.track_axis = "TRACK_NEGATIVE_Z"
    c.up_axis = "UP_Y"
    bpy.context.scene.camera = cam
    return cam, tgt


def push_in(cam, f0, f1, amount=0.15):
    p0 = cam.location.copy()
    tgt = cam.constraints[0].target.location
    p1 = p0.lerp(tgt, amount)
    key(cam, f0, loc=p0)
    key(cam, f1, loc=p1)


def shake(cam, f0, f1, strength=0.04):
    base = cam.location.copy()
    for f in range(f0, f1 + 1, 2):
        key(cam, f, loc=base + Vector((rng.uniform(-1, 1), 0, rng.uniform(-1, 1))) * strength)
    key(cam, f1 + 2, loc=base)


# ---------------------------------------------------------------- sets
GRASS = (0.42, 0.68, 0.32)


def noise_mat(c1, c2, scale=0.6, rough=0.85):
    m = bpy.data.materials.new("noise")
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Roughness"].default_value = rough
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = scale
    nz.inputs["Detail"].default_value = 4
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[1].position = 0.35, 0.7
    ramp.color_ramp.elements[0].color, ramp.color_ramp.elements[1].color = (*c1, 1), (*c2, 1)
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], p.inputs["Base Color"])
    return m


def ground(color=GRASS, size=200, textured=True):
    g = box((size, size, 0.2), (0, 0, -0.1), color, bevel=0)
    if textured:
        g.data.materials[0] = noise_mat(color, tuple(c * 0.82 for c in color), scale=0.35)
    return g


def tree(loc, s=1.0):
    cyl(0.12 * s, 1.6 * s, (loc[0], loc[1], 0.8 * s), (0.45, 0.3, 0.18))
    ball(0.9 * s, (loc[0], loc[1], 2.1 * s), (0.3, 0.6, 0.28), scale=(1, 1, 0.9), seg=12)


def house(loc, w=5, d=5, h=3, wall=(0.72, 0.4, 0.32), roof=(0.45, 0.45, 0.5), rot_z=0):
    root = empty("house", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((w, d, h), (0, 0, h / 2), wall, root, bevel=0.03)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=max(w, d) * 0.75, depth=1.6)
    r = bpy.context.active_object
    r.location = (0, 0, h + 0.8)
    r.rotation_euler = (0, 0, math.pi / 4)
    r.scale = (w / max(w, d), d / max(w, d), 1)
    _finish(r, roof, root)
    for x in (-w / 4, w / 4):
        box((0.9, 0.08, 0.9), (x, -d / 2, h * 0.62), (0.75, 0.88, 0.95), root, bevel=0.01, rough=0.2)
    box((0.9, 0.08, 1.7), (0, -d / 2, 0.85), (0.75, 0.15, 0.15), root, bevel=0.01)
    return root


def street_set(night=False):
    ground()
    box((200, 7, 0.06), (0, 4, 0.0), (0.33, 0.33, 0.36), bevel=0)        # road
    for x in range(-60, 61, 6):
        box((2.5, 0.2, 0.065), (x, 4, 0.005), (0.95, 0.85, 0.3), bevel=0)  # centre line
    box((200, 1.8, 0.12), (0, 0, 0.03), (0.72, 0.72, 0.7), bevel=0)       # sidewalk
    for i, x in enumerate(range(-30, 31, 9)):
        house((x, 13, 0), wall=[(0.72, 0.4, 0.32), (0.85, 0.82, 0.7), (0.55, 0.65, 0.78)][i % 3])
        tree((x + 4.2, 9.5, 0), 0.9)


def backyard_set():
    ground()
    house((0, 9, 0), w=8, d=5, h=3.2, wall=(0.85, 0.82, 0.7))
    for x in range(-9, 10, 2):
        box((0.12, 0.12, 1.2), (x, 6, 0.6), (0.9, 0.9, 0.88))                 # fence posts
    box((19, 0.06, 0.12), (0, 6, 1.0), (0.9, 0.9, 0.88))
    box((19, 0.06, 0.12), (0, 6, 0.5), (0.9, 0.9, 0.88))
    tree((-6, 3, 0), 1.1)
    tree((7, 2.5, 0), 0.9)


def kitchen_set(table=True):
    ground((0.86, 0.8, 0.7), size=20)                                         # floor
    box((14, 0.2, 9), (0, 3.5, 4.5), (0.94, 0.92, 0.86), bevel=0)            # back wall
    box((0.2, 10, 9), (-5, -1, 4.5), (0.9, 0.88, 0.82), bevel=0)             # side wall
    box((6, 0.9, 0.95), (0.5, 2.9, 0.475), (0.35, 0.55, 0.6), bevel=0.02)    # counter
    box((6.1, 1.0, 0.06), (0.5, 2.85, 0.98), (0.92, 0.92, 0.9), bevel=0.01)  # countertop
    box((1.1, 0.9, 2.1), (4.2, 2.9, 1.05), (0.92, 0.94, 0.96), bevel=0.04)   # fridge
    if table:
        box((1.8, 1.2, 0.08), (-1.5, 0.3, 0.9), (0.6, 0.42, 0.28), bevel=0.02)   # table top
        for x in (-2.25, -0.75):
            for y in (-0.15, 0.75):
                box((0.07, 0.07, 0.86), (x, y, 0.43), (0.5, 0.35, 0.22))
    lamp = bpy.data.lights.new("Ceiling", "POINT")
    lamp.energy = 150
    lo = bpy.data.objects.new("Ceiling", lamp)
    lo.location = (0, 0, 4.3)
    bpy.context.scene.collection.objects.link(lo)


def rooftop_set():
    ground((0.45, 0.6, 0.4), size=400)
    top = 40.0
    box((10, 10, top), (0, 3, top / 2), (0.7, 0.72, 0.76), bevel=0)          # our building
    for z in range(2, int(top), 3):
        box((10.05, 10.05, 0.9), (0, 3, z), (0.45, 0.6, 0.75), bevel=0, rough=0.2)  # window bands
    box((10.2, 10.2, 0.4), (0, 3, top + 0.2), (0.6, 0.6, 0.62), bevel=0)     # roof edge
    box((1.5, 1.5, 1.2), (2.5, 5, top + 0.8), (0.55, 0.55, 0.58))           # AC unit
    for i in range(18):                                                       # skyline far below
        x, y = rng.uniform(-60, 60), rng.uniform(20, 90)
        h = rng.uniform(8, 30)
        box((rng.uniform(5, 10), rng.uniform(5, 10), h), (x, y, h / 2),
            rng.choice([(0.6, 0.65, 0.72), (0.75, 0.72, 0.68), (0.5, 0.55, 0.62)]), bevel=0)
    return top


# ---------------------------------------------------------------- props
def microwave(loc, parent=None):
    root = empty("microwave", loc, parent)
    box((0.7, 0.45, 0.42), (0, 0, 0.21), (0.85, 0.85, 0.88), root, bevel=0.04)
    box((0.42, 0.02, 0.3), (-0.08, -0.226, 0.21), (0.12, 0.14, 0.16), root, bevel=0.01, rough=0.15)
    box((0.14, 0.02, 0.3), (0.24, -0.226, 0.21), (0.7, 0.7, 0.72), root, bevel=0.01)
    googly_eyes(root, (-0.08, -0.25, 0.28), spacing=0.09, r=0.055)
    return root


def paper(loc, parent=None, rot=(0, 0, 0)):
    o = box((0.3, 0.004, 0.4), loc, (0.98, 0.98, 0.96), parent, rot=rot, bevel=0)
    box((0.15, 0.006, 0.012), (0, -0.001, 0.08), (0.4, 0.4, 0.45), o, bevel=0)
    box((0.15, 0.006, 0.012), (0, -0.001, 0.04), (0.4, 0.4, 0.45), o, bevel=0)
    return o


def paper_stack(loc, eyes=True):
    root = empty("stack", loc)
    for i in range(14):
        box((0.3, 0.42, 0.012), (rng.uniform(-0.01, 0.01), rng.uniform(-0.01, 0.01), i * 0.014),
            (0.98, 0.98, 0.95), root, rot=(0, 0, rng.uniform(-0.05, 0.05)), bevel=0)
    text("TAXES", (0, -0.215, 0.1), (0.8, 0.15, 0.15), size=0.07, parent=root)
    if eyes:
        googly_eyes(root, (0, -0.22, 0.3), spacing=0.07, r=0.05)
    return root


def sofa(loc, color=(0.6, 0.25, 0.3), rot_z=0):
    root = empty("sofa", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((2.2, 0.9, 0.45), (0, 0, 0.32), color, root, bevel=0.08)
    box((2.2, 0.25, 0.6), (0, 0.33, 0.75), color, root, bevel=0.08)
    for x in (-1.05, 1.05):
        box((0.25, 0.9, 0.35), (x, 0, 0.65), color, root, bevel=0.08)
    return root


def rubber_duck(loc, parent=None, s=1.0):
    root = empty("duck", loc, parent)
    root.scale = (s, s, s)
    ball(0.12, (0, 0, 0.1), (1, 0.85, 0.1), root, scale=(1.1, 1.3, 0.85))
    ball(0.075, (0, -0.1, 0.24), (1, 0.85, 0.1), root)
    cone(0.03, 0.0, 0.07, (0, -0.18, 0.23), (1, 0.5, 0.05), root, rot=(math.pi / 2, 0, 0))
    for side in (-1, 1):
        ball(0.012, (side * 0.035, -0.165, 0.27), (0.02, 0.02, 0.02), root)
    return root


def goose(loc, s=1.0, rot_z=0):
    """A goose facing -Y. Returns (root, neck_pivot) so the head can bob."""
    root = empty("goose", loc)
    root.scale = (s, s, s)
    root.rotation_euler = (0, 0, rot_z)
    white, orange = (0.97, 0.97, 0.95), (1.0, 0.55, 0.1)
    ball(0.35, (0, 0, 0.55), white, root, scale=(0.8, 1.3, 0.75))
    cone(0.18, 0.02, 0.35, (0, 0.5, 0.62), white, root, rot=(math.radians(-70), 0, 0))  # tail
    neck = empty("goose_neck", (0, -0.35, 0.7), root)
    for i in range(5):
        ball(0.09 - i * 0.004, (0, -0.04 * i, 0.09 * i), white, neck)
    head = ball(0.11, (0, -0.22, 0.5), white, neck, scale=(0.9, 1.25, 0.9))
    cone(0.05, 0.015, 0.16, (0, -0.4, 0.48), orange, neck, rot=(math.pi / 2, 0, 0))
    for side in (-1, 1):
        ball(0.018, (side * 0.07, -0.29, 0.54), (0.02, 0.02, 0.02), neck)
        cyl(0.025, 0.3, (side * 0.12, 0.05, 0.15), orange, root)
        box((0.12, 0.16, 0.02), (side * 0.12, -0.02, 0.01), orange, root, bevel=0.005)
    del head
    return root, neck


def trombone(parent, loc=(0, 0, 0), rot=(0, 0, 0)):
    root = empty("trombone", loc, parent)
    root.rotation_euler = rot
    brass = (0.95, 0.72, 0.2)
    kw = dict(rough=0.25, metal=0.9)
    cyl(0.018, 0.9, (0, -0.45, 0), brass, root, rot=(math.pi / 2, 0, 0), **kw)
    cyl(0.018, 0.9, (0, -0.45, 0.12), brass, root, rot=(math.pi / 2, 0, 0), **kw)
    torus(0.06, 0.018, (0, -0.9, 0.06), brass, root, rot=(0, math.pi / 2, 0), **kw)
    cyl(0.018, 0.55, (0, 0.27, 0.06), brass, root, rot=(math.pi / 2, 0, 0), **kw)
    cone(0.06, 0.16, 0.25, (0, -0.1, 0.25), brass, root, rot=(math.pi / 2, 0, 0), **kw)
    return root


def moon(loc, r=6):
    m = ball(r, loc, (0.85, 0.85, 0.8), emit=0.6, seg=32)
    for _ in range(9):
        d = Vector((rng.uniform(-1, 1), -1, rng.uniform(-1, 1))).normalized() * r * 0.97
        ball(r * rng.uniform(0.08, 0.18), Vector(loc) + d, (0.68, 0.68, 0.64), emit=0.4, seg=12)
    return m


def bank(loc):
    root = empty("bank", loc)
    box((8, 6, 4.5), (0, 0, 2.25), (0.92, 0.9, 0.82), root, bevel=0.03)
    for x in range(-3, 4, 2):
        cyl(0.3, 4, (x, -3.2, 2), (0.97, 0.96, 0.92), root)
    bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=5, depth=8.4)
    r = bpy.context.active_object
    r.location, r.rotation_euler = (0, -0.6, 5.2), (math.pi / 2, 0, 0)
    r.scale = (1, 0.35, 1)
    _finish(r, (0.92, 0.9, 0.82), root)
    text("BANK", (0, -3.7, 4.95), (0.15, 0.2, 0.3), size=0.9, parent=root)
    return root


def filing_cabinet(loc):
    root = empty("cabinet", loc)
    box((0.7, 0.75, 1.4), (0, 0, 0.7), (0.55, 0.6, 0.62), root, bevel=0.02, metal=0.3)
    for z in (0.35, 0.8):
        box((0.62, 0.02, 0.38), (0, -0.38, z), (0.6, 0.65, 0.67), root, bevel=0.01)
        box((0.18, 0.04, 0.04), (0, -0.4, z + 0.1), (0.85, 0.85, 0.85), root, bevel=0.005)
    drawer = box((0.62, 0.8, 0.38), (0, -0.55, 1.2), (0.6, 0.65, 0.67), root, bevel=0.01)
    return root, drawer


def dirt_mound(loc, s=1.0):
    return ball(1.2 * s, loc, (0.42, 0.28, 0.16), scale=(1.4, 1.0, 0.35), seg=16)


# ---------------------------------------------------------------- episode 2 props
def fridge_open(loc, door_angle=100):
    """Open fridge facing -Y with a lit interior. Returns (root, shelf_z list)."""
    root = empty("fridge", loc)
    white = (0.93, 0.95, 0.97)
    box((1.1, 0.8, 0.06), (0, 0, 0.03), white, root, bevel=0.01)          # bottom
    box((1.1, 0.8, 0.06), (0, 0, 2.07), white, root, bevel=0.01)          # top
    box((0.06, 0.8, 2.1), (-0.52, 0, 1.05), white, root, bevel=0.01)      # sides
    box((0.06, 0.8, 2.1), (0.52, 0, 1.05), white, root, bevel=0.01)
    box((1.1, 0.06, 2.1), (0, 0.37, 1.05), (0.85, 0.9, 0.95), root, bevel=0.01, emit=0.25)  # back (glow)
    shelves = [0.55, 1.05, 1.5]
    for z in shelves:
        box((0.98, 0.7, 0.025), (0, 0, z), (0.8, 0.9, 0.95), root, bevel=0, rough=0.1)
    hinge = empty("fridge_hinge", (0.55, -0.4, 0), root)
    hinge.rotation_euler = (0, 0, math.radians(-door_angle))
    box((1.1, 0.08, 2.1), (-0.55, -0.04, 1.05), white, hinge, bevel=0.02)
    box((0.04, 0.05, 0.6), (-1.0, -0.1, 1.2), (0.7, 0.72, 0.75), hinge, bevel=0.01)
    lamp = bpy.data.lights.new("FridgeLight", "POINT")
    lamp.energy = 60
    lamp.color = (0.85, 0.93, 1.0)
    lo = bpy.data.objects.new("FridgeLight", lamp)
    lo.parent = root
    lo.location = (0, 0.1, 1.8)
    bpy.context.scene.collection.objects.link(lo)
    return root, shelves


def takeout_box(loc, parent=None, s=1.0):
    root = empty("takeout", loc, parent)
    root.scale = (s, s, s)
    box((0.2, 0.16, 0.16), (0, 0, 0.08), (0.97, 0.96, 0.92), root, bevel=0.01)
    box((0.21, 0.165, 0.03), (0, 0, 0.17), (0.97, 0.96, 0.92), root, bevel=0.005)
    box((0.08, 0.005, 0.08), (0, -0.083, 0.09), (0.85, 0.15, 0.15), root, bevel=0)   # red logo
    torus(0.07, 0.006, (0, 0, 0.2), (0.6, 0.6, 0.62), root, rot=(math.pi / 2, 0, 0), metal=0.8, rough=0.3)
    return root


def sticky_note(loc, parent=None, label="DO NOT\nEAT", rot=(0, 0, 0)):
    root = empty("note", loc, parent)
    root.rotation_euler = rot
    box((0.12, 0.004, 0.12), (0, 0, 0), (1.0, 0.88, 0.25), root, bevel=0)
    text(label, (0, -0.004, 0), (0.1, 0.1, 0.12), size=0.032, parent=root, extrude=0.001)
    return root


def safe(loc, parent=None, s=1.0):
    root = empty("safe", loc, parent)
    root.scale = (s, s, s)
    box((0.6, 0.55, 0.6), (0, 0, 0.3), (0.22, 0.24, 0.27), root, bevel=0.03, metal=0.5, rough=0.4)
    box((0.5, 0.02, 0.5), (0, -0.28, 0.3), (0.28, 0.3, 0.33), root, bevel=0.01, metal=0.5, rough=0.4)
    cyl(0.07, 0.04, (0.08, -0.3, 0.35), (0.75, 0.75, 0.78), root, rot=(math.pi / 2, 0, 0), metal=0.9, rough=0.25)
    box((0.03, 0.05, 0.18), (-0.15, -0.31, 0.3), (0.75, 0.75, 0.78), root, bevel=0.01, metal=0.9, rough=0.25)
    return root


def police_hat(parent, loc=(0, 0, 0), s=1.0):
    root = empty("hat", loc, parent)
    root.scale = (s, s, s)
    navy = (0.08, 0.12, 0.28)
    cyl(0.11, 0.07, (0, 0, 0.035), navy, root)
    cyl(0.13, 0.02, (0, 0, 0.075), navy, root)
    box((0.14, 0.09, 0.012), (0, -0.1, 0.0), (0.05, 0.05, 0.06), root, bevel=0.005)   # visor
    ball(0.025, (0, -0.105, 0.04), (0.95, 0.78, 0.2), root, scale=(1, 0.4, 1), metal=0.8, rough=0.3)
    return root


def rent_check(loc, parent=None, rot=(0, 0, 0)):
    root = empty("check", loc, parent)
    root.rotation_euler = rot
    box((0.5, 0.006, 0.22), (0, 0, 0), (0.86, 0.95, 0.86), root, bevel=0)
    text("RENT  $1,200", (0, -0.005, 0.03), (0.1, 0.25, 0.12), size=0.055, parent=root, extrude=0.001)
    box((0.3, 0.008, 0.008), (0.05, -0.005, -0.06), (0.1, 0.1, 0.12), root, bevel=0)
    return root


def belly(person, color, size=0.42):
    """A cube belly for a person who just swallowed a safe."""
    return box((size, size * 0.9, size), (0, -0.2, 0.18), color, person.torso, bevel=0.05)


def hoodie_on_goose(goose_root, color):
    ball(0.37, (0, 0.02, 0.58), color, goose_root, scale=(0.84, 1.15, 0.78))


# ---------------------------------------------------------------- episode 3 props
SHIBA = (0.86, 0.55, 0.25)


def dog(loc, s=1.0, rot_z=0.0, color=SHIBA):
    """A cartoon dog facing -Y. Returns (root, neck, jaw); animate with bark()."""
    root = empty("dog", loc)
    root.scale = (s, s, s)
    root.rotation_euler = (0, 0, rot_z)
    cream = (0.97, 0.93, 0.85)
    ball(0.22, (0, 0, 0.45), color, root, scale=(0.95, 1.7, 0.9))
    ball(0.15, (0, -0.22, 0.4), cream, root, scale=(0.9, 1.0, 1.0))           # chest
    for x in (-0.12, 0.12):
        for y in (-0.22, 0.22):
            cyl(0.05, 0.36, (x, y, 0.18), color, root)
            ball(0.06, (x, y - 0.02, 0.02), cream, root, scale=(1, 1.3, 0.6))
    tail = ball(0.07, (0, 0.38, 0.62), color, root, scale=(1, 1, 1.6))
    neck = empty("dog_neck", (0, -0.3, 0.6), root)
    ball(0.17, (0, -0.06, 0.12), color, neck)
    ball(0.1, (0, -0.2, 0.07), cream, neck, scale=(1, 1.2, 0.8))               # snout
    ball(0.035, (0, -0.32, 0.1), (0.05, 0.05, 0.05), neck, rough=0.2)          # nose
    for side in (-1, 1):
        cone(0.06, 0.0, 0.13, (side * 0.09, -0.02, 0.27), color, neck, rot=(0, side * 0.3, 0))
        ball(0.03, (side * 0.065, -0.19, 0.17), (0.98, 0.98, 0.98), neck, rough=0.3)
        ball(0.017, (side * 0.065, -0.215, 0.17), (0.04, 0.04, 0.04), neck, rough=0.15)
    jaw = empty("dog_jaw", (0, -0.12, 0.01), neck)
    box((0.12, 0.17, 0.04), (0, -0.08, -0.01), cream, jaw, bevel=0.015)
    box((0.08, 0.12, 0.02), (0, -0.08, 0.012), (0.85, 0.35, 0.4), jaw, bevel=0.005)   # tongue
    del tail
    return root, neck, jaw


def bark(neck, jaw, f0, f1, rate=6, wide=40):
    f, up = f0, True
    while f <= f1:
        key(neck, f, rot=(math.radians(-18 if up else 4), 0, 0))
        key(jaw, f, rot=(math.radians(wide if up else 0), 0, 0))
        up = not up
        f += rate


def headphones(parent, loc=(0, -0.06, 0.12), s=1.0, color=(0.95, 0.45, 0.15)):
    root = empty("headphones", loc, parent)
    root.scale = (s, s, s)
    for k in range(11):                      # headband: an arc over the top of the head only
        ang = math.pi * k / 10
        ball(0.026, (0.19 * math.cos(ang), 0, 0.19 * math.sin(ang)), (0.15, 0.15, 0.17), root, seg=12)
    for side in (-1, 1):
        cyl(0.09, 0.07, (side * 0.19, 0, -0.02), color, root, rot=(0, math.pi / 2, 0))
    return root


def earplugs(person, color=(1.0, 0.85, 0.15)):
    for side in (-1, 1):
        cyl(0.025, 0.05, (side * 0.19, 0.0, 0.12), color, person.head, rot=(0, math.pi / 2, 0))


def bedroom_set(night=True):
    floor = box((14, 14, 0.2), (0, 0, -0.1), (0.55, 0.4, 0.28), bevel=0)
    floor.data.materials[0] = noise_mat((0.55, 0.4, 0.28), (0.45, 0.32, 0.22), scale=1.5)
    wall = (0.62, 0.6, 0.78)
    box((14, 0.2, 9), (0, 3.5, 4.5), wall, bevel=0)
    box((0.2, 14, 9), (-4, 0, 4.5), tuple(c * 0.92 for c in wall), bevel=0)
    win = (0.08, 0.12, 0.3) if night else (0.6, 0.8, 1.0)
    box((1.6, 0.05, 1.3), (-2.2, 3.38, 1.9), win, emit=0.6 if night else 0.8, bevel=0)
    for x in (-3.0, -1.4):
        box((0.06, 0.08, 1.4), (x, 3.36, 1.9), (0.95, 0.95, 0.95), bevel=0)
    box((1.7, 0.08, 0.06), (-2.2, 3.36, 2.58), (0.95, 0.95, 0.95), bevel=0)
    box((1.7, 0.08, 0.06), (-2.2, 3.36, 1.22), (0.95, 0.95, 0.95), bevel=0)
    lamp = bpy.data.lights.new("Lamp", "POINT")
    lamp.energy = 120 if night else 60
    lamp.color = (1.0, 0.82, 0.6)
    lo = bpy.data.objects.new("Lamp", lamp)
    lo.location = (1.4, 2.4, 1.4)
    bpy.context.scene.collection.objects.link(lo)


def bed(loc, blanket=(0.3, 0.45, 0.75)):
    root = empty("bed", loc)
    box((1.7, 2.3, 0.35), (0, 0, 0.2), (0.55, 0.38, 0.25), root, bevel=0.03)
    box((1.6, 2.2, 0.22), (0, 0, 0.48), (0.95, 0.95, 0.93), root, bevel=0.08)
    box((1.8, 0.12, 1.0), (0, 1.15, 0.5), (0.5, 0.34, 0.22), root, bevel=0.03)
    box((0.9, 0.42, 0.16), (0, 0.82, 0.66), (1, 1, 1), root, bevel=0.07)
    return root


def blanket(loc, color=(0.3, 0.45, 0.75), size=(1.66, 1.5, 0.12)):
    return box(size, loc, color, bevel=0.05)


def nightstand(loc):
    root = empty("nightstand", loc)
    box((0.55, 0.45, 0.6), (0, 0, 0.3), (0.5, 0.34, 0.22), root, bevel=0.02)
    return root


def alarm_clock(loc, label="9:47"):
    root = empty("clock", loc)
    red = (0.85, 0.15, 0.15)
    cyl(0.12, 0.08, (0, 0, 0.13), red, root, rot=(math.pi / 2, 0, 0))
    cyl(0.1, 0.01, (0, -0.045, 0.13), (0.98, 0.98, 0.95), root, rot=(math.pi / 2, 0, 0))
    text(label, (0, -0.052, 0.13), (0.1, 0.1, 0.12), size=0.06, parent=root, extrude=0.002)
    for side in (-1, 1):
        ball(0.05, (side * 0.08, 0, 0.26), (0.85, 0.85, 0.88), root, metal=0.8, rough=0.3)
        cyl(0.012, 0.06, (side * 0.07, 0, 0.03), (0.2, 0.2, 0.2), root)
    return root


def jiggle(obj, f0, f1, amount=0.25, rate=2):
    f, sgn = f0, 1
    while f <= f1:
        key(obj, f, rot=(0, sgn * amount, sgn * amount * 0.5))
        sgn = -sgn
        f += rate
    key(obj, f1 + 1, rot=(0, 0, 0))


def float_text(body, loc, f0, f1, color=(1, 1, 1), size=0.25, rise=1.0, drift=0.3, rot=(math.pi / 2, 0, 0)):
    """A letter or symbol that fades in, floats up and away (Z's, music notes)."""
    t = text(body, loc, color, size=size, rot=rot, extrude=0.02)
    key(t, f0, loc=loc, scale=0.01)
    key(t, f0 + 6, scale=1.0)
    key(t, f1, loc=(loc[0] + drift, loc[1], loc[2] + rise), scale=0.6)
    hide_until(t, f0, show=True)
    return t


def mic_stand(loc, h=0.9):
    root = empty("mic", loc)
    cyl(0.12, 0.03, (0, 0, 0.015), (0.15, 0.15, 0.17), root)
    cyl(0.012, h, (0, 0, h / 2), (0.25, 0.25, 0.28), root, metal=0.8, rough=0.3)
    ball(0.045, (0, -0.02, h + 0.04), (0.3, 0.3, 0.33), root, metal=0.6, rough=0.4)
    return root


def stage_set(crowd=True, banner="WORLD TOUR"):
    box((200, 200, 0.2), (0, 0, -0.1), (0.05, 0.05, 0.07), bevel=0)
    box((10, 6, 1.0), (0, 2.0, 0.5), (0.12, 0.12, 0.15), bevel=0.02)                    # stage
    box((10, 0.08, 0.08), (0, -0.98, 1.0), (1.0, 0.3, 0.8), emit=3, bevel=0)           # neon edge
    box((12, 0.3, 6), (0, 5.2, 3), (0.08, 0.08, 0.12), bevel=0)                        # back wall
    if banner:
        text(banner, (0, 5.0, 4.6), (1.0, 0.85, 0.2), size=0.9).data.materials[0] = mat((1.0, 0.85, 0.2), emit=2.5)
    for x, col in ((-3.5, (1.0, 0.3, 0.7)), (0, (0.3, 0.6, 1.0)), (3.5, (1.0, 0.85, 0.3))):
        sp = bpy.data.lights.new("Spot", "SPOT")
        sp.energy, sp.spot_size, sp.color = 1500, math.radians(28), col
        so = bpy.data.objects.new("Spot", sp)
        so.location = (x * 0.6, -3, 7)
        bpy.context.scene.collection.objects.link(so)
        c = so.constraints.new("TRACK_TO")
        c.target = empty("spot_t", (x * 0.25, 1.5, 1.0))
        c.track_axis, c.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
    if crowd:
        for row in range(7):
            for i in range(26):
                x = -6.5 + i * 0.5 + rng.uniform(-0.1, 0.1)
                y = -2.0 - row * 0.6
                col = rng.choice([(0.9, 0.3, 0.3), (0.3, 0.5, 0.9), (0.95, 0.8, 0.3), (0.4, 0.8, 0.5),
                                  (0.8, 0.5, 0.9), (0.95, 0.95, 0.95)])
                ball(0.17, (x, y, 0.95 + rng.uniform(-0.05, 0.08)), col, seg=10)
                ball(0.11, (x, y, 1.25), SKIN, seg=10)


def crowd_bounce(f0, f1):
    """Make every crowd head/body bob (objects created by stage_set)."""
    heads = [o for o in bpy.data.objects if o.type == "MESH" and o.location.y < -1.8 and 0.8 < o.location.z < 1.4]
    for o in heads:
        base = o.location.copy()
        ph = rng.randint(0, 6)
        for f in range(f0 + ph, f1, 7):
            key(o, f, loc=base)
            key(o, f + 3, loc=base + Vector((0, 0, 0.12)))


def tour_bus(loc, rot_z=0.0, label="WORLD TOUR"):
    root = empty("bus", loc)
    root.rotation_euler = (0, 0, rot_z)
    body = (0.15, 0.15, 0.2)
    box((10, 2.5, 3.0), (0, 0, 1.9), body, root, bevel=0.15)
    box((9.2, 0.04, 0.8), (0.2, -1.26, 2.5), (0.25, 0.35, 0.5), root, emit=0.6, bevel=0, rough=0.1)   # windows
    box((10.02, 0.05, 0.25), (0, -1.27, 1.2), (1.0, 0.3, 0.75), root, emit=2.0, bevel=0)              # stripe
    text(label, (0.6, -1.3, 1.65), (1.0, 0.85, 0.2), size=0.55, parent=root).data.materials[0] = mat((1.0, 0.85, 0.2), emit=2.0)
    for x in (-3.5, 3.2):
        for y in (-1.15, 1.15):
            cyl(0.5, 0.35, (x, y, 0.5), (0.05, 0.05, 0.05), root, rot=(math.pi / 2, 0, 0))
    for y in (-0.9, 0.9):
        ball(0.15, (-5.0, y, 1.0), (1, 1, 0.85), root, emit=4)
    return root


def night(s_sky=(0.04, 0.06, 0.16)):
    return reset_scene(sky=s_sky, sky_strength=0.7, sun_energy=0.35, sun_angle=(60, 0, 140))



# ---------------------------------------------------------------- episode 4 (boxing) props
def gloves(person, color=(0.85, 0.1, 0.1)):
    for side in ("R", "L"):
        ball(0.11, (0, -0.02, -0.02), color, person.hand(side), scale=(1, 1.2, 1.1), rough=0.35)
        cyl(0.07, 0.08, (0, 0, 0.08), (0.95, 0.95, 0.95), person.hand(side))


def punch(person, frame, side="R", hold=3):
    """Snap a punch so it lands exactly on `frame`, then return to guard."""
    person.pose(max(1, frame - 3), "guard")
    person.pose(frame, "jab_" + side)
    person.pose(frame + hold, "jab_" + side)
    person.pose(frame + hold + 4, "guard")


def pigeon(loc, s=1.0, rot_z=0.0):
    """A pigeon facing -Y. Returns (root, neck)."""
    root = empty("pigeon", loc)
    root.scale = (s, s, s)
    root.rotation_euler = (0, 0, rot_z)
    grey, dark = (0.55, 0.57, 0.62), (0.35, 0.36, 0.42)
    ball(0.13, (0, 0.02, 0.16), grey, root, scale=(0.85, 1.4, 0.85))
    for side in (-1, 1):
        ball(0.09, (side * 0.09, 0.05, 0.17), dark, root, scale=(0.4, 1.4, 0.7))          # wings
        cyl(0.012, 0.08, (side * 0.04, 0.0, 0.04), (0.9, 0.45, 0.45), root)
    cone(0.07, 0.01, 0.12, (0, 0.2, 0.17), dark, root, rot=(math.radians(-80), 0, 0))     # tail
    neck = empty("pigeon_neck", (0, -0.1, 0.24), root)
    ball(0.07, (0, -0.01, 0.02), (0.35, 0.55, 0.5), neck, scale=(1, 1, 1.1), rough=0.3)  # shiny neck
    ball(0.065, (0, -0.03, 0.1), grey, neck)
    cone(0.018, 0.0, 0.05, (0, -0.1, 0.09), (0.85, 0.75, 0.6), neck, rot=(math.pi / 2, 0, 0))
    for side in (-1, 1):
        ball(0.017, (side * 0.04, -0.075, 0.115), (0.95, 0.45, 0.1), neck, rough=0.2)      # angry orange eyes
        ball(0.008, (side * 0.04, -0.09, 0.115), (0.02, 0.02, 0.02), neck)
        box((0.04, 0.01, 0.008), (side * 0.035, -0.08, 0.145), (0.1, 0.1, 0.1), neck, rot=(0, side * 0.5, 0), bevel=0)
    return root, neck


def turkey(loc, s=1.0, frozen=True):
    """A roast/frozen turkey. Returns (root, eyes[]) - eyes start hidden-scale for 'comes alive'."""
    root = empty("turkey", loc)
    root.scale = (s, s, s)
    col = (0.93, 0.85, 0.78) if frozen else (0.8, 0.5, 0.25)
    ball(0.25, (0, 0, 0.22), col, root, scale=(1.1, 1.3, 0.85), rough=0.3 if frozen else 0.6)
    for side in (-1, 1):
        ball(0.1, (side * 0.2, -0.22, 0.2), col, root, scale=(0.8, 1.6, 0.8))
        ball(0.05, (side * 0.24, -0.38, 0.2), (0.97, 0.95, 0.9), root)
    eyes = []
    for side in (-1, 1):
        e = ball(0.05, (side * 0.08, -0.3, 0.3), (1, 1, 1), root, rough=0.3)
        ball(0.022, (0, -0.04, 0), (0.03, 0.03, 0.03), e)
        eyes.append(e)
    return root, eyes


def traffic_cone(loc, s=1.0):
    root = empty("cone", loc)
    root.scale = (s, s, s)
    box((0.5, 0.5, 0.05), (0, 0, 0.025), (0.95, 0.4, 0.05), root, bevel=0.01)
    cone(0.2, 0.04, 0.75, (0, 0, 0.42), (0.98, 0.45, 0.05), root)
    cyl(0.135, 0.1, (0, 0, 0.42), (0.97, 0.97, 0.97), root)
    googly_eyes(root, (0, -0.15, 0.55), spacing=0.06, r=0.045)
    return root


def shopping_cart(loc, rot_z=0.0):
    root = empty("cart", loc)
    root.rotation_euler = (0, 0, rot_z)
    metal = (0.75, 0.77, 0.8)
    box((0.55, 0.85, 0.45), (0, 0, 0.75), metal, root, bevel=0.01, metal=0.7, rough=0.3)
    box((0.5, 0.8, 0.02), (0, 0, 0.55), (0.6, 0.62, 0.65), root, bevel=0)
    cyl(0.02, 0.6, (0, 0.5, 1.0), (0.85, 0.15, 0.15), root, rot=(0, math.pi / 2, 0))
    for x in (-0.22, 0.22):
        for y in (-0.35, 0.35):
            cyl(0.05, 0.03, (x, y, 0.05), (0.1, 0.1, 0.1), root, rot=(0, math.pi / 2, 0))
            cyl(0.012, 0.5, (x, y, 0.3), metal, root, metal=0.7)
    return root


def parking_set():
    box((200, 200, 0.2), (0, 0, -0.1), (0.3, 0.3, 0.32), bevel=0)
    for x in range(-12, 13, 3):
        box((0.12, 5, 0.01), (x, 2, 0.002), (0.95, 0.95, 0.9), bevel=0)
    box((26, 1, 6), (0, 12, 3), (0.85, 0.78, 0.62), bevel=0.05)                               # store
    box((10, 0.2, 1.2), (0, 11.4, 5.0), (0.85, 0.15, 0.15), bevel=0.02)
    text("GROCERY", (0, 11.25, 5.0), (1, 1, 1), size=0.9).data.materials[0] = mat((1, 1, 1), emit=1.5)
    box((5, 0.1, 2.8), (0, 11.45, 1.4), (0.5, 0.7, 0.85), rough=0.1, bevel=0)                  # doors
    for x in (-9, 9):
        cyl(0.12, 6, (x, 6, 3), (0.4, 0.4, 0.42))
        box((1.2, 0.4, 0.2), (x, 6, 6), (0.95, 0.95, 0.8), emit=1.0)


def living_set():
    floor = box((14, 14, 0.2), (0, 0, -0.1), (0.5, 0.36, 0.25), bevel=0)
    floor.data.materials[0] = noise_mat((0.5, 0.36, 0.25), (0.42, 0.3, 0.2), scale=1.5)
    box((14, 0.2, 9), (0, 3.5, 4.5), (0.85, 0.78, 0.65), bevel=0)
    box((0.2, 14, 9), (-4, 0, 4.5), (0.8, 0.73, 0.6), bevel=0)
    lamp = bpy.data.lights.new("Lamp", "POINT")
    lamp.energy, lamp.color = 150, (1.0, 0.85, 0.65)
    lo = bpy.data.objects.new("Lamp", lamp)
    lo.location = (1.5, 1.0, 2.6)
    bpy.context.scene.collection.objects.link(lo)


def tv(loc, rot_z=0.0, label="BOXING"):
    root = empty("tv", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((1.2, 0.5, 0.55), (0, 0, 0.275), (0.35, 0.25, 0.18), root, bevel=0.02)                # stand
    box((1.5, 0.08, 0.9), (0, 0, 1.05), (0.05, 0.05, 0.06), root, bevel=0.02)
    box((1.38, 0.02, 0.8), (0, -0.045, 1.05), (0.25, 0.5, 0.85), root, emit=1.6, bevel=0)
    text(label, (0, -0.06, 1.05), (1, 1, 1), size=0.16, parent=root).data.materials[0] = mat((1, 1, 1), emit=2.0)
    return root


def dark_kitchen():
    reset_scene(sky=(0.12, 0.14, 0.25), sky_strength=0.6, sun_energy=0.05)
    kitchen_set(table=False)
    for o in list(bpy.data.objects):
        if o.type == "LIGHT" and o.name.startswith("Ceiling"):
            o.data.energy = 0
    bulb = bpy.data.lights.new("Bulb", "POINT")
    bulb.energy, bulb.color = 700, (1.0, 0.85, 0.6)
    bo = bpy.data.objects.new("Bulb", bulb)
    bo.location = (0, 0.6, 3.2)
    bpy.context.scene.collection.objects.link(bo)
    cyl(0.01, 1.6, (0, 0.6, 4.0), (0.1, 0.1, 0.1))
    ball(0.07, (0, 0.6, 3.2), (1, 0.9, 0.7), emit=6)


def wedding_set():
    reset_scene(sky=(0.85, 0.8, 0.75), sun_energy=1.6)
    floor = box((40, 40, 0.2), (0, 0, -0.1), (0.9, 0.88, 0.84), bevel=0)
    box((1.4, 14, 0.01), (0, 1, 0.005), (0.75, 0.1, 0.15), bevel=0)                           # aisle
    box((16, 0.2, 9), (0, 8.5, 4.5), (0.95, 0.93, 0.9), bevel=0)
    for side in (-1, 1):
        for row in range(6):
            for k in range(3):
                x = side * (1.3 + k * 0.7)
                y = -2 + row * 1.2
                box((0.5, 0.5, 0.06), (x, y, 0.5), (0.98, 0.98, 0.98), bevel=0.01)
                box((0.5, 0.06, 0.6), (x, y + 0.25, 0.8), (0.98, 0.98, 0.98), bevel=0.01)
    torus(1.6, 0.12, (0, 6.5, 1.6), (0.97, 0.97, 0.95), rot=(math.pi / 2, 0, 0))              # arch
    for k in range(14):
        ang = math.pi * k / 13
        ball(0.17, (1.6 * math.cos(ang), 6.4, 1.6 + 1.6 * math.sin(ang)),
             rng.choice([(1, 0.6, 0.7), (1, 1, 1), (0.95, 0.35, 0.45)]), seg=12)


def wedding_cake(loc):
    root = empty("cake", loc)
    for k, r in enumerate((0.4, 0.3, 0.2)):
        cyl(r, 0.25, (0, 0, 0.125 + k * 0.25), (0.98, 0.96, 0.92), root)
        torus(r, 0.025, (0, 0, k * 0.25 + 0.01), (1, 0.75, 0.8), root)
    return root


def bride(loc, rot_z=0.0):
    p = Person(name="bride", shirt=(0.98, 0.98, 0.98), pants=(0.98, 0.98, 0.98), hair=(0.6, 0.4, 0.2), loc=loc)
    p.root.rotation_euler = (0, 0, rot_z)
    cone(0.45, 0.2, 0.95, (0, 0, -0.5), (0.98, 0.98, 0.98), p.torso)                          # dress
    return p


def groom(loc, rot_z=0.0):
    p = Person(name="groom", shirt=(0.08, 0.08, 0.1), pants=(0.08, 0.08, 0.1), hair=(0.1, 0.07, 0.05), loc=loc)
    p.root.rotation_euler = (0, 0, rot_z)
    return p


def tiny_belt(parent, loc=(0, 0, 0), s=1.0):
    root = empty("belt", loc, parent)
    root.scale = (s, s, s)
    box((0.3, 0.02, 0.07), (0, 0, 0), (0.15, 0.1, 0.05), root, bevel=0.005)
    box((0.12, 0.03, 0.1), (0, -0.01, 0), (0.95, 0.75, 0.2), root, bevel=0.01, metal=0.9, rough=0.25)
    return root


def tux_on_pigeon(pigeon_root):
    box((0.2, 0.3, 0.16), (0, 0.0, 0.17), (0.05, 0.05, 0.06), pigeon_root, bevel=0.04)
    box((0.05, 0.02, 0.1), (0, -0.155, 0.2), (0.98, 0.98, 0.98), pigeon_root, bevel=0)
    box((0.06, 0.02, 0.025), (0, -0.165, 0.25), (0.05, 0.05, 0.06), pigeon_root, bevel=0.005)   # bow tie


def ring_box(parent, loc=(0, 0, 0), s=1.0):
    root = empty("ringbox", loc, parent)
    root.scale = (s, s, s)
    box((0.08, 0.08, 0.05), (0, 0, 0.025), (0.6, 0.05, 0.1), root, bevel=0.01)
    torus(0.018, 0.005, (0, 0, 0.065), (0.95, 0.8, 0.3), root, rot=(math.pi / 2, 0, 0), metal=0.9, rough=0.2)
    return root


def stars_orbit(center, f0, f1, r=0.35, n=4):
    for k in range(n):
        st = text("\u2605", center, (1.0, 0.85, 0.2), size=0.18)
        st.data.materials[0] = mat((1.0, 0.85, 0.2), emit=1.5)
        for f in range(f0, f1 + 1, 3):
            ang = (f - f0) * 0.25 + k * 2 * math.pi / n
            key(st, f, loc=(center[0] + r * math.cos(ang), center[1] + r * math.sin(ang) * 0.5, center[2]))


def jump_rope(person, f0, f1, period=8):
    rope = torus(0.55, 0.012, (0, 0, 0.9), (0.15, 0.15, 0.15), person.root, rot=(0, math.pi / 2, 0))
    f = f0
    while f <= f1:
        k = (f - f0) / period
        key(rope, f, rot=(k * 2 * math.pi, math.pi / 2, 0))
        f += 2
    return rope


# ---------------------------------------------------------------- episode 5 (smoke detector) props
def _glow_light(name, loc, color, energy=0.0, parent=None, radius=0.1):
    ld = bpy.data.lights.new(name, "POINT")
    ld.energy, ld.color = energy, color
    ld.shadow_soft_size = radius
    lo = bpy.data.objects.new(name, ld)
    bpy.context.scene.collection.objects.link(lo)
    lo.parent = parent
    lo.location = loc
    return lo


def key_energy(light_obj, frame, energy):
    light_obj.data.energy = energy
    light_obj.data.keyframe_insert("energy", frame=frame)


def smoke_detector(loc, s=1.0, ceiling=False, smug=True, battery_door=False):
    """A smug smoke detector with googly eyes. Its face points along -Y (or straight down with ceiling=True).
    Returns dict: root, led (bright LED, scale 0 = off), led_light, lids [L, R], mouth, body."""
    root = empty("detector", loc)
    root.scale = (s, s, s)
    if ceiling:
        root.rotation_euler = (math.radians(90), 0, 0)
    white = (0.95, 0.95, 0.92)
    body = cyl(0.3, 0.09, (0, 0, 0), white, root, rot=(math.pi / 2, 0, 0), rough=0.4)
    cyl(0.22, 0.05, (0, -0.06, 0), (0.98, 0.98, 0.96), root, rot=(math.pi / 2, 0, 0), rough=0.35)
    for r in (0.25, 0.14):
        torus(r, 0.008, (0, -0.088, 0), (0.8, 0.8, 0.78), root, rot=(math.pi / 2, 0, 0))
    if battery_door:
        box((0.16, 0.02, 0.09), (0.0, -0.09, -0.2), (0.05, 0.05, 0.06), root, bevel=0.005)  # empty battery slot
    eye_r, sp, ez = 0.058, 0.085, 0.045
    lids = []
    for side in (-1, 1):
        x = side * sp
        ball(eye_r, (x, -0.1, ez), (1, 1, 1), root, rough=0.3)
        ball(eye_r * 0.45, (x + side * 0.008, -0.1 - eye_r * 0.8, ez - 0.008), (0.02, 0.02, 0.02), root, rough=0.2)
        lid_pivot = empty(f"lid{side}", (x, -0.1, ez), root)
        lid = ball(eye_r * 1.08, (0, 0, 0), (0.88, 0.88, 0.84), lid_pivot, rough=0.4, scale=(1, 1, 1))
        # a half-sphere lid: squash it and push it up so it covers the top of the eye
        lid.scale = (1, 1.02, 0.55)
        lid.location = (0, -0.004, eye_r * 0.55)
        lid_pivot.rotation_euler = (math.radians(-12), 0, math.radians(side * 10)) if smug else (0, 0, 0)
        if not smug:
            lid.location = (0, -0.004, eye_r * 1.25)
        lids.append(lid)
    mouth = box((0.11, 0.02, 0.018), (0.02, -0.1, -0.075), (0.25, 0.1, 0.1), root, rot=(0, math.radians(12), 0), bevel=0.006)
    ball(0.024, (0.2, -0.08, -0.12), (0.35, 0.05, 0.05), root, rough=0.3)               # LED housing (off)
    led = ball(0.03, (0.2, -0.085, -0.12), (1.0, 0.05, 0.03), root, emit=25, rough=0.3)
    led.scale = (0.01, 0.01, 0.01)
    led_light = _glow_light("led_light", (0.2, -0.25, -0.12), (1.0, 0.1, 0.05), 0.0, root)
    return {"root": root, "led": led, "led_light": led_light, "lids": lids, "mouth": mouth, "body": body, "s": s}


def chirp_flash(det, frame, light=40.0, hop=True):
    """LED flash (and a tiny smug hop) exactly on `frame`."""
    led, lo = det["led"], det["led_light"]
    key(led, max(1, frame - 1), scale=0.01)
    key(led, frame, scale=1.5)
    key(led, frame + 3, scale=1.0)
    key(led, frame + 7, scale=0.01)
    key_energy(lo, max(1, frame - 1), 0.0)
    key_energy(lo, frame, light * det["s"])
    key_energy(lo, frame + 7, 0.0)
    if hop:
        m = det["mouth"]
        key(m, max(1, frame - 1), scale=(1, 1, 1))
        key(m, frame, scale=(0.6, 1, 3.0))
        key(m, frame + 5, scale=(1, 1, 1))


def wink(det, frame, side=1):
    lid = det["lids"][0 if side < 0 else 1]
    sc = tuple(lid.scale)
    loc = tuple(lid.location)
    key(lid, frame - 2, loc=loc, scale=sc)
    key(lid, frame + 1, loc=(loc[0], loc[1], 0.0), scale=(sc[0], sc[1], 1.0))
    key(lid, frame + 9, loc=(loc[0], loc[1], 0.0), scale=(sc[0], sc[1], 1.0))
    key(lid, frame + 12, loc=loc, scale=sc)


def happy_eyes(det):
    """Close both eyes into content little arcs (bliss)."""
    for lid in det["lids"]:
        lid.location = (0, -0.004, 0.0)
        lid.scale = (1, 1.02, 1.0)
        lid.parent.rotation_euler = (0, 0, 0)
    for side in (-1, 1):
        torus(0.04, 0.008, (side * 0.085, -0.165, 0.035), (0.1, 0.1, 0.1), det["root"],
              rot=(math.pi / 2, 0, 0))
        box((0.1, 0.03, 0.05), (side * 0.085, -0.17, 0.012), (0.88, 0.88, 0.84), det["root"], bevel=0)  # hide lower arc
    det["mouth"].scale = (1.3, 1, 2.5)


def ceiling(z=2.75, color=(0.85, 0.84, 0.8), size=14):
    return box((size, size, 0.1), (0, 0, z + 0.05), color, bevel=0)


def chair(loc, rot_z=0.0, color=(0.55, 0.38, 0.24)):
    root = empty("chair", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((0.5, 0.5, 0.06), (0, 0, 0.47), color, root, bevel=0.01)
    for x in (-0.21, 0.21):
        for y in (-0.21, 0.21):
            box((0.05, 0.05, 0.47), (x, y, 0.235), color, root, bevel=0.005)
    box((0.5, 0.05, 0.5), (0, 0.23, 0.75), color, root, bevel=0.01)
    return root


def battery_9v(parent=None, loc=(0, 0, 0)):
    root = empty("battery", loc, parent)
    box((0.07, 0.04, 0.11), (0, 0, 0), (0.15, 0.15, 0.17), root, bevel=0.006)
    box((0.072, 0.042, 0.04), (0, 0, -0.03), (0.95, 0.6, 0.1), root, bevel=0.004)
    for x in (-0.017, 0.017):
        cyl(0.01, 0.02, (x, 0, 0.064), (0.8, 0.8, 0.82), root, metal=0.8, rough=0.3)
    return root


def trash_can(loc, s=1.0):
    """Metal trash can. Returns (root, lid)."""
    root = empty("trash", loc)
    root.scale = (s, s, s)
    grey = (0.62, 0.64, 0.66)
    cyl(0.32, 0.8, (0, 0, 0.4), grey, root, metal=0.6, rough=0.35, verts=32)
    for z in (0.2, 0.45, 0.7):
        torus(0.325, 0.012, (0, 0, z), (0.55, 0.57, 0.6), root, metal=0.6, rough=0.35)
    lid = empty("trash_lid", (0, 0, 0.82), root)
    cyl(0.35, 0.05, (0, 0, 0), grey, lid, metal=0.6, rough=0.3, verts=32)
    ball(0.33, (0, 0, 0.02), grey, lid, scale=(1, 1, 0.18), metal=0.6, rough=0.3)
    torus(0.06, 0.015, (0, 0, 0.1), (0.5, 0.5, 0.52), lid, rot=(math.pi / 2, 0, 0), metal=0.7)
    return root, lid


def shovel(parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    root = empty("shovel", loc, parent)
    root.rotation_euler = rot
    cyl(0.022, 1.2, (0, 0, 0), (0.6, 0.42, 0.24), root)
    box((0.14, 0.03, 0.04), (0, 0, 0.62), (0.15, 0.15, 0.15), root, bevel=0.01)
    box((0.24, 0.025, 0.3), (0, 0, -0.73), (0.55, 0.57, 0.6), root, bevel=0.02, metal=0.7, rough=0.35)
    return root


class Priest(Person):
    """A priest in black with a white collar and a Bible. Red eye glow: self.red (scale 0 = off) + self.red_light."""

    def __init__(self, loc=(0, 0, 0), **kw):
        super().__init__("priest", shirt=(0.07, 0.07, 0.08), pants=(0.06, 0.06, 0.07), hair=(0.55, 0.55, 0.55),
                         loc=loc, **kw)
        box((0.12, 0.03, 0.06), (0, -0.135, 0.58), (1, 1, 1), self.torso, bevel=0.01)       # collar tab
        torus(0.085, 0.018, (0, 0, 0.62), (0.07, 0.07, 0.08), self.torso)                   # collar band
        self.book = empty("bible", (0, -0.08, 0.02), self.joints["handL"])
        box((0.2, 0.06, 0.27), (0, 0, 0), (0.08, 0.06, 0.05), self.book, bevel=0.01)
        box((0.025, 0.065, 0.14), (0, -0.002, 0.01), (0.9, 0.75, 0.3), self.book, bevel=0, metal=0.6)
        box((0.09, 0.065, 0.025), (0, -0.002, 0.04), (0.9, 0.75, 0.3), self.book, bevel=0, metal=0.6)
        self.red = []
        for e in self.eyes:
            g = ball(0.03, (0, -0.008, 0), (1.0, 0.04, 0.02), e, emit=40, rough=0.2)
            g.scale = (0.01, 0.01, 0.01)
            self.red.append(g)
        self.red_light = _glow_light("priest_eyes", (0, -0.6, 0.15), (1.0, 0.1, 0.05), 0.0, self.head, radius=0.2)

    def glow(self, frame, on=True, energy=60):
        for g in self.red:
            key(g, frame, scale=1.0 if on else 0.01)
        key_energy(self.red_light, frame, energy if on else 0.0)

    def chirp(self, frame):
        self.glow(max(1, frame - 1), False)
        self.glow(frame, True, 120)
        self.glow(frame + 8, True, 40)
        key(self.mouth, max(1, frame - 1), scale=(1, 1, 1))
        key(self.mouth, frame, scale=(0.5, 1, 5.0))
        key(self.mouth, frame + 5, scale=(1, 1, 1))
        key(self.head, max(1, frame - 1), rot=(0, 0, 0))
        key(self.head, frame, rot=(math.radians(-12), 0, math.radians(6)))
        key(self.head, frame + 6, rot=(0, 0, 0))


def grave(loc, s=1.0):
    """Fresh dirt mound with a little wooden cross. Returns (mound, glow_light)."""
    m = dirt_mound(loc, s * 0.8)
    m.scale = (0.9, 1.4, 1.0)
    wood = (0.5, 0.35, 0.2)
    box((0.07, 0.07, 0.8), (loc[0], loc[1] + 1.25 * s, 0.4), wood)
    box((0.42, 0.07, 0.07), (loc[0], loc[1] + 1.25 * s, 0.6), wood)
    glow = _glow_light("grave_glow", (loc[0], loc[1], 0.55), (1.0, 0.08, 0.04), 0.0)
    return m, glow


def suitcase(parent=None, loc=(0, 0, 0), color=(0.75, 0.2, 0.25)):
    root = empty("suitcase", loc, parent)
    box((0.5, 0.18, 0.38), (0, 0, -0.27), color, root, bevel=0.03)
    box((0.14, 0.03, 0.08), (0, 0, -0.04), (0.15, 0.15, 0.15), root, bevel=0.01)
    for x in (-0.12, 0.12):
        box((0.04, 0.185, 0.385), (x, 0, -0.27), tuple(c * 0.7 for c in color), root, bevel=0.005)
    return root


def match_stick(parent=None, loc=(0, 0, 0), lit=True):
    root = empty("match", loc, parent)
    cyl(0.008, 0.16, (0, 0, 0.05), (0.92, 0.82, 0.6), root)
    ball(0.015, (0, 0, 0.135), (0.7, 0.1, 0.08), root)
    flame = None
    if lit:
        flame = ball(0.03, (0, 0, 0.175), (1.0, 0.6, 0.15), root, scale=(1, 1, 1.8), emit=20)
        _glow_light("match_light", (0, -0.1, 0.2), (1.0, 0.55, 0.2), 25, root, radius=0.05)
    return root, flame


def flames(center, n, f1, spread=(1.5, 0.5), height=1.2, seed=1, light=2500):
    """A flickering bonfire of emissive cones + flickering orange light, frames 1..f1."""
    r = random.Random(seed)
    root = empty("flames", center)
    cols = [(1.0, 0.35, 0.05), (1.0, 0.55, 0.1), (1.0, 0.8, 0.25)]
    for i in range(n):
        x, y = r.uniform(-spread[0], spread[0]), r.uniform(-spread[1], spread[1])
        h = height * r.uniform(0.5, 1.1)
        c = cone(0.18 * h, 0.0, h, (x, y, h / 2), cols[i % 3], root, emit=8 + 6 * (i % 3))
        c.scale = (1, 1, 1)
        ph = r.randint(0, 6)
        for f in range(1 + ph % 3, f1 + 1, 3):
            k = r.uniform(0.75, 1.25)
            key(c, f, scale=(r.uniform(0.85, 1.1), r.uniform(0.85, 1.1), k),
                loc=(x + r.uniform(-0.05, 0.05), y, h * k / 2))
    lo = _glow_light("fire_light", (0, -1.5, height * 0.8), (1.0, 0.45, 0.12), light, root, radius=1.0)
    for f in range(1, f1 + 1, 2):
        key_energy(lo, f, light * r.uniform(0.75, 1.2))
    return root


def smoke_puffs(center, f1, n=10, rise=4.0, seed=2, size=0.5):
    r = random.Random(seed)
    for i in range(n):
        f0 = 1 + int(i * f1 / n) - 30
        p0 = (center[0] + r.uniform(-1, 1), center[1] + r.uniform(-0.5, 0.5), center[2])
        b = ball(size * r.uniform(0.7, 1.3), p0, (0.035, 0.033, 0.033), seg=12, rough=1.0)
        fa = max(1, f0)
        t0 = (fa - f0) / 60
        key(b, fa, loc=(p0[0], p0[1], p0[2] + rise * t0), scale=0.4 + t0)
        key(b, f0 + 60, loc=(p0[0] + r.uniform(-1, 1), p0[1], p0[2] + rise), scale=1.6)


def _aurora_mat():
    m = bpy.data.materials.new("aurora")
    m.use_nodes = True
    m.blend_method = "BLEND"
    try:
        m.shadow_method = "NONE"
    except AttributeError:
        pass
    nt = m.node_tree
    for nd in list(nt.nodes):
        nt.nodes.remove(nd)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = 3.0
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")         # alpha along height
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0, 0, 0, 1)
    ramp.color_ramp.elements[1].position = 1.0
    ramp.color_ramp.elements[1].color = (0, 0, 0, 1)
    e = ramp.color_ramp.elements.new(0.25)
    e.color = (0.85, 0.85, 0.85, 1)
    col = nt.nodes.new("ShaderNodeValToRGB")          # colour along height: green -> violet
    col.color_ramp.elements[0].color = (0.1, 1.0, 0.45, 1)
    col.color_ramp.elements[1].color = (0.55, 0.2, 1.0, 1)
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    nt.links.new(sep.outputs["Z"], col.inputs["Fac"])
    nt.links.new(col.outputs["Color"], em.inputs["Color"])
    nt.links.new(ramp.outputs["Color"], mix.inputs["Fac"])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    return m


def iceland_set(fire=False):
    """Snowy night under the northern lights, mountains, stars and a little red house at (0, 8, 0)."""
    reset_scene(sky=(0.03, 0.05, 0.14), sky_strength=0.8, sun_energy=0.25, sun_angle=(55, 0, 150))
    g = box((300, 300, 0.2), (0, 0, -0.1), (0.85, 0.9, 0.98), bevel=0)
    g.data.materials[0] = noise_mat((0.9, 0.94, 1.0), (0.75, 0.8, 0.9), scale=0.4, rough=0.6)
    r = random.Random(7)
    for i in range(9):                                                    # mountains
        x = -70 + i * 17 + r.uniform(-4, 4)
        h = r.uniform(14, 26)
        cone(h * 0.9, 0, h, (x, 85 + r.uniform(-8, 8), h / 2), (0.18, 0.2, 0.28))
        cone(h * 0.27, 0, h * 0.3, (x, 85 - 0.01, h * 0.85 + 0.0), (0.92, 0.94, 1.0))
    for i in range(120):                                                  # stars
        ball(r.uniform(0.08, 0.2), (r.uniform(-90, 90), r.uniform(100, 120), r.uniform(15, 70)),
             (1, 1, 0.95), emit=6, seg=6)
    am = _aurora_mat()                                                    # aurora ribbons
    for band, (y, z0, amp) in enumerate(((70, 18, 8), (90, 24, 12))):
        for k in range(26):
            x = -60 + k * 5
            yy = y + amp * math.sin(k * 0.45 + band)
            o = box((5.2, 0.05, 18 + 6 * math.sin(k * 0.7)), (x, yy, z0 + 9), (0.2, 1, 0.5), bevel=0)
            o.data.materials[0] = am
            o.rotation_euler = (0, 0, math.cos(k * 0.45 + band) * 0.5)
    hz = house((0, 8, 0), w=5, d=4, h=3, wall=(0.72, 0.12, 0.1), roof=(0.15, 0.15, 0.18))
    for x in (-1.25, 1.25):                                               # warm lit windows
        box((0.92, 0.05, 0.92), (x, 5.97, 1.86), (1.0, 0.8, 0.45), emit=2.5 if not fire else 6, bevel=0)
    box((5.4, 4.4, 0.25), (0, 8, 3.2), (0.95, 0.97, 1.0), bevel=0.05)    # snow on the roof edge
    for x in (-6, 5.5, 9):                                                # snowy pines
        cone(1.0, 0, 3.0, (x, 10 + x * 0.2, 1.6), (0.12, 0.3, 0.2))
        cone(0.6, 0, 1.4, (x, 10 + x * 0.2, 3.2), (0.92, 0.95, 1.0))
    return hz


# ---------------------------------------------------------------- episode 6 (self-checkout) props
def key_input(inp, frame, value):
    inp.default_value = value
    inp.keyframe_insert("default_value", frame=frame)


def unique_emit_mat(rgb, strength=2.0, name="screen"):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1)
    p.inputs["Roughness"].default_value = 0.3
    p.inputs["Emission Color"].default_value = (*rgb, 1)
    p.inputs["Emission Strength"].default_value = strength
    return m


def supermarket_set():
    reset_scene(sky=(0.92, 0.94, 0.96), sky_strength=0.55, sun_energy=0.4)
    floor = box((40, 40, 0.2), (0, 0, -0.1), (0.9, 0.9, 0.88), bevel=0)
    floor.data.materials[0] = noise_mat((0.92, 0.92, 0.9), (0.82, 0.83, 0.82), scale=2.0, rough=0.25)
    box((40, 0.2, 6), (0, 7, 3), (0.94, 0.95, 0.93), bevel=0)
    box((40, 0.05, 0.5), (0, 6.88, 2.9), (0.15, 0.55, 0.35), bevel=0)                    # green stripe
    r = random.Random(11)
    cols = [(0.9, 0.2, 0.2), (0.95, 0.75, 0.15), (0.2, 0.5, 0.9), (0.25, 0.75, 0.35), (0.95, 0.5, 0.15),
            (0.85, 0.85, 0.9), (0.6, 0.3, 0.7)]
    for x0 in (-6.5, -2.5, 2.5, 6.5):                                                      # shelving aisles
        box((3.4, 0.9, 2.2), (x0, 5.6, 1.1), (0.75, 0.77, 0.8), bevel=0.01, metal=0.3)
        for z in (0.35, 0.95, 1.55, 2.1):
            x = x0 - 1.55
            while x < x0 + 1.5:
                w = r.uniform(0.18, 0.34)
                h = r.uniform(0.25, 0.42) if z < 2 else r.uniform(0.15, 0.3)
                box((w * 0.92, 0.3, h), (x + w / 2, 5.1, z + h / 2), r.choice(cols), bevel=0.01, rough=0.5)
                x += w
    for x in range(-12, 13, 4):                                                            # fluorescent tubes
        for y in (-2, 2.5):
            box((2.2, 0.25, 0.06), (x, y, 4.2), (1, 1, 1), emit=6, bevel=0)
    for (x, y) in ((-3, -1), (3, -1), (0, 3)):
        _glow_light("fluo", (x, y, 3.8), (0.95, 1.0, 1.0), 260, radius=1.5)


def self_checkout(loc, rot_z=0.0, wig=False):
    """Self-checkout kiosk facing -Y with a screen face. Returns dict(root, screen_mat, eyes, mouth, lids,
    beacon, bag_shelf_z, arm (gavel pivot or None), slot)."""
    root = empty("kiosk", loc)
    root.rotation_euler = (0, 0, rot_z)
    body_c = (0.2, 0.22, 0.26)
    box((0.62, 0.5, 1.05), (0, 0, 0.525), body_c, root, bevel=0.03)
    box((0.66, 0.52, 0.06), (0, -0.02, 1.08), (0.12, 0.12, 0.14), root, bevel=0.01)        # scanner top
    box((0.36, 0.3, 0.012), (0, -0.04, 1.115), (0.25, 0.05, 0.05), root, emit=1.5, bevel=0)  # red scan glass
    cyl(0.05, 0.5, (0, 0.18, 1.35), body_c, root)
    scr = empty("screen", (0, 0.1, 1.62), root)
    scr.rotation_euler = (math.radians(-12), 0, 0)
    box((0.56, 0.06, 0.44), (0, 0.0, 0), (0.08, 0.08, 0.1), scr, bevel=0.02)
    sm = unique_emit_mat((0.25, 0.55, 0.95), 1.6)
    s = box((0.5, 0.01, 0.38), (0, -0.032, 0), (1, 1, 1), scr, bevel=0)
    s.data.materials[0] = sm
    eyes, lids = [], []
    for side in (-1, 1):
        e = box((0.07, 0.01, 0.07), (side * 0.11, -0.04, 0.05), (0.03, 0.03, 0.05), scr, bevel=0.01)
        eyes.append(e)
        lid = box((0.1, 0.012, 0.05), (side * 0.11, -0.042, 0.11), (0.08, 0.08, 0.1), scr, bevel=0)
        lids.append(lid)
    mouth = box((0.16, 0.01, 0.02), (0, -0.04, -0.09), (0.03, 0.03, 0.05), scr, bevel=0.005)
    beacon = cyl(0.05, 0.08, (0.22, 0.1, 1.9), (1.0, 0.45, 0.05), root, emit=0.5)
    # bagging area to the right
    box((0.05, 0.05, 0.85), (0.6, 0.1, 0.425), (0.6, 0.62, 0.65), root, metal=0.7)
    box((0.6, 0.5, 0.05), (0.85, 0.0, 0.85), (0.6, 0.62, 0.65), root, bevel=0.01, metal=0.6, rough=0.3)
    box((0.04, 0.04, 0.5), (0.85, 0.22, 1.1), (0.6, 0.62, 0.65), root, metal=0.7)
    box((0.5, 0.04, 0.04), (0.85, 0.22, 1.35), (0.6, 0.62, 0.65), root, metal=0.7)
    slot = empty("receipt_slot", (-0.2, -0.27, 0.95), root)
    box((0.14, 0.02, 0.02), (0, 0, 0), (0.05, 0.05, 0.05), slot, bevel=0)
    arm = None
    if wig:
        for i in range(14):                                         # powdered judge wig
            a = i / 13 * math.pi
            ball(0.075, (math.cos(a) * 0.3, 0.12, 0.22 + math.sin(a) * 0.16), (0.96, 0.95, 0.9), scr, rough=0.9)
        for side in (-1, 1):
            for k in range(3):
                ball(0.06, (side * 0.31, 0.1, 0.1 - k * 0.11), (0.96, 0.95, 0.9), scr, rough=0.9)
        arm = empty("gavel_arm", (0.34, -0.05, 1.3), root)
        cyl(0.02, 0.35, (0.0, -0.17, 0), (0.6, 0.62, 0.65), arm, rot=(math.pi / 2, 0, 0), metal=0.7)
        cyl(0.04, 0.16, (0.0, -0.36, 0), (0.4, 0.24, 0.12), arm, rot=(0, math.pi / 2, 0))
    return {"root": root, "screen_mat": sm, "eyes": eyes, "lids": lids, "mouth": mouth, "beacon": beacon,
            "arm": arm, "slot": slot, "screen": scr}


def screen_state(k, frame, rgb, strength=1.6):
    inp = k["screen_mat"].node_tree.nodes["Principled BSDF"].inputs
    key_input(inp["Emission Color"], frame, (*rgb, 1))
    key_input(inp["Base Color"], frame, (*rgb, 1))
    key_input(inp["Emission Strength"], frame, strength)


SCREEN_BLUE, SCREEN_YELLOW, SCREEN_RED, SCREEN_GREEN = (0.25, 0.55, 0.95), (1.0, 0.8, 0.1), (1.0, 0.1, 0.08), (0.2, 0.9, 0.35)


def kiosk_glare(k, frame, angry=True):
    """Narrow the screen eyes (angry stare) from `frame`."""
    for side, lid in zip((-1, 1), k["lids"]):
        key(lid, frame - 1, loc=(side * 0.11, -0.042, 0.11), rot=(0, 0, 0))
        key(lid, frame + 2, loc=(side * 0.11, -0.042, 0.08), rot=(0, side * (0.35 if angry else 0), 0))


def banana(loc, s=1.0, kind="dad", rot_z=0.0):
    """A banana person standing on its little legs, facing -Y. kind: dad (mustache), widow (veil, tissue),
    kid (bib, fork). Returns dict(root, mouth, armR, armL, body)."""
    root = empty("banana_" + kind, loc)
    root.scale = (s, s, s)
    root.rotation_euler = (0, 0, rot_z)
    body = empty("banana_body", (0, 0, 0.07), root)
    R, yel = 0.17, (0.98, 0.83, 0.2)
    pts = []
    for i in range(9):
        a = -0.75 + 1.5 * i / 8
        x, z = R - R * math.cos(a) - 0.02, R * math.sin(a) + 0.13
        r = 0.048 * (1 - 0.55 * abs(a) / 0.75)
        ball(r, (x, 0, z), yel, body, rough=0.45, seg=16)
        pts.append((x, z))
    ball(0.012, (pts[0][0], 0, pts[0][1] - 0.02), (0.3, 0.2, 0.08), body)
    cyl(0.01, 0.04, (pts[-1][0], 0, pts[-1][1] + 0.025), (0.45, 0.4, 0.15), body)       # stem
    fz = 0.15
    for side in (-1, 1):
        ball(0.017, (side * 0.02 + 0.003, -0.04, fz), (1, 1, 1), body, rough=0.3)
        ball(0.008, (side * 0.02 + 0.003, -0.054, fz - 0.002), (0.02, 0.02, 0.02), body)
    mouth = box((0.022, 0.006, 0.006), (0.003, -0.045, fz - 0.04), (0.35, 0.08, 0.08), body, bevel=0.002)
    arms = []
    for side in (-1, 1):
        piv = empty(f"barm{side}", (side * 0.045, -0.005, 0.12), body)
        cyl(0.005, 0.07, (0, 0, -0.035), (0.15, 0.12, 0.1), piv)
        ball(0.009, (0, 0, -0.07), (1, 1, 1), piv)                                       # cartoon glove
        piv.rotation_euler = (0, side * 0.35, 0)
        arms.append(piv)
        cyl(0.005, 0.07, (side * 0.015, 0, 0.035), (0.15, 0.12, 0.1), root)              # legs
        box((0.022, 0.03, 0.01), (side * 0.015, -0.008, 0.005), (0.15, 0.12, 0.1), root, bevel=0.003)
    if kind == "dad":
        box((0.04, 0.008, 0.01), (0.003, -0.048, fz - 0.022), (0.3, 0.18, 0.08), body, bevel=0.004)
    if kind == "widow":
        cone(0.06, 0.035, 0.09, (pts[-1][0] - 0.005, 0.0, pts[-1][1] - 0.03), (0.04, 0.04, 0.05), body)
        cyl(0.07, 0.008, (pts[-1][0] - 0.005, 0, pts[-1][1] + 0.01), (0.04, 0.04, 0.05), body)
        ball(0.016, (0, 0, -0.075), (1, 1, 1), arms[1], rough=0.9)                       # tissue
    if kind == "kid":
        box((0.05, 0.006, 0.05), (0.003, -0.05, 0.08), (1, 1, 1), body, bevel=0.004)     # bib
        f = empty("fork", (0, 0, -0.075), arms[1])
        cyl(0.003, 0.08, (0, 0, 0.03), (0.75, 0.75, 0.78), f, metal=0.9, rough=0.3)
        for dx in (-0.006, 0, 0.006):
            cyl(0.0015, 0.02, (dx, 0, 0.078), (0.75, 0.75, 0.78), f, metal=0.9, rough=0.3)
    return {"root": root, "mouth": mouth, "armL": arms[1], "armR": arms[0], "body": body}


def scream(b, f0, f1, rate=3):
    f, o = f0, True
    while f <= f1:
        key(b["mouth"], f, scale=(1.2, 1, 6.0) if o else (1.0, 1, 4.0))
        o = not o
        f += rate
    key(b["mouth"], f1 + 2, scale=(1, 1, 1))


def roast_person(loc=(0, 0, 0)):
    """You, roasted golden brown from the neck down, with paper frills on the feet."""
    gold = (0.62, 0.32, 0.1)
    p = Person("you", shirt=gold, pants=gold, loc=loc)
    for side in ("R", "L"):
        kn = p.joints["knee" + side]
        cyl(0.075, 0.08, (0, -0.06, -0.55), (1, 1, 1), kn, rough=0.9)
        torus(0.08, 0.012, (0, -0.06, -0.59), (1, 1, 1), kn)
    for o in p.torso.children_recursive:                       # glossy roast
        if o.type == "MESH" and o.data.materials and tuple(o.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value)[:3] == gold:
            o.data.materials[0] = mat(gold, rough=0.25)
    return p


def rotisserie_case(loc, w=3.2):
    """Stainless hot case with heat lamps, back wall and a $7.99 sign. Spit axis at z=1.35 along X."""
    root = empty("hotcase", loc)
    steel = (0.7, 0.72, 0.75)
    box((w, 1.2, 0.9), (0, 0, 0.45), steel, root, metal=0.7, rough=0.3)
    box((w, 0.08, 2.0), (0, 0.6, 1.9), (0.22, 0.23, 0.25), root, metal=0.6, rough=0.35, bevel=0)  # back panel
    box((w + 0.1, 1.3, 0.2), (0, 0, 2.9), steel, root, metal=0.7, rough=0.3)
    for x in (-w / 2, w / 2):
        box((0.08, 1.2, 2.1), (x, 0, 1.95), steel, root, metal=0.7, rough=0.3)
    for x in (-w / 4, w / 4):
        box((w / 2.4, 0.15, 0.05), (x, 0, 2.77), (1.0, 0.35, 0.1), root, emit=5, bevel=0)  # heat lamps
        _glow_light("heat", (x, -0.3, 2.5), (1.0, 0.6, 0.3), 110, root, radius=0.6)
    cyl(0.02, w, (0, 0, 1.35), (0.85, 0.85, 0.88), root, rot=(0, math.pi / 2, 0), metal=0.9, rough=0.2)
    for z in (0.95, 2.35):                                          # normal chickens above and below
        cyl(0.015, w, (0, 0.15, z), (0.85, 0.85, 0.88), root, rot=(0, math.pi / 2, 0), metal=0.9, rough=0.2)
        for x in (-1.1, -0.55, 0.55, 1.1):
            ball(0.17, (x, 0.15, z), (0.62, 0.32, 0.1), root, scale=(1.2, 1, 0.9), rough=0.25)
    sign = text("$7.99", (w / 2 - 0.45, -0.62, 0.55), (0.95, 0.15, 0.1), size=0.28, parent=root)
    box((0.85, 0.02, 0.4), (w / 2 - 0.45, -0.605, 0.55), (1, 0.95, 0.4), root, bevel=0)
    return root


def spit_person(case_loc, f1, period=120, phase=0.0):
    """Skewer `you` horizontally on the case's main spit and rotate (face to camera at rotation 0)."""
    spit = empty("spit", (case_loc[0], case_loc[1], case_loc[2] + 1.35))
    you = roast_person(loc=(-1.05, 0.0, 0.0))
    you.root.parent = spit
    you.root.rotation_euler = (0, math.radians(90), 0)
    for f in range(1, f1 + 1, 6):
        key(spit, f, rot=(2 * math.pi * ((f - 1) / period + phase), 0, 0))
    for fc in spit.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    return spit, you


def courtroom_set():
    reset_scene(sky=(0.6, 0.5, 0.4), sky_strength=0.5, sun_energy=0.8, sun_angle=(55, 0, 20))
    wood, dark = (0.45, 0.28, 0.15), (0.3, 0.18, 0.1)
    floor = box((30, 30, 0.2), (0, 0, -0.1), (0.5, 0.33, 0.2), bevel=0)
    floor.data.materials[0] = noise_mat((0.5, 0.33, 0.2), (0.42, 0.27, 0.16), scale=3.0, rough=0.5)
    box((30, 0.2, 7), (0, 4.5, 3.5), (0.62, 0.45, 0.3), bevel=0)
    for x in range(-12, 13, 2):
        box((0.08, 0.1, 7), (x, 4.38, 3.5), dark, bevel=0)
    cyl(0.6, 0.05, (0, 4.37, 3.6), (0.85, 0.7, 0.3), rot=(math.pi / 2, 0, 0), metal=0.8, rough=0.3)  # seal
    box((2.6, 1.0, 1.45), (0, 2.6, 0.725), wood, bevel=0.03)                               # bench
    box((2.8, 1.1, 0.08), (0, 2.55, 1.49), dark, bevel=0.02)
    box((1.0, 0.8, 0.7), (0, 3.4, 0.35), dark, bevel=0)                                     # kiosk platform
    box((0.9, 0.8, 1.0), (-2.0, 2.4, 0.5), wood, bevel=0.03)                               # witness stand
    box((1.0, 0.9, 0.06), (-2.0, 2.38, 1.02), dark, bevel=0.01)
    box((2.2, 1.0, 0.08), (1.4, 0.2, 0.78), wood, bevel=0.02)                              # defense table
    for x in (0.4, 2.4):
        for y in (-0.2, 0.6):
            box((0.08, 0.08, 0.76), (x, y, 0.38), dark)
    _glow_light("court", (0, -2, 4), (1.0, 0.9, 0.75), 700, radius=2)


def papers(loc, n=6, parent=None, seed=3):
    r = random.Random(seed)
    for i in range(n):
        box((0.21, 0.29, 0.003), (loc[0] + r.uniform(-0.15, 0.15), loc[1] + r.uniform(-0.1, 0.1), loc[2] + i * 0.004),
            (0.97, 0.97, 0.95), parent, rot=(0, 0, r.uniform(-0.4, 0.4)), bevel=0)


def barcode(person):
    """Barcode tattoo on the forehead."""
    r = random.Random(5)
    x = -0.06
    while x < 0.06:
        w = r.choice((0.004, 0.006, 0.01))
        box((w, 0.01, 0.045), (x, -0.165, 0.245), (0.03, 0.03, 0.03), person.head, bevel=0)
        x += w + r.choice((0.004, 0.006))


def prison_set():
    reset_scene(sky=(0.55, 0.75, 1.0), sky_strength=1.0, sun_energy=3.2, sun_angle=(45, 0, 30))
    ground((0.5, 0.5, 0.5), textured=True)
    grey = (0.62, 0.62, 0.6)
    box((6, 1.0, 5), (-4.5, 3, 2.5), grey, bevel=0)
    box((6, 1.0, 5), (4.5, 3, 2.5), grey, bevel=0)
    box((3, 1.0, 1.6), (0, 3, 4.2), grey, bevel=0)
    for x in [-1.2 + 0.3 * i for i in range(9)]:                       # gate bars, open
        cyl(0.03, 3.4, (x + 1.9, 2.6, 1.7), (0.3, 0.3, 0.32), metal=0.8)
    text("BAGGING AREA", (0, 2.45, 4.45), (0.15, 0.15, 0.18), size=0.3)
    text("CORRECTIONAL FACILITY", (0, 2.45, 4.05), (0.15, 0.15, 0.18), size=0.22)
    for x in (-7.5, 7.5):
        cyl(0.05, 1.0, (x, 3, 5.5), (0.3, 0.3, 0.3))
        torus(0.25, 0.03, (x, 3, 6.0), (0.75, 0.75, 0.78), rot=(math.pi / 2, 0, 0), metal=0.8)  # razor wire


def deli_set():
    reset_scene(sky=(0.92, 0.94, 0.96), sky_strength=0.55, sun_energy=0.4)
    floor = box((30, 30, 0.2), (0, 0, -0.1), (0.85, 0.85, 0.82), bevel=0)
    floor.data.materials[0] = noise_mat((0.88, 0.88, 0.85), (0.78, 0.78, 0.76), scale=2.0, rough=0.3)
    box((30, 0.2, 6), (0, 3.2, 3), (0.95, 0.92, 0.85), bevel=0)
    for x in range(-8, 9, 1):
        box((0.5, 0.02, 0.5), (x + 0.25, 3.08, 1.3), (0.85, 0.2, 0.2) if x % 2 else (1, 1, 1), bevel=0)  # tiles
    text("DELI", (0, 3.05, 3.0), (0.85, 0.15, 0.12), size=0.7)
    box((4, 0.9, 1.1), (0, 1.0, 0.55), (0.92, 0.92, 0.94), bevel=0.02, metal=0.3)            # counter
    box((4, 0.05, 0.45), (0, 0.55, 1.33), (0.7, 0.85, 0.9), rough=0.05, bevel=0)               # glass
    r = random.Random(4)
    for x in [-1.6 + 0.4 * i for i in range(9)]:
        cyl(0.12, 0.3, (x, 0.95, 1.2), r.choice([(0.85, 0.5, 0.5), (0.75, 0.3, 0.25), (0.95, 0.85, 0.6)]),
            rot=(0, math.pi / 2, 0))
    for (x, y) in ((-2, -1), (2, -1), (0, 2)):
        _glow_light("fluo", (x, y, 3.8), (0.95, 1.0, 1.0), 240, radius=1.5)


def price_gun(parent, loc=(0, 0, 0), rot=(0, 0, 0)):
    root = empty("price_gun", loc, parent)
    root.rotation_euler = rot
    box((0.06, 0.2, 0.1), (0, -0.07, 0.04), (0.9, 0.45, 0.1), root, bevel=0.015)
    box((0.04, 0.05, 0.1), (0, 0.0, -0.04), (0.2, 0.2, 0.22), root, bevel=0.01)
    laser = cyl(0.004, 1.0, (0, -0.67, 0.04), (1, 0.05, 0.05), root, rot=(math.pi / 2, 0, 0), emit=20)
    return root, laser


# ---------------------------------------------------------------- ep008: Todd / the bathroom
# Layout: room x in [-1.25, 1.25], open front at y=-1.5, back wall y=1.3, ceiling 2.5.
#   door in the back wall (x -0.35..0.45, hinge on the right, swings OUT into the hallway)
#   toilet against the right wall facing -X, tub along the left wall, window above the tub
BATH_WALL = (0.6, 0.8, 0.78)
HALL_WALL = (0.86, 0.78, 0.62)
SIDING = (0.9, 0.86, 0.74)
PORCELAIN = (0.95, 0.95, 0.96)
BRASS = (0.88, 0.66, 0.26)
DOOR_C = (0.93, 0.91, 0.86)
FOAM = (0.07, 0.07, 0.08)
TODD_SKIN = SKIN
DOOR_X0, DOOR_X1, DOOR_TOP = -0.35, 0.45, 2.05
WIN_Y0, WIN_Y1, WIN_Z0, WIN_Z1 = 0.2, 0.84, 1.35, 2.05
VENT_XY = (0.3, 0.3)


def checker_mat(c1, c2, scale=4.0, rough=0.3):
    m = bpy.data.materials.new("checker")
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    ch = nt.nodes.new("ShaderNodeTexChecker")
    ch.inputs["Color1"].default_value = (*c1, 1)
    ch.inputs["Color2"].default_value = (*c2, 1)
    ch.inputs["Scale"].default_value = scale
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(tc.outputs["Object"], ch.inputs["Vector"])
    nt.links.new(ch.outputs["Color"], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = rough
    return m


def _wall(run, at, span, h, hole=None, t=0.12, color=BATH_WALL):
    """A wall along X (run='x', at=y) or along Y (run='y', at=x), with an optional (u0, u1, z0, z1) hole."""
    a, b = span
    out = []

    def piece(u0, u1, z0, z1):
        if u1 - u0 < 1e-3 or z1 - z0 < 1e-3:
            return
        cu, cz = (u0 + u1) / 2, (z0 + z1) / 2
        if run == "x":
            out.append(box((u1 - u0, t, z1 - z0), (cu, at, cz), color, bevel=0))
        else:
            out.append(box((t, u1 - u0, z1 - z0), (at, cu, cz), color, bevel=0))
    if hole is None:
        piece(a, b, 0, h)
    else:
        u0, u1, z0, z1 = hole
        piece(a, u0, 0, h)
        piece(u1, b, 0, h)
        piece(u0, u1, 0, z0)
        piece(u0, u1, z1, h)
    return out


def toilet(loc, rot_z=0.0):
    """Faces -Y in local space (rotate it). Seat top at ~0.5."""
    root = empty("toilet", loc)
    root.rotation_euler = (0, 0, rot_z)
    cyl(0.13, 0.3, (0, -0.02, 0.15), PORCELAIN, root, rough=0.15)
    ball(0.23, (0, -0.08, 0.36), PORCELAIN, root, scale=(1, 1.25, 0.55), rough=0.15)
    seat = torus(0.19, 0.032, (0, -0.08, 0.475), PORCELAIN, root, rough=0.2)
    seat.scale = (1, 1.22, 1)
    box((0.48, 0.2, 0.42), (0, 0.22, 0.72), PORCELAIN, root, bevel=0.03, rough=0.15)
    box((0.5, 0.22, 0.04), (0, 0.22, 0.95), PORCELAIN, root, bevel=0.015, rough=0.15)
    box((0.36, 0.025, 0.42), (0, 0.105, 0.7), PORCELAIN, root, rot=(-0.12, 0, 0), bevel=0.02, rough=0.2)  # lid up
    cyl(0.012, 0.07, (-0.2, 0.1, 0.86), (0.8, 0.8, 0.82), root, rot=(0, math.pi / 2, 0), metal=0.8, rough=0.2)
    return root


def bathtub(x0=-1.19, x1=-0.5, y0=-1.0, y1=1.24, h=0.55):
    cx, cy, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    box((w, d, h), (cx, cy, h / 2), PORCELAIN, bevel=0.05, rough=0.15)
    box((w - 0.14, d - 0.14, 0.02), (cx, cy, h + 0.002), (0.78, 0.86, 0.9), bevel=0.04, rough=0.1)  # basin
    cyl(0.012, d, (x1 - 0.02, cy, 2.1), (0.8, 0.8, 0.82), rot=(math.pi / 2, 0, 0), metal=0.8)       # curtain rod
    for i in range(6):                                                                                # bunched curtain
        cyl(0.05, 1.5, (x1 - 0.04 + 0.02 * (i % 2), y1 - 0.08 - i * 0.07, 1.33), (0.98, 0.85, 0.3), rough=0.8)
    rubber_duck((x1 - 0.06, y0 + 0.3, h + 0.01), s=0.7)


def door_parts(hinges_inside=False):
    """The bathroom door on its hinge pivot. Returns dict(pivot, button, turn, bolt, deadbolt, sweep, pins, hinges)."""
    pv = empty("door_pivot", (DOOR_X1, 1.3, 0))
    W = DOOR_X1 - DOOR_X0
    box((W, 0.05, 1.98), (-W / 2, 0, 1.03), DOOR_C, pv, bevel=0.01)
    for sy in (-1, 1):
        for z in (0.55, 1.45):
            box((W - 0.2, 0.012, 0.7), (-W / 2, sy * 0.027, z), tuple(c * 0.93 for c in DOOR_C), pv, bevel=0.006)
    kx = -W + 0.08
    for sy in (-1, 1):
        cyl(0.04, 0.012, (kx, sy * 0.03, 0.95), BRASS, pv, rot=(math.pi / 2, 0, 0), metal=0.8, rough=0.25)
        cyl(0.018, 0.06, (kx, sy * 0.055, 0.95), BRASS, pv, rot=(math.pi / 2, 0, 0), metal=0.8, rough=0.25)
        ball(0.045, (kx, sy * 0.09, 0.95), BRASS, pv, metal=0.8, rough=0.25)
    button = cyl(0.009, 0.02, (kx, -0.137, 0.95), (0.6, 0.45, 0.2), pv, rot=(math.pi / 2, 0, 0), metal=0.7)
    cyl(0.008, 0.004, (kx, 0.135, 0.95), (0.05, 0.05, 0.05), pv, rot=(math.pi / 2, 0, 0))       # release hole
    dead = empty("deadbolt", (kx, 0, 1.25), pv)
    cyl(0.05, 0.014, (0, -0.042, 0), BRASS, dead, rot=(math.pi / 2, 0, 0), metal=0.8, rough=0.25)
    turn = box((0.085, 0.03, 0.026), (0, -0.062, 0), BRASS, dead, bevel=0.008, metal=0.8, rough=0.25)
    cyl(0.03, 0.012, (0, 0.031, 0), BRASS, dead, rot=(math.pi / 2, 0, 0), metal=0.8, rough=0.25)
    bolt = box((0.06, 0.024, 0.03), (-0.04, 0, 0), BRASS, dead, bevel=0.004, metal=0.8, rough=0.25)
    sweep = box((W - 0.02, 0.02, 0.06), (-W / 2, -0.036, 0.03), (0.08, 0.08, 0.08), pv, bevel=0.004, rough=0.9)
    sweep.scale = (1, 1, 0.001)                            # hidden until someone installs it
    sy = -1 if hinges_inside else 1
    pins, hinges = [], []
    for z in (0.3, 1.0, 1.7):
        hinges.append(cyl(0.018, 0.11, (0, sy * 0.036, z), BRASS, pv, metal=0.8, rough=0.25))
        box((0.07, 0.006, 0.09), (-0.04, sy * 0.028, z), BRASS, pv, bevel=0.002, metal=0.8, rough=0.3)
        pin = empty("pin", (DOOR_X1, 1.3 + sy * 0.036, z))
        cyl(0.006, 0.13, (0, 0, 0), (0.75, 0.6, 0.25), pin, metal=0.8)
        ball(0.016, (0, 0, 0.065), BRASS, pin, scale=(1, 1, 0.6), metal=0.8, rough=0.25)
        pins.append(pin)
    return dict(pivot=pv, button=button, turn=turn, bolt=bolt, deadbolt=dead, sweep=sweep, pins=pins, hinges=hinges)


def window_parts(state="glass"):
    """Window in the left wall. state: glass | open | frosted. Returns dict(glass, sash, bars)."""
    x, cy, cz = -1.25, (WIN_Y0 + WIN_Y1) / 2, (WIN_Z0 + WIN_Z1) / 2
    wy, hz = WIN_Y1 - WIN_Y0, WIN_Z1 - WIN_Z0
    white = (0.97, 0.97, 0.95)
    for (sy, sz, y, z) in ((wy + 0.12, 0.06, cy, WIN_Z0 - 0.03), (wy + 0.12, 0.06, cy, WIN_Z1 + 0.03),
                           (0.06, hz, WIN_Y0 - 0.03, cz), (0.06, hz, WIN_Y1 + 0.03, cz)):
        box((0.16, sy, sz), (x, y, z), white, bevel=0.005)
    box((0.12, wy + 0.2, 0.04), (x + 0.1, cy, WIN_Z0 - 0.04), white, bevel=0.005)          # inside sill
    box((0.12, wy + 0.2, 0.04), (x - 0.12, cy, WIN_Z0 - 0.04), white, bevel=0.005)         # outside sill
    sash = empty("sash", (x, cy, cz))
    if state == "frosted":
        glass = box((0.02, wy, hz), (0, 0, 0), (0.88, 0.92, 0.95), sash, bevel=0, emit=0.9, rough=0.9)
    else:
        glass = box((0.02, wy, hz), (0, 0, 0), (0.62, 0.8, 0.95), sash, bevel=0, emit=0.35, rough=0.05)
        box((0.03, wy, 0.04), (0, 0, 0), white, sash, bevel=0.004)                         # meeting rail
    if state == "open":
        sash.location.z += hz * 0.95
    bars = empty("bars", (x + 0.09, cy, cz))
    for i in range(5):
        cyl(0.013, hz, (0, -wy / 2 + wy * (i + 0.5) / 5, 0), (0.15, 0.15, 0.17), bars, metal=0.6, rough=0.4)
    for z in (-hz / 2 + 0.06, hz / 2 - 0.06):
        box((0.02, wy, 0.03), (0, 0, z), (0.15, 0.15, 0.17), bars, bevel=0.004, metal=0.6, rough=0.4)
    if state != "frosted":
        bars.scale = (0, 0, 0)
    return dict(glass=glass, sash=sash, bars=bars)


def foam_wall(origin, rot, u_range, v_range, cell=0.3, parent=None, skip=None):
    """Acoustic egg-crate foam: a grid of black pyramids on a wall. The returned empty's local Z is the
    wall normal, so animating its Z scale from 0 to 1 makes the foam 'grow' out of the wall."""
    root = empty("foam", origin, parent)
    root.rotation_euler = rot
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=cell * 0.7, radius2=0, depth=cell * 0.4)
    proto = bpy.context.active_object
    proto.data.materials.append(mat(FOAM, rough=0.95))
    mesh = proto.data
    bpy.data.objects.remove(proto)
    u = u_range[0] + cell / 2
    while u < u_range[1]:
        v = v_range[0] + cell / 2
        while v < v_range[1]:
            if not (skip and skip(u, v)):
                o = bpy.data.objects.new("pyr", mesh)
                bpy.context.scene.collection.objects.link(o)
                o.parent = root
                o.location = (u, v, cell * 0.2)
                o.rotation_euler = (0, 0, math.pi / 4)
            v += cell
        u += cell
    return root


def bathroom_set(ceiling=False, hinges_inside=False, window="glass", foam=False, outside=True, with_toilet=True):
    """Builds the bathroom + hallway (+ yard outside the window). Returns dict with door/window parts."""
    reset_scene(sky=(0.5, 0.72, 0.98), sky_strength=0.7, sun_energy=2.2, sun_angle=(50, 0, -50))
    fl = box((2.5, 2.9, 0.1), (0, -0.05, -0.044), PORCELAIN, bevel=0)
    fl.data.materials[0] = checker_mat((0.95, 0.95, 0.93), (0.22, 0.52, 0.58), scale=3.0, rough=0.25)
    hall = box((6, 4, 0.1), (0.5, 3.35, -0.044), (0.55, 0.4, 0.28), bevel=0)
    hall.data.materials[0] = noise_mat((0.55, 0.4, 0.28), (0.45, 0.32, 0.22), scale=1.5)
    if outside:
        ground(GRASS, size=60)
    # walls
    _wall("x", 1.3, (-1.31, 1.31), 2.5, hole=(DOOR_X0, DOOR_X1, 0, DOOR_TOP))
    _wall("x", 1.37, (-2.5, 3.5), 2.5, hole=(DOOR_X0, DOOR_X1, 0, DOOR_TOP), t=0.02, color=HALL_WALL)
    _wall("y", -1.25, (-1.56, 1.36), 2.5, hole=(WIN_Y0, WIN_Y1, WIN_Z0, WIN_Z1))
    _wall("y", -1.32, (-1.56, 1.36), 2.5, hole=(WIN_Y0, WIN_Y1, WIN_Z0, WIN_Z1), t=0.02, color=SIDING)
    _wall("y", 1.25, (-1.56, 1.36), 2.5)
    box((2.4, 0.12, 2.5), (0.5, 3.75, 1.25), HALL_WALL, bevel=0)                              # hallway end wall
    box((0.55, 0.03, 0.4), (-0.3, 3.68, 1.5), (0.35, 0.22, 0.12), bevel=0.01)                  # picture frame
    box((0.47, 0.035, 0.32), (-0.3, 3.68, 1.5), (0.45, 0.65, 0.85), bevel=0)
    # tile wainscot (inside faces, 1.1 m high) with a dark trim line
    tile = (0.93, 0.94, 0.91)
    for (sz, loc) in (((DOOR_X0 + 1.19, 0.02, 1.1), ((DOOR_X0 - 1.19) / 2, 1.235, 0.55)),
                      ((1.19 - DOOR_X1, 0.02, 1.1), ((DOOR_X1 + 1.19) / 2, 1.235, 0.55)),
                      ((0.02, 2.8, 1.1), (-1.185, -0.16, 0.55)), ((0.02, 2.8, 1.1), (1.185, -0.16, 0.55))):
        box(sz, loc, tile, bevel=0, rough=0.2)
        trim = (sz[0] + 0.004, sz[1] + 0.004, 0.04)
        box(trim, (loc[0], loc[1], 1.12), (0.18, 0.4, 0.45), bevel=0)
    # door frame trim (both faces)
    white = (0.97, 0.97, 0.95)
    for y in (1.23, 1.37):
        box((0.07, 0.03, DOOR_TOP + 0.04), (DOOR_X0 - 0.035, y, (DOOR_TOP + 0.04) / 2), white, bevel=0.004)
        box((0.07, 0.03, DOOR_TOP + 0.04), (DOOR_X1 + 0.035, y, (DOOR_TOP + 0.04) / 2), white, bevel=0.004)
        box((DOOR_X1 - DOOR_X0 + 0.14, 0.03, 0.07), ((DOOR_X0 + DOOR_X1) / 2, y, DOOR_TOP + 0.035), white, bevel=0.004)
    d = door_parts(hinges_inside)
    d.update(window_parts(window))
    if with_toilet:
        toilet((0.92, 0.3, 0), rot_z=-math.pi / 2)
    bathtub()
    cyl(0.055, 0.11, (1.13, -0.25, 0.75), (1, 1, 1), rot=(math.pi / 2, 0, 0), rough=0.9)       # toilet paper
    cyl(0.008, 0.16, (1.17, -0.25, 0.75), (0.8, 0.8, 0.82), rot=(math.pi / 2, 0, 0), metal=0.8)
    box((0.4, 0.04, 0.55), (0.85, 1.21, 1.35), (0.95, 0.55, 0.5), bevel=0.02, rough=0.95)       # towel
    if ceiling:
        vx, vy, hs = VENT_XY[0], VENT_XY[1], 0.22
        for (x0, x1, y0, y1) in ((-1.31, vx - hs, -1.56, 1.36), (vx + hs, 1.31, -1.56, 1.36),
                                 (vx - hs, vx + hs, -1.56, vy - hs), (vx - hs, vx + hs, vy + hs, 1.36)):
            box((x1 - x0, y1 - y0, 0.1), ((x0 + x1) / 2, (y0 + y1) / 2, 2.55), (0.92, 0.92, 0.9), bevel=0)
        box((0.7, 0.7, 0.6), (vx, vy, 2.95), (0.02, 0.02, 0.02), bevel=0)                      # dark duct
        grate = empty("grate", (vx, vy, 2.49))
        box((2 * hs + 0.06, 2 * hs + 0.06, 0.02), (0, 0, 0), (0.85, 0.85, 0.85), grate, bevel=0.005, metal=0.4)
        for i in range(6):
            box((2 * hs - 0.04, 0.025, 0.025), (0, -hs + 0.05 + i * (2 * hs - 0.1) / 5, -0.012), (0.3, 0.3, 0.32), grate, bevel=0)
        d["grate"] = grate
    else:
        box((2.62, 2.92, 0.1), (0, -0.1, 2.55), (0.92, 0.92, 0.9), bevel=0)
    box((6, 2.6, 0.1), (0.5, 2.6, 2.55), (0.92, 0.92, 0.9), bevel=0)                          # hallway ceiling
    box((0.3, 0.3, 0.06), (-0.2, -0.2, 2.48), (1, 0.95, 0.85), emit=3.0, bevel=0.02)           # light fixture
    _glow_light("bulb", (-0.2, -0.2, 2.3), (1.0, 0.86, 0.68), 70, radius=0.5)
    _glow_light("fill", (0.0, -1.7, 1.6), (0.9, 0.95, 1.0), 35, radius=1.0)
    _glow_light("hall", (0.3, 2.6, 2.2), (1.0, 0.85, 0.6), 45, radius=0.6)
    if outside:
        for (x, y, r) in ((-1.75, -0.5, 0.45), (-1.7, 1.6, 0.5), (-1.8, 2.4, 0.4)):
            ball(r, (x, y, r * 0.6), (0.25, 0.55, 0.25), scale=(1, 1, 0.8))                     # bushes
    if foam:
        add_foam(d)
    return d


def add_foam(d):
    """Black egg-crate foam on every wall + the door. Returns the wall roots (scale Z 0->1 to grow them)."""
    in_door = lambda u, v: DOOR_X0 - 0.05 < u < DOOR_X1 + 0.05 and v < DOOR_TOP + 0.05
    back = foam_wall((0, 1.235, 0), (math.pi / 2, 0, 0), (-1.19, 1.19), (0, 2.5), skip=in_door)
    left = foam_wall((-1.185, 0, 0), (math.pi / 2, 0, math.pi / 2), (-1.5, 1.24), (0, 2.5))
    right = foam_wall((1.185, 0, 0), (math.pi / 2, 0, -math.pi / 2), (-1.24, 1.5), (0, 2.5))
    door = foam_wall((0, -0.04, 0), (math.pi / 2, 0, 0), (-(DOOR_X1 - DOOR_X0) + 0.02, -0.02), (0.06, 2.0),
                     parent=d["pivot"])
    d["foam"] = dict(back=back, left=left, right=right, door=door)
    return d["foam"]


def grow(obj, frame, dur=6, axis=2):
    """Pop an object's scale on one axis from ~0 to 1 over `dur` frames (with a small overshoot)."""
    s0 = [1, 1, 1]
    s0[axis] = 0.001
    key(obj, 1, scale=tuple(s0))
    key(obj, frame, scale=tuple(s0))
    s1 = [1, 1, 1]
    s1[axis] = 1.25
    key(obj, frame + max(2, dur - 2), scale=tuple(s1))
    key(obj, frame + dur, scale=(1, 1, 1))


def cereal_bowl(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0):
    root = empty("bowl", loc, parent)
    root.rotation_euler = rot
    root.scale = (s, s, s)
    cone(0.06, 0.11, 0.08, (0, 0, 0.04), (0.2, 0.45, 0.85), root)
    cyl(0.1, 0.012, (0, 0, 0.072), (0.97, 0.96, 0.92), root, rough=0.3)
    r = random.Random(4)
    for _ in range(11):
        a, dd = r.uniform(0, 6.28), r.uniform(0, 0.075)
        torus(0.015, 0.007, (dd * math.cos(a), dd * math.sin(a), 0.08),
              r.choice([(0.95, 0.75, 0.2), (0.9, 0.3, 0.25), (0.4, 0.75, 0.3), (0.95, 0.55, 0.15)]), root)
    cyl(0.007, 0.18, (0.045, 0, 0.13), (0.8, 0.8, 0.82), root, rot=(0, 0.45, 0), metal=0.7, rough=0.25)  # spoon
    return root


TODD_BOWL = {"shoulderL": (-38, 0, 8), "elbowL": (-52, 0, 0)}     # x angles add to -90: the bowl stays level


class Todd(Person):
    """The roommate: messy hair, stained tank top, sweatpants, half-asleep eyes, ALWAYS has cereal."""

    def __init__(self, loc=(0, 0, 0), rot_z=0.0, bowl=True, **kw):
        super().__init__("todd", shirt=(0.96, 0.95, 0.9), pants=(0.48, 0.5, 0.56), hair=(0.32, 0.2, 0.1), loc=loc, **kw)
        self.root.rotation_euler = (0, 0, rot_z)
        for tag in "RL":                                   # tank top: bare upper arms
            for o in self.joints["shoulder" + tag].children:
                if o.type == "MESH":
                    o.data.materials[0] = mat(SKIN)
        for (x, z, r, c) in ((0.1, 0.4, 0.06, (0.72, 0.52, 0.22)), (-0.1, 0.2, 0.045, (0.95, 0.55, 0.12)),
                             (0.02, 0.52, 0.035, (0.55, 0.35, 0.2)), (-0.05, 0.33, 0.03, (0.72, 0.52, 0.22))):
            ball(r, (x, -0.13, z), c, self.torso, scale=(1, 0.18, 0.85))                # stains + cheeto dust
        r = random.Random(8)
        hair = (0.32, 0.2, 0.1)
        for _ in range(11):                                # messy tufts
            a, el = r.uniform(0, 2 * math.pi), r.uniform(0.35, 1.25)
            p = (0.17 * math.cos(a) * math.cos(el), 0.03 + 0.17 * math.sin(a) * math.cos(el), 0.19 + 0.14 * math.sin(el))
            cone(0.055, 0.0, 0.13, p, hair, self.head, rot=(r.uniform(-0.9, 0.9), r.uniform(-0.9, 0.9), 0))
        self.lids = []
        for side in (-1, 1):                               # droopy half-closed lids
            self.lids.append(ball(0.05, (side * 0.062, -0.14, 0.172), SKIN, self.head, scale=(1.0, 1.0, 0.5)))
        ball(0.06, (0, -0.14, 0.0), (0.42, 0.3, 0.2), self.head, scale=(1.25, 0.55, 0.55))   # scruff
        self.bowl = cereal_bowl(self.hand("L"), (0, -0.045, 0.0), rot=(math.pi / 2, 0, 0)) if bowl else None

    def pose(self, frame, name_or_dict, **kw):
        p = dict(POSES[name_or_dict] if isinstance(name_or_dict, str) else name_or_dict)
        if self.bowl is not None:
            for k_, v in TODD_BOWL.items():
                p.setdefault(k_, v)
        super().pose(frame, p, **kw)

    def chew(self, f0, f1, rate=5):
        self.talk(f0, f1, rate)


def facetime_phone(loc, rot_z=0.0, s=1.0, parent=None):
    """A phone lying screen-up (+Z) on a FaceTime call with Todd (big) and his mom (inset).
    Returns dict(root, screen, mom_hand, screen_mat)."""
    root = empty("phone", loc, parent)
    root.rotation_euler = (0, 0, rot_z)
    root.scale = (s, s, s)
    box((0.09, 0.18, 0.012), (0, 0, 0.006), (0.08, 0.08, 0.09), root, bevel=0.006, rough=0.3)
    scr = box((0.082, 0.168, 0.002), (0, 0, 0.0125), (0.2, 0.35, 0.5), root, bevel=0)
    sm = unique_emit_mat((0.25, 0.45, 0.6), 0.0, "ft_screen")
    scr.data.materials[0] = sm
    face = empty("ft_face", (0, 0.012, 0.0135), root)
    ball(0.032, (0, 0, 0.001), SKIN, face, scale=(1, 1.15, 0.12), emit=0.5)
    ball(0.03, (0, 0.03, 0.002), (0.32, 0.2, 0.1), face, scale=(1.15, 0.42, 0.12), emit=0.3)
    for sx in (-1, 1):
        ball(0.005, (sx * 0.011, 0.004, 0.005), (0.05, 0.05, 0.05), face, scale=(1, 1, 0.4))
    box((0.016, 0.004, 0.002), (0, -0.016, 0.005), (0.6, 0.25, 0.25), face, bevel=0)
    box((0.07, 0.03, 0.002), (0, -0.05, 0.002), (0.96, 0.95, 0.9), face, bevel=0, emit=0.4)       # tank top
    mom = empty("ft_mom", (0.019, 0.054, 0.0145), root)
    box((0.036, 0.052, 0.001), (0, 0, 0), (0.95, 0.7, 0.8), mom, bevel=0, emit=0.6)
    ball(0.011, (0, -0.003, 0.001), SKIN, mom, scale=(1, 1.15, 0.2), emit=0.6)
    ball(0.013, (0, 0.007, 0.0012), (0.9, 0.9, 0.93), mom, scale=(1.3, 0.75, 0.2), emit=0.7)      # grey perm
    for sx in (-1, 1):
        ball(0.0018, (sx * 0.004, -0.002, 0.004), (0.05, 0.05, 0.05), mom)
    box((0.03, 0.012, 0.001), (0, -0.02, 0.0012), (0.85, 0.25, 0.45), mom, bevel=0, emit=0.6)      # cardigan
    hand = ball(0.005, (0.012, -0.008, 0.002), SKIN, mom, emit=0.6)
    for x, c in ((-0.025, (0.45, 0.45, 0.5)), (0, (0.95, 0.2, 0.2)), (0.025, (0.45, 0.45, 0.5))):
        cyl(0.009, 0.002, (x, -0.066, 0.015), c, root, emit=1.0)
    return dict(root=root, screen=scr, mom_hand=hand, screen_mat=sm)


def butter_knife(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0):
    """Blade points along local -Y."""
    root = empty("knife", loc, parent)
    root.rotation_euler = rot
    root.scale = (s, s, s)
    box((0.022, 0.13, 0.004), (0, -0.065, 0), (0.82, 0.83, 0.86), root, bevel=0.002, metal=0.85, rough=0.2)
    cyl(0.012, 0.1, (0, 0.05, 0), (0.85, 0.8, 0.7), root, rot=(math.pi / 2, 0, 0))
    return root


def screwdriver(parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    """Tip points along local -Z."""
    root = empty("screwdriver", loc, parent)
    root.rotation_euler = rot
    cyl(0.018, 0.1, (0, 0, 0.05), (0.9, 0.15, 0.15), root)
    cyl(0.005, 0.12, (0, 0, -0.06), (0.75, 0.75, 0.78), root, metal=0.7)
    return root


def handheld_mic(parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    root = empty("mic", loc, parent)
    root.rotation_euler = rot
    cyl(0.018, 0.16, (0, 0, 0), (0.1, 0.1, 0.11), root)
    ball(0.035, (0, 0, 0.1), (0.55, 0.55, 0.58), root, metal=0.6, rough=0.4)
    return root


def safari_hat(parent=None, loc=(0, 0, 0), s=1.0):
    root = empty("safari_hat", loc, parent)
    root.scale = (s, s, s)
    khaki = (0.76, 0.66, 0.45)
    cyl(0.27, 0.015, (0, 0, 0), khaki, root)
    ball(0.17, (0, 0, 0.02), khaki, root, scale=(1, 1, 0.75))
    cyl(0.172, 0.035, (0, 0, 0.03), (0.35, 0.25, 0.15), root)
    return root


def prop_arm(hand_loc, from_dir, length=0.9, sleeve=(0.3, 0.5, 0.78), finger=True):
    """A disembodied arm reaching in from off-screen: hand at hand_loc, arm extending along from_dir.
    Returns the root empty (at the hand) so it can be keyframed."""
    root = empty("arm", hand_loc)
    q = Vector(from_dir).normalized().to_track_quat("Z", "Y")
    root.rotation_euler = q.to_euler()
    ball(0.055, (0, 0, 0), SKIN, root)
    cyl(0.045, length * 0.45, (0, 0, length * 0.25), SKIN, root)
    cyl(0.06, length * 0.55, (0, 0, length * 0.72), sleeve, root)
    if finger:
        cyl(0.014, 0.07, (0, 0, -0.06), SKIN, root)
    return root


def cam_text(cam, body, loc, size=0.05, color=(1.0, 0.85, 0.2)):
    """Text glued to the camera (lower-thirds). loc is in camera space (-Z is forward)."""
    t = text(body, loc, color, size=size, rot=(0, 0, 0), extrude=0.0)
    t.data.materials[0] = unique_emit_mat(color, 3.0, "camtext")
    t.parent = cam
    return t


def cut(cam, tgt, frame, cam_loc, tgt_loc, lens=None):
    """Hard cut inside a shot: the camera jumps to a new place at `frame`."""
    key(cam, frame - 1)
    key(tgt, frame - 1)
    cam.keyframe_insert("location", frame=frame - 1)
    tgt.keyframe_insert("location", frame=frame - 1)
    key(cam, frame, loc=cam_loc)
    key(tgt, frame, loc=tgt_loc)
    if lens is not None:
        cam.data.keyframe_insert("lens", frame=frame - 1)
        cam.data.lens = lens
        cam.data.keyframe_insert("lens", frame=frame)


# ---------------------------------------------------------------- episode 9 (Dad's last wish): cemetery
CREAM = (0.98, 0.96, 0.9)
SOUR = (0.96, 0.97, 0.9)
CONCRETE = (0.6, 0.6, 0.6)
DIRT = (0.36, 0.24, 0.14)
STONE = (0.62, 0.63, 0.66)
HOLE_X, HOLE_Y, HOLE_D = 0.45, 1.05, 1.2         # half-width, half-length, depth of Dad's grave


def headstone(loc, label="", sub="", s=1.0, rot_z=0.0, color=STONE):
    root = empty("headstone", loc)
    root.rotation_euler = (0, 0, rot_z)
    root.scale = (s, s, s)
    box((0.7, 0.16, 0.75), (0, 0, 0.375), color, root, bevel=0.02)
    cyl(0.35, 0.155, (0, 0, 0.75), color, root, rot=(math.pi / 2, 0, 0), verts=32)
    box((0.85, 0.3, 0.12), (0, 0, 0.06), tuple(c * 0.85 for c in color), root, bevel=0.01)
    if label:
        t = text(label, (0, -0.085, 0.72), (0.2, 0.2, 0.22), size=0.2, parent=root, extrude=0.008)
        t.location = (0, -0.085, 0.72)
    if sub:
        t = text(sub, (0, -0.085, 0.38), (0.2, 0.2, 0.22), size=0.1, parent=root, extrude=0.006)
        t.location = (0, -0.085, 0.38)
    return root


def fill(level, color=CREAM, dollops=True, name="cream"):
    """What's in the grave. Returns the root empty: its z is the fill's top surface (animate it)."""
    root = empty(name, (0, 0, level))
    box((HOLE_X * 2 - 0.02, HOLE_Y * 2 - 0.02, 1.4), (0, 0, -0.7), color, root, bevel=0.0, rough=0.35)
    if dollops:
        r = random.Random(11)
        for _ in range(24):
            x, y = r.uniform(-HOLE_X + 0.08, HOLE_X - 0.08), r.uniform(-HOLE_Y + 0.08, HOLE_Y - 0.08)
            ball(r.uniform(0.06, 0.11), (x, y, -0.02), color, root, scale=(1, 1, r.uniform(0.4, 0.7)), seg=12,
                 rough=0.35)
            if r.random() < 0.4:
                cone(0.05, 0.0, 0.08, (x, y, 0.04), color, root)          # whipped peaks
    return root


def coffin(loc, open_lid=False, parent=None):
    root = empty("coffin", loc, parent)
    wood, trim = (0.36, 0.2, 0.1), (0.85, 0.68, 0.3)
    box((0.7, 1.9, 0.08), (0, 0, 0.04), wood, root, bevel=0.01)
    for x in (-0.33, 0.33):
        box((0.06, 1.9, 0.42), (x, 0, 0.25), wood, root, bevel=0.01)
    for y in (-0.92, 0.92):
        box((0.7, 0.06, 0.42), (0, y, 0.25), wood, root, bevel=0.01)
    if not open_lid:
        box((0.74, 1.94, 0.07), (0, 0, 0.49), wood, root, bevel=0.015)
        for y in (-0.6, 0.6):
            box((0.12, 0.04, 0.03), (0.37, y, 0.3), trim, root, bevel=0.005, metal=0.8, rough=0.3)
    return root


def cemetery_set(time="day", fill_level=None, fill_color=CREAM, coffin_in=True):
    """Dad's open grave at the origin (long axis along Y), headstone at +Y, other graves around.
    time: day | night | sunset. Returns dict(fill=root or None, stone=headstone, light=extra light)."""
    if time == "night":
        reset_scene(sky=(0.05, 0.07, 0.18), sky_strength=0.9, sun_energy=0.6, sun_angle=(55, 0, 150))
        moon((-14, 40, 16), r=3.0)
    elif time == "sunset":
        reset_scene(sky=(0.98, 0.55, 0.35), sky_strength=0.8, sun_energy=2.4, sun_angle=(78, 0, -120))
    else:
        reset_scene(sky=(0.5, 0.7, 0.96), sky_strength=0.75, sun_energy=2.5, sun_angle=(48, 0, 30))
    grass = (0.36, 0.6, 0.3) if time != "night" else (0.2, 0.32, 0.2)
    gm = noise_mat(grass, tuple(c * 0.8 for c in grass), scale=0.35)
    S = 40
    for (cx, cy, sx, sy) in (((-HOLE_X - S) / 2, 0, S - HOLE_X, S * 2),                  # ground with a hole
                             ((HOLE_X + S) / 2, 0, S - HOLE_X, S * 2),
                             (0, (HOLE_Y + S) / 2, HOLE_X * 2, S - HOLE_Y),
                             (0, (-HOLE_Y - S) / 2, HOLE_X * 2, S - HOLE_Y)):
        g = box((sx, sy, 0.2), (cx, cy, -0.1), grass, bevel=0)
        g.data.materials[0] = gm
    dm = noise_mat(DIRT, tuple(c * 0.7 for c in DIRT), scale=3.0)
    for (loc, size) in (((-HOLE_X - 0.05, 0, -HOLE_D / 2), (0.1, HOLE_Y * 2 + 0.2, HOLE_D)),
                        ((HOLE_X + 0.05, 0, -HOLE_D / 2), (0.1, HOLE_Y * 2 + 0.2, HOLE_D)),
                        ((0, HOLE_Y + 0.05, -HOLE_D / 2), (HOLE_X * 2, 0.1, HOLE_D)),
                        ((0, -HOLE_Y - 0.05, -HOLE_D / 2), (HOLE_X * 2, 0.1, HOLE_D)),
                        ((0, 0, -HOLE_D - 0.05), (HOLE_X * 2 + 0.2, HOLE_Y * 2 + 0.2, 0.1))):
        b = box(size, loc, DIRT, bevel=0)
        b.data.materials[0] = dm
    if coffin_in:
        coffin((0, 0, -HOLE_D))
    m = dirt_mound((2.1, 0.6, 0), 0.6)
    m.data.materials[0] = dm
    stone = headstone((0, HOLE_Y + 0.35, 0), "DAD", "HE LOVED\nCREAM", s=1.15)
    r = random.Random(5)
    for gx in (-3.2, -1.8, 1.8, 3.2):
        for gy in (1.4, 4.0, 6.6):
            if abs(gx) < 2 and gy < 2:
                continue
            headstone((gx + r.uniform(-0.2, 0.2), gy, 0), s=r.uniform(0.75, 1.0), rot_z=r.uniform(-0.12, 0.12),
                      color=tuple(c * r.uniform(0.85, 1.05) for c in STONE))
    for x in range(-9, 10):                                                 # wrought-iron fence
        cyl(0.02, 1.3, (x * 0.5, 8.6, 0.65), (0.06, 0.06, 0.07), metal=0.5, rough=0.4, verts=8)
        cone(0.04, 0.0, 0.1, (x * 0.5, 8.6, 1.35), (0.06, 0.06, 0.07), metal=0.5)
    for z in (0.25, 1.1):
        box((9.5, 0.03, 0.04), (0, 8.6, z), (0.06, 0.06, 0.07), bevel=0, metal=0.5)
    for (tx, ty, ts) in ((-5.5, 7, 1.3), (5.0, 9.5, 1.5), (-7.5, 1.5, 1.1), (7.5, 3.0, 1.2), (-4.5, -6, 1.2),
                         (5, -6.5, 1.3)):
        tree((tx, ty, 0), ts)
    light = None
    if time == "night":
        light = _glow_light("night_fill", (1.5, -2.5, 3.0), (0.65, 0.75, 1.0), 260.0, radius=1.5)
    f = fill(fill_level, fill_color) if fill_level is not None else None
    return {"fill": f, "stone": stone, "light": light}


def cream_can(loc, rot=(0, 0, 0), parent=None, s=1.0):
    """Whipped-cream can, nozzle along local -Z (held upside down). Returns (root, nozzle_tip empty)."""
    root = empty("can", loc, parent)
    root.rotation_euler = rot
    root.scale = (s, s, s)
    cyl(0.05, 0.22, (0, 0, 0), (0.85, 0.86, 0.9), root, metal=0.7, rough=0.3)
    cyl(0.052, 0.1, (0, 0, 0.02), (0.85, 0.15, 0.2), root)                   # label
    cyl(0.053, 0.03, (0, 0, -0.02), (0.15, 0.3, 0.75), root)
    cone(0.05, 0.02, 0.05, (0, 0, -0.135), (0.9, 0.9, 0.92), root, rot=(math.pi, 0, 0))
    cone(0.018, 0.008, 0.06, (0, 0, -0.19), (0.95, 0.95, 0.95), root, rot=(math.pi, 0, 0))
    tip = empty("can_tip", (0, 0, -0.22), root)
    return root, tip


def stream(p0, p1, r=0.025, color=CREAM, name="stream"):
    """A straight liquid stream from p0 to p1 (a cylinder). Returns the object."""
    p0, p1 = Vector(p0), Vector(p1)
    d = p1 - p0
    o = cyl(r, d.length, (p0 + p1) / 2, color, rough=0.3, verts=12)
    o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    o.name = name
    return o


def sour_bucket(loc, rot=(0, 0, 0), parent=None):
    root = empty("bucket", loc, parent)
    root.rotation_euler = rot
    cone(0.16, 0.19, 0.3, (0, 0, 0), (0.97, 0.97, 0.95), root)
    cyl(0.19, 0.12, (0, 0, 0.02), (0.25, 0.65, 0.3), root)
    t = text("SOUR\nCREAM", (0, -0.2, 0.02), (1, 1, 1), size=0.055, parent=root, extrude=0.002)
    t.location = (0, -0.195, 0.02)
    cyl(0.17, 0.02, (0, 0, 0.14), SOUR, root)
    return root


def chip_bag(parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    root = empty("chips", loc, parent)
    root.rotation_euler = rot
    box((0.2, 0.08, 0.28), (0, 0, 0), (0.95, 0.75, 0.1), root, bevel=0.03)
    box((0.2, 0.02, 0.03), (0, 0, 0.15), (0.95, 0.75, 0.1), root, bevel=0.005)
    ball(0.05, (0, -0.042, 0.02), (0.85, 0.15, 0.15), root, scale=(1.2, 0.2, 1))
    return root


def chip(parent=None, loc=(0, 0, 0)):
    return ball(0.04, loc, (0.95, 0.8, 0.35), parent, scale=(1.2, 0.25, 1.0), seg=10)


def guard_gear(person):
    """Hi-vis vest + cap on a person. Returns the vest root."""
    root = empty("vest", (0, 0, 0), person.torso)
    hv = (0.85, 0.95, 0.1)
    box((0.48, 0.28, 0.44), (0, 0, 0.36), hv, root, bevel=0.06)
    for z in (0.26, 0.42):
        box((0.485, 0.285, 0.035), (0, 0, z), (0.85, 0.86, 0.9), root, bevel=0.01, metal=0.6, rough=0.25)
    t = text("SECURITY", (0, 0.145, 0.52), (0.05, 0.05, 0.05), size=0.06, parent=root, extrude=0.002)
    t.location, t.rotation_euler = (0, 0.145, 0.53), (math.pi / 2, 0, math.pi)
    police_hat(person.head, (0, 0.0, 0.29), s=1.35)
    return root


def mustache(person):
    root = empty("stache", (0.02, -0.18, 0.075), person.head)
    root.rotation_euler = (0, 0.25, 0)                                        # crooked
    for side in (-1, 1):
        ball(0.045, (side * 0.04, 0, 0), (0.12, 0.08, 0.05), root, scale=(1.2, 0.5, 0.5), seg=12)
    return root


def cream_face(person, n=5, seed=2):
    r = random.Random(seed)
    for _ in range(n):
        a = r.uniform(-1.1, 1.1)
        ball(r.uniform(0.025, 0.04), (0.16 * math.sin(a), -0.16 * math.cos(a), r.uniform(0.0, 0.12)), CREAM,
             person.head, seg=10)


def headlamp(person, on=True):
    torus(0.175, 0.015, (0, 0.0, 0.2), (0.15, 0.15, 0.15), person.head, rot=(0.15, 0, 0))
    cyl(0.03, 0.03, (0, -0.18, 0.21), (1.0, 0.95, 0.75), person.head, rot=(math.pi / 2, 0, 0), emit=8 if on else 0)
    ld = bpy.data.lights.new("headlamp", "SPOT")
    ld.energy, ld.spot_size, ld.color = 120.0, math.radians(45), (1.0, 0.95, 0.8)
    lo = bpy.data.objects.new("headlamp", ld)
    bpy.context.scene.collection.objects.link(lo)
    lo.parent = person.head
    lo.location = (0, -0.2, 0.21)
    lo.rotation_euler = (math.radians(130), 0, 0)
    return lo


def flashlight_beam(loc, target, energy=900.0, size=28):
    ld = bpy.data.lights.new("flash", "SPOT")
    ld.energy, ld.spot_size, ld.spot_blend = energy, math.radians(size), 0.35
    ld.color = (1.0, 0.96, 0.85)
    lo = bpy.data.objects.new("flash", ld)
    bpy.context.scene.collection.objects.link(lo)
    lo.location = loc
    lo.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return lo


def pillow(loc, parent=None):
    return ball(0.2, loc, (0.95, 0.95, 0.98), parent, scale=(1.4, 0.8, 0.45))


def firehose(parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    """Brass nozzle (add the hose with stream()). Nozzle points along local +Y. Returns (root, tip empty)."""
    root = empty("hose", loc, parent)
    root.rotation_euler = rot
    cyl(0.045, 0.3, (0, 0.05, 0), (0.85, 0.66, 0.26), root, rot=(math.pi / 2, 0, 0), metal=0.8, rough=0.3)
    cone(0.045, 0.025, 0.12, (0, 0.26, 0), (0.85, 0.66, 0.26), root, rot=(-math.pi / 2, 0, 0), metal=0.8)
    tip = empty("hose_tip", (0, 0.33, 0), root)
    return root, tip


def mixer_truck(loc, rot_z=0.0):
    """Cement mixer. Returns (root, drum, chute_tip empty)."""
    root = empty("mixer", loc)
    root.rotation_euler = (0, 0, rot_z)
    red, grey = (0.85, 0.2, 0.15), (0.75, 0.75, 0.78)
    box((1.6, 1.4, 1.3), (0, 2.3, 1.0), red, root, bevel=0.06)                     # cab
    box((1.5, 0.05, 0.6), (0, 1.58, 1.35), (0.4, 0.55, 0.7), root, bevel=0, rough=0.2)
    box((1.7, 4.6, 0.3), (0, 0.4, 0.45), (0.2, 0.2, 0.22), root, bevel=0.02)        # chassis
    for y in (2.2, 0.0, -1.1):
        for x in (-0.8, 0.8):
            cyl(0.42, 0.3, (x, y, 0.42), (0.08, 0.08, 0.08), root, rot=(0, math.pi / 2, 0))
    drum = empty("drum", (0, -0.2, 1.55), root)
    drum.rotation_euler = (math.radians(-12), 0, 0)
    cyl(0.85, 2.4, (0, 0, 0), grey, drum, rot=(math.pi / 2, 0, 0), verts=32, metal=0.4, rough=0.35)
    for k in range(5):
        box((0.12, 0.3, 1.75), (0, -1.0 + k * 0.5, 0), red, drum, rot=(0, math.radians(k * 36), 0), bevel=0.01)
    box((0.35, 1.4, 0.08), (0, -2.1, 0.75), grey, root, rot=(math.radians(-28), 0, 0), bevel=0.01, metal=0.5)
    tip = empty("chute_tip", (0, -2.7, 0.42), root)
    return root, drum, tip


def flowers(loc, parent=None, seed=1):
    root = empty("flowers", loc, parent)
    r = random.Random(seed)
    for _ in range(7):
        a, d = r.uniform(0, 6.28), r.uniform(0, 0.08)
        h = r.uniform(0.18, 0.3)
        p = (d * math.cos(a), d * math.sin(a), 0)
        cyl(0.006, h, (p[0], p[1], h / 2), (0.25, 0.55, 0.2), root, verts=6)
        ball(0.03, (p[0], p[1], h), r.choice([(0.95, 0.3, 0.4), (0.98, 0.85, 0.2), (0.95, 0.95, 0.95)]), root,
             seg=10)
    return root


def skeleton(loc, parent=None, rot=(0, 0, 0)):
    """Lying on its back, head toward -Y. Returns root."""
    root = empty("skeleton", loc, parent)
    root.rotation_euler = rot
    bone = (0.93, 0.9, 0.8)
    ball(0.13, (0, -0.75, 0.1), bone, root, scale=(1, 1.1, 0.95))
    for side in (-1, 1):
        ball(0.035, (side * 0.045, -0.82, 0.19), (0.05, 0.04, 0.04), root)
    box((0.12, 0.05, 0.04), (0, -0.66, 0.15), bone, root, bevel=0.01)                 # jaw
    for k in range(5):
        torus(0.13 - k * 0.008, 0.012, (0, -0.48 + k * 0.07, 0.08), bone, root, rot=(math.pi / 2, 0, 0))
    cyl(0.018, 0.8, (0, -0.15, 0.06), bone, root, rot=(math.pi / 2, 0, 0))             # spine
    ball(0.1, (0, 0.25, 0.06), bone, root, scale=(1.4, 0.7, 0.5))                      # pelvis
    for side in (-1, 1):
        cyl(0.018, 0.45, (side * 0.2, -0.28, 0.05), bone, root, rot=(math.pi / 2, 0, side * 0.1))
        cyl(0.02, 0.75, (side * 0.09, 0.65, 0.05), bone, root, rot=(math.pi / 2, 0, 0))
    return root


def splat(loc, n, f0, color=CREAM, spread=0.5, seed=4, size=0.05):
    """Little blobs that burst out from loc at f0."""
    r = random.Random(seed)
    for _ in range(n):
        b = ball(size * r.uniform(0.6, 1.4), loc, color, seg=10)
        p1 = Vector(loc) + Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0.2, 1))) * spread
        key(b, 1, scale=0.001)
        key(b, f0 - 1, scale=0.001)
        fly(b, f0, f0 + 10, loc, p1, arc=spread * 0.6, spin=(0, 0, 0))
        key(b, f0, scale=1.0)
        key(b, f0 + 12, scale=1.0)
        key(b, f0 + 16, scale=0.001)


# ---------------------------------------------------------------- episode 11 (the witness)
def folding_chair(loc, rot_z=0.0):
    root = empty("fchair", loc)
    root.rotation_euler = (0, 0, rot_z)
    grey, seat = (0.25, 0.25, 0.28), (0.55, 0.56, 0.6)
    box((0.42, 0.4, 0.04), (0, 0, 0.46), seat, root, bevel=0.01, metal=0.4, rough=0.4)
    box((0.42, 0.04, 0.32), (0, 0.2, 0.78), seat, root, bevel=0.01, metal=0.4, rough=0.4)
    for x in (-0.2, 0.2):
        box((0.025, 0.025, 1.0), (x, 0.0, 0.48), grey, root, rot=(0.35, 0, 0), bevel=0, metal=0.6)
        box((0.025, 0.025, 0.95), (x, 0.0, 0.46), grey, root, rot=(-0.35, 0, 0), bevel=0, metal=0.6)
    return root


def popcorn_bucket(parent=None, loc=(0, 0, 0), s=1.0):
    root = empty("popcorn", loc, parent)
    root.scale = (s, s, s)
    for k in range(8):
        a = k * math.pi / 4
        box((0.035, 0.008, 0.2), (0.085 * math.cos(a), 0.085 * math.sin(a), 0), (0.9, 0.15, 0.15) if k % 2 else
            (0.97, 0.97, 0.95), root, rot=(0, 0, a + math.pi / 2), bevel=0)
    cyl(0.07, 0.01, (0, 0, -0.1), (0.95, 0.95, 0.93), root)
    r = random.Random(6)
    for _ in range(14):
        ball(0.022, (r.uniform(-0.06, 0.06), r.uniform(-0.06, 0.06), 0.1 + r.uniform(0, 0.04)), (1.0, 0.95, 0.7),
             root, seg=8)
    return root


def wall_note(loc, body, rot_z=0.0, size=(0.42, 0.55), font=0.045, color=(0.98, 0.98, 0.94), ink=(0.1, 0.1, 0.12)):
    """A sheet of paper on a wall. The sheet faces -Y in local space (rotate it)."""
    root = empty("note", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((size[0], 0.004, size[1]), (0, 0, 0), color, root, bevel=0)
    box((0.05, 0.006, 0.02), (0, -0.002, size[1] / 2 - 0.01), (0.9, 0.85, 0.6), root, bevel=0)     # tape
    t = text(body, (0, -0.004, 0), ink, size=font, parent=root, extrude=0.0)
    t.location = (0, -0.004, 0)
    return root


def calendar_x(loc, rot_z=0.0, days=21):
    root = wall_note(loc, "", rot_z, size=(0.5, 0.42), color=(0.97, 0.97, 0.97))
    t = text("NO POOP", (0, -0.005, 0.16), (0.8, 0.1, 0.1), size=0.05, parent=root, extrude=0)
    t.location = (0, -0.005, 0.165)
    for i in range(28):
        x, z = -0.2 + (i % 7) * 0.066, 0.09 - (i // 7) * 0.075
        box((0.06, 0.003, 0.065), (x, -0.003, z), (0.85, 0.85, 0.88), root, bevel=0)
        if i < days:
            xt = text("X", (x, -0.006, z), (0.85, 0.05, 0.05), size=0.07, parent=root, extrude=0)
            xt.location = (x, -0.006, z - 0.002)
    return root


def boombox(loc, rot_z=0.0, s=1.0):
    """Returns (root, [speaker cones])."""
    root = empty("boombox", loc)
    root.rotation_euler = (0, 0, rot_z)
    root.scale = (s, s, s)
    box((0.5, 0.16, 0.26), (0, 0, 0.13), (0.15, 0.15, 0.17), root, bevel=0.03)
    cyl(0.012, 0.42, (0, 0, 0.33), (0.6, 0.6, 0.62), root, rot=(0, math.pi / 2, 0), metal=0.7)       # handle
    for x in (-0.19, 0.19):
        box((0.02, 0.02, 0.08), (x, 0, 0.29), (0.6, 0.6, 0.62), root, bevel=0, metal=0.7)
    box((0.12, 0.01, 0.07), (0, -0.082, 0.17), (0.3, 0.75, 0.95), root, bevel=0, emit=2.0)              # display
    cones = []
    for x in (-0.15, 0.15):
        cyl(0.085, 0.02, (x, -0.08, 0.12), (0.3, 0.3, 0.32), root, rot=(math.pi / 2, 0, 0))
        cones.append(cyl(0.05, 0.02, (x, -0.09, 0.12), (0.08, 0.08, 0.08), root, rot=(math.pi / 2, 0, 0)))
    return root, cones


def camcorder(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0):
    """Lens points along local -Y."""
    root = empty("camcorder", loc, parent)
    root.rotation_euler = rot
    root.scale = (s, s, s)
    box((0.1, 0.2, 0.11), (0, 0, 0), (0.12, 0.12, 0.13), root, bevel=0.015)
    cyl(0.04, 0.07, (0, -0.13, 0.01), (0.08, 0.08, 0.09), root, rot=(math.pi / 2, 0, 0))
    cyl(0.03, 0.005, (0, -0.166, 0.01), (0.3, 0.45, 0.6), root, rot=(math.pi / 2, 0, 0), rough=0.1, metal=0.5)
    box((0.01, 0.09, 0.06), (0.06, -0.01, 0.0), (0.2, 0.3, 0.45), root, bevel=0, emit=1.2)          # flip screen
    ball(0.008, (0.03, -0.1, 0.06), (1.0, 0.05, 0.05), root, emit=8)                                    # REC light
    return root


class ToddMom(Person):
    """Todd's mom: grey perm, pink cardigan, pearls, already crying."""

    def __init__(self, loc=(0, 0, 0), rot_z=0.0, **kw):
        super().__init__("mom", shirt=(0.95, 0.55, 0.72), pants=(0.45, 0.4, 0.55), hair=(0.88, 0.88, 0.9),
                         loc=loc, **kw)
        self.root.rotation_euler = (0, 0, rot_z)
        r = random.Random(9)
        for _ in range(14):                                                # perm curls
            a, el = r.uniform(0, 2 * math.pi), r.uniform(0.2, 1.3)
            ball(0.05, (0.17 * math.cos(a) * math.cos(el), 0.03 + 0.17 * math.sin(a) * math.cos(el),
                        0.17 + 0.13 * math.sin(el)), (0.88, 0.88, 0.9), self.head, seg=10)
        for k in range(9):                                                 # pearls
            a = math.pi + (k - 4) * 0.28
            ball(0.014, (0.13 * math.sin(a), 0.13 * math.cos(a) * 0.6 - 0.02, 0.6), (0.97, 0.95, 0.9), self.torso,
                 seg=8, rough=0.15)
        for side in (-1, 1):                                               # glasses
            torus(0.035, 0.006, (side * 0.062, -0.185, 0.15), (0.6, 0.2, 0.4), self.head, rot=(math.pi / 2, 0, 0))
        self.tears = []
        for side in (-1, 1):
            self.tears.append(ball(0.014, (side * 0.07, -0.17, 0.12), (0.5, 0.75, 1.0), self.head, rough=0.05))


def tear_run(head, f0, f1, side=1, period=14, color=(0.5, 0.75, 1.0)):
    """A tear that keeps rolling down a cheek (head-space)."""
    t = ball(0.014, (side * 0.07, -0.17, 0.12), color, head, rough=0.05)
    f = f0
    while f < f1:
        key(t, f, loc=(side * 0.07, -0.17, 0.12), scale=1.0)
        key(t, f + period - 2, loc=(side * 0.08, -0.165, 0.0), scale=0.7)
        key(t, f + period - 1, loc=(side * 0.07, -0.17, 0.12), scale=0.01)
        f += period
    return t


def scrubs_on_pigeon(root, neck):
    teal = (0.3, 0.7, 0.68)
    ball(0.135, (0, 0.02, 0.16), teal, root, scale=(0.9, 1.3, 0.8))
    ball(0.067, (0, -0.03, 0.115), teal, neck, scale=(1.05, 1.05, 0.55))                     # surgical cap
    box((0.075, 0.03, 0.05), (0, -0.095, 0.085), (0.75, 0.88, 0.95), neck, bevel=0.01)       # mask
    t = text("DR.", (0, -0.1, 0.17), (1, 1, 1), size=0.05, parent=root, extrude=0)
    t.location = (0, -0.115, 0.17)


def rocket_flame(parent, loc=(0, 0, 0), s=1.0):
    """Exhaust pointing down (local -Z). Scale it from 0 to light it."""
    root = empty("exhaust", loc, parent)
    root.scale = (s, s, s)
    cone(0.16, 0.0, 0.7, (0, 0, -0.35), (1.0, 0.55, 0.1), root, rot=(math.pi, 0, 0), emit=12)
    cone(0.09, 0.0, 0.45, (0, 0, -0.22), (1.0, 0.9, 0.5), root, rot=(math.pi, 0, 0), emit=20)
    _glow_light("exhaust_light", (0, 0, -0.4), (1.0, 0.5, 0.15), 400.0, root, radius=0.4)
    return root


def mission_control_set():
    """Dark control room. Big screen at y=4. Returns dict(screen_texts=[...], staff=[Person])."""
    reset_scene(sky=(0.05, 0.06, 0.1), sky_strength=0.3, sun_energy=0.0)
    box((14, 12, 0.1), (0, 2, -0.05), (0.18, 0.19, 0.22), bevel=0)
    box((14, 0.2, 5), (0, 4.6, 2.5), (0.12, 0.13, 0.16), bevel=0)
    box((14, 12, 0.1), (0, 2, 3.6), (0.1, 0.1, 0.12), bevel=0)
    box((5.2, 0.08, 2.4), (0, 4.45, 2.2), (0.05, 0.12, 0.3), bevel=0.01, emit=1.4)          # big screen
    staff = []
    r = random.Random(12)
    for row, (y, z) in enumerate(((0.4, 0.0), (-1.2, 0.25))):
        if z:
            box((7, 1.3, z), (0, y, z / 2), (0.16, 0.17, 0.2), bevel=0)
        box((6.5, 0.6, 0.06), (0, y + 0.3, z + 0.75), (0.3, 0.32, 0.36), bevel=0.01)
        for k in range(5):
            x = -2.6 + k * 1.3
            box((0.5, 0.04, 0.32), (x, y + 0.45, z + 0.98), (0.2, 0.6, 0.4) if (k + row) % 2 else (0.3, 0.5, 0.9),
                bevel=0.01, emit=1.5)
            p = Person(f"staff{row}{k}", shirt=(0.92, 0.92, 0.95), pants=(0.2, 0.2, 0.25),
                       hair=r.choice([(0.2, 0.12, 0.06), (0.1, 0.08, 0.06), (0.7, 0.55, 0.3), (0.5, 0.5, 0.5)]),
                       loc=(x, y - 0.25, z))
            p.root.rotation_euler = (0, 0, math.pi)
            staff.append(p)
    _glow_light("mc_fill", (0, -3.5, 3.0), (0.8, 0.85, 1.0), 400.0, radius=2.0)
    _glow_light("mc_screen", (0, 3.6, 2.2), (0.4, 0.6, 1.0), 250.0, radius=2.0)
    return {"staff": staff}


def screen_text(body, loc=(0, 4.39, 2.2), size=0.45, color=(1, 1, 1)):
    t = text(body, loc, color, size=size, extrude=0.0)
    t.data.materials[0] = unique_emit_mat(color, 4.0, "mc_text")
    return t


def capsule(loc, chute=True):
    """Re-entry capsule. Returns dict(root, hatch, chute)."""
    root = empty("capsule", loc)
    white, dark = (0.92, 0.92, 0.9), (0.15, 0.13, 0.12)
    cone(0.6, 0.28, 0.9, (0, 0, 0.55), white, root)
    cyl(0.62, 0.12, (0, 0, 0.08), dark, root, verts=32)
    cyl(0.28, 0.1, (0, 0, 1.05), (0.7, 0.7, 0.72), root, metal=0.5)
    cyl(0.08, 0.02, (0.3, -0.37, 0.75), (0.3, 0.45, 0.6), root, rot=(math.radians(-60), 0, math.radians(-38)),
        rough=0.1)
    hatch = empty("hatch", (-0.2, -0.47, 0.3), root)                     # hinge on the left edge
    box((0.36, 0.04, 0.42), (0.18, -0.02, 0.18), (0.85, 0.85, 0.83), hatch, rot=(math.radians(-17), 0, 0),
        bevel=0.02)
    t = text("TODD 2", (0, -0.5, 0.82), (0.15, 0.2, 0.6), size=0.09, parent=root, extrude=0)
    t.location, t.rotation_euler = (0, -0.43, 0.8), (math.radians(72), 0, 0)
    ch = None
    if chute:
        ch = empty("chute", (0, 0, 1.1), root)
        ball(1.1, (0, 0, 1.8), (0.95, 0.45, 0.15), ch, scale=(1, 1, 0.45))
        for a in range(4):
            ang = a * math.pi / 2 + math.pi / 4
            cyl(0.006, 1.7, (0.38 * math.cos(ang), 0.38 * math.sin(ang), 0.85), (0.9, 0.9, 0.9), ch,
                rot=(math.sin(ang) * -0.45, math.cos(ang) * 0.45, 0))
    return {"root": root, "hatch": hatch, "chute": ch}


# ---------------------------------------------------------------- episode 12 (the shower)
HAZMAT = (0.98, 0.82, 0.12)
CURTAIN = (0.98, 0.85, 0.3)
CRUST = (0.42, 0.3, 0.16)
TUB_TOP = 0.55


def hazmat(person):
    """Hood, face rim and respirator on a Person built with yellow shirt/pants."""
    h = person.head
    ball(0.2, (0, 0.05, 0.15), HAZMAT, h, scale=(1.06, 1.0, 1.08), rough=0.35)
    torus(0.13, 0.022, (0, -0.16, 0.13), (0.15, 0.15, 0.17), h, rot=(math.pi / 2, 0, 0)).scale = (1, 1.25, 1)
    cyl(0.045, 0.06, (0, -0.19, 0.05), (0.2, 0.2, 0.22), h, rot=(math.pi / 2, 0, 0))
    for s in (-1, 1):
        cyl(0.035, 0.05, (s * 0.07, -0.18, 0.03), (0.35, 0.35, 0.38), h, rot=(math.pi / 2, 0, s * 0.5))
    for tag in "RL":                                       # gloves
        ball(0.075, (0, 0, 0), (0.15, 0.45, 0.2), person.hand(tag))


def clipboard(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), label="SHOWER\nLOG"):
    root = empty("clipboard", loc, parent)
    root.rotation_euler = rot
    box((0.22, 0.012, 0.3), (0, 0, 0), (0.55, 0.38, 0.22), root, bevel=0.005)
    box((0.19, 0.006, 0.24), (0, -0.008, -0.01), (0.98, 0.98, 0.95), root, bevel=0)
    box((0.08, 0.02, 0.03), (0, -0.01, 0.15), (0.75, 0.75, 0.78), root, bevel=0.005, metal=0.7)
    text(label, (0, -0.013, 0.05), (0.1, 0.1, 0.12), size=0.035, parent=root, extrude=0.0)
    for i in range(4):
        box((0.12, 0.003, 0.006), (0, -0.012, -0.03 - i * 0.03), (0.3, 0.3, 0.35), root, bevel=0)
    return root


def stink_lines(loc, f0, f1, n=3, spread=0.25, seed=1, period=24, rise=0.6, color=(0.45, 0.85, 0.2), size=1.0):
    """Wavy green cartoon stink lines that keep curling upward from loc."""
    r = random.Random(seed)
    m = mat(color, emit=1.2)
    for k in range(n):
        root = empty("stink", loc)
        root.scale = (size, size, size)
        for i in range(5):
            o = cyl(0.012, 0.075, (0, 0, i * 0.065), color, root, rot=(0, 0.55 * (1 if i % 2 else -1), 0), verts=8)
            o.data.materials[0] = m
        x0 = loc[0] + r.uniform(-spread, spread)
        y0 = loc[1] + r.uniform(-spread, spread)
        rz = r.uniform(0, math.pi)
        f = f0 - r.randint(0, period)
        while f < f1:
            key(root, max(1, f), loc=(x0, y0, loc[2]), rot=(0, 0, rz), scale=0.001)
            key(root, max(1, f) + 4, scale=size)
            key(root, max(1, f) + period - 4, loc=(x0 + 0.08, y0, loc[2] + rise), rot=(0, 0, rz + 0.6), scale=size)
            key(root, max(1, f) + period - 1, scale=0.001)
            f += period


def flies(head, f0, f1, n=5, r=0.32, z=0.25, seed=2):
    """Little flies orbiting a head (head-space)."""
    rr = random.Random(seed)
    for k in range(n):
        fly_ = empty("fly", (0, 0, z), head)
        ball(0.018, (0, 0, 0), (0.05, 0.05, 0.05), fly_, seg=8)
        for s in (-1, 1):
            ball(0.014, (s * 0.016, 0, 0.012), (0.9, 0.95, 1.0), fly_, scale=(1, 0.4, 0.3), seg=8, emit=0.5)
        ph, rad, zz, sp = rr.uniform(0, 6.28), r * rr.uniform(0.8, 1.2), z + rr.uniform(-0.12, 0.15), rr.uniform(0.35, 0.5)
        for f in range(f0, f1 + 1, 2):
            a = ph + (f - f0) * sp * (1 if k % 2 else -1)
            key(fly_, f, loc=(rad * math.cos(a), rad * math.sin(a), zz + 0.04 * math.sin(f * 0.9 + k)))


def shower_curtain(y0=-0.95, y1=0.8, x=-0.52):
    """A closed curtain on the tub rod. Returns the list of folds (animate with open_curtain)."""
    folds = []
    n = int((y1 - y0) / 0.07) + 1
    for i in range(n):
        y = y0 + i * (y1 - y0) / (n - 1)
        folds.append(cyl(0.05, 1.5, (x + 0.02 * (i % 2), y, 1.33), CURTAIN, rough=0.8))
    for i in range(0, n, 3):                                   # rings
        torus(0.025, 0.006, (x, folds[i].location.y, 2.1), (0.8, 0.8, 0.82), rot=(0, math.pi / 2, 0), metal=0.8)
    return folds


def open_curtain(folds, f0, f1, to_y=0.8):
    for i, o in enumerate(folds):
        key(o, f0, loc=o.location.copy())
        key(o, f1, loc=(o.location.x, to_y - 0.012 * (len(folds) - i), o.location.z))


def showerhead(loc=(-1.17, 0.15, 2.05)):
    root = empty("showerhead", loc)
    chrome = (0.82, 0.82, 0.85)
    cyl(0.015, 0.22, (0.1, 0, 0), chrome, root, rot=(0, math.pi / 2, 0), metal=0.9, rough=0.2)
    cone(0.03, 0.08, 0.07, (0.24, 0, -0.03), chrome, root, rot=(0, math.radians(-150), 0), metal=0.9, rough=0.2)
    return root


def shower_water(f0, f1, top=(-0.93, 0.15, 1.98), bottom_z=TUB_TOP, n=16, spread=0.12, seed=3, color=(0.65, 0.85, 1.0)):
    """Falling water: thin glossy streaks that flicker down. Returns the root empty (scale it to 0 to turn off)."""
    rr = random.Random(seed)
    root = empty("water", (0, 0, 0))
    m = mat(color, rough=0.05, emit=0.4)
    L = top[2] - bottom_z
    for k in range(n):
        dx, dy = rr.uniform(-spread, spread), rr.uniform(-spread, spread)
        o = cyl(0.006, L * 0.35, (top[0] + dx, top[1] + dy, top[2] - L * 0.2), color, root, verts=6)
        o.data.materials[0] = m
        ph = rr.randint(0, 5)
        for f in range(f0, f1 + 1, 2):
            t = ((f + ph * 2) % 12) / 12
            key(o, f, loc=(top[0] + dx * (1 + t), top[1] + dy * (1 + t), top[2] - L * 0.18 - t * L * 0.65))
    return root


def umbrella(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0, color=(0.2, 0.35, 0.85)):
    """Shaft along local +Z from the hand. Returns (root, canopy)."""
    root = empty("umbrella", loc, parent)
    root.rotation_euler = rot
    root.scale = (s, s, s)
    cyl(0.01, 0.75, (0, 0, 0.3), (0.2, 0.2, 0.22), root, metal=0.5)
    torus(0.04, 0.01, (0.04, 0, -0.07), (0.3, 0.2, 0.12), root, rot=(math.pi / 2, 0, 0))   # J handle
    canopy = empty("canopy", (0, 0, 0.62), root)
    cone(0.42, 0.0, 0.2, (0, 0, 0.0), color, canopy, rough=0.5)
    for i in range(8):                                     # ribs
        a = i * math.pi / 4
        box((0.42, 0.012, 0.012), (0.21 * math.cos(a), 0.21 * math.sin(a), 0.0), (0.95, 0.95, 0.95), canopy,
            rot=(0, math.atan2(0.2, 0.42), a), bevel=0)
    ball(0.02, (0, 0, 0.11), (0.95, 0.95, 0.95), canopy)
    return root, canopy


def outfit(p, top, bottom=None, hood=None, sleeves=True, rough=0.6, name="outfit"):
    """Clothes over a Person: a bigger torso shell, long sleeves, optional pant legs and hood.
    Returns every piece (each parented to a joint) so they can be hidden/shown together."""
    out = [box((0.5, 0.3, 0.65), (0, 0, 0.31), top, p.torso, bevel=0.09, rough=rough)]
    out.append(box((0.48, 0.29, 0.16), (0, 0, -0.02), bottom or top, p.torso, bevel=0.05, rough=rough))
    if sleeves:
        for tag in "RL":
            out.append(cyl(0.074, 0.35, (0, 0, -0.17), top, p.joints["shoulder" + tag], rough=rough))
            out.append(cyl(0.064, 0.27, (0, 0, -0.13), top, p.joints["elbow" + tag], rough=rough))
    if bottom is not None:
        for tag in "RL":
            out.append(cyl(0.094, 0.47, (0, 0, -0.23), bottom, p.joints["hip" + tag], rough=rough))
            out.append(cyl(0.084, 0.4, (0, 0, -0.2), bottom, p.joints["knee" + tag], rough=rough))
    if hood is not None:
        out.append(ball(0.2, (0, 0.06, 0.15), hood, p.head, scale=(1.05, 1.0, 1.06), rough=rough))
    for o in out:
        o.name = name
    return out


def show_from(objs, frame, show=True):
    for o in objs:
        hide_until(o, frame, show)


def dive_mask(p):
    """Scuba mask + snorkel on a head. Returns the pieces."""
    h = p.head
    out = [torus(0.1, 0.02, (0, -0.17, 0.15), (0.1, 0.1, 0.12), h, rot=(math.pi / 2, 0, 0))]
    out[0].scale = (1.15, 0.7, 1)
    out.append(box((0.24, 0.02, 0.012), (0, -0.19, 0.205), (0.1, 0.1, 0.12), h, bevel=0.004))
    out.append(cyl(0.018, 0.42, (0.13, -0.08, 0.3), (1.0, 0.85, 0.1), h, rot=(0.25, 0, 0)))
    out.append(cyl(0.018, 0.1, (0.07, -0.19, 0.05), (1.0, 0.85, 0.1), h, rot=(0, math.pi / 2, 0)))
    return out


def crusty(p, skip=None, seed=5):
    """Turn a Person into a crust shell: every mesh goes crusty brown, plus lumps."""
    m = noise_mat(CRUST, (0.3, 0.2, 0.1), scale=8.0, rough=0.95)
    skip_set = set(skip.children_recursive) | {skip} if skip is not None else set()
    for o in p.root.children_recursive:
        if o.type == "MESH" and o not in skip_set:
            o.data.materials.clear()
            o.data.materials.append(m)
    r = random.Random(seed)
    for _ in range(14):
        ball(r.uniform(0.03, 0.06), (r.uniform(-0.2, 0.2), -0.13, r.uniform(0.05, 0.6)), (0.35, 0.25, 0.12),
             p.torso, scale=(1, 0.5, 1), seg=10)


def cockpit(loc, rot_z=0.0):
    """A tiny pilot seat with a steering wheel and control panel (faces -Y). Returns dict(root, wheel)."""
    root = empty("cockpit", loc)
    root.rotation_euler = (0, 0, rot_z)
    steel = (0.6, 0.62, 0.66)
    cyl(0.02, 0.9, (0, 0.05, -0.45), steel, root, metal=0.7)                                  # pole
    box((0.22, 0.2, 0.04), (0, 0.02, 0.0), (0.75, 0.15, 0.15), root, bevel=0.015)            # seat
    box((0.22, 0.04, 0.22), (0, 0.12, 0.11), (0.75, 0.15, 0.15), root, bevel=0.015)          # backrest
    box((0.34, 0.1, 0.12), (0, -0.2, 0.1), (0.25, 0.27, 0.3), root, bevel=0.02, metal=0.3)   # panel
    for i, c in enumerate([(1, 0.2, 0.2), (0.2, 1, 0.3), (1, 0.85, 0.2), (0.3, 0.6, 1)]):
        cyl(0.012, 0.012, (-0.1 + i * 0.065, -0.24, 0.165), c, root, emit=2.5)
    for s in (-1, 1):                                                                         # levers
        cyl(0.007, 0.12, (s * 0.15, -0.2, 0.2), steel, root, rot=(0.3, 0, 0), metal=0.7)
        ball(0.016, (s * 0.15, -0.218, 0.26), (0.85, 0.1, 0.1), root)
    col = cyl(0.01, 0.12, (0, -0.15, 0.17), steel, root, rot=(0.6, 0, 0), metal=0.7)
    tilt = empty("wheel_tilt", (0, -0.12, 0.22), root)
    tilt.rotation_euler = (0.6 + math.pi / 2, 0, 0)
    wheel = empty("wheel", (0, 0, 0), tilt)                 # spin this one about its local Z
    torus(0.06, 0.01, (0, 0, 0), (0.15, 0.15, 0.17), wheel)
    box((0.12, 0.012, 0.012), (0, 0, 0), (0.15, 0.15, 0.17), wheel, bevel=0)
    del col
    return dict(root=root, wheel=wheel)


def vet_card(loc, rot=(0, 0, 0), parent=None):
    root = empty("vet_card", loc, parent)
    root.rotation_euler = rot
    box((0.3, 0.18, 0.006), (0, 0, 0), (0.98, 0.98, 0.95), root, bevel=0.003)
    text("DR. PAWS VET", (0, 0.035, 0.004), (0.15, 0.35, 0.6), size=0.035, parent=root, rot=(0, 0, 0), extrude=0.0)
    text("PUT-DOWNS $49", (0, -0.03, 0.004), (0.8, 0.15, 0.15), size=0.03, parent=root, rot=(0, 0, 0), extrude=0.0)
    return root


# ---------------------------------------------------------------- SIGNATURE: "certified dumbass" (every episode)
DUMBASS_STING = "mi:/media/sounds/tacobellsound.mp3"


def dumb_face(p, frame, hold=None):
    """The certified-dumbass face on any Person: crossed eyes, tongue out, mouth hanging open, one brow up."""
    for side, e in zip((-1, 1), p.eyes):
        key(e, frame - 1, loc=(side * 0.062, -0.172, 0.148))
        key(e, frame, loc=(side * 0.04, -0.172, 0.15))
    key(p.mouth, frame - 1, scale=(1, 1, 1))
    key(p.mouth, frame, scale=(1.3, 1, 5.5))
    tongue = ball(0.035, (0.015, -0.17, 0.03), (0.92, 0.4, 0.45), p.head, scale=(1, 1.2, 0.5), rough=0.3)
    key(tongue, 1, scale=0.001)
    key(tongue, frame - 1, scale=0.001)
    key(tongue, frame + 1, scale=(1, 1.2, 0.5))
    for side, b in zip((-1, 1), p.brows):
        key(b, frame - 1, loc=(side * 0.065, -0.162, 0.215), rot=(0, 0, 0))
        key(b, frame, loc=(side * 0.065, -0.162, 0.215 + (0.045 if side > 0 else -0.005)), rot=(0, side * 0.3, 0))
    if hold is not None:                       # back to normal after the beat
        for side, e in zip((-1, 1), p.eyes):
            key(e, hold, loc=(side * 0.04, -0.172, 0.15))
            key(e, hold + 2, loc=(side * 0.062, -0.172, 0.148))
        key(p.mouth, hold, scale=(1.3, 1, 5.5))
        key(p.mouth, hold + 2, scale=(1, 1, 1))
        key(tongue, hold, scale=(1, 1.2, 0.5))
        key(tongue, hold + 2, scale=0.001)
    return tongue


def dumbass_zoom(cam, tgt, head, frame, dist=0.62, snap=3):
    """The signature snap zoom: camera slams into an extreme close-up of `head` over `snap` frames, then holds."""
    bpy.context.scene.frame_set(max(1, frame - 1))
    c0, t0 = cam.location.copy(), tgt.location.copy()
    hp = world_pos(head, frame) + Vector((0, 0, 0.12))
    d = (c0 - hp)
    d.z = d.z * 0.3
    d = d.normalized()
    key(cam, frame - 1, loc=c0)
    key(tgt, frame - 1, loc=t0)
    key(cam, frame + snap, loc=hp + d * dist)
    key(tgt, frame + snap, loc=hp)
    for fc in (cam.animation_data.action.fcurves if cam.animation_data else []):
        for kp in fc.keyframe_points:
            if frame - 1 <= kp.co.x <= frame + snap:
                kp.interpolation = "LINEAR"
    return hp + d * dist, hp


# ---------------------------------------------------------------- episode 13 (neighbour Wi-Fi)
POLICE = (0.1, 0.14, 0.32)


def laptop(loc, rot_z=0.0, open_deg=105, screen=(0.85, 0.92, 1.0), parent=None, s=1.0):
    """A laptop facing -Y (screen toward -Y viewer). Returns dict(root, lid, screen). Screen content goes on `screen`
    (local +Z out of the screen? no: children placed at y=-0.006 in screen space face -Y)."""
    root = empty("laptop", loc, parent)
    root.rotation_euler = (0, 0, rot_z)
    root.scale = (s, s, s)
    box((0.34, 0.24, 0.018), (0, 0, 0.009), (0.7, 0.72, 0.75), root, bevel=0.006, metal=0.5, rough=0.35)
    box((0.3, 0.1, 0.002), (0, -0.03, 0.019), (0.15, 0.15, 0.17), root, bevel=0)               # keys
    lid = empty("lid", (0, 0.12, 0.018), root)
    lid.rotation_euler = (math.radians(90 - open_deg), 0, 0)          # leans back, away from the viewer
    box((0.34, 0.012, 0.23), (0, 0, 0.115), (0.7, 0.72, 0.75), lid, bevel=0.006, metal=0.5, rough=0.35)
    scr = box((0.31, 0.002, 0.2), (0, -0.007, 0.115), screen, lid, bevel=0)
    scr.data.materials[0] = unique_emit_mat(screen, 1.4, "laptop_screen")
    return dict(root=root, lid=lid, screen=scr)


def screen_label(scr, body, x=0.0, z=0.0, size=0.025, color=(0.1, 0.1, 0.12), emit=0.0):
    """Text on a laptop screen (screen-local: x across, z up)."""
    t = text(body, (x, -0.0025, z), color, size=size, parent=scr, extrude=0.0)
    if emit:
        t.data.materials[0] = mat(color, emit=emit)
    return t


def buffering(scr, f0, f1, z=0.01, r=0.03):
    """A spinning ring of dots on a screen."""
    root = empty("buffer", (0, -0.003, z), scr)
    root.rotation_euler = (math.pi / 2, 0, 0)
    for k in range(8):
        a = k * math.pi / 4
        ball(0.0045 + 0.0007 * k, (r * math.cos(a), r * math.sin(a), 0), (0.3, 0.3, 0.35), root, seg=8)
    for f in range(f0, f1 + 1, 4):
        key(root, f, rot=(math.pi / 2, (f - f0) * 0.35, 0))
    return root


def wifi_bars(scr, n=4, x=0.0, z=0.0, color=(0.2, 0.75, 0.3), size=1.0):
    root = empty("bars", (x, -0.003, z), scr)
    root.scale = (size, size, size)
    for k in range(n):
        h = 0.012 + k * 0.012
        box((0.012, 0.002, h), (-0.03 + k * 0.02, 0, h / 2), color, root, bevel=0, emit=1.0)
    return root


def router(loc, rot_z=0.0):
    """A router with antennas and a blinking light. Returns (root, light_obj)."""
    root = empty("router", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((0.3, 0.2, 0.05), (0, 0, 0.025), (0.12, 0.12, 0.14), root, bevel=0.01)
    for x in (-0.11, 0.0, 0.11):
        cyl(0.008, 0.2, (x, 0.08, 0.15), (0.12, 0.12, 0.14), root, rot=(0.15, 0, x))
    led = ball(0.01, (0.1, -0.1, 0.03), (1, 0.15, 0.1), root, emit=4.0, seg=8)
    return root, led


def blink(obj, f0, f1, period=10):
    for f in range(f0, f1, period):
        key(obj, f, scale=1.0)
        key(obj, f + period // 2, scale=0.001)


def wifi_stream(p0, p1, f0, f1, n=6, period=24, color=(0.35, 0.7, 1.0), r=0.25):
    """Glowing Wi-Fi rings that keep flying from p0 to p1."""
    p0, p1 = Vector(p0), Vector(p1)
    q = (p1 - p0).to_track_quat("Z", "Y").to_euler()
    m = mat(color, emit=3.0)
    for k in range(n):
        o = torus(r, 0.05, tuple(p0), color)
        o.data.materials[0] = m
        o.rotation_euler = q
        f = f0 - int(k * period / n)
        while f < f1:
            key(o, max(1, f), loc=p0, scale=0.3)
            key(o, max(1, f) + period, loc=p1, scale=1.4)
            f += period


def sat_dish(loc, target, s=1.0):
    """A big satellite dish on a pole, aimed at target."""
    root = empty("dish", loc)
    root.scale = (s, s, s)
    cyl(0.04, 1.1, (0, 0, 0.55), (0.6, 0.6, 0.62), root, metal=0.6)
    head = empty("dish_head", (0, 0, 1.15), root)
    d = Vector(target) - Vector(loc) - Vector((0, 0, 1.15 * s))
    head.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    cone(0.6, 0.12, 0.22, (0, 0, 0.0), (0.92, 0.92, 0.94), head, rough=0.4)
    cyl(0.012, 0.55, (0, 0, 0.3), (0.5, 0.5, 0.52), head, metal=0.6)
    ball(0.045, (0, 0, 0.58), (0.3, 0.3, 0.32), head)
    return root


def shredder(loc, rot_z=0.0):
    """Office shredder (bin + head with slot at the top). Returns dict(root, slot_z)."""
    root = empty("shredder", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((0.42, 0.3, 0.5), (0, 0, 0.25), (0.2, 0.2, 0.22), root, bevel=0.02)
    box((0.44, 0.32, 0.12), (0, 0, 0.56), (0.12, 0.12, 0.13), root, bevel=0.02)
    box((0.3, 0.02, 0.01), (0, 0, 0.625), (0.02, 0.02, 0.02), root, bevel=0)
    ball(0.012, (0.17, -0.12, 0.6), (0.2, 1.0, 0.3), root, emit=3.0, seg=8)
    return dict(root=root, slot_z=0.63)


def shred(loc, f0, f1, every=6, seed=4):
    """Paper sheets diving into a slot at loc, strips spraying out the sides."""
    r = random.Random(seed)
    f = f0
    while f < f1 - 6:
        sh = box((0.21, 0.004, 0.28), (loc[0], loc[1], loc[2] + 0.2), (0.97, 0.97, 0.95), bevel=0)
        key(sh, 1, scale=0.001)
        key(sh, f - 1, scale=0.001)
        key(sh, f, loc=(loc[0], loc[1], loc[2] + 0.2), scale=1.0)
        key(sh, f + 6, loc=(loc[0], loc[1], loc[2] - 0.1), scale=(1, 1, 0.1))
        key(sh, f + 7, scale=0.001)
        for k in range(3):
            st = box((0.012, 0.003, 0.12), loc, (0.97, 0.97, 0.95), bevel=0)
            p1 = Vector(loc) + Vector((r.uniform(-0.5, 0.5), r.uniform(-0.4, 0.2), r.uniform(-0.3, 0.3)))
            key(st, 1, scale=0.001)
            key(st, f + 4, scale=0.001)
            key(st, f + 5, scale=1.0)
            fly(st, f + 5, f + 18, loc, p1, arc=0.3, spin=(r.uniform(-400, 400), 0, r.uniform(-400, 400)))
            key(st, f + 22, scale=1.0)
            key(st, f + 26, scale=0.001)
        f += every


def sunglasses(p, f0, drop=0.5):
    """Deal-with-it shades that drop onto a Person's face at f0."""
    root = empty("shades", (0, -0.19, 0.15 + drop), p.head)
    for s in (-1, 1):
        box((0.1, 0.012, 0.05), (s * 0.062, 0, 0), (0.02, 0.02, 0.02), root, bevel=0.01, rough=0.1)
    box((0.04, 0.01, 0.012), (0, 0, 0.012), (0.02, 0.02, 0.02), root, bevel=0)
    key(root, 1, loc=(0, -0.19, 0.15 + drop))
    key(root, f0, loc=(0, -0.19, 0.15 + drop))
    key(root, f0 + 8, loc=(0, -0.19, 0.15))
    return root


def cop(loc, rot_z=0.0):
    p = Person("cop", shirt=POLICE, pants=(0.08, 0.1, 0.2), loc=loc)
    p.root.rotation_euler = (0, 0, rot_z)
    police_hat(p.head, (0, 0.01, 0.28), s=1.2)
    box((0.05, 0.01, 0.06), (0.1, -0.135, 0.5), (0.95, 0.78, 0.2), p.torso, bevel=0.01, metal=0.8)   # badge
    return p


def police_lights(loc, f0, f1, period=8, energy=400):
    red = _glow_light("red", loc, (1, 0.1, 0.1), 0, radius=0.3)
    blue = _glow_light("blue", (loc[0] + 0.4, loc[1], loc[2]), (0.15, 0.3, 1.0), 0, radius=0.3)
    for f in range(f0, f1, period):
        key_energy(red, f, energy)
        key_energy(blue, f, 0)
        key_energy(red, f + period // 2, 0)
        key_energy(blue, f + period // 2, energy)
    return red, blue


def dealer_visor(p, color=(0.2, 0.75, 0.35)):
    box((0.22, 0.12, 0.012), (0, -0.17, 0.24), color, p.head, rot=(-0.25, 0, 0), bevel=0.01, emit=0.4)
    torus(0.175, 0.01, (0, 0, 0.22), (0.1, 0.1, 0.1), p.head)


def chip_stack(loc, n=5, color=(0.85, 0.15, 0.15), parent=None):
    for i in range(n):
        cyl(0.03, 0.008, (loc[0], loc[1], loc[2] + 0.004 + i * 0.009), color if i % 2 == 0 else (0.95, 0.95, 0.95),
            parent, verts=16)


def neon(body, loc, size=0.4, color=(1.0, 0.25, 0.7), rot=(math.pi / 2, 0, 0)):
    t = text(body, loc, color, size=size, rot=rot, extrude=0.02)
    t.data.materials[0] = unique_emit_mat(color, 6.0, "neon")
    return t


def casino_set():
    """Todd's basement casino. Poker table at (0, 0.8) (top z 0.82), roulette at (-1.7, 1.9), slots at x=2.1 facing -X.
    Returns dict(table_z, wheel, slots=[screens])."""
    reset_scene(sky=(0.03, 0.02, 0.05), sky_strength=0.2, sun_energy=0.0)
    fl = box((10, 10, 0.1), (0, 0, -0.05), (0.45, 0.08, 0.12), bevel=0)
    fl.data.materials[0] = noise_mat((0.45, 0.08, 0.12), (0.3, 0.05, 0.08), scale=3.0)
    box((10, 0.2, 4), (0, 3.2, 2), (0.16, 0.1, 0.22), bevel=0)
    box((0.2, 10, 4), (-3.4, 0, 2), (0.14, 0.09, 0.2), bevel=0)
    box((0.2, 10, 4), (3.4, 0, 2), (0.14, 0.09, 0.2), bevel=0)
    box((10, 10, 0.1), (0, 0, 3.0), (0.05, 0.04, 0.06), bevel=0, rough=0.95)
    for x in (-2.6, 2.6):                                                     # basement pipes
        cyl(0.06, 6, (x, 3.0, 2.8), (0.5, 0.45, 0.4), rot=(0, math.pi / 2, 0), metal=0.6)
    # poker table
    top = cyl(1.0, 0.08, (0, 0.8, 0.78), (0.1, 0.45, 0.2), rough=0.9)
    top.scale = (1.4, 0.8, 1)
    rim = torus(1.0, 0.06, (0, 0.8, 0.82), (0.35, 0.2, 0.1))
    rim.scale = (1.4, 0.8, 1)
    cyl(0.12, 0.74, (0, 0.8, 0.37), (0.25, 0.15, 0.08))
    rr = random.Random(3)
    for k in range(9):
        a = rr.uniform(0, 2 * math.pi)
        chip_stack((0.9 * math.cos(a), 0.8 + 0.45 * math.sin(a), 0.82), n=rr.randint(3, 8),
                   color=rr.choice([(0.85, 0.15, 0.15), (0.15, 0.3, 0.85), (0.1, 0.1, 0.1), (0.2, 0.65, 0.3)]))
    for k in range(5):
        box((0.07, 0.1, 0.003), (-0.4 + k * 0.12, 0.55, 0.825), (0.97, 0.97, 0.95), rot=(0, 0, rr.uniform(-0.2, 0.2)),
            bevel=0)
    # roulette
    cyl(0.12, 0.8, (-1.7, 1.9, 0.4), (0.25, 0.15, 0.08))
    cyl(0.62, 0.1, (-1.7, 1.9, 0.85), (0.35, 0.2, 0.1))
    wheel = empty("roulette", (-1.7, 1.9, 0.91))
    for k in range(16):
        a = k * math.pi / 8
        box((0.14, 0.08, 0.02), (0.42 * math.cos(a), 0.42 * math.sin(a), 0), (0.8, 0.1, 0.1) if k % 2 else (0.05, 0.05, 0.05),
            wheel, rot=(0, 0, a), bevel=0)
    cyl(0.32, 0.03, (0, 0, 0), (0.6, 0.4, 0.2), wheel, metal=0.6, rough=0.3)
    cone(0.06, 0.0, 0.12, (0, 0, 0.06), (0.9, 0.75, 0.3), wheel, metal=0.8)
    # slot machines
    slots = []
    for i, y in enumerate((2.6, 1.9, 1.2)):
        r_ = empty("slot", (2.1, y, 0), None)
        r_.rotation_euler = (0, 0, -math.pi / 2)
        box((0.6, 0.5, 1.5), (0, 0, 0.75), (0.75, 0.6, 0.15), r_, bevel=0.04, metal=0.5, rough=0.3)
        scr = box((0.46, 0.02, 0.3), (0, -0.26, 1.05), (0.95, 0.95, 0.9), r_, bevel=0)
        scr.data.materials[0] = unique_emit_mat((0.95, 0.95, 0.9), 1.6, "slotscreen")
        text("7 7 7", (0, -0.275, 1.05), (0.85, 0.1, 0.1), size=0.12, parent=r_, extrude=0.0)
        ball(0.08, (0, -0.1, 1.62), (1, 0.2, 0.2), r_, emit=3.0)
        cyl(0.015, 0.35, (0.34, 0, 1.0), (0.7, 0.7, 0.72), r_, metal=0.8)
        ball(0.04, (0.34, 0, 1.18), (0.9, 0.1, 0.1), r_)
        slots.append(r_)
    for (loc, c, e) in (((0, 0.8, 2.2), (1.0, 0.85, 0.6), 150), ((-2.0, 1.6, 2.4), (1.0, 0.3, 0.6), 120),
                        ((2.4, 1.6, 2.4), (0.4, 0.5, 1.0), 120), ((0, -2.5, 2.0), (0.9, 0.85, 1.0), 120)):
        _glow_light("casino", loc, c, e, radius=0.5)
    return dict(table_z=0.82, wheel=wheel, slots=slots)


# ---------------------------------------------------------------- episode 14 (huss): classroom, morgue, church
CHALK = (0.12, 0.3, 0.2)
CASH = (0.45, 0.72, 0.4)


def student_desk(loc, rot_z=0.0):
    """A school desk (top at 0.72) with its chair behind it (the chair's seat at y+0.45). Faces -Y."""
    root = empty("desk", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((0.7, 0.48, 0.04), (0, -0.42, 0.72), (0.78, 0.6, 0.4), root, bevel=0.01)
    for x in (-0.31, 0.31):
        cyl(0.015, 0.7, (x, -0.42, 0.35), (0.3, 0.3, 0.32), root, metal=0.6, rough=0.4, verts=8)
    box((0.44, 0.42, 0.04), (0, 0.02, 0.45), (0.2, 0.42, 0.7), root, bevel=0.01)       # chair seat
    box((0.44, 0.04, 0.34), (0, 0.24, 0.72), (0.2, 0.42, 0.7), root, bevel=0.01)       # chair back
    for x in (-0.19, 0.19):
        for y in (-0.16, 0.2):
            cyl(0.012, 0.45, (x, y, 0.225), (0.3, 0.3, 0.32), root, metal=0.6, rough=0.4, verts=8)
    return root


def classroom_set(board="", rows=((-1.7, 1.3), (0.0, 1.3), (1.7, 1.3), (-1.7, 2.6), (0.0, 2.6), (1.7, 2.6),
                                  (-1.7, 0.0), (1.7, 0.0))):
    """Students face -Y, toward the chalkboard on the front wall (y=-2.9). Your desk sits at the origin.
    Returns dict(board=chalkboard, desks=[...])."""
    reset_scene(sky=(0.75, 0.82, 0.9), sky_strength=0.45, sun_energy=1.0, sun_angle=(55, 0, -30))
    floor = box((14, 14, 0.2), (0, 0, -0.1), (0.72, 0.7, 0.62), bevel=0)
    floor.data.materials[0] = checker_mat((0.78, 0.76, 0.7), (0.6, 0.62, 0.6), scale=6.0, rough=0.35)
    wall = (0.86, 0.84, 0.72)
    box((14, 0.2, 6), (0, -3.0, 3.0), wall, bevel=0)                                  # front wall
    box((14, 0.2, 6), (0, 4.2, 3.0), wall, bevel=0)                                   # back wall
    box((0.2, 14, 6), (3.6, 0, 3.0), wall, bevel=0)                                   # window wall
    box((0.2, 14, 6), (-3.6, 0, 3.0), wall, bevel=0)
    for y in (-1.2, 1.0, 3.2):
        box((0.04, 1.4, 1.3), (3.48, y, 1.75), (0.75, 0.88, 1.0), bevel=0, emit=0.8)  # windows
    box((14, 14, 0.1), (0, 0, 3.05), (0.92, 0.92, 0.9), bevel=0)                      # ceiling
    for x in (-1.5, 1.5):
        for y in (-1.0, 1.8):
            box((0.4, 1.2, 0.04), (x, y, 2.99), (1, 1, 0.95), bevel=0, emit=1.2)       # strip lights
    box((3.4, 0.06, 1.25), (0, -2.87, 1.65), (0.45, 0.32, 0.2), bevel=0.01)           # chalkboard frame
    bd = box((3.25, 0.06, 1.1), (0, -2.85, 1.65), CHALK, bevel=0, rough=0.9)
    box((3.3, 0.12, 0.03), (0, -2.8, 1.03), (0.45, 0.32, 0.2), bevel=0)               # chalk ledge
    if board:
        text(board, (-1.4, -2.81, 1.95), (0.95, 0.95, 0.92), size=0.16, rot=(math.pi / 2, 0, math.pi), extrude=0.0)
    cyl(0.17, 0.03, (2.2, -2.88, 2.55), (0.97, 0.97, 0.97), rot=(math.pi / 2, 0, 0))      # clock
    for k in range(2):
        box((0.015, 0.01, 0.12 - k * 0.04), (2.2, -2.86, 2.55 + 0.05), (0.05, 0.05, 0.05), bevel=0,
            rot=(0, k * 1.9, 0))
    desks = [student_desk((x, y, 0)) for x, y in rows]
    td = box((1.4, 0.7, 0.76), (-1.6, -2.0, 0.38), (0.5, 0.33, 0.2), bevel=0.02)      # teacher's desk
    sp = bpy.data.lights.new("class", "SPOT")                     # points down: lights the room, not the ceiling
    sp.energy, sp.color, sp.spot_size, sp.shadow_soft_size = 700, (1.0, 0.97, 0.9), math.radians(150), 1.5
    so = bpy.data.objects.new("class", sp)
    so.location = (0, 0.3, 2.9)
    bpy.context.scene.collection.objects.link(so)
    return dict(board=bd, desks=desks, teacher_desk=td)


def board_text(body, x, z, size=0.16, color=(0.95, 0.95, 0.92)):
    """Chalk writing on the classroom board, readable from the class (it faces +Y)."""
    t = text(body, (x, -2.81, z), color, size=size, rot=(math.pi / 2, 0, math.pi), extrude=0.0)
    t.data.materials[0] = unique_emit_mat(color, 0.6, "chalk")
    return t


def student(loc, shirt, hair=(0.25, 0.15, 0.08), look=0.0, name="kid"):
    """A seated student facing -Y (sitting on a student_desk chair at loc). look = head turn in degrees (+ = +X)."""
    p = Person(name, shirt=shirt, pants=(0.2, 0.22, 0.3), hair=hair, loc=loc)
    p.pose(1, dict(POSES["sit"], head=(0, 0, look)), pelvis_z=0.47 + 0.17)
    return p


def cash_fan(parent, loc=(0, 0, 0), rot=(0, 0, 0), n=5):
    """A fan of dollar bills held in a hand."""
    root = empty("cash", loc, parent)
    root.rotation_euler = rot
    for k in range(n):
        a = math.radians(-40 + k * 80 / max(1, n - 1))
        b = box((0.07, 0.003, 0.16), (math.sin(a) * 0.06, -0.002 * k, math.cos(a) * 0.06), CASH, root,
                rot=(0, a, 0), bevel=0)
        del b
    return root


def teacher(loc, rot_z=0.0):
    """The teacher: grey bun, glasses, mustard cardigan."""
    p = Person("teacher", shirt=(0.85, 0.65, 0.2), pants=(0.25, 0.25, 0.3), hair=(0.55, 0.5, 0.48), loc=loc)
    p.root.rotation_euler = (0, 0, rot_z)
    ball(0.08, (0, 0.13, 0.3), (0.55, 0.5, 0.48), p.head)                                # bun
    for side in (-1, 1):
        torus(0.036, 0.006, (side * 0.062, -0.185, 0.15), (0.15, 0.15, 0.18), p.head, rot=(math.pi / 2, 0, 0))
    return p


def morgue_set():
    """A cold morgue: tiles, fridge drawers, a steel table under a hanging lamp at the origin."""
    reset_scene(sky=(0.3, 0.38, 0.45), sky_strength=0.25, sun_energy=0.25, sun_angle=(60, 0, 20))
    floor = box((14, 14, 0.2), (0, 0, -0.1), (0.5, 0.55, 0.58), bevel=0)
    floor.data.materials[0] = checker_mat((0.55, 0.6, 0.62), (0.42, 0.46, 0.5), scale=8.0, rough=0.3)
    tile = (0.62, 0.72, 0.74)
    wall = box((14, 0.2, 6), (0, 2.6, 3.0), tile, bevel=0)
    wall.data.materials[0] = checker_mat((0.66, 0.76, 0.78), (0.58, 0.68, 0.7), scale=12.0, rough=0.3)
    box((0.2, 14, 6), (-3.2, 0, 3.0), tile, bevel=0)
    for c in range(4):                                                                 # fridge drawers
        for r in range(3):
            x, z = -1.8 + c * 0.75, 0.5 + r * 0.62
            box((0.68, 0.06, 0.56), (x, 2.47, z), (0.72, 0.74, 0.76), bevel=0.01, metal=0.8, rough=0.3)
            box((0.2, 0.04, 0.04), (x, 2.42, z + 0.15), (0.4, 0.4, 0.42), bevel=0.005, metal=0.9, rough=0.2)
    box((2.0, 0.8, 0.05), (0, 0, 0.88), (0.75, 0.77, 0.8), bevel=0.01, metal=0.85, rough=0.25)   # table
    for x in (-0.85, 0.85):
        cyl(0.04, 0.86, (x, 0, 0.43), (0.6, 0.62, 0.65), metal=0.8, rough=0.3)
    cyl(0.005, 0.8, (0, 0, 2.6), (0.1, 0.1, 0.1))                                       # lamp cord
    cone(0.28, 0.06, 0.22, (0, 0, 2.15), (0.25, 0.3, 0.3), metal=0.4)
    ball(0.07, (0, 0, 2.04), (1, 0.98, 0.9), emit=6.0)
    lamp = bpy.data.lights.new("morgue_lamp", "SPOT")
    lamp.energy, lamp.color, lamp.spot_size = 260, (1.0, 0.97, 0.88), math.radians(75)
    lo = bpy.data.objects.new("morgue_lamp", lamp)
    lo.location = (0, 0, 2.0)
    bpy.context.scene.collection.objects.link(lo)
    _glow_light("morgue_fill", (1.5, -2.5, 2.2), (0.6, 0.8, 1.0), 120, radius=1.5)


def sheet_body(loc, length=1.85):
    """A body under a white sheet on the table, head toward -X, feet with a toe tag sticking out at +X."""
    root = empty("sheet_body", loc)
    sheet = (0.94, 0.95, 0.96)
    ball(0.2, (-length / 2 + 0.2, 0, 0.12), sheet, root, scale=(1.0, 1.0, 0.75))           # head
    box((length - 0.45, 0.62, 0.22), (0.05, 0, 0.11), sheet, root, bevel=0.1)               # body
    box((0.06, 0.66, 0.16), (length / 2 - 0.15, 0, 0.08), sheet, root, bevel=0.03)
    for y in (-0.1, 0.1):
        ball(0.06, (length / 2 - 0.05, y, 0.09), SKIN, root, scale=(0.9, 0.8, 1.1))           # feet
    tag = box((0.005, 0.07, 0.04), (length / 2 + 0.02, 0.1, 0.03), (0.95, 0.85, 0.55), root, bevel=0)
    del tag
    return root


def coroner(loc, rot_z=0.0):
    """The coroner: lab coat, glasses, blue gloves."""
    p = Person("coroner", shirt=(0.3, 0.4, 0.5), pants=(0.2, 0.22, 0.3), hair=(0.15, 0.12, 0.1), loc=loc)
    p.root.rotation_euler = (0, 0, rot_z)
    outfit(p, (0.95, 0.96, 0.97), name="labcoat")
    box((0.5, 0.31, 0.3), (0, 0, -0.18), (0.95, 0.96, 0.97), p.torso, bevel=0.06)               # coat tail
    for side in (-1, 1):
        torus(0.036, 0.006, (side * 0.062, -0.185, 0.15), (0.1, 0.1, 0.12), p.head, rot=(math.pi / 2, 0, 0))
    for tag in "RL":
        ball(0.07, (0, 0, 0), (0.35, 0.55, 0.9), p.hand(tag), rough=0.3)
    return p


def church_set():
    """A funeral: pews either side of a red aisle facing the altar (+Y). The coffin stands at (0, 4.6) along X,
    the podium at (1.75, 4.5) on the altar step (z 0.3). Returns dict(coffin=root, stand_top=z, pews=[(x, y)...])."""
    reset_scene(sky=(0.85, 0.78, 0.65), sky_strength=0.55, sun_energy=0.9, sun_angle=(50, 0, 160))
    floor = box((20, 20, 0.2), (0, 0, -0.1), (0.55, 0.5, 0.45), bevel=0)
    floor.data.materials[0] = checker_mat((0.6, 0.55, 0.48), (0.5, 0.45, 0.4), scale=3.0, rough=0.4)
    box((1.2, 12, 0.01), (0, 0.5, 0.005), (0.55, 0.06, 0.08), bevel=0)                        # aisle runner
    stone = (0.88, 0.84, 0.76)
    box((14, 0.3, 8), (0, 6.2, 4.0), stone, bevel=0)                                          # altar wall
    box((0.3, 20, 8), (-4.2, 0, 4.0), stone, bevel=0)
    box((0.3, 20, 8), (4.2, 0, 4.0), stone, bevel=0)
    glass = [(0.9, 0.2, 0.2), (0.2, 0.4, 0.9), (0.95, 0.75, 0.2), (0.3, 0.75, 0.35)]
    for wx in (-2.4, 0.0, 2.4):                                                                # stained glass
        for i in range(3):
            for j in range(5):
                box((0.28, 0.04, 0.3), (wx - 0.3 + i * 0.3, 6.04, 2.4 + j * 0.32), glass[(i + j + int(wx)) % 4],
                    bevel=0, emit=1.6)
        box((1.0, 0.03, 1.72), (wx, 6.06, 3.04), (0.2, 0.18, 0.15), bevel=0)
    box((5.0, 1.9, 0.3), (0, 5.15, 0.15), (0.6, 0.45, 0.3), bevel=0.02)                         # altar step
    wood = (0.4, 0.24, 0.12)
    pews = []
    for row in range(5):
        y = 2.6 - row * 1.1
        for side in (-1, 1):
            x = side * 1.9
            box((2.4, 0.42, 0.06), (x, y, 0.45), wood, bevel=0.01)
            box((2.4, 0.06, 0.5), (x, y - 0.22, 0.75), wood, bevel=0.01)                        # backrest (toward -Y)
            for ex in (-1.18, 1.18):
                box((0.06, 0.5, 0.95), (x + ex, y - 0.02, 0.47), wood, bevel=0.01)
            pews.append((x, y))
    box((1.1, 0.6, 0.55), (0, 4.6, 0.575), (0.2, 0.15, 0.12), bevel=0.02)                       # coffin stand
    cf = coffin((0, 4.6, 0.85), open_lid=True)
    cf.rotation_euler = (0, 0, math.pi / 2)
    box((1.9, 0.66, 0.05), (0, 4.6, 0.95), (0.95, 0.92, 0.9), bevel=0.01)                       # satin lining
    for x in (-1.0, 1.0):
        flowers((x, 4.75, 0.3), seed=int(x * 3 + 5))
        box((0.3, 0.3, 0.3), (x, 4.75, 0.15), (0.85, 0.85, 0.82), bevel=0.02)
        ball(0.22, (x, 4.75, 0.55), (0.95, 0.95, 0.96), seg=12, scale=(1, 1, 0.8))              # white wreath
    pod = empty("podium", (1.75, 4.5, 0.3))
    box((0.6, 0.45, 1.05), (0, 0, 0.52), (0.45, 0.28, 0.15), pod, bevel=0.02)
    box((0.66, 0.5, 0.05), (0, -0.04, 1.08), (0.35, 0.2, 0.1), pod, rot=(math.radians(-18), 0, 0), bevel=0.01)
    _glow_light("church", (0, 1.5, 4.5), (1.0, 0.9, 0.75), 900, radius=2.5)
    _glow_light("altar", (0, 3.4, 2.8), (1.0, 0.85, 0.65), 250, radius=1.0)
    return dict(coffin=cf, stand_top=0.85, pews=pews, podium=pod)


def corpse(loc, rot_x=-90.0, name="you", **kw):
    """You, lying face up in the coffin: head toward -X, root at the feet. Eyes shut, hands folded."""
    p = Person(name, loc=loc, **kw)
    p.root.rotation_euler = (math.radians(rot_x), 0, math.radians(90))
    for e in p.eyes:
        key(e, 1, scale=(1, 1, 0.1))
    p.pose(1, CORPSE_REST)
    return p


CORPSE_REST = {"shoulderR": (0, -5, 0), "elbowR": (-8, 0, 0), "shoulderL": (0, 5, 0), "elbowL": (-8, 0, 0)}


# ---------------------------------------------------------------- episode 15 (late to work): office, boss, censor
SUIT = (0.22, 0.24, 0.3)
HAIR_BIT = (0.18, 0.12, 0.07)
FUZZ = ((0.36, 0.24, 0.14), (0.24, 0.15, 0.08))


def _spot(name, loc, energy, size_deg=120, soft=1.0, color=(1.0, 0.96, 0.9)):
    sp = bpy.data.lights.new(name, "SPOT")
    sp.energy, sp.color, sp.spot_size, sp.shadow_soft_size = energy, color, math.radians(size_deg), soft
    so = bpy.data.objects.new(name, sp)
    so.location = loc
    bpy.context.scene.collection.objects.link(so)
    return so


def wall_clock(loc, hour=9, minute=47, rot_z=0.0):
    """A wall clock facing -Y (rotate with rot_z). Returns (hour_hand, minute_hand) pivots: rotate about local Y."""
    root = empty("clock", loc)
    root.rotation_euler = (0, 0, rot_z)
    cyl(0.24, 0.05, (0, 0, 0), (0.12, 0.12, 0.14), root, rot=(math.pi / 2, 0, 0))
    cyl(0.21, 0.052, (0, -0.002, 0), (0.98, 0.98, 0.96), root, rot=(math.pi / 2, 0, 0))
    for k in range(12):
        a = k * math.pi / 6
        box((0.012, 0.01, 0.035), (0.18 * math.sin(a), -0.03, 0.18 * math.cos(a)), (0.1, 0.1, 0.1), root,
            rot=(0, a, 0), bevel=0)
    hands = []
    for length, w, ang in ((0.1, 0.022, (hour % 12 + minute / 60) * 30), (0.16, 0.014, minute * 6)):
        pv = empty("hand", (0, -0.035 - len(hands) * 0.006, 0), root)
        box((w, 0.006, length), (0, 0, length / 2 - 0.02), (0.08, 0.08, 0.1), pv, bevel=0)
        pv.rotation_euler = (0, math.radians(ang), 0)
        hands.append(pv)
    ball(0.015, (0, -0.045, 0), (0.8, 0.15, 0.1), root)
    return hands[0], hands[1]


def spin_clock(hands, f0, f1, hours=6.0, start=(9, 47)):
    """Time-lapse: the minute hand whips round `hours` times between f0 and f1."""
    h, m = hands
    a_m0 = start[1] * 6
    a_h0 = (start[0] % 12 + start[1] / 60) * 30
    for i in range(0, 9):
        t = i / 8
        f = int(f0 + (f1 - f0) * t)
        key(m, f, rot=(0, math.radians(a_m0 + 360 * hours * t), 0))
        key(h, f, rot=(0, math.radians(a_h0 + 30 * hours * t), 0))
    for o in (h, m):
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"


def office_set(window="day"):
    """The boss's corner office. The boss's chair sits at (0, 0.65) facing -Y; his desk is behind it at y=1.45.
    Returns dict(clock=(hour, minute) hands, windows={day, dusk, night} panels)."""
    reset_scene(sky=(0.75, 0.82, 0.9), sky_strength=0.45, sun_energy=0.8, sun_angle=(55, 0, 30))
    floor = box((14, 14, 0.2), (0, 0, -0.1), (0.35, 0.4, 0.48), bevel=0)
    floor.data.materials[0] = noise_mat((0.35, 0.4, 0.48), (0.3, 0.34, 0.42), scale=4.0)
    wall = (0.82, 0.8, 0.74)
    box((14, 0.2, 6), (0, 2.6, 3.0), wall, bevel=0)
    box((0.2, 14, 6), (-2.7, 0, 3.0), wall, bevel=0)
    box((0.2, 14, 6), (2.9, 0, 3.0), wall, bevel=0)
    box((14, 14, 0.1), (0, 0, 2.85), (0.92, 0.92, 0.9), bevel=0)
    wins = {}
    for name, col, em in (("day", (0.55, 0.78, 1.0), 1.4), ("dusk", (1.0, 0.55, 0.3), 1.2), ("night", (0.08, 0.1, 0.25), 0.6)):
        wins[name] = box((2.6, 0.03, 1.5), (0.6, 2.48, 1.65), col, bevel=0, emit=em)
    for i, (x, h) in enumerate(((-0.4, 0.9), (0.0, 1.3), (0.45, 0.7), (0.9, 1.1), (1.4, 0.8), (1.75, 1.2))):
        box((0.32, 0.02, h), (x, 2.46, 0.9 + h / 2), (0.25, 0.3, 0.38), bevel=0)                 # skyline
    for x in (-0.72, 1.92):
        box((0.08, 0.06, 1.6), (x, 2.45, 1.65), (0.3, 0.3, 0.32), bevel=0)
    box((2.7, 0.06, 0.08), (0.6, 2.45, 2.44), (0.3, 0.3, 0.32), bevel=0)
    box((2.7, 0.06, 0.08), (0.6, 2.45, 0.88), (0.3, 0.3, 0.32), bevel=0)
    for k in ("dusk", "night"):
        hide_until(wins[k], 10 ** 6)
    wood = (0.4, 0.24, 0.13)
    box((1.9, 0.85, 0.06), (0, 1.5, 0.76), wood, bevel=0.015)                                   # desk
    box((1.85, 0.8, 0.7), (0, 1.55, 0.37), (0.33, 0.2, 0.1), bevel=0.01)
    box((0.5, 0.04, 0.32), (0.35, 1.7, 1.0), (0.1, 0.1, 0.12), bevel=0.01)                      # monitor
    box((0.46, 0.03, 0.28), (0.35, 1.68, 1.0), (0.3, 0.55, 0.85), bevel=0, emit=1.2)
    np_ = box((0.42, 0.08, 0.1), (-0.45, 1.15, 0.84), (0.85, 0.7, 0.3), bevel=0.01, metal=0.7, rough=0.3)
    del np_
    text("BOSS", (-0.45, 1.105, 0.84), (0.1, 0.08, 0.05), size=0.065, extrude=0.0)
    ch = empty("exec_chair", (0, 0.68, 0))                                                      # executive chair
    box((0.62, 0.6, 0.12), (0, 0, 0.48), (0.08, 0.08, 0.09), ch, bevel=0.04)
    box((0.62, 0.14, 0.95), (0, 0.32, 0.98), (0.08, 0.08, 0.09), ch, bevel=0.05)
    cyl(0.04, 0.4, (0, 0, 0.22), (0.5, 0.5, 0.52), ch, metal=0.8)
    for k in range(5):
        a = k * 2 * math.pi / 5
        box((0.04, 0.32, 0.03), (0.16 * math.sin(a), 0.16 * math.cos(a), 0.03), (0.4, 0.4, 0.42), ch,
            rot=(0, 0, -a), bevel=0, metal=0.8)
    pot = cyl(0.16, 0.36, (-2.2, 2.1, 0.18), (0.75, 0.75, 0.72))                                # plant
    del pot
    for k in range(6):
        cone(0.1, 0.0, 0.7, (-2.2 + 0.08 * math.sin(k), 2.1 + 0.08 * math.cos(k), 0.7), (0.2, 0.5, 0.25),
             rot=(0.35 * math.sin(k * 2), 0.35 * math.cos(k * 2), 0))
    clock = wall_clock((-1.55, 2.47, 2.0))
    _spot("office", (0, 0.2, 2.75), 650, size_deg=150, soft=1.5)
    _glow_light("office_fill", (1.8, -2.5, 1.8), (1.0, 0.95, 0.9), 120, radius=1.5)
    return dict(clock=clock, windows=wins, chair=ch)


def mosaic(parent, loc, size=(0.3, 0.22, 0.24), n=(5, 4, 4), seed=1, cell=None):
    """A chunky pixel-mosaic censor block (cubes in random skin/pink/brown tones)."""
    r = random.Random(seed)
    root = empty("mosaic", loc, parent)
    pal = [(0.95, 0.75, 0.62), (0.85, 0.6, 0.5), (0.98, 0.82, 0.72), (0.75, 0.5, 0.42), (0.6, 0.4, 0.32),
           (0.9, 0.55, 0.6), (0.35, 0.22, 0.15)]
    sx, sy, sz = size
    nx, ny, nz = n
    for i in range(nx):
        for j in range(ny):
            for k in range(nz):
                if 0 < i < nx - 1 and 0 < j < ny - 1 and 0 < k < nz - 1:
                    continue                                                  # hollow: outer shell only
                c = (sx / nx, sy / ny, sz / nz)
                box(c, (-sx / 2 + c[0] * (i + 0.5), -sy / 2 + c[1] * (j + 0.5), -sz / 2 + c[2] * (k + 0.5)),
                    r.choice(pal), root, bevel=0, rough=0.8)
    return root


def pants_down(p, pants=None, boxers=None, dots=None, seed=3):
    """Bare legs with the trousers bunched round the ankles. boxers=colour keeps underwear on (else bare)."""
    pants = pants or (0.2, 0.22, 0.3)
    for tag in "RL":
        for j in ("hip", "knee"):
            for o in p.joints[j + tag].children:
                if o.type == "MESH" and abs(o.location.z + (0.23 if j == "hip" else 0.22)) < 0.01:
                    o.data.materials[0] = mat(SKIN)
        torus(0.085, 0.04, (0, 0, -0.36), pants, p.joints["knee" + tag])                    # bunched trousers
        torus(0.08, 0.035, (0, 0, -0.31), pants, p.joints["knee" + tag])
    for o in p.torso.children:
        if o.type == "MESH" and abs(o.location.z + 0.02) < 0.01:
            o.data.materials[0] = mat(boxers if boxers else SKIN)
    if boxers:
        r = random.Random(seed)
        for tag in "RL":
            b = cyl(0.095, 0.18, (0, 0, -0.08), boxers, p.joints["hip" + tag])
            del b
            if dots:
                for _ in range(5):
                    a, z = r.uniform(0, 6.28), r.uniform(-0.15, -0.01)
                    ball(0.022, (0.096 * math.cos(a), 0.096 * math.sin(a), z), dots, p.joints["hip" + tag],
                         scale=(1, 1, 1), seg=8)
        if dots:
            for x, z in ((-0.12, 0.0), (0.1, -0.05), (0.0, 0.03), (0.16, 0.02), (-0.05, -0.06)):
                for y in (-0.127, 0.127):
                    ball(0.022, (x, y, z), dots, p.torso, scale=(1, 0.3, 1), seg=8)


def boss(loc=(0, 0.68, 0), rot_z=0.0, pants_down_=True, sweater=False):
    """The boss: bald, crooked mustache, grey suit, red tie. With pants_down_, a mosaic block covers his lap."""
    p = Person("boss", shirt=(0.95, 0.95, 0.97), pants=SUIT, hair=SKIN, loc=loc)
    p.root.rotation_euler = (0, 0, rot_z)
    for side in (-1, 1):
        ball(0.06, (side * 0.15, 0.03, 0.12), (0.45, 0.42, 0.4), p.head, scale=(0.6, 1.2, 0.7))   # side fringe
    mustache(p)
    if sweater:
        out = outfit(p, FUZZ[0], name="hair_sweater")
        for o in out:
            o.data.materials[0] = noise_mat(FUZZ[0], FUZZ[1], scale=40.0, rough=1.0)
        r = random.Random(4)
        for _ in range(26):                                              # fuzz tufts
            ball(0.03, (r.uniform(-0.24, 0.24), r.choice((-0.15, 0.15)) * r.uniform(0.9, 1.05), r.uniform(0.0, 0.6)),
                 FUZZ[1], p.torso, seg=6)
    else:
        outfit(p, SUIT, name="jacket")
        box((0.07, 0.02, 0.34), (0, -0.155, 0.38), (0.8, 0.1, 0.12), p.torso, bevel=0.005)          # tie
        box((0.1, 0.02, 0.06), (0, -0.157, 0.56), (0.8, 0.1, 0.12), p.torso, bevel=0.01)
        box((0.18, 0.012, 0.42), (0, -0.152, 0.38), (0.95, 0.95, 0.97), p.torso, bevel=0)          # shirt front
    p.mosaic = None
    if pants_down_:
        pants_down(p, pants=SUIT)
        p.mosaic = mosaic(p.pelvis, (0, -0.2, 0.02), size=(0.3, 0.26, 0.24))
    return p


SIT_SPREAD = {"hipR": (-88, 0, -20), "hipL": (-88, 0, 20), "kneeR": (88, 0, 0), "kneeL": (88, 0, 0),
              "shoulderR": (-20, 20, 0), "elbowR": (-40, 0, 0), "shoulderL": (-20, -20, 0), "elbowL": (-40, 0, 0),
              "_pelvis_z": 0.62}
KNEEL = {"hipR": (-10, 0, -6), "hipL": (-10, 0, 6), "kneeR": (100, 0, 0), "kneeL": (100, 0, 0),
         "torso": (30, 0, 0), "head": (-10, 0, 0), "shoulderR": (-75, 0, -10), "elbowR": (-35, 0, 0),
         "shoulderL": (-70, 0, 15), "elbowL": (-40, 0, 0), "_pelvis_z": 0.5}


def tiny_scissors(parent, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0):
    """Little grooming scissors. Returns (root, blade_a, blade_b): snip() opens and closes them."""
    root = empty("scissors", loc, parent)
    root.rotation_euler = rot
    root.scale = (s, s, s)
    blades = []
    for side in (-1, 1):
        b = empty("blade", (0, 0, 0), root)
        box((0.008, 0.004, 0.09), (0, 0, 0.045), (0.85, 0.86, 0.9), b, bevel=0, metal=0.9, rough=0.15)
        torus(0.016, 0.005, (side * 0.012, 0, -0.025), (0.9, 0.2, 0.3), b, rot=(math.pi / 2, 0, 0))
        blades.append(b)
    return root, blades[0], blades[1]


def snip(sc, f0, f1, rate=4, wide=22):
    _, a, b = sc
    f, open_ = f0, True
    while f <= f1:
        ang = math.radians(wide if open_ else 2)
        key(a, f, rot=(0, ang, 0))
        key(b, f, rot=(0, -ang, 0))
        open_ = not open_
        f += rate // 2 or 1


def hair_bits(loc, f0, f1, every=2, seed=6, spread=0.35, floor=0.01, color=HAIR_BIT, n_max=70):
    """Hair confetti: little curls pop from loc and drift to the floor (and stay there)."""
    r = random.Random(seed)
    out = []
    f = f0
    while f < f1 and len(out) < n_max:
        h = box((0.035, 0.004, 0.006), loc, color, rot=(r.uniform(0, 3), r.uniform(0, 3), r.uniform(0, 3)), bevel=0)
        key(h, 1, scale=0.001)
        key(h, f - 1, scale=0.001)
        key(h, f, scale=1.0)
        dest = (loc[0] + r.uniform(-spread, spread), loc[1] + r.uniform(-spread, spread * 0.6), floor)
        fly(h, f, f + r.randint(14, 22), loc, dest, arc=r.uniform(0.05, 0.2),
            spin=(r.uniform(-400, 400), r.uniform(-400, 400), r.uniform(-400, 400)))
        out.append(h)
        f += every
    return out


def hair_pile(loc, f0, f1, top=0.55, r=0.6):
    """A heap of hair that grows from nothing to `top` metres between f0 and f1."""
    root = empty("hair_pile", loc)
    m = noise_mat(HAIR_BIT, (0.1, 0.06, 0.03), scale=60.0, rough=1.0)
    b = ball(r, (0, 0, 0), HAIR_BIT, root, scale=(1, 1, top / r), seg=20)
    b.data.materials[0] = m
    for k in range(9):
        a = k * 0.7
        t = ball(r * 0.35, (r * 0.7 * math.cos(a), r * 0.7 * math.sin(a), 0.0), HAIR_BIT, root, seg=10)
        t.data.materials[0] = m
    key(root, 1, scale=(0.001, 0.001, 0.001))
    key(root, f0, scale=(0.15, 0.15, 0.08))
    key(root, f1, scale=(1, 1, 1))
    return root


def car(loc, rot_z=0.0, color=(0.75, 0.1, 0.12)):
    root = empty("car", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((1.7, 3.9, 0.6), (0, 0, 0.55), color, root, bevel=0.12, metal=0.3, rough=0.3)
    box((1.5, 2.0, 0.55), (0, 0.25, 1.05), color, root, bevel=0.15, metal=0.3, rough=0.3)
    box((1.52, 1.8, 0.4), (0, 0.25, 1.07), (0.15, 0.2, 0.28), root, bevel=0.1, rough=0.1)
    for x in (-0.8, 0.8):
        for y in (-1.25, 1.25):
            cyl(0.33, 0.24, (x, y, 0.33), (0.08, 0.08, 0.08), root, rot=(0, math.pi / 2, 0))
    return root


def parking_set(sign="RESERVED\nCERTIFIED\nDUMBASS"):
    """Office parking lot. Spots run along X; your empty spot is at x=0 with its sign at y=2.4."""
    reset_scene(sky=(0.45, 0.65, 0.95), sky_strength=0.8, sun_energy=2.4, sun_angle=(50, 0, 30))
    lot = box((40, 40, 0.2), (0, 0, -0.1), (0.25, 0.25, 0.27), bevel=0)
    lot.data.materials[0] = noise_mat((0.27, 0.27, 0.29), (0.2, 0.2, 0.22), scale=8.0, rough=0.9)
    for x in (-3.9, -1.3, 1.3, 3.9):
        box((0.12, 4.6, 0.012), (x, 0.0, 0.006), (0.95, 0.95, 0.92), bevel=0)
    for x in (-2.6, 0.0, 2.6):
        box((1.6, 0.18, 0.12), (x, 2.0, 0.06), (0.7, 0.7, 0.68), bevel=0.02)                     # wheel stop
    box((40, 0.4, 0.15), (0, 2.6, 0.075), (0.6, 0.6, 0.58), bevel=0)                              # curb
    bld = box((30, 1.0, 9), (0, 6.0, 4.5), (0.72, 0.74, 0.78), bevel=0)
    del bld
    for x in range(-12, 13, 2):
        for z in (1.6, 3.6, 5.6, 7.6):
            box((1.3, 0.05, 1.1), (x, 5.48, z), (0.4, 0.6, 0.8), bevel=0, rough=0.1, metal=0.3)
    box((3.0, 0.06, 0.6), (0, 5.45, 0.9), (0.15, 0.15, 0.17), bevel=0)
    text("MEGACORP", (0, 5.41, 0.9), (0.95, 0.95, 0.95), size=0.38, extrude=0.0)
    cyl(0.04, 2.6, (0, 2.4, 1.3), (0.5, 0.5, 0.52), metal=0.8)                                    # sign post
    box((1.15, 0.04, 0.85), (0, 2.37, 2.35), (0.97, 0.97, 0.97), bevel=0.01)
    box((1.09, 0.03, 0.79), (0, 2.355, 2.35), (0.1, 0.25, 0.65), bevel=0)
    t = text(sign, (0, 2.335, 2.35), (1, 1, 1), size=0.15, extrude=0.0)
    t.data.align_y = "CENTER"
    for x, c in ((-2.6, (0.85, 0.75, 0.2)), (2.6, (0.15, 0.2, 0.25))):
        car((x, 0.0, 0), color=c)


def coworker(loc, rot_z=0.0, shirt=(0.6, 0.7, 0.8), boxers=(0.9, 0.3, 0.35), dots=None, hair=(0.25, 0.15, 0.08),
             name="cow"):
    """An office worker with their trousers round their ankles and their boxers out."""
    p = Person(name, shirt=shirt, pants=(0.2, 0.22, 0.3), hair=hair, loc=loc)
    p.root.rotation_euler = (0, 0, rot_z)
    box((0.07, 0.02, 0.3), (0, -0.14, 0.4), (0.2, 0.25, 0.5), p.torso, bevel=0.005)                # tie
    pants_down(p, boxers=boxers, dots=dots)
    p.pose(1, "stand")
    return p


def cubicles(origin=(0, 0, 0), n=4, label="BALL HAIR\nDEPT."):
    """A row of grey cubicles along X (openings facing -Y); the last one (+X end) is yours, with a sign."""
    ox, oy, oz = origin
    grey = (0.6, 0.62, 0.66)
    for k in range(n + 1):
        box((0.06, 1.6, 1.4), (ox + k * 1.8, oy + 0.4, 0.7), grey, bevel=0.01)
    box((1.8 * n, 0.06, 1.4), (ox + 0.9 * n, oy + 1.2, 0.7), grey, bevel=0.01)
    for k in range(n):
        box((1.2, 0.6, 0.05), (ox + 0.9 + k * 1.8, oy + 0.85, 0.74), (0.85, 0.85, 0.82), bevel=0.01)
        box((0.4, 0.04, 0.28), (ox + 0.9 + k * 1.8, oy + 1.05, 0.95), (0.1, 0.1, 0.12), bevel=0.01)
    sx = ox + 0.9 + (n - 1) * 1.8
    box((0.9, 0.04, 0.5), (sx, oy - 0.35, 1.75), (0.95, 0.85, 0.2), bevel=0.01)
    cyl(0.015, 0.4, (sx - 0.35, oy - 0.35, 1.3), (0.4, 0.4, 0.42))
    cyl(0.015, 0.4, (sx + 0.35, oy - 0.35, 1.3), (0.4, 0.4, 0.42))
    text(label, (sx, oy - 0.375, 1.75), (0.1, 0.08, 0.05), size=0.1, extrude=0.0)


def open_office_set():
    reset_scene(sky=(0.75, 0.82, 0.9), sky_strength=0.45, sun_energy=0.8, sun_angle=(55, 0, 30))
    floor = box((40, 40, 0.2), (0, 0, -0.1), (0.35, 0.4, 0.48), bevel=0)
    floor.data.materials[0] = noise_mat((0.35, 0.4, 0.48), (0.3, 0.34, 0.42), scale=4.0)
    box((40, 0.2, 6), (0, 3.2, 3.0), (0.82, 0.8, 0.74), bevel=0)
    box((40, 40, 0.1), (0, 0, 2.85), (0.92, 0.92, 0.9), bevel=0)
    for x in (-3, 0, 3, 6):
        box((0.5, 1.4, 0.04), (x, 0.5, 2.79), (1, 1, 0.95), bevel=0, emit=1.2)
    _spot("open_office", (1.5, -0.5, 2.75), 900, size_deg=160, soft=2.0)
    _glow_light("open_fill", (1.5, -4.0, 1.8), (1.0, 0.95, 0.9), 200, radius=2.0)


def stamp(parent, loc=(0, 0, 0), rot=(0, 0, 0)):
    root = empty("stamp", loc, parent)
    root.rotation_euler = rot
    cyl(0.025, 0.1, (0, 0, 0.06), (0.15, 0.1, 0.08), root)
    ball(0.035, (0, 0, 0.12), (0.15, 0.1, 0.08), root)
    box((0.09, 0.06, 0.03), (0, 0, 0.0), (0.7, 0.1, 0.1), root, bevel=0.005)
    return root


def rocking_chair(loc, rot_z=0.0, color=(0.45, 0.28, 0.15)):
    """Seat at 0.45, facing -Y. Rock it by keying root rot x."""
    root = empty("rocker", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((0.5, 0.48, 0.05), (0, 0, 0.45), color, root, bevel=0.01)
    box((0.5, 0.05, 0.7), (0, 0.24, 0.85), color, root, bevel=0.01, rot=(math.radians(-10), 0, 0))
    for x in (-0.23, 0.23):
        for y in (-0.18, 0.18):
            box((0.04, 0.04, 0.4), (x, y, 0.25), color, root, bevel=0.005)
        for k in range(7):                                                   # curved runner
            t = (k - 3) / 3.0
            box((0.04, 0.16, 0.03), (x, t * 0.42, 0.05 + 0.06 * t * t), color, root,
                rot=(math.atan(0.12 * t / 0.42 * 3), 0, 0), bevel=0)
        box((0.04, 0.45, 0.04), (x, 0.0, 0.68), color, root, bevel=0.005)    # arm rest
    return root


def hair_sweater_wip(parent, loc=(0, 0, 0)):
    """A half-knitted hairy sweater hanging from knitting needles."""
    root = empty("sweater", loc, parent)
    m = noise_mat(FUZZ[0], FUZZ[1], scale=40.0, rough=1.0)
    for size, l in (((0.36, 0.06, 0.3), (0, 0, -0.17)), ((0.12, 0.06, 0.24), (-0.22, 0, -0.12)),
                    ((0.12, 0.06, 0.24), (0.22, 0, -0.12))):
        b = box(size, l, FUZZ[0], root, bevel=0.03)
        b.data.materials[0] = m
    for side in (-1, 1):
        cyl(0.006, 0.36, (side * 0.06, 0, 0.02), (0.75, 0.75, 0.8), root, rot=(0, math.radians(90 + side * 20), 0),
            metal=0.8)
    return root


# ---------------------------------------------------------------- episode 16 (Todd ate the sun)
SUNGLOW = (1.0, 0.72, 0.18)


def pitch_dark(bloom=0.05):
    """Near-black world, a faint blue moon fill so silhouettes still read."""
    s = reset_scene(sky=(0.006, 0.008, 0.02), sky_strength=0.35, sun_energy=0.06, sun_angle=(55, 0, 150))
    s.eevee.bloom_intensity = bloom
    s.eevee.bloom_threshold = 0.9
    return s


def glow_eyes(p, strength=0.6, closed_until=None, open_at=None):
    """Cartoon eyes that read in the dark (emissive whites). Optionally shut until `open_at`, then pop open."""
    whites = [o for o in p.head.children if o.type == "MESH" and abs(o.location.y + 0.135) < 1e-3
              and abs(abs(o.location.x) - 0.062) < 1e-3]
    for w in whites:
        w.data.materials[0] = unique_emit_mat((0.98, 0.98, 0.98), strength, "eyewhite")
    if open_at is not None:
        for o in whites + list(p.eyes):
            key(o, 1, scale=(1, 1, 0.08))
            key(o, open_at - 1, scale=(1, 1, 0.08))
            key(o, open_at + 2, scale=(1.2, 1.2, 1.3))
            key(o, open_at + 5, scale=(1, 1, 1))
    return whites


def digital_clock(loc, label="9:00 AM", rot_z=0.0, glow=5.0):
    root = empty("dclock", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((0.32, 0.12, 0.14), (0, 0, 0.07), (0.03, 0.03, 0.035), root, bevel=0.02, rough=0.3)
    t = text(label, (0, -0.062, 0.07), (1.0, 0.1, 0.08), size=0.055, parent=root, extrude=0.0)
    t.data.materials[0] = unique_emit_mat((1.0, 0.1, 0.08), 3.0, "clock_digits")
    _glow_light("clock_glow", (0, -0.25, 0.1), (1.0, 0.15, 0.1), glow, root, radius=0.05)
    return root


def lying_in_bed(p, bed_loc=(0, 2.1, 0)):
    """Put a Person flat on their back in kit.bed (head on the pillow), blanket up to the chest."""
    p.root.location = (bed_loc[0], bed_loc[1] - 1.1, 0.72)
    p.root.rotation_euler = (math.radians(-90), 0, 0)
    p.pose(1, {"shoulderR": (0, 0, -6), "shoulderL": (0, 0, 6), "elbowR": (-10, 0, 0), "elbowL": (-10, 0, 0)},
           pelvis_z=0.95)
    return blanket((bed_loc[0], bed_loc[1] - 0.45, 0.9), color=(0.3, 0.42, 0.72), size=(1.66, 1.45, 0.14))


def sun_belly(t, energy=110.0, r=0.3, emit=2.2):
    """Todd swallowed the sun: a glowing ball of a belly, a warm light inside it and a glowing mouth."""
    b = ball(r, (0, -0.15, 0.22), SUNGLOW, t.torso, scale=(1, 0.85, 0.92), seg=32)
    b.data.materials[0] = unique_emit_mat(SUNGLOW, emit, "sunbelly")
    for k in range(10):                                            # little rays poking out of it
        a = k * 2 * math.pi / 10
        c = cone(0.035, 0.0, 0.16, (0.33 * math.cos(a), -0.2, 0.22 + 0.3 * math.sin(a)), SUNGLOW, t.torso,
                 rot=(0, -a + math.pi / 2, 0))
        c.data.materials[0] = b.data.materials[0]
    t.mouth.data.materials[0] = unique_emit_mat((1.0, 0.8, 0.3), 2.5, "sunmouth")
    lo = _glow_light("sun_in_todd", (0, -0.45, 0.25), (1.0, 0.75, 0.4), energy, t.torso, radius=0.35)
    return b, lo


def flat_house(loc=(0, 3, 0), w=7.0, d=6.0, h=3.2, wall=(0.82, 0.78, 0.68)):
    """A boxy house with a flat walkable roof (front face at y = loc.y - d/2). Returns the roof height."""
    x, y, _ = loc
    box((w, d, h), (x, y, h / 2), wall, bevel=0.03)
    box((w + 0.2, d + 0.2, 0.12), (x, y, h + 0.06), (0.4, 0.38, 0.38), bevel=0.01)
    for sx in (-1, 1):                                               # back and side parapets only
        box((0.15, d, 0.35), (x + sx * w / 2, y, h + 0.29), (0.45, 0.43, 0.42), bevel=0.01)
    box((w, 0.15, 0.35), (x, y + d / 2, h + 0.29), (0.45, 0.43, 0.42), bevel=0.01)
    fy = y - d / 2
    for wx in (-w / 3.2, w / 3.2):
        box((1.1, 0.06, 1.0), (x + wx, fy - 0.01, h * 0.55), (0.05, 0.06, 0.09), bevel=0.01, rough=0.15)
    box((1.0, 0.06, 2.0), (x, fy - 0.01, 1.0), (0.45, 0.16, 0.12), bevel=0.01)
    return h


def dark_street(houses=True):
    """The street at 'night' (no sun): a dark ground, dark neighbour houses and trees."""
    ground((0.16, 0.22, 0.14), size=300)
    box((300, 7, 0.06), (0, -6.5, 0.0), (0.12, 0.12, 0.13), bevel=0)
    box((300, 1.6, 0.1), (0, -2.3, 0.03), (0.3, 0.3, 0.3), bevel=0)
    if houses:
        for x, c in ((-11, (0.62, 0.36, 0.3)), (11, (0.5, 0.58, 0.7)), (-21, (0.8, 0.76, 0.6)), (21, (0.7, 0.4, 0.32))):
            house((x, 3, 0), w=6, d=6, h=3, wall=c)
        for x, c in ((-6, (0.6, 0.62, 0.7)), (6, (0.75, 0.5, 0.35)), (-16, (0.62, 0.36, 0.3)), (16, (0.82, 0.8, 0.7))):
            house((x, -15, 0), w=6, d=6, h=3, wall=c, rot_z=math.pi)
        for x in (-5.2, 5.4, -15.5, 15.8):
            tree((x, 0.5, 0), 0.9)
    for x in (-8.0, 8.5):                                            # streetlights still work (they're electric)
        streetlamp((x, -3.4, 0))


def streetlamp(loc, energy=220.0):
    x, y, _ = loc
    cyl(0.07, 4.2, (x, y, 2.1), (0.2, 0.2, 0.22), metal=0.6, rough=0.4)
    box((0.7, 0.12, 0.08), (x, y - 0.3, 4.2), (0.2, 0.2, 0.22), bevel=0.01, rot=(0, 0, math.pi / 2))
    h = box((0.36, 0.22, 0.1), (x, y - 0.6, 4.14), (1.0, 0.85, 0.55), bevel=0.02)
    h.data.materials[0] = unique_emit_mat((1.0, 0.85, 0.55), 5.0, "lamp_head")
    lo = _glow_light("streetlamp", (x, y - 0.6, 3.95), (1.0, 0.78, 0.5), energy, radius=0.2)
    return lo


def beam(p0, p1, r=0.06, color=SUNGLOW, strength=8.0, name="beam"):
    """An emissive rod of light from p0 to p1."""
    o = stream(p0, p1, r=r, color=color, name=name)
    o.data.materials[0] = unique_emit_mat(color, strength, name)
    return o


def agent(loc, rot_z=0.0, name="agent"):
    p = Person(name, shirt=(0.95, 0.95, 0.95), pants=(0.08, 0.08, 0.1), hair=(0.12, 0.1, 0.08), loc=loc)
    p.root.rotation_euler = (0, 0, rot_z)
    box((0.06, 0.02, 0.4), (0, -0.135, 0.36), (0.05, 0.05, 0.06), p.torso, bevel=0.005)     # black tie
    sunglasses(p, 1, drop=0.0)
    return p


def van(loc, rot_z=0.0, label="SPACE\nAGENCY"):
    root = empty("van", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((4.6, 2.0, 2.0), (0, 0, 1.3), (0.94, 0.94, 0.95), root, bevel=0.12)
    box((1.0, 1.9, 0.9), (-2.3, 0, 1.1), (0.94, 0.94, 0.95), root, bevel=0.1)
    box((0.06, 1.7, 0.6), (-2.82, 0, 1.4), (0.08, 0.1, 0.14), root, bevel=0.01, rough=0.1)
    for x in (-1.6, 1.5):
        for y in (-1.0, 1.0):
            cyl(0.4, 0.3, (x, y, 0.4), (0.06, 0.06, 0.06), root, rot=(math.pi / 2, 0, 0))
    text(label, (0.4, -1.02, 1.45), (0.12, 0.2, 0.6), size=0.32, parent=root, extrude=0.0)
    cyl(0.6, 0.06, (1.2, 0, 2.55), (0.85, 0.85, 0.88), root, rot=(0.5, 0, 0))                # dish
    return root


def robe_on_pigeon(root, color=(0.95, 0.95, 0.98)):
    cone(0.16, 0.08, 0.26, (0, 0.02, 0.15), color, root)
    box((0.04, 0.015, 0.2), (0, -0.13, 0.16), (0.85, 0.65, 0.15), root, bevel=0.003)          # gold stole


def book(parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    root = empty("book", loc, parent)
    root.rotation_euler = rot
    for s in (-1, 1):
        box((0.15, 0.2, 0.02), (s * 0.078, 0, 0), (0.6, 0.15, 0.15), root, rot=(0, s * 0.18, 0), bevel=0.003)
        box((0.14, 0.19, 0.012), (s * 0.075, 0, 0.012), (0.97, 0.95, 0.88), root, rot=(0, s * 0.18, 0), bevel=0.002)
    return root


# ---------------------------------------------------------------- episode 17 (the cow's date)
COW_W, COW_B = (0.97, 0.96, 0.93), (0.08, 0.08, 0.09)
BULL = (0.36, 0.2, 0.12)
SHEATH = (1.0, 0.52, 0.68)


class Cow:
    """A cartoon cow facing -Y, root on the ground between the hooves. Legs are pivots (rotate X to fold).
    kind: "cow" (white, black spots), "bull" (brown, nose ring, bow tie), "calf" (small cow)."""

    def __init__(self, loc=(0, 0, 0), rot_z=0.0, kind="cow", name="cow", s=None):
        bull = kind == "bull"
        body_c = BULL if bull else COW_W
        self.root = empty(name, loc)
        self.root.rotation_euler = (0, 0, rot_z)
        sc = s if s is not None else (0.5 if kind == "calf" else (1.08 if bull else 1.0))
        self.root.scale = (sc, sc, sc)
        self.body = empty(name + "_body", (0, 0, 0.95), self.root)
        box((0.56, 1.3, 0.58), (0, 0, 0), body_c, self.body, bevel=0.2)
        r = random.Random(17 if not bull else 18)
        if not bull:
            for _ in range(7):                                         # spots on the sides and back
                side = r.choice((-1, 1))
                ball(r.uniform(0.1, 0.17), (side * 0.27, r.uniform(-0.5, 0.5), r.uniform(-0.15, 0.2)), COW_B,
                     self.body, scale=(0.25, 1.2, 1.0))
            ball(0.16, (0.05, 0.25, 0.28), COW_B, self.body, scale=(1.2, 1.3, 0.25))
        self.legs = {}
        for tag, (x, y) in {"FR": (-0.17, -0.45), "FL": (0.17, -0.45), "BR": (-0.17, 0.45), "BL": (0.17, 0.45)}.items():
            lp = empty(f"{name}_leg{tag}", (x, y, -0.2), self.body)
            cyl(0.075, 0.62, (0, 0, -0.31), body_c, lp)
            cyl(0.085, 0.12, (0, 0, -0.69), (0.15, 0.12, 0.1), lp)
            self.legs[tag] = lp
        tail = empty(name + "_tail", (0, 0.66, 0.15), self.body)
        cyl(0.025, 0.55, (0, 0.05, -0.27), body_c, tail, rot=(0.15, 0, 0))
        ball(0.06, (0, 0.09, -0.56), COW_B if not bull else (0.15, 0.08, 0.05), tail, scale=(1, 1, 1.6))
        self.tail = tail
        self.head = empty(name + "_head", (0, -0.72, 0.22), self.body)
        box((0.36, 0.44, 0.36), (0, -0.08, 0.02), body_c, self.head, bevel=0.12)
        box((0.38, 0.2, 0.24), (0, -0.33, -0.08), (0.96, 0.66, 0.68), self.head, bevel=0.08)       # muzzle
        for sd in (-1, 1):
            ball(0.03, (sd * 0.08, -0.43, -0.06), (0.35, 0.15, 0.18), self.head, scale=(1, 0.5, 1.3))
        self.eyes, self.whites = [], []
        for sd in (-1, 1):
            w = ball(0.06, (sd * 0.13, -0.27, 0.1), (0.98, 0.98, 0.98), self.head, rough=0.3)
            e = ball(0.032, (sd * 0.135, -0.315, 0.105), (0.03, 0.03, 0.04), self.head, rough=0.15)
            ball(0.01, (sd * 0.135 + 0.01, -0.343, 0.118), (1, 1, 1), e)
            self.whites.append(w)
            self.eyes.append(e)
            ball(0.07, (sd * 0.24, 0.0, 0.12), body_c, self.head, scale=(1.4, 0.4, 0.7))          # ears
            cone(0.04, 0.008, 0.2, (sd * 0.16, 0.02, 0.28), (0.95, 0.9, 0.75), self.head,
                 rot=(0, sd * 0.9, 0))                                                            # horns
        if bull:
            torus(0.05, 0.012, (0, -0.44, -0.14), (0.95, 0.75, 0.25), self.head, rot=(0, math.pi / 2, 0),
                  metal=0.9, rough=0.2)
            box((0.24, 0.06, 0.1), (0, -0.62, 0.12), (0.8, 0.1, 0.15), self.body, bevel=0.03)        # bow tie
            ball(0.04, (0, -0.65, 0.12), (0.6, 0.05, 0.1), self.body)
            for sd in (-1, 1):
                cone(0.06, 0.0, 0.1, (sd * 0.08, -0.64, 0.12), (0.8, 0.1, 0.15), self.body,
                     rot=(0, sd * math.pi / 2, 0))

    def blink(self, frame):
        for e in self.whites + self.eyes:
            key(e, frame - 2, scale=(1, 1, 1))
            key(e, frame, scale=(1, 1, 0.1))
            key(e, frame + 3, scale=(1, 1, 1))

    def auto_blink(self, n, every=(40, 70), seed=5):
        r = random.Random(seed)
        f = r.randint(8, 25)
        while f < n - 4:
            self.blink(f)
            f += r.randint(*every)

    def nod(self, f0, f1, rate=8, amt=18):
        for k, f in enumerate(range(f0, f1, rate)):
            key(self.head, f, rot=(math.radians(amt if k % 2 else -amt * 0.3), 0, 0))
        key(self.head, f1, rot=(0, 0, 0))

    def wag(self, f0, f1, rate=8):
        for k, f in enumerate(range(f0, f1, rate)):
            key(self.tail, f, rot=(0, math.radians(25 if k % 2 else -25), 0))


def sheath_mat(alpha=0.55):
    m = bpy.data.materials.new("sheath")
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*SHEATH, 1)
    p.inputs["Roughness"].default_value = 0.12
    p.inputs["Alpha"].default_value = alpha
    m.blend_method = "BLEND"
    m.shadow_method = "HASHED"
    m.show_transparent_back = False
    return m


def sheath(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), r=0.24, length=0.55, alpha=0.55):
    """The big pink condom sleeve: a tube along local -Y with a round tip and a nub, a rolled ring at +Y."""
    root = empty("sheath", loc, parent)
    root.rotation_euler = rot
    m = sheath_mat(alpha)
    parts = [cyl(r, length, (0, -length / 2, 0), SHEATH, root, rot=(math.pi / 2, 0, 0), verts=32),
             ball(r, (0, -length, 0), SHEATH, root, seg=32),
             ball(r * 0.22, (0, -length - r - 0.02, 0), SHEATH, root, scale=(1, 1.4, 1)),
             torus(r + 0.015, 0.02, (0, 0, 0), SHEATH, root, rot=(math.pi / 2, 0, 0))]
    for o in parts:
        o.data.materials[0] = m
    parts[-1].data.materials[0] = sheath_mat(0.9)
    return root


def veil(parent, loc=(0, 0, 0)):
    m = sheath_mat(0.45)
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (1, 1, 1, 1)
    v = cone(0.3, 0.08, 0.55, loc, (1, 1, 1), parent, rot=(math.radians(-60), 0, 0))
    v.data.materials[0] = m
    torus(0.1, 0.02, (loc[0], loc[1] - 0.05, loc[2] + 0.16), (1.0, 0.75, 0.8), parent)            # flower crown
    return v


def top_hat(parent, loc=(0, 0, 0)):
    root = empty("tophat", loc, parent)
    cyl(0.2, 0.02, (0, 0, 0), (0.05, 0.05, 0.06), root)
    cyl(0.13, 0.26, (0, 0, 0.13), (0.05, 0.05, 0.06), root)
    cyl(0.135, 0.04, (0, 0, 0.04), (0.75, 0.1, 0.15), root)
    return root


def rose(parent, loc=(0, 0, 0), rot=(0, 0, 0)):
    root = empty("rose", loc, parent)
    root.rotation_euler = rot
    cyl(0.008, 0.32, (0, 0, 0), (0.2, 0.55, 0.2), root, rot=(0, math.pi / 2, 0))
    ball(0.045, (0.17, 0, 0), (0.85, 0.05, 0.12), root, scale=(1, 1, 1.2))
    return root


def restaurant_set():
    reset_scene(sky=(0.2, 0.15, 0.12), sky_strength=0.3, sun_energy=0.0)
    fl = box((14, 14, 0.2), (0, 0, -0.1), (0.35, 0.18, 0.12), bevel=0)
    fl.data.materials[0] = noise_mat((0.35, 0.18, 0.12), (0.28, 0.14, 0.09), scale=1.2)
    box((14, 0.2, 5), (0, 3.2, 2.5), (0.45, 0.08, 0.12), bevel=0)                                 # burgundy wall
    box((0.2, 14, 5), (-4.5, 0, 2.5), (0.42, 0.07, 0.11), bevel=0)
    box((14, 0.22, 0.12), (0, 3.08, 1.0), (0.85, 0.7, 0.35), bevel=0, metal=0.6, rough=0.3)          # gold rail
    for x in (-2.6, 0.0, 2.6):                                                                       # sconces
        s = ball(0.12, (x, 3.02, 2.2), (1.0, 0.8, 0.5), scale=(1, 0.5, 1.3))
        s.data.materials[0] = unique_emit_mat((1.0, 0.8, 0.5), 4.0, "sconce")
        _glow_light("sconce", (x, 2.7, 2.2), (1.0, 0.7, 0.45), 60.0, radius=0.3)
    for (x, y) in ((-2.8, 1.8), (2.9, 2.0), (-3.4, -1.5)):                                          # empty tables
        dining_table((x, y, 0), candle=True)
    _glow_light("room_fill", (0.5, -3.5, 2.6), (1.0, 0.85, 0.7), 220.0, radius=1.5)


def dining_table(loc, candle=True, r=0.55):
    x, y, _ = loc
    cyl(r, 0.04, (x, y, 0.76), (0.98, 0.97, 0.94), rough=0.8)
    cyl(r + 0.02, 0.3, (x, y, 0.62), (0.98, 0.97, 0.94), rough=0.8)
    cyl(0.05, 0.7, (x, y, 0.35), (0.2, 0.15, 0.12))
    if candle:
        cyl(0.025, 0.2, (x, y, 0.88), (0.98, 0.95, 0.85))
        f = ball(0.022, (x, y, 1.0), (1.0, 0.7, 0.3), scale=(1, 1, 1.8))
        f.data.materials[0] = unique_emit_mat((1.0, 0.7, 0.3), 8.0, "flame")
        _glow_light("candle", (x, y, 1.06), (1.0, 0.65, 0.35), 25.0, radius=0.05)


def big_bathroom():
    """A roomy bathroom: freestanding tub mid-room (x -1.6..0.8, y 0.38..1.12), back wall y=2.3. For the cow."""
    reset_scene(sky=(0.5, 0.72, 0.98), sky_strength=0.7, sun_energy=1.6, sun_angle=(50, 0, -40))
    fl = box((9, 9, 0.1), (0, 0, -0.05), PORCELAIN, bevel=0)
    fl.data.materials[0] = checker_mat((0.95, 0.95, 0.93), (0.22, 0.52, 0.58), scale=2.0, rough=0.25)
    for (sz, loc, c) in (((9, 0.15, 3.0), (0, 2.38, 1.5), BATH_WALL), ((0.15, 9, 3.0), (-3.2, 0, 1.5), BATH_WALL),
                         ((0.15, 9, 3.0), (3.0, 0, 1.5), BATH_WALL)):
        box(sz, loc, c, bevel=0)
    box((9, 0.03, 1.1), (0, 2.29, 0.55), (0.93, 0.94, 0.91), bevel=0, rough=0.2)                 # tiles
    box((9, 0.04, 0.05), (0, 2.28, 1.12), (0.18, 0.4, 0.45), bevel=0)
    box((1.2, 0.04, 0.9), (1.6, 2.29, 1.75), (0.7, 0.85, 0.95), bevel=0.01, rough=0.05)        # mirror
    box((0.7, 0.45, 0.12), (1.6, 2.08, 0.85), PORCELAIN, bevel=0.04, rough=0.15)                 # sink
    box((0.12, 0.4, 0.8), (1.6, 2.15, 0.4), PORCELAIN, bevel=0.03)
    toilet((2.45, 1.5, 0), rot_z=-math.pi / 2)
    box((0.04, 1.3, 1.1), (-3.12, 0.4, 1.7), (0.6, 0.8, 1.0), emit=0.6, bevel=0)                 # window
    x0, x1, y0, y1, h = -1.6, 0.8, 0.38, 1.12, 0.55
    box((x1 - x0, y1 - y0, h), ((x0 + x1) / 2, (y0 + y1) / 2, h / 2), PORCELAIN, bevel=0.08, rough=0.15)
    box((x1 - x0 - 0.12, y1 - y0 - 0.12, 0.02), ((x0 + x1) / 2, (y0 + y1) / 2, h + 0.003), (0.78, 0.86, 0.9),
        bevel=0.04, rough=0.1)
    rubber_duck((0.6, 0.5, h + 0.01), s=0.8)
    box((0.5, 0.04, 0.6), (-2.3, 2.28, 1.4), (0.95, 0.55, 0.5), bevel=0.02, rough=0.95)          # towel
    box((9, 9, 0.1), (0, 0, 3.0), (0.92, 0.92, 0.9), bevel=0)
    _glow_light("bulb", (-0.3, 0.0, 2.7), (1.0, 0.88, 0.72), 260, radius=0.8)
    _glow_light("fill", (0.5, -2.8, 1.8), (0.9, 0.95, 1.0), 140, radius=1.2)


# ---------------------------------------------------------------- episode 18 (browser history)
GHOST = (0.72, 0.86, 1.0)
CENSOR_PAL = [(0.95, 0.75, 0.62), (0.85, 0.6, 0.5), (0.98, 0.82, 0.72), (0.75, 0.5, 0.42), (0.6, 0.4, 0.32),
              (0.9, 0.55, 0.6), (0.35, 0.22, 0.15)]


def x_eyes(p, color=(0.05, 0.05, 0.06), tongue=True):
    """Cartoon dead face: an X over each eye (pupils hidden), mouth hanging open, tongue out."""
    for side, e in zip((-1, 1), p.eyes):
        key(e, 1, scale=0.001)
        for a in (45, -45):
            box((0.1, 0.012, 0.024), (side * 0.064, -0.182, 0.15), color, p.head, rot=(0, math.radians(a), 0),
                bevel=0)
    key(p.mouth, 1, scale=(1.2, 1, 4.5))
    if tongue:
        ball(0.035, (0.02, -0.17, 0.025), (0.92, 0.4, 0.45), p.head, scale=(1, 1.2, 0.6), rough=0.3)


def desk(loc, w=1.4, d=0.65, rot_z=0.0, color=(0.42, 0.3, 0.2)):
    """A plain desk, top at z=0.76."""
    root = empty("desk", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((w, d, 0.05), (0, 0, 0.735), color, root, bevel=0.01)
    for x in (-w / 2 + 0.05, w / 2 - 0.05):
        for y in (-d / 2 + 0.05, d / 2 - 0.05):
            box((0.05, 0.05, 0.71), (x, y, 0.355), color, root, bevel=0.005)
    return root


def lotion(loc, s=1.0):
    root = empty("lotion", loc)
    root.scale = (s, s, s)
    cyl(0.035, 0.15, (0, 0, 0.075), (0.95, 0.93, 0.86), root)
    box((0.05, 0.002, 0.05), (0, -0.035, 0.08), (0.45, 0.7, 0.95), root, bevel=0)               # label
    cyl(0.009, 0.05, (0, 0, 0.175), (0.9, 0.9, 0.9), root)
    box((0.012, 0.045, 0.012), (0, -0.018, 0.2), (0.9, 0.9, 0.9), root, bevel=0.003)          # pump nozzle
    return root


def tissue_box(loc, rot_z=0.0):
    root = empty("tissues", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((0.22, 0.12, 0.1), (0, 0, 0.05), (0.35, 0.55, 0.85), root, bevel=0.01)
    ball(0.05, (0, 0, 0.115), (1, 1, 1), root, scale=(1.1, 0.6, 0.9), rough=0.9)
    return root


def censor(parent, w, h, nx, ny, seed=1, emit=1.2, y=-0.003, depth=0.002):
    """A flat pixel-mosaic censor block on a screen (parent-local: x across, z up, faces -Y)."""
    r = random.Random(seed)
    root = empty("censor", (0, y, 0), parent)
    cw, ch = w / nx, h / ny
    for i in range(nx):
        for j in range(ny):
            box((cw, depth, ch), (-w / 2 + cw * (i + 0.5), 0, -h / 2 + ch * (j + 0.5)), r.choice(CENSOR_PAL), root,
                bevel=0, emit=emit)
    return root


def playing(blocks, f0, f1, period=6):
    """Flip between censor blocks so the screen looks like it's playing video."""
    k = len(blocks)
    for f in range(max(2, f0), f1 + period, period):
        idx = ((f - f0) // period) % k
        for i, b in enumerate(blocks):
            for o in [b] + list(b.children_recursive):
                o.hide_render = i != idx
                o.keyframe_insert("hide_render", frame=f)


def big_tv(loc, w=2.6, h=1.5, seeds=(3, 4, 5), nx=14, ny=8, emit=0.6):
    """A big wall TV facing -Y playing a censored video. Returns dict(root, blocks, light)."""
    root = empty("bigtv", loc)
    box((w + 0.1, 0.07, h + 0.1), (0, 0, 0), (0.04, 0.04, 0.05), root, bevel=0.015)
    box((w, 0.01, h), (0, -0.036, 0), (0.1, 0.1, 0.12), root, bevel=0)
    blocks = [censor(root, w * 0.94, h * 0.92, nx, ny, seed=s, emit=emit, y=-0.044, depth=0.004) for s in seeds]
    lt = _glow_light("tv_glow", (0, -1.2, 0), (1.0, 0.78, 0.72), 70.0, root, radius=1.0)
    return dict(root=root, blocks=blocks, light=lt)


def wall_plug(loc, rot_z=0.0, parent=None):
    """A plug, prongs along local +Y (into the wall). Returns root."""
    root = empty("plug", loc, parent)
    root.rotation_euler = (0, 0, rot_z)
    box((0.06, 0.05, 0.08), (0, 0, 0), (0.95, 0.95, 0.93), root, bevel=0.008)
    for x in (-0.013, 0.013):
        box((0.006, 0.03, 0.012), (x, 0.038, 0), (0.85, 0.75, 0.35), root, bevel=0, metal=0.8, rough=0.3)
    return root


def ghost_mat(alpha=0.42):
    m = bpy.data.materials.new("ghost")
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*GHOST, 1)
    p.inputs["Emission Color"].default_value = (*GHOST, 1)
    p.inputs["Emission Strength"].default_value = 0.35
    p.inputs["Alpha"].default_value = alpha
    m.blend_method = "BLEND"
    m.shadow_method = "NONE"
    m.show_transparent_back = False
    return m


def ghostify(p, alpha=0.32, tail=True):
    """Turn a Person into a see-through ghost: everything pale blue and translucent, legs become a wispy tail.
    The eyes stay dark so the face reads."""
    gm = ghost_mat(alpha)
    keep = set(p.eyes) | {c for e in p.eyes for c in e.children}
    for o in [p.root] + list(p.root.children_recursive):
        if o.type == "MESH" and o not in keep:
            o.data.materials.clear()
            o.data.materials.append(gm)
    for tag in "RL":
        for o in p.joints["hip" + tag].children_recursive:
            o.hide_render = True
        for o in p.joints["hip" + tag].children:
            o.hide_render = True
    if tail:
        t = cone(0.24, 0.02, 0.85, (0, 0.04, -0.42), GHOST, p.pelvis, rot=(math.radians(8), 0, 0))
        t.data.materials.clear()
        t.data.materials.append(gm)
    _glow_light("ghost_glow", (0, -0.5, 0.5), GHOST, 10.0, p.torso, radius=0.3)
    return gm


def bob(obj, f0, f1, base, amp=0.06, period=30):
    """Float up and down around `base` (world/parent loc)."""
    for f in range(f0, f1 + 1, period // 2):
        k = ((f - f0) // (period // 2)) % 2
        key(obj, f, loc=(base[0], base[1], base[2] + (amp if k else -amp)))


def scroll_sheet(parent, loc, w=0.42, length=0.9, lines=(), rot=(0, 0, 0)):
    """A hanging paper scroll (faces -Y) with a roll at the bottom. lines: text rows from the top."""
    root = empty("scroll", loc, parent)
    root.rotation_euler = rot
    paper = (0.97, 0.94, 0.84)
    box((w, 0.004, length), (0, 0, -length / 2), paper, root, bevel=0)
    cyl(0.03, w + 0.06, (0, 0, 0.01), (0.55, 0.38, 0.2), root, rot=(0, math.pi / 2, 0))
    cyl(0.04, w + 0.02, (0, -0.01, -length), paper, root, rot=(0, math.pi / 2, 0))
    for k, body in enumerate(lines):
        t = text(body, (0, -0.004, -0.07 - k * 0.075), (0.12, 0.1, 0.1), size=0.034, parent=root, extrude=0)
        t.location = (0, -0.004, -0.07 - k * 0.075)
    return root


def floor_scroll(start, length=6.0, w=0.42, rows=26, seed=4):
    """Paper running along the floor from `start` toward -Y. Grow it by scaling the returned root's Y (0 -> 1)."""
    r = random.Random(seed)
    root = empty("floor_scroll", start)
    paper = (0.97, 0.94, 0.84)
    box((w, length, 0.004), (0, -length / 2, 0.016), paper, root, bevel=0)
    for k in range(rows):
        y = -0.2 - k * (length - 0.4) / rows
        box((r.uniform(0.18, 0.34), 0.03, 0.002), (r.uniform(-0.04, 0.04), y, 0.0195), (0.2, 0.18, 0.18), root,
            bevel=0)
    roll = cyl(0.05, w + 0.02, (0, -length, 0.05), paper, root, rot=(0, math.pi / 2, 0))
    return root, roll


def window_wall(loc, w=1.6, h=1.55, sill=0.7, wall=(0.62, 0.6, 0.78), night=(0.05, 0.07, 0.16)):
    """An interior wall (front face at loc.y, facing -Y) with a real window hole and a night backdrop
    1.4 m behind it. Things placed between y+0.15 and y+1.3 are seen through the window."""
    x, y, z = loc
    th = 0.15
    W = 8.0
    box(((W - w) / 2, th, 4), (x - (w + (W - w) / 2) / 2 - 0, y + th / 2, 2), wall, bevel=0)
    box(((W - w) / 2, th, 4), (x + (w + (W - w) / 2) / 2, y + th / 2, 2), wall, bevel=0)
    box((w, th, sill), (x, y + th / 2, sill / 2), wall, bevel=0)
    box((w, th, 4 - sill - h), (x, y + th / 2, sill + h + (4 - sill - h) / 2), wall, bevel=0)
    white = (0.95, 0.95, 0.95)
    for dx in (-w / 2, w / 2):
        box((0.06, 0.08, h + 0.06), (x + dx, y - 0.01, sill + h / 2), white, bevel=0)
    for dz in (0, h):
        box((w + 0.06, 0.08, 0.06), (x, y - 0.01, sill + dz), white, bevel=0)
    box((10, 0.1, 6), (x, y + 2.6, 2.5), night, bevel=0, emit=0.5)                               # night sky
    for k in range(18):
        r = random.Random(k)
        ball(0.012, (x + r.uniform(-1.5, 1.5), y + 2.5, sill + r.uniform(0.3, 2.0)), (1, 1, 0.9), emit=6, seg=8)
    box((10, 3, 0.1), (x, y + 1.6, -0.05), (0.1, 0.16, 0.09), bevel=0)                           # dark lawn


# ---------------------------------------------------------------- batch 19-22 (user scripts): shared signature + props
STAMP_RED = (0.92, 0.06, 0.05)
WHITE_COAT = (0.97, 0.97, 0.97)
SCRUB = (0.35, 0.68, 0.7)
ORANGE_APRON = (0.98, 0.45, 0.05)


def dumbass_stamp(cam, frame, hold=None, lines="CERTIFIED\nDUMBASS", y=0.08, color=STAMP_RED):
    """The giant red CERTIFIED DUMBASS stamp slamming onto the screen (glued to the camera). Scales with the lens."""
    D = 0.25  # in front of anything the snap zoom brings close (dist ~0.6)
    k = cam.data.lens / 28.0 / D
    root = empty("stamp", (0, y / k, -D), cam)
    root.rotation_euler = (0, 0, math.radians(-9))
    m = mat(color, emit=0.45)
    t = text(lines, (0, 0, 0), color, size=0.115 / k, rot=(0, 0, 0), extrude=0.0)
    t.data.materials[0] = m
    t.parent = root
    t.data.space_line = 0.85
    w, h, th = 0.66 / k, 0.33 / k, 0.016 / k
    for (sx, sz, x, z) in ((w, th, 0, h / 2), (w, th, 0, -h / 2), (th, h, -w / 2, 0), (th, h, w / 2, 0)):
        b = box((sx, sz, 0.001), (x, z, 0), color, root, bevel=0)
        b.data.materials[0] = m
    key(root, 1, scale=0.001)
    key(root, frame - 1, scale=0.001)
    key(root, frame, scale=2.6)
    key(root, frame + 2, scale=0.92)
    key(root, frame + 4, scale=1.0)
    if hold is not None:
        key(root, hold, scale=1.0)
        key(root, hold + 3, scale=0.001)
    return root


def signature(cam, tgt, p, frame, hold=None, dist=0.62):
    """The whole signature beat on Person p: dumb face + snap zoom + stamp."""
    from_ = dumb_face(p, frame)
    dumbass_zoom(cam, tgt, p.head, frame, dist=dist)
    dumbass_stamp(cam, frame + 2, hold=hold)
    return from_


def censor_bar(parent, loc, w=0.32, h=0.1, rot=(0, 0, 0), label="CENSORED"):
    """A black censor bar with white text, facing -Y in parent space."""
    root = empty("censor_bar", loc, parent)
    root.rotation_euler = rot
    box((w, 0.01, h), (0, 0, 0), (0.02, 0.02, 0.02), root, bevel=0)
    t = text(label, (0, -0.007, 0), (1, 1, 1), size=h * 0.45, parent=root, extrude=0.0)
    t.location = (0, -0.007, 0)
    return root


def vibrate(obj, f0, f1, amt=0.03, base=None, rot_amt=0.05, seed=5):
    """Shake an object uncontrollably every frame (loc + a little rotation)."""
    r = random.Random(seed)
    b = Vector(base) if base is not None else obj.location.copy()
    r0 = obj.rotation_euler.copy()
    for f in range(f0, f1 + 1):
        key(obj, f, loc=b + Vector((r.uniform(-amt, amt), r.uniform(-amt, amt), r.uniform(-amt, amt) * 0.6)),
            rot=(r0.x + r.uniform(-rot_amt, rot_amt), r0.y + r.uniform(-rot_amt, rot_amt), r0.z + r.uniform(-rot_amt, rot_amt)))
    key(obj, f1 + 1, loc=b, rot=tuple(r0))


def black_cut(cam, frame):
    """Hard cut to black at `frame`: a black card in front of the lens."""
    c = box((3, 0.01, 3), (0, 0, -0.12), (0, 0, 0), cam, rot=(math.pi / 2, 0, 0), bevel=0)
    c.data.materials[0] = mat((0, 0, 0), rough=1.0)
    hide_until(c, frame)
    return c


def heart_shape(parent=None, loc=(0, 0, 0), s=1.0, color=(0.9, 0.08, 0.12), emit=0.0):
    """A cartoon heart facing -Y (two lobes + a point)."""
    root = empty("heart", loc, parent)
    root.scale = (s, s, s)
    for sx in (-1, 1):
        ball(0.1, (sx * 0.075, 0, 0.05), color, root, emit=emit)
    cone(0.155, 0.0, 0.2, (0, 0, -0.07), color, root, rot=(math.pi, 0, 0), emit=emit)
    return root


def phone_prop(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), screen=(0.3, 0.6, 0.95)):
    root = empty("phone", loc, parent)
    root.rotation_euler = rot
    box((0.075, 0.012, 0.15), (0, 0, 0), (0.08, 0.08, 0.09), root, bevel=0.006)
    box((0.066, 0.002, 0.135), (0, -0.007, 0), screen, root, bevel=0, emit=1.2)
    return root


def power_drill(parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    """Bit points along local -Y. Returns (root, bit) - spin the bit about Y."""
    root = empty("drill", loc, parent)
    root.rotation_euler = rot
    yel, blk = (0.95, 0.75, 0.1), (0.1, 0.1, 0.1)
    box((0.07, 0.22, 0.09), (0, 0, 0), yel, root, bevel=0.02)
    box((0.06, 0.07, 0.17), (0, 0.05, -0.11), blk, root, bevel=0.015)
    box((0.08, 0.1, 0.06), (0, 0.06, -0.21), yel, root, bevel=0.01)                               # battery
    cyl(0.03, 0.05, (0, -0.13, 0), blk, root, rot=(math.pi / 2, 0, 0))
    bit = empty("bit", (0, -0.16, 0), root)
    cyl(0.008, 0.12, (0, -0.06, 0), (0.75, 0.75, 0.78), bit, rot=(math.pi / 2, 0, 0), metal=0.8, verts=6)
    for k in range(4):
        box((0.02, 0.012, 0.004), (0, -0.02 - k * 0.025, 0), (0.6, 0.6, 0.62), bit, rot=(0, k * 0.8, 0), bevel=0)
    return root, bit


def spin(obj, f0, f1, axis=1, turns_per_frame=0.6):
    for f in range(f0, f1 + 1, 2):
        r = [0, 0, 0]
        r[axis] = (f - f0) * turns_per_frame
        key(obj, f, rot=tuple(r))


def apron(p, color=ORANGE_APRON):
    """A plain hardware-store apron (no logo) over a Person's torso."""
    box((0.4, 0.02, 0.62), (0, -0.14, 0.27), color, p.torso, bevel=0.02)
    box((0.12, 0.02, 0.06), (0.1, -0.155, 0.4), (0.97, 0.97, 0.97), p.torso, bevel=0.005)          # name tag
    for sx in (-1, 1):
        box((0.04, 0.27, 0.025), (sx * 0.12, 0, 0.6), color, p.torso, bevel=0.005)


def white_coat(p, color=WHITE_COAT, stethoscope=True):
    for o in p.torso.children:
        if o.type == "MESH" and o.dimensions.z > 0.5:
            o.data.materials[0] = mat(color)
    box((0.48, 0.27, 0.35), (0, 0, -0.12), color, p.torso, bevel=0.06)                             # coat tails
    for tag in "RL":
        for o in p.joints["shoulder" + tag].children:
            if o.type == "MESH":
                o.data.materials[0] = mat(color)
    if stethoscope:
        torus(0.1, 0.012, (0, -0.1, 0.52), (0.15, 0.15, 0.18), p.torso, rot=(math.radians(70), 0, 0))
        cyl(0.025, 0.02, (0.05, -0.15, 0.36), (0.75, 0.75, 0.78), p.torso, rot=(math.pi / 2, 0, 0), metal=0.8)


def doctor(loc, rot_z=0.0, name="doc", scrubs=False, seed=0, **kw):
    r = random.Random(seed)
    hair = r.choice([(0.2, 0.12, 0.06), (0.1, 0.08, 0.06), (0.7, 0.55, 0.3), (0.55, 0.55, 0.55)])
    p = Person(name, shirt=SCRUB if scrubs else WHITE_COAT, pants=SCRUB, hair=hair, loc=loc, **kw)
    p.root.rotation_euler = (0, 0, rot_z)
    if not scrubs:
        white_coat(p)
    else:
        ball(0.18, (0, 0.02, 0.2), SCRUB, p.head, scale=(1.02, 1.02, 0.6))                          # scrub cap
        box((0.2, 0.03, 0.12), (0, -0.17, 0.06), (0.75, 0.88, 0.95), p.head, bevel=0.02)            # mask
    return p


def paramedic(loc, rot_z=0.0, name="medic"):
    navy = (0.1, 0.16, 0.32)
    p = Person(name, shirt=navy, pants=navy, hair=(0.15, 0.1, 0.06), loc=loc)
    p.root.rotation_euler = (0, 0, rot_z)
    box((0.3, 0.02, 0.07), (0, -0.135, 0.42), (0.95, 0.85, 0.15), p.torso, bevel=0.005, emit=0.4)   # reflective
    box((0.08, 0.02, 0.08), (0.12, -0.135, 0.5), (0.95, 0.95, 0.95), p.torso, bevel=0.005)
    for (sx, sz) in ((0.05, 0.016), (0.016, 0.05)):
        box((sx, 0.005, sz), (0.12, -0.147, 0.5), (0.85, 0.1, 0.1), p.torso, bevel=0)               # red cross
    return p


def medic_bag(parent=None, loc=(0, 0, 0)):
    root = empty("medbag", loc, parent)
    box((0.36, 0.2, 0.22), (0, 0, 0), (0.85, 0.12, 0.1), root, bevel=0.03)
    box((0.1, 0.205, 0.03), (0, 0, 0), (1, 1, 1), root, bevel=0)
    box((0.03, 0.205, 0.1), (0, 0, 0), (1, 1, 1), root, bevel=0)
    torus(0.06, 0.01, (0, 0, 0.13), (0.1, 0.1, 0.1), root, rot=(0, math.pi / 2, 0))
    return root


def caution_tape(p0, p1, z=0.95, parent=None):
    """A yellow CAUTION tape strip between two points (on the floor plane, at height z)."""
    p0, p1 = Vector((p0[0], p0[1], z)), Vector((p1[0], p1[1], z))
    mid, d = (p0 + p1) / 2, p1 - p0
    ang = math.atan2(d.y, d.x)
    root = empty("tape", mid, parent)
    root.rotation_euler = (0, 0, ang)
    box((d.length, 0.004, 0.07), (0, 0, 0), (0.98, 0.85, 0.05), root, bevel=0)
    n = max(1, int(d.length / 0.55))
    for k in range(n):
        x = -d.length / 2 + (k + 0.5) * d.length / n
        for sy in (-1, 1):
            t = text("CAUTION", (x, sy * 0.004, 0), (0.05, 0.05, 0.05), size=0.04, parent=root, extrude=0.0,
                     rot=(math.pi / 2, 0, 0 if sy < 0 else math.pi))
            t.location = (x, sy * 0.0045, 0)
    return root


def hard_hat(parent, loc=(0, 0.01, 0.24), color=(0.98, 0.8, 0.05)):
    root = empty("hardhat", loc, parent)
    ball(0.19, (0, 0, 0), color, root, scale=(1, 1.05, 0.7))
    cyl(0.23, 0.015, (0, -0.02, -0.04), color, root)
    return root


def hospital_room(monitor=True):
    """Clean, too-bright hospital room. Bed at (0, 1.6) (head at +Y). Returns dict(bed, monitor_screen)."""
    reset_scene(sky=(0.9, 0.93, 0.95), sky_strength=0.25, sun_energy=0.15)
    fl = box((14, 14, 0.2), (0, 0, -0.1), (0.85, 0.87, 0.85), bevel=0)
    fl.data.materials[0] = checker_mat((0.86, 0.88, 0.86), (0.78, 0.82, 0.8), scale=4.0, rough=0.35)
    box((14, 0.2, 6), (0, 3.4, 3), (0.72, 0.86, 0.84), bevel=0)
    box((0.2, 14, 6), (-3.6, 0, 3), (0.78, 0.9, 0.88), bevel=0)
    box((0.2, 14, 6), (3.6, 0, 3), (0.78, 0.9, 0.88), bevel=0)
    root = empty("hbed", (0, 1.6, 0))
    box((1.0, 2.1, 0.12), (0, 0, 0.62), (0.75, 0.75, 0.78), root, bevel=0.02, metal=0.5)
    box((0.95, 2.05, 0.16), (0, 0, 0.76), (0.98, 0.98, 0.98), root, bevel=0.05)
    box((1.0, 0.06, 0.6), (0, 1.07, 0.95), (0.75, 0.75, 0.78), root, bevel=0.02, metal=0.5)
    box((0.6, 0.35, 0.14), (0, 0.78, 0.9), (1, 1, 1), root, bevel=0.06)
    for x in (-0.45, 0.45):
        for y in (-0.95, 0.95):
            cyl(0.03, 0.6, (x, y, 0.3), (0.6, 0.6, 0.62), root, metal=0.6)
    out = dict(bed=root)
    if monitor:
        mon = empty("monitor", (0.95, 2.6, 1.55))
        box((0.55, 0.12, 0.4), (0, 0, 0), (0.15, 0.15, 0.17), mon, bevel=0.02)
        scr = box((0.48, 0.01, 0.32), (0, -0.065, 0), (0.02, 0.05, 0.03), mon, bevel=0, emit=0.6)
        cyl(0.025, 1.0, (0, 0.05, -0.7), (0.6, 0.6, 0.62), mon, metal=0.6)
        out["monitor"], out["monitor_screen"] = mon, scr
    cyl(0.015, 1.8, (-0.85, 2.3, 0.9), (0.7, 0.7, 0.72), metal=0.7)                               # IV stand
    box((0.15, 0.05, 0.25), (-0.85, 2.3, 1.7), (0.85, 0.92, 1.0), bevel=0.03, rough=0.1)
    box((1.2, 0.6, 0.05), (0, 0.5, 3.0), (1, 1, 0.97), emit=0.8, bevel=0)                           # ceiling panel
    _glow_light("hosp_main", (0, 0.5, 2.8), (1.0, 1.0, 0.97), 170, radius=1.5)
    _glow_light("hosp_fill", (0, -3.0, 1.8), (0.95, 0.97, 1.0), 70, radius=2.0)
    _glow_light("hosp_fill2", (0, 3.1, 2.0), (0.95, 0.97, 1.0), 60, radius=1.5)
    return out


def ecg_line(scr, f0, f1, mode="beat", color=(0.2, 1.0, 0.3), period=18, n=12):
    """A scrolling heart-monitor trace on a screen (screen-local x across, z up, faces -Y)."""
    root = empty("ecg", (0, -0.006, 0), scr)
    m = mat(color, emit=4.0)
    segs = []
    w = 0.44
    for k in range(n):
        o = box((w / n, 0.002, 0.008), (-w / 2 + (k + 0.5) * w / n, 0, 0), color, root, bevel=0)
        o.data.materials[0] = m
        segs.append(o)
    for f in range(f0, f1 + 1, 2):
        for k, o in enumerate(segs):
            ph = (f * 0.7 - k) % (period / 2)
            if mode == "flat":
                z = 0.0
            elif mode == "dance":
                z = 0.08 * math.sin(f * 0.9 + k * 1.3) * (1 if k % 2 else -0.7)
            else:
                z = 0.1 if ph < 0.8 else (-0.04 if ph < 1.6 else 0.0)
            key(o, f, loc=(-w / 2 + (k + 0.5) * w / n, 0, z))
    return root


def gas_station(loc=(0, 0, 0), sign="GAS-N-GO"):
    """A grubby gas station: shop with a glass door (door at loc + (0, 3.0)), canopy and two pumps in front."""
    x, y, z = loc
    reset_scene(sky=(0.55, 0.7, 0.95), sky_strength=0.8, sun_energy=2.4, sun_angle=(50, 0, 30))
    ground((0.32, 0.32, 0.34), size=60)
    shop = (0.88, 0.86, 0.8)
    box((7, 4, 3.2), (x, y + 5, 1.6), shop, bevel=0.03)
    box((7.2, 0.1, 0.6), (x, y + 2.95, 3.0), (0.85, 0.12, 0.1), bevel=0.01)                       # red fascia
    t = text(sign, (x, y + 2.88, 3.0), (1, 1, 1), size=0.42, extrude=0.02)
    t.data.materials[0] = mat((1, 1, 0.9), emit=2.0)
    box((1.1, 0.06, 2.1), (x, y + 2.98, 1.05), (0.35, 0.5, 0.6), bevel=0.01, rough=0.1)          # glass door
    for wx in (-2.3, 2.3):
        box((2.2, 0.06, 1.4), (x + wx, y + 2.98, 1.4), (0.4, 0.55, 0.65), bevel=0.01, rough=0.1)
        text("COLD BEER\nHOT DOGS" if wx < 0 else "PILLS\nLOTTO", (x + wx, y + 2.93, 1.4), (0.95, 0.85, 0.2),
             size=0.22, extrude=0.0)
    box((8, 4, 0.3), (x, y - 1.5, 4.2), (0.92, 0.92, 0.92), bevel=0.02)                           # canopy
    box((8.04, 4.04, 0.12), (x, y - 1.5, 4.0), (0.85, 0.12, 0.1), bevel=0.0)
    for cx in (-2.8, 2.8):
        box((0.3, 0.3, 4.0), (x + cx, y - 1.5, 2.0), (0.9, 0.9, 0.9), bevel=0.02)
    for px in (-1.6, 1.6):
        box((0.5, 0.35, 1.5), (x + px, y - 1.5, 0.75), (0.85, 0.12, 0.1), bevel=0.03)
        box((0.36, 0.02, 0.3), (x + px, y - 1.69, 1.15), (0.1, 0.12, 0.1), bevel=0, emit=0.8)
    _glow_light("canopy", (x, y - 1.5, 3.7), (1.0, 0.97, 0.9), 400, radius=2.0)
    return t


def pill_box(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0, name="RHINO\nTHUNDER XXL"):
    """The suspicious gas-station pill box (front faces -Y): a horse being struck by lightning. Returns
    dict(root, bolt) - toggle the bolt's emission/visibility for a flash."""
    root = empty("pillbox", loc, parent)
    root.rotation_euler = rot
    root.scale = (s, s, s)
    purple, gold = (0.35, 0.05, 0.45), (1.0, 0.82, 0.1)
    box((0.24, 0.07, 0.34), (0, 0, 0), purple, root, bevel=0.01)
    box((0.22, 0.072, 0.03), (0, 0, 0.15), gold, root, bevel=0)
    t = text(name, (0, -0.037, 0.11), gold, size=0.032, parent=root, extrude=0.0)
    t.location, t.data.space_line = (0, -0.037, 0.105), 0.8
    t.data.materials[0] = mat(gold, emit=0.6)
    horse = empty("horse", (0, -0.04, -0.03), root)
    brown = (0.5, 0.3, 0.15)
    ball(0.045, (0, 0, 0), brown, horse, scale=(1.4, 0.4, 0.8))
    ball(0.025, (0.07, 0, 0.04), brown, horse, scale=(1.3, 0.4, 0.8))
    box((0.02, 0.01, 0.05), (0.055, 0, 0.02), brown, horse, rot=(0, -0.6, 0), bevel=0)
    for lx in (-0.04, -0.02, 0.025, 0.045):
        box((0.01, 0.01, 0.05), (lx, 0, -0.045), brown, horse, bevel=0)
    box((0.05, 0.01, 0.006), (-0.07, 0, 0.01), (0.2, 0.12, 0.06), horse, rot=(0, 0.5, 0), bevel=0)  # tail
    for sx in (-1, 1):                                                                             # cartoon shock lines
        box((0.03, 0.005, 0.004), (sx * 0.085, 0, 0.03), (1, 1, 0.6), horse, rot=(0, sx * 0.6, 0), bevel=0, emit=2)
    bolt = empty("bolt", (0.02, -0.042, 0.06), root)
    for (bx, bz, a, ln) in ((0.0, 0.03, 0.5, 0.05), (-0.008, 0.0, -0.5, 0.04), (0.0, -0.03, 0.5, 0.05)):
        b = box((0.012, 0.004, ln), (bx, 0, bz), gold, bolt, rot=(0, a, 0), bevel=0)
        b.data.materials[0] = mat((1.0, 0.95, 0.4), emit=5.0)
    for k, ln in enumerate(("100% LEGAL-ISH", "NOT FOR HUMANS", "MAX STRENGTH")):
        tt = text(ln, (0, -0.037, -0.095 - k * 0.022), (1, 1, 1), size=0.014, parent=root, extrude=0.0)
        tt.location = (0, -0.037, -0.095 - k * 0.022)
        if k == 1:
            tt.data.materials[0] = mat((1, 0.3, 0.3), emit=0.8)
    return dict(root=root, bolt=bolt)


def filthy_bathroom(seed=3):
    """A disgusting gas-station bathroom (3.2 x 3 m, back wall at y=1.5, door in the right wall).
    Returns dict(door_pivot, bulb, toilet)."""
    r = random.Random(seed)
    reset_scene(sky=(0.2, 0.2, 0.18), sky_strength=0.3, sun_energy=0.0)
    fl = box((3.4, 3.4, 0.1), (0, 0, -0.05), (0.6, 0.6, 0.5), bevel=0)
    fl.data.materials[0] = checker_mat((0.62, 0.6, 0.45), (0.3, 0.28, 0.2), scale=6.0, rough=0.5)
    grime = (0.6, 0.62, 0.42)
    back = box((3.4, 0.12, 2.8), (0, 1.56, 1.4), grime, bevel=0)
    back.data.materials[0] = noise_mat(grime, (0.38, 0.33, 0.2), scale=2.5)
    left = box((0.12, 3.4, 2.8), (-1.66, 0, 1.4), grime, bevel=0)
    left.data.materials[0] = back.data.materials[0]
    _wall("y", 1.66, (-1.7, 1.7), 2.8, hole=(-0.2, 0.7, 0, 2.05), color=grime)
    box((3.4, 3.4, 0.1), (0, 0, 2.85), (0.45, 0.43, 0.35), bevel=0)
    for k in range(14):                                                                            # stains
        x, z = r.uniform(-1.5, 1.5), r.uniform(0.2, 2.4)
        ball(r.uniform(0.08, 0.25), (x, 1.5, z), r.choice([(0.35, 0.25, 0.1), (0.25, 0.3, 0.1), (0.2, 0.16, 0.1)]),
             scale=(1, 0.08, r.uniform(1.2, 2.5)), rough=0.4)
    for k in range(6):                                                                             # puddles
        ball(r.uniform(0.15, 0.35), (r.uniform(-1.3, 1.3), r.uniform(-1.2, 1.2), 0.0), (0.75, 0.68, 0.2),
             scale=(1.3, 1, 0.03), rough=0.05)
    tl = toilet((-0.9, 1.2, 0), rot_z=0.0)
    ball(0.17, (-0.9, 1.12, 0.42), (0.35, 0.25, 0.08), scale=(1, 1.2, 0.15), rough=0.2)           # do not look
    box((0.55, 0.4, 0.15), (0.55, 1.3, 0.9), (0.85, 0.85, 0.82), bevel=0.04, rough=0.2)           # sink
    box((0.5, 0.03, 0.6), (0.55, 1.49, 1.55), (0.45, 0.5, 0.48), bevel=0.01, rough=0.1)           # cracked mirror
    for a in (0.4, -0.7, 1.2):
        box((0.004, 0.005, 0.5), (0.55, 1.47, 1.55), (0.15, 0.15, 0.15), rot=(0, a, 0), bevel=0)
    for (msg, x, z, c) in (("NO REFUNDS", -1.1, 2.1, (0.8, 0.1, 0.1)), ("TRUST ME", 1.1, 2.2, (0.1, 0.2, 0.7)),
                           ("RIP DEREK", -0.2, 2.45, (0.1, 0.1, 0.1))):
        t = text(msg, (x, 1.49, z), c, size=0.14, extrude=0.0)
        t.rotation_euler = (math.pi / 2, 0, r.uniform(-0.15, 0.15))
    pv = empty("door_pivot", (0.7, 1.66, 0))
    pv.rotation_euler = (0, 0, 0)
    box((0.12, 0.88, 2.0), (0, -0.44, 1.0), (0.4, 0.3, 0.22), pv, bevel=0.01)                      # door (in wall)
    pv.location = (1.66, 0.7, 0)
    box((0.08, 0.06, 0.06), (1.6, 0.0, 1.0), (0.7, 0.7, 0.72), metal=0.7)
    bulb = _glow_light("dirty_bulb", (0, 0, 2.6), (1.0, 0.92, 0.6), 160, radius=0.2)
    ball(0.06, (0, 0, 2.7), (1, 0.95, 0.7), emit=4)
    _glow_light("bath_fill", (0, -2.6, 1.7), (0.9, 0.95, 0.85), 70, radius=1.5)
    return dict(door_pivot=pv, bulb=bulb, toilet=tl)


def flicker(light, f0, f1, base, seed=1):
    r = random.Random(seed)
    for f in range(f0, f1, 3):
        key_energy(light, f, base * (0.15 if r.random() < 0.18 else r.uniform(0.85, 1.05)))


def room_flies(center, f0, f1, n=6, r=0.6, seed=4):
    rr = random.Random(seed)
    for k in range(n):
        fl = empty("rfly", center)
        ball(0.02, (0, 0, 0), (0.05, 0.05, 0.05), fl, seg=8)
        ph, rad, sp = rr.uniform(0, 6.28), r * rr.uniform(0.6, 1.3), rr.uniform(0.2, 0.35)
        for f in range(f0, f1 + 1, 2):
            a = ph + (f - f0) * sp
            key(fl, f, loc=(center[0] + rad * math.cos(a), center[1] + rad * math.sin(a) * 0.6,
                            center[2] + 0.2 * math.sin(f * 0.4 + k)))


def wall_vending(loc, label="RHINO\nTHUNDER"):
    """A wall-mounted condom/pill vending box (front faces -Y). Returns (root, slot_loc)."""
    root = empty("vend", loc)
    box((0.45, 0.18, 0.6), (0, 0, 0), (0.65, 0.65, 0.68), root, bevel=0.02, metal=0.5, rough=0.4)
    box((0.38, 0.02, 0.25), (0, -0.095, 0.12), (0.35, 0.05, 0.45), root, bevel=0, emit=0.8)
    t = text(label, (0, -0.108, 0.12), (1.0, 0.85, 0.1), size=0.055, parent=root, extrude=0.0)
    t.location = (0, -0.108, 0.12)
    t.data.materials[0] = mat((1.0, 0.85, 0.1), emit=1.5)
    box((0.06, 0.02, 0.03), (0.13, -0.1, -0.12), (0.2, 0.2, 0.2), root, bevel=0)                  # coin slot
    box((0.25, 0.03, 0.08), (0, -0.1, -0.22), (0.1, 0.1, 0.1), root, bevel=0.01)                  # tray
    text("$5", (0.13, -0.11, -0.06), (1, 1, 1), size=0.04, parent=root, extrude=0.0).location = (0.13, -0.11, -0.06)
    return root


def xray_set(loc=(80, 0, 0)):
    """A dark blue X-ray screen with a white ribcage. Returns the heart root (at the ribcage centre)."""
    x, y, z = loc
    blue = (0.05, 0.12, 0.3)
    box((6, 0.1, 8), (x, y + 0.6, z + 1.2), blue, bevel=0, emit=0.6)
    bone = (0.92, 0.95, 1.0)
    bm = mat(bone, emit=1.2)
    o = box((0.06, 0.04, 1.0), (x, y, z + 1.2), bone, bevel=0.01)
    o.data.materials[0] = bm
    for k in range(6):
        for sx in (-1, 1):
            rib = torus(0.32 - k * 0.012, 0.018, (x + sx * 0.18, y, z + 1.55 - k * 0.13), bone,
                        rot=(math.pi / 2, 0, 0))
            rib.scale = (1, 0.55, 1)
            rib.data.materials[0] = bm
    for sx in (-1, 1):
        o = cyl(0.03, 0.5, (x + sx * 0.32, y, z + 1.85), bone, rot=(0, math.pi / 2 + sx * 0.25, 0))
        o.data.materials[0] = bm
    ball(0.25, (x, y + 0.1, z + 2.15), bone, scale=(0.9, 0.6, 1.1)).data.materials[0] = mat(bone, emit=0.6)
    h = heart_shape(None, (x + 0.06, y - 0.08, z + 1.25), s=1.4, color=(0.95, 0.1, 0.15), emit=1.8)
    for sx in (-1, 1):                                                                              # tiny sunglasses
        box((0.08, 0.01, 0.045), (sx * 0.07, -0.11, 0.06), (0.02, 0.02, 0.02), h, bevel=0.01)
    box((0.06, 0.01, 0.012), (0, -0.11, 0.07), (0.02, 0.02, 0.02), h, bevel=0)
    _glow_light("xray_front", (x, y - 2.0, z + 1.4), (0.7, 0.8, 1.0), 120, radius=1.0)
    return h


def mailbox(loc, rot_z=0.0):
    """Returns (root, flap_pivot)."""
    root = empty("mailbox", loc)
    root.rotation_euler = (0, 0, rot_z)
    cyl(0.04, 1.0, (0, 0, 0.5), (0.4, 0.28, 0.18), root)
    box((0.25, 0.45, 0.22), (0, 0, 1.1), (0.15, 0.25, 0.55), root, bevel=0.05)
    flap = empty("flap", (0, -0.225, 1.0), root)
    box((0.25, 0.02, 0.22), (0, 0, 0.11), (0.12, 0.2, 0.45), flap, bevel=0.01)
    box((0.03, 0.15, 0.03), (0.14, 0.05, 1.25), (0.9, 0.1, 0.1), root, bevel=0.005)
    return root, flap


def coupon(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0, lines=("GAS-N-GO", "BUY 2", "GET 1 FREE")):
    root = empty("coupon", loc, parent)
    root.rotation_euler = rot
    root.scale = (s, s, s)
    box((0.42, 0.006, 0.24), (0, 0, 0), (1.0, 0.95, 0.6), root, bevel=0)
    for sx in (-1, 1):
        for sz in (-1, 1):
            box((0.42, 0.007, 0.012), (0, 0, sz * 0.112), (0.85, 0.12, 0.1), root, bevel=0)
    for k, (ln, sz) in enumerate(zip(lines, (0.03, 0.06, 0.045))):
        t = text(ln, (0, -0.005, 0.07 - k * 0.065), (0.75, 0.08, 0.08), size=sz, parent=root, extrude=0.0)
        t.location = (0, -0.005, 0.07 - k * 0.065)
    return root


def pill_bag(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), n=14, seed=2):
    """A plastic shopping bag overflowing with purple pill boxes."""
    r = random.Random(seed)
    root = empty("pillbag", loc, parent)
    root.rotation_euler = rot
    bag = box((0.46, 0.3, 0.46), (0, 0, -0.2), (0.72, 0.55, 0.34), root, bevel=0.01, rough=0.9)  # paper bag
    text("GAS-N-GO", (0, -0.152, -0.2), (0.85, 0.15, 0.1), size=0.07, parent=root, extrude=0.0).location = (0, -0.152, -0.2)
    for k in range(n):
        pill_box(root, (r.uniform(-0.2, 0.2), r.uniform(-0.12, 0.12), 0.0 + r.uniform(-0.05, 0.25)),
                 rot=(r.uniform(-0.6, 0.6), r.uniform(-0.6, 0.6), r.uniform(-1, 1)), s=0.55)
    return root


# ---------------------------------------------------------------- episode 20 (stripper at the retirement home)
BEIGE = (0.78, 0.74, 0.6)
CARDIGAN_G = (0.62, 0.5, 0.78)       # grandma lavender
CARDIGAN_P = (0.5, 0.36, 0.24)       # grandpa brown
SEQUIN = (0.95, 0.15, 0.6)


def specs(p, color=(0.12, 0.1, 0.1), r=0.052):
    """Big round old-person glasses on a Person's head."""
    root = empty("specs", (0, -0.19, 0.15), p.head)
    for side in (-1, 1):
        torus(r, 0.008, (side * 0.064, 0, 0), color, root, rot=(math.pi / 2, 0, 0))
    box((0.03, 0.008, 0.008), (0, 0, 0.01), color, root, bevel=0)
    return root


def x_eyes_at(p, frame, color=(0.05, 0.05, 0.06)):
    """X eyes + dropped jaw that switch on at `frame` (cartoon dead, non-graphic)."""
    for side, e in zip((-1, 1), p.eyes):
        key(e, frame - 1, scale=1.0)
        key(e, frame, scale=0.001)
        for a in (45, -45):
            b = box((0.1, 0.012, 0.024), (side * 0.064, -0.2, 0.15), color, p.head, rot=(0, math.radians(a), 0),
                    bevel=0)
            key(b, 1, scale=0.001)
            key(b, frame - 1, scale=0.001)
            key(b, frame, scale=1.0)
    key(p.mouth, frame - 1, scale=(1, 1, 1))
    key(p.mouth, frame, scale=(1.2, 1, 4.5))


def old_person(name, loc=(0, 0, 0), rot_z=0.0, shirt=CARDIGAN_P, pants=(0.45, 0.42, 0.38), hair=(0.92, 0.92, 0.94),
               bald=False, bun=False, glasses=True):
    p = Person(name, shirt=shirt, pants=pants, hair=hair, loc=loc)
    p.root.rotation_euler = (0, 0, rot_z)
    if bald:                                     # hide the hair cap, add white side tufts
        for o in p.head.children:
            if o.type == "MESH" and abs(o.location.z - 0.185) < 1e-3:
                o.scale = (0.001, 0.001, 0.001)
        for side in (-1, 1):
            ball(0.06, (side * 0.15, 0.04, 0.17), hair, p.head, scale=(0.6, 1, 0.8))
    if bun:
        ball(0.085, (0, 0.13, 0.3), hair, p.head)
    if glasses:
        specs(p)
    for b in p.brows:
        b.data.materials[0] = mat(hair)
    p.pose(1, "stand")
    return p


def party_hat(head, color=(0.2, 0.6, 0.95), tilt=0.25):
    root = empty("phat", (0.04, 0.0, 0.3), head)
    root.rotation_euler = (0, tilt, 0)
    cone(0.09, 0.0, 0.26, (0, 0, 0.13), color, root)
    ball(0.035, (0, 0, 0.27), (1, 0.9, 0.2), root)
    torus(0.07, 0.012, (0, 0, 0.06), (1, 0.9, 0.2), root)
    return root


def grandpa(loc=(0, 0, 0), rot_z=0.0):
    p = old_person("grandpa", loc, rot_z, shirt=CARDIGAN_P, pants=(0.42, 0.4, 0.36), bald=True)
    for k in range(3):                           # cardigan buttons
        ball(0.015, (0, -0.135, 0.5 - k * 0.12), (0.9, 0.85, 0.6), p.torso)
    party_hat(p.head)
    return p


def grandma(loc=(0, 0, 0), rot_z=0.0):
    p = old_person("grandma", loc, rot_z, shirt=CARDIGAN_G, pants=(0.4, 0.38, 0.5), hair=(0.8, 0.8, 0.84), bun=True)
    for k in range(9):                           # pearls
        a = math.radians(-60 + k * 15)
        ball(0.018, (math.sin(a) * 0.13, -0.135 + (1 - math.cos(a)) * 0.05, 0.6 - math.cos(a) * 0.06),
             (0.97, 0.96, 0.92), p.torso, rough=0.2)
    return p


def walker(loc=(0, 0, 0), rot_z=0.0):
    """Aluminium walking frame, open side toward +Y. Root at floor centre."""
    root = empty("walker", loc)
    root.rotation_euler = (0, 0, rot_z)
    al = (0.78, 0.8, 0.82)
    for x in (-0.25, 0.25):
        for y in (-0.15, 0.15):
            cyl(0.016, 0.82, (x, y, 0.41), al, root, metal=0.8, rough=0.3)
            ball(0.04, (x, y, 0.035), (0.8, 0.95, 0.2), root)                       # tennis balls
        cyl(0.018, 0.34, (x, 0, 0.82), al, root, rot=(math.pi / 2, 0, 0), metal=0.8, rough=0.3)
        cyl(0.03, 0.18, (x, 0.02, 0.83), (0.15, 0.15, 0.15), root, rot=(math.pi / 2, 0, 0))   # grips
    cyl(0.016, 0.5, (0, -0.15, 0.82), al, root, rot=(0, math.pi / 2, 0), metal=0.8, rough=0.3)
    cyl(0.016, 0.5, (0, -0.15, 0.3), al, root, rot=(0, math.pi / 2, 0), metal=0.8, rough=0.3)
    return root


def boa(p, color=(1.0, 0.45, 0.75)):
    """Feather boa round the shoulders (fuzzy ring of balls)."""
    root = empty("boa", (0, 0, 0.58), p.torso)
    for k in range(18):
        a = k / 18 * math.tau
        ball(0.05, (math.sin(a) * 0.24, math.cos(a) * 0.16, 0.02 * math.sin(3 * a)), color, root, rough=0.95)
    for side in (-1, 1):
        for k in range(4):
            ball(0.045, (side * 0.17, -0.15, -0.08 - k * 0.08), color, root, rough=0.95)
    return root


def stripper(loc=(0, 0, 0), rot_z=0.0):
    """Fully clothed: sequin jumpsuit, feather boa, big hair, heart sunglasses."""
    p = Person("stripper", shirt=SEQUIN, pants=SEQUIN, hair=(0.95, 0.8, 0.35), loc=loc)
    p.root.rotation_euler = (0, 0, rot_z)
    sq = mat(SEQUIN, rough=0.15, emit=0.25, metal=0.6)
    for o in p.torso.children:
        if o.type == "MESH":
            o.data.materials[0] = sq
    ball(0.22, (0, 0.08, 0.12), (0.95, 0.8, 0.35), p.head, scale=(1.05, 0.9, 1.15))                # big hair
    box((0.2, 0.12, 0.3), (0, 0.12, -0.12), (0.95, 0.8, 0.35), p.head, bevel=0.05)
    for side in (-1, 1):                                                                               # lashes
        box((0.06, 0.01, 0.012), (side * 0.062, -0.175, 0.185), (0.05, 0.05, 0.05), p.head, bevel=0)
    p.mouth.data.materials[0] = mat((0.85, 0.1, 0.25))
    boa(p)
    p.pose(1, "stand")
    return p


def dance_sexy(p, f0, f1, period=16, base=None, amp=1.0):
    """Suggestive (fully clothed) dance: hip sways, arms up, slow body roll."""
    f, k = f0, 0
    while f <= f1:
        s = 1 if k % 2 == 0 else -1
        p.pose(f, {"shoulderR": (-160 + 20 * s, 0, -25), "elbowR": (-50, 0, 0),
                   "shoulderL": (-150 - 20 * s, 0, 25), "elbowL": (-60, 0, 0),
                   "torso": (6 * amp, 10 * s * amp, 8 * s * amp), "head": (-6, -8 * s, 6 * s),
                   "hipR": (-10 * (s > 0), 0, -6), "hipL": (-10 * (s < 0), 0, 6),
                   "kneeR": (14 * (s > 0), 0, 0), "kneeL": (14 * (s < 0), 0, 0)},
               pelvis_z=0.93 - 0.03 * (s > 0))
        f += period // 2
        k += 1


def heart_monitor(loc, rot_z=0.0):
    """Monitor on a wheeled pole (screen faces -Y). Returns the screen for ecg_line."""
    root = empty("hmon", loc)
    root.rotation_euler = (0, 0, rot_z)
    cyl(0.025, 1.2, (0, 0.05, 0.6), (0.65, 0.65, 0.68), root, metal=0.6)
    for k in range(4):
        a = k * math.pi / 2
        box((0.3, 0.03, 0.03), (math.cos(a) * 0.15, 0.05 + math.sin(a) * 0.15, 0.05), (0.3, 0.3, 0.32), root,
            rot=(0, 0, a), bevel=0)
    box((0.55, 0.12, 0.4), (0, 0, 1.35), (0.85, 0.85, 0.82), root, bevel=0.03)
    scr = box((0.48, 0.01, 0.32), (0, -0.065, 1.35), (0.02, 0.05, 0.03), root, bevel=0, emit=0.6)
    ball(0.025, (0.22, -0.06, 1.52), (1, 0.15, 0.1), root, emit=2.0)
    return scr


def balloon(loc, color, s=1.0, sad=False, string=0.9):
    root = empty("balloon", loc)
    b = ball(0.16 * s, (0, 0, 0), color, root, scale=(1, 1, 1.18 if not sad else 0.55), rough=0.2)
    cone(0.03 * s, 0.0, 0.05 * s, (0, 0, -0.2 * s * (1 if not sad else 0.5)), color, root, rot=(math.pi, 0, 0))
    cyl(0.003, string, (0, 0, -0.2 * s - string / 2), (0.9, 0.9, 0.9), root)
    del b
    return root


def banner(body, loc, w=2.0, color=(0.95, 0.85, 0.3), text_color=(0.7, 0.15, 0.2), rot_z=0.0, droop=None):
    """A party banner (faces -Y). droop: index of a letter that hangs crooked."""
    root = empty("banner", loc)
    root.rotation_euler = (0, 0, rot_z)
    n = len(body)
    for k, ch in enumerate(body):
        x = -w / 2 + (k + 0.5) * w / n
        sag = -0.08 * math.sin(math.pi * (k + 0.5) / n)
        pv = empty("flag", (x, 0, sag), root)
        if droop is not None and k == droop:
            pv.rotation_euler = (0, math.radians(70), 0)
        box((w / n * 0.85, 0.01, 0.28), (0, 0, -0.15), color if k % 2 else (0.5, 0.75, 0.95), pv, bevel=0)
        if ch != " ":
            t = text(ch, (0, -0.06, -0.1), text_color, size=0.11, parent=pv, extrude=0.0)
            t.location = (0, -0.06, -0.1)
    cyl(0.005, w, (0, 0, 0.02), (0.9, 0.9, 0.9), root, rot=(0, math.pi / 2, 0))
    return root


def retirement_room(n=200, sign="HAPPY 90TH"):
    """Depressing care-home common room. Back wall y=2.6, side walls x=+-2.6, door hole in the right wall
    (y 0.0..0.9), window in the back wall at x -1.2. Returns dict(door_pivot, light, window_glass)."""
    reset_scene(sky=(0.55, 0.6, 0.62), sky_strength=0.2, sun_energy=0.15)
    fl = box((7, 7, 0.1), (0, 0, -0.05), (0.7, 0.68, 0.55), bevel=0)
    fl.data.materials[0] = checker_mat((0.72, 0.7, 0.58), (0.6, 0.62, 0.5), scale=5.0, rough=0.45)
    wall = (0.62, 0.66, 0.5)
    _wall("x", 2.6, (-2.7, 2.7), 2.9, hole=(-1.75, -0.65, 1.0, 2.1), color=wall)
    _wall("y", -2.6, (-3.0, 2.7), 2.9, color=wall)
    _wall("y", 2.6, (-3.0, 2.7), 2.9, hole=(0.0, 0.9, 0.0, 2.1), color=wall)
    box((5.4, 0.04, 0.9), (0, 2.53, 0.45), (0.55, 0.6, 0.45), bevel=0)                       # sad wainscot
    box((7, 7, 0.1), (0, 0, 2.95), (0.85, 0.85, 0.8), bevel=0)                             # ceiling
    box((1.1, 0.03, 1.1), (-1.2, 2.66, 1.55), (0.6, 0.7, 0.75), bevel=0, emit=0.6)          # grey sky outside
    glass = box((1.1, 0.02, 1.1), (-1.2, 2.6, 1.55), (0.75, 0.85, 0.9), bevel=0, rough=0.05)
    glass.data.materials[0] = mat((0.75, 0.85, 0.9), rough=0.05, metal=0.3)
    for z in (1.0, 2.1):
        box((1.2, 0.08, 0.06), (-1.2, 2.55, z), (0.9, 0.9, 0.88), bevel=0)
    pv = empty("door_pivot", (2.6, 0.9, 0))
    box((0.05, 0.9, 2.1), (0, -0.45, 1.05), (0.6, 0.45, 0.3), pv, bevel=0.01)
    ball(0.03, (-0.05, -0.8, 1.0), (0.8, 0.75, 0.4), pv, metal=0.8)
    banner(sign, (0.6, 2.5, 2.45), w=2.2, droop=len(sign) - 2)
    wall_clock((1.9, 2.52, 2.1), hour=4, minute=10)
    sg = box((0.7, 0.02, 0.4), (1.65, 2.52, 1.4), (0.97, 0.97, 0.95), bevel=0)
    t = text("BINGO\nTUESDAY", (1.65, 2.5, 1.42), (0.2, 0.3, 0.6), size=0.09, extrude=0.0)
    del sg, t
    cyl(0.14, 0.3, (-2.2, 2.2, 0.15), (0.55, 0.3, 0.2))                                     # dead plant
    for k in range(4):
        cyl(0.01, 0.4, (-2.2 + 0.05 * (k - 1.5), 2.2, 0.45), (0.45, 0.38, 0.2), rot=(0.4 * (k - 1.5), 0.3, 0))
    tube = box((1.4, 0.15, 0.04), (0, 0.8, 2.9), (0.9, 1.0, 0.9), bevel=0, emit=1.2)
    del tube
    light = _glow_light("fluoro", (0, 0.8, 2.7), (0.85, 1.0, 0.85), 150, radius=0.8)
    _glow_light("room_fill", (0, -3.0, 1.8), (1.0, 0.95, 0.88), 60, radius=1.5)
    for (x, y, c, sad) in ((-2.0, 2.2, (0.95, 0.3, 0.3), False), (2.3, 2.3, (0.3, 0.6, 0.95), True),
                           (-2.3, -1.5, (0.95, 0.85, 0.2), True)):
        balloon((x, y, 1.6 if not sad else 0.12), c, sad=sad, string=0.9 if not sad else 0.05)
    return dict(door_pivot=pv, light=light, window_glass=glass)


def cash_bill(parent, loc, rot=(0, 0, 0), label="$50", s=1.0):
    root = empty("bill", loc, parent)
    root.rotation_euler = rot
    box((0.16 * s, 0.004, 0.07 * s), (0, 0, 0), (0.55, 0.8, 0.5), root, bevel=0)
    t = text(label, (0, -0.004, -0.015 * s), (0.1, 0.35, 0.15), size=0.04 * s, parent=root, extrude=0.0)
    t.location = (0, -0.004, -0.015 * s)
    return root


def uno_card(parent, loc, color, rot=(0, 0, 0), s=1.0, label="UNO"):
    root = empty("card", loc, parent)
    root.rotation_euler = rot
    box((0.07 * s, 0.003, 0.1 * s), (0, 0, 0), color, root, bevel=0)
    ball(0.028 * s, (0, -0.002, 0), (0.98, 0.98, 0.98), root, scale=(1, 0.05, 1.4))
    if label:
        t = text(label, (0, -0.006, -0.008 * s), color, size=0.018 * s, parent=root, extrude=0.0)
        t.location = (0, -0.006, -0.008 * s)
    return root


def stretcher(loc, rot_z=0.0):
    """Ambulance stretcher (long axis along Y). Top at z 0.8. Returns root."""
    root = empty("stretcher", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((0.62, 1.95, 0.1), (0, 0, 0.78), (0.95, 0.95, 0.93), root, bevel=0.03)
    box((0.66, 2.0, 0.05), (0, 0, 0.7), (0.65, 0.65, 0.68), root, bevel=0.01, metal=0.6)
    box((0.45, 0.3, 0.1), (0, 0.75, 0.86), (1, 1, 1), root, bevel=0.04)
    for y in (-0.8, 0.8):
        for x in (-0.28, 0.28):
            cyl(0.02, 0.6, (x, y, 0.38), (0.65, 0.65, 0.68), root, metal=0.6)
            ball(0.06, (x, y, 0.06), (0.1, 0.1, 0.1), root)
    box((0.66, 0.06, 0.06), (0, 0.4, 0.86), (0.95, 0.5, 0.1), root, bevel=0)               # orange strap
    return root


def giant_cake(loc, s=1.0, label="90"):
    root = empty("gcake", loc)
    for k, (r, h, c) in enumerate(((0.75, 0.45, (0.98, 0.85, 0.9)), (0.55, 0.4, (0.98, 0.96, 0.92)),
                                   (0.35, 0.35, (0.98, 0.85, 0.9)))):
        z = sum((0.45, 0.4, 0.35)[:k])
        cyl(r * s, h * s, (0, 0, (z + h / 2) * s), c, root)
        torus(r * s, 0.04 * s, (0, 0, (z + h) * s), (0.98, 0.98, 0.98), root)
        for j in range(10):
            a = j / 10 * math.tau
            ball(0.04 * s, (math.cos(a) * r * s, math.sin(a) * r * s, (z + h * 0.5) * s),
                 ((0.9, 0.2, 0.3), (0.3, 0.6, 0.95), (1, 0.85, 0.2))[j % 3], root)
    top = 1.2 * s
    t = text(label, (0, -0.36 * s, top - 0.2 * s), (0.85, 0.15, 0.3), size=0.22 * s, parent=root, extrude=0.02)
    t.location = (0, -0.36 * s, top - 0.2 * s)
    for j in range(7):
        a = j / 7 * math.tau
        cyl(0.012 * s, 0.14 * s, (math.cos(a) * 0.2 * s, math.sin(a) * 0.2 * s, top + 0.07 * s), (0.4, 0.7, 1.0), root)
        ball(0.02 * s, (math.cos(a) * 0.2 * s, math.sin(a) * 0.2 * s, top + 0.16 * s), (1, 0.7, 0.2), root, emit=4.0)
    return root


def cake_explode(loc, f0, n=26, seed=5, spread=1.6):
    """Frosting chunks blasting out of a cake at f0."""
    r = random.Random(seed)
    for k in range(n):
        c = ((0.98, 0.85, 0.9), (0.98, 0.96, 0.92), (0.9, 0.2, 0.3))[k % 3]
        b = ball(r.uniform(0.05, 0.12), loc, c, seg=10)
        p1 = Vector(loc) + Vector((r.uniform(-1, 1), r.uniform(-1, 0.6), r.uniform(-0.2, 0.3))) * spread
        p1.z = max(0.05, p1.z)
        key(b, 1, scale=0.001)
        key(b, f0 - 1, scale=0.001)
        key(b, f0, scale=1.0)
        fly(b, f0, f0 + 12, loc, p1, arc=spread * 0.5, spin=(0, 0, 0))


def ramp_exterior(sign="SUNNY ACRES\nRETIREMENT HOME"):
    """Outside the care home: door at (0, 3.0), a long ramp from (0, 2.4, 1.0) down toward -Y to (0, -3.6, 0).
    Returns dict(top, bottom, slope) where slope is the ramp angle in radians."""
    reset_scene(sky=(0.55, 0.7, 0.95), sky_strength=0.8, sun_energy=2.2)
    ground((0.35, 0.6, 0.3), size=40)
    box((12, 3, 6), (0, 4.6, 3), (0.85, 0.8, 0.68), bevel=0.02)
    box((1.4, 0.1, 2.3), (0, 3.1, 2.15), (0.45, 0.3, 0.2), bevel=0.01)
    t = text(sign, (0, 3.05, 4.4), (0.25, 0.4, 0.6), size=0.32, extrude=0.03)
    del t
    box((2.4, 1.6, 1.0), (0, 2.3, 0.5), (0.72, 0.72, 0.7), bevel=0.01)                     # landing
    top, bottom = Vector((0, 1.5, 1.0)), Vector((0, -4.5, 0.0))
    L = (top - bottom).length
    slope = math.atan2(1.0, 6.0)
    mid = (top + bottom) / 2
    box((1.3, L, 0.08), (0, mid.y, mid.z - 0.04), (0.72, 0.72, 0.7), rot=(-slope, 0, 0), bevel=0.01)
    for x in (-0.68, 0.68):
        box((0.05, L, 0.05), (x, mid.y, mid.z + 0.85), (0.8, 0.8, 0.82), rot=(-slope, 0, 0), metal=0.7, bevel=0)
        for k in range(6):
            y = top.y - (k + 0.5) / 6 * (top.y - bottom.y)
            z = 1.0 * (y - bottom.y) / (top.y - bottom.y)
            cyl(0.025, 0.85, (x, y, z + 0.42), (0.8, 0.8, 0.82), metal=0.7)
    return dict(top=top, bottom=bottom, slope=slope)


# ---------------------------------------------------------------- episode 21 (sperm donor)
FF_RED = (0.85, 0.12, 0.1)
FF_YEL = (1.0, 0.78, 0.1)


def visor(p, color=FF_RED):
    root = empty("visor", (0, 0, 0.24), p.head)
    torus(0.17, 0.02, (0, 0, 0), color, root)
    box((0.22, 0.13, 0.012), (0, -0.2, -0.01), color, root, rot=(math.radians(-10), 0, 0), bevel=0.01)
    return root


def menu_board(loc, items, w=2.6, h=0.9, rot_z=0.0):
    """Fast-food menu board (faces -Y): rows of (name, price) in two columns."""
    root = empty("menu", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((w, 0.05, h), (0, 0, 0), (0.08, 0.08, 0.1), root, bevel=0.01)
    box((w - 0.08, 0.01, h - 0.08), (0, -0.03, 0), (0.12, 0.1, 0.1), root, bevel=0, emit=0.3)
    per_col = (len(items) + 1) // 2
    for k, (name, price) in enumerate(items):
        col, row = k // per_col, k % per_col
        x0 = -w / 2 + 0.12 + col * w / 2
        z = h / 2 - 0.16 - row * (h - 0.2) / per_col
        t = text(name, (x0, -0.04, z), FF_YEL, size=0.075, parent=root, extrude=0.0)
        t.location = (x0, -0.04, z)
        t.data.align_x = "LEFT"
        t.data.materials[0] = mat(FF_YEL, emit=1.5)
        p = text(price, (x0 + w / 2 - 0.3, -0.04, z), (1, 1, 1), size=0.075, parent=root, extrude=0.0)
        p.location = (x0 + w / 2 - 0.3, -0.04, z)
        p.data.materials[0] = mat((1, 1, 1), emit=1.5)
    return root


def mini_portrait(parent, loc, hair=(0.25, 0.15, 0.08), shirt=(0.95, 0.65, 0.15), s=1.0):
    """A tiny framed photo of 'you' (faces -Y)."""
    root = empty("portrait", loc, parent)
    root.scale = (s, s, s)
    box((0.3, 0.03, 0.38), (0, 0, 0), (0.85, 0.7, 0.2), root, bevel=0.01, metal=0.6, rough=0.3)
    box((0.25, 0.01, 0.3), (0, -0.016, 0.02), (0.75, 0.85, 0.95), root, bevel=0)
    ball(0.06, (0, -0.03, 0.07), SKIN, root)
    ball(0.062, (0, -0.025, 0.1), hair, root, scale=(1, 1, 0.6))
    box((0.16, 0.02, 0.08), (0, -0.025, -0.06), shirt, root, bevel=0.02)
    t = text("EMPLOYEE\nOF THE MONTH", (0, -0.03, -0.155), (0.1, 0.1, 0.1), size=0.022, parent=root, extrude=0.0)
    t.location = (0, -0.03, -0.155)
    return root


def clinic_front(sign="SEED & GO"):
    """A donation clinic that looks exactly like a burger joint. Front faces -Y at y=1.5. Returns root."""
    root = empty("clinic", (0, 0, 0))
    box((6, 4, 3.0), (0, 3.5, 1.5), (0.95, 0.92, 0.85), root, bevel=0.02)
    box((6.1, 4.1, 0.5), (0, 3.5, 3.1), FF_RED, root, bevel=0.02)
    for x in (-1.8, 1.8):
        box((1.6, 0.05, 1.5), (x, 1.47, 1.3), (0.6, 0.75, 0.85), root, bevel=0, rough=0.1)
    box((1.1, 0.05, 2.1), (0, 1.47, 1.05), (0.5, 0.65, 0.75), root, bevel=0, rough=0.1)
    box((3.6, 0.3, 1.0), (0, 2.2, 3.85), FF_YEL, root, bevel=0.04)
    t = text(sign, (0, 2.03, 3.75), FF_RED, size=0.55, parent=root, extrude=0.04)
    t.location = (0, 2.03, 3.75)
    for k in range(3):                                            # stripy awning
        box((6.0 / 3 - 0.02, 0.6, 0.06), (-2 + k * 2, 1.2, 2.4), FF_RED if k % 2 == 0 else (0.98, 0.98, 0.95),
            root, rot=(math.radians(-18), 0, 0), bevel=0)
    pole = cyl(0.06, 3.2, (3.8, 0.2, 1.6), (0.6, 0.6, 0.62), root, metal=0.6)
    del pole
    box((1.6, 0.15, 0.8), (3.8, 0.2, 3.3), FF_YEL, root, bevel=0.03)
    t2 = text("DRIVE-THRU\nOPEN 24/7", (3.8, 0.11, 3.3), FF_RED, size=0.17, parent=root, extrude=0.0)
    t2.location = (3.8, 0.11, 3.3)
    box((1.2, 0.04, 0.6), (-1.8, 1.43, 2.25), (1, 1, 1), root, bevel=0)
    t3 = text("NOW HIRING\nDONORS", (-1.8, 1.4, 2.25), FF_RED, size=0.12, parent=root, extrude=0.0)
    t3.location = (-1.8, 1.4, 2.25)
    return root


def clinic_inside():
    """Counter at y=1.0 (top 1.05), menu board above at y=2.4, receptionist spot (0, 1.5). Portrait wall on x=-2.4."""
    reset_scene(sky=(0.6, 0.55, 0.5), sky_strength=0.4, sun_energy=0.3)
    fl = box((8, 8, 0.1), (0, 0, -0.05), (0.8, 0.8, 0.8), bevel=0)
    fl.data.materials[0] = checker_mat((0.9, 0.9, 0.88), (0.75, 0.15, 0.12), scale=6.0, rough=0.35)
    _wall("x", 2.7, (-2.5, 2.5), 3.0, color=(0.98, 0.92, 0.75))
    _wall("y", -2.5, (-3.0, 2.7), 3.0, color=(0.98, 0.92, 0.75))
    _wall("y", 2.5, (-3.0, 2.7), 3.0, color=(0.98, 0.92, 0.75))
    box((3.4, 0.6, 1.05), (0, 1.0, 0.525), FF_RED, bevel=0.02)
    box((3.5, 0.7, 0.05), (0, 1.0, 1.07), (0.9, 0.9, 0.92), bevel=0.01, metal=0.4)
    box((0.35, 0.3, 0.35), (1.2, 1.0, 1.27), (0.15, 0.15, 0.17), bevel=0.02)                 # register
    box((0.3, 0.02, 0.18), (1.2, 0.84, 1.36), (0.2, 0.6, 0.3), bevel=0, emit=1.0)
    menu_board((0, 2.6, 2.3), [("THE USUAL", "$50"), ("DOUBLE DEPOSIT", "$90"), ("SUPER SIZE", "$120"),
                               ("COMBO + MAGAZINE", "$65"), ("TO GO", "N/A"), ("REFILLS", "FREE")])
    for k in range(6):
        mini_portrait(None, (-2.42, 1.6 - k * 0.55, 1.75), s=1.0).rotation_euler = (0, 0, math.radians(90))
    box((0.04, 3.4, 0.3), (-2.42, -0.0, 2.3), FF_YEL, bevel=0)
    t = text("WALL OF FAME", (-2.38, 0.0, 2.25), FF_RED, size=0.14, rot=(math.pi / 2, 0, math.radians(90)),
             extrude=0.0)
    del t
    box((8, 8, 0.1), (0, 0, 3.05), (0.95, 0.95, 0.92), bevel=0)
    _glow_light("ff_main", (0, 0.0, 2.8), (1.0, 0.95, 0.85), 220, radius=1.2)
    _glow_light("ff_fill", (0, -3.0, 1.8), (1.0, 0.95, 0.9), 90, radius=1.5)


def loyalty_card(loc, n=10, rot=(math.pi / 2, 0, 0), s=1.0, title="DONOR REWARDS", foot="10th VISIT: FREE MAGAZINE"):
    """A big loyalty punch card. Returns the list of stamp objects (hidden: key their scale to pop them in)."""
    root = empty("lcard", loc)
    root.rotation_euler = rot
    root.scale = (s, s, s)
    box((1.0, 0.6, 0.01), (0, 0, 0), (0.98, 0.95, 0.85), root, bevel=0.0)
    box((1.0, 0.14, 0.012), (0, 0.23, 0.001), FF_RED, root, bevel=0)
    t = text(title, (0, 0.21, 0.008), FF_YEL, size=0.08, parent=root, rot=(0, 0, 0), extrude=0.0)
    t.location = (0, 0.21, 0.008)
    f = text(foot, (0, -0.25, 0.008), (0.3, 0.3, 0.3), size=0.035, parent=root, rot=(0, 0, 0), extrude=0.0)
    f.location = (0, -0.25, 0.008)
    stamps = []
    for k in range(n):
        x = -0.38 + (k % 5) * 0.19
        y = 0.04 - (k // 5) * 0.18
        torus(0.06, 0.006, (x, y, 0.006), (0.6, 0.6, 0.6), root)
        st = cyl(0.055, 0.004, (x, y, 0.009), FF_RED, root)
        stamps.append(st)
        key(st, 1, scale=0.001)
    return stamps


def year_calendar(loc, f0, f1, y0=2026, y1=2046, rot_z=0.0):
    """A wall calendar whose year flips from y0 to y1 between f0 and f1; torn pages flutter away."""
    root = empty("ycal", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((0.6, 0.03, 0.7), (0, 0, 0), (0.98, 0.98, 0.97), root, bevel=0.01)
    box((0.6, 0.035, 0.14), (0, 0, 0.28), FF_RED, root, bevel=0.01)
    years = list(range(y0, y1 + 1))
    for k, y in enumerate(years):
        t = text(str(y), (0, -0.025, -0.05), (0.1, 0.1, 0.12), size=0.17, parent=root, extrude=0.0)
        t.location = (0, -0.025, -0.05)
        fa = f0 + int(k * (f1 - f0) / max(1, len(years) - 1))
        fb = f0 + int((k + 1) * (f1 - f0) / max(1, len(years) - 1))
        t.hide_render = True
        t.keyframe_insert("hide_render", frame=1)
        if k > 0:
            t.keyframe_insert("hide_render", frame=fa - 1)
        t.hide_render = False
        t.keyframe_insert("hide_render", frame=fa if k > 0 else 1)
        if k < len(years) - 1:
            t.keyframe_insert("hide_render", frame=fb - 1)
            t.hide_render = True
            t.keyframe_insert("hide_render", frame=fb)
            pg = box((0.55, 0.005, 0.5), (0, -0.03, -0.08), (0.97, 0.97, 0.95), bevel=0)
            wp = Vector(loc) + Vector((0, -0.03, -0.08))
            key(pg, 1, scale=0.001)
            key(pg, fb - 1, scale=0.001, loc=wp)
            key(pg, fb, scale=1.0)
            fly(pg, fb, fb + 14, wp, wp + Vector((random.uniform(-1.5, 1.5), -1.2, random.uniform(-0.8, 0.6))),
                arc=0.4, spin=(200, 300, 100))
            key(pg, fb + 15, scale=0.001)
    return root


def mini_clone(loc, rot_z=0.0, shirt=(0.95, 0.65, 0.15), pants=(0.35, 0.25, 0.18), hair=(0.25, 0.15, 0.08),
               s=1.0, seed=0):
    """A cheap background person (5 meshes) that bobs about."""
    root = empty("mclone", loc)
    root.rotation_euler = (0, 0, rot_z)
    root.scale = (s, s, s)
    for x in (-0.1, 0.1):
        box((0.14, 0.16, 0.9), (x, 0, 0.45), pants, root, bevel=0.03)
    box((0.46, 0.26, 0.62), (0, 0, 1.25), shirt, root, bevel=0.06)
    ball(0.17, (0, 0, 1.8), SKIN, root)
    ball(0.175, (0, 0.025, 1.86), hair, root, scale=(1.03, 1.02, 0.82))
    for side in (-1, 1):
        ball(0.03, (side * 0.06, -0.16, 1.82), (0.05, 0.05, 0.05), root)
    return root


def family_tree(scr, f0, f1, crash_f, w=0.29, h=0.18):
    """A family-tree app on a screen: nodes multiply until the machine blue-screens at crash_f."""
    r = random.Random(7)
    rows = 6
    for row in range(rows):
        cnt = 2 ** row
        for k in range(min(cnt, 40)):
            x = -w / 2 + (k + 0.5) * w / min(cnt, 40)
            z = h / 2 - 0.02 - row * (h - 0.03) / rows
            b = box((min(0.03, w / min(cnt, 40) * 0.8), 0.001, 0.012), (x, -0.0025, z), (0.3, 0.55, 0.9), scr,
                    bevel=0)
            fa = f0 + int(row * (f1 - f0) / rows) + r.randint(0, 3)
            key(b, 1, scale=0.001)
            key(b, fa - 1, scale=0.001)
            key(b, fa, scale=1.0)
    blue = box((w + 0.01, 0.001, h + 0.01), (0, -0.004, 0), (0.1, 0.3, 0.8), scr, bevel=0)
    blue.data.materials[0] = mat((0.1, 0.3, 0.85), emit=1.5)
    t = text(":(\nTOO MANY\nCHILDREN", (0, -0.005, 0.0), (1, 1, 1), size=0.028, parent=scr, extrude=0.0)
    t.location = (0, -0.005, 0.02)
    t.data.materials[0] = mat((1, 1, 1), emit=1.5)
    for o in (blue, t):
        hide_until(o, crash_f, show=True)


def stress_age(p, frames_colors, hunch=None):
    """Grey a Person's hair over time: frames_colors = [(frame, rgb), ...]. hunch = [(frame, torso_deg)]."""
    hair = None
    for o in p.head.children:
        if o.type == "MESH" and abs(o.location.z - 0.185) < 1e-3:
            hair = o
    targets = [o for o in [hair] + list(p.brows) if o is not None]
    for o in targets:
        m = bpy.data.materials.new("agehair")
        m.use_nodes = True
        bsdf = m.node_tree.nodes["Principled BSDF"]
        bsdf.inputs["Roughness"].default_value = 0.8
        for f, c in frames_colors:
            bsdf.inputs["Base Color"].default_value = (*c, 1)
            bsdf.inputs["Base Color"].keyframe_insert("default_value", frame=f)
        o.data.materials[0] = m


def beach_set():
    reset_scene(sky=(0.35, 0.65, 1.0), sky_strength=0.9, sun_energy=2.8)
    ground((0.93, 0.83, 0.6), size=60)
    sea = box((80, 40, 0.05), (0, 24, 0.02), (0.1, 0.45, 0.7), bevel=0, rough=0.1)
    del sea
    for (x, y) in ((-1.6, 2.0), (2.2, 3.0)):
        cyl(0.1, 3.2, (x, y, 1.6), (0.55, 0.38, 0.2), rot=(0, 0.12, 0))
        for k in range(6):
            a = k / 6 * math.tau
            box((1.2, 0.3, 0.04), (x + 0.2 + math.cos(a) * 0.5, y + math.sin(a) * 0.5, 3.15), (0.2, 0.6, 0.25),
                rot=(0.3 * math.sin(a), -0.3 * math.cos(a), a), bevel=0)


def beach_chair(loc, rot_z=0.0, color=(0.95, 0.35, 0.3)):
    """Low deck chair, seat at 0.35, facing -Y."""
    root = empty("bchair", loc)
    root.rotation_euler = (0, 0, rot_z)
    box((0.55, 0.5, 0.04), (0, 0, 0.32), color, root, bevel=0.01)
    box((0.55, 0.05, 0.7), (0, 0.32, 0.6), color, root, rot=(math.radians(-30), 0, 0), bevel=0.01)
    for x in (-0.27, 0.27):
        cyl(0.02, 0.6, (x, 0, 0.2), (0.85, 0.85, 0.85), root, rot=(math.radians(50), 0, 0), metal=0.5)
        cyl(0.02, 0.6, (x, 0, 0.2), (0.85, 0.85, 0.85), root, rot=(math.radians(-50), 0, 0), metal=0.5)
    return root


# ---------------------------------------------------------------- ep022: secondhand doll
DOLL_SKIN = (0.98, 0.7, 0.64)
TRENCH = (0.7, 0.58, 0.4)


def _descendants(o):
    for c in o.children:
        yield c
        yield from _descendants(c)


def clear_mat(color=(0.85, 0.9, 0.95), alpha=0.25, name="clear"):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Roughness"].default_value = 0.08
    p.inputs["Alpha"].default_value = alpha
    m.blend_method = "BLEND"
    m.shadow_method = "NONE"
    m.show_transparent_back = False
    return m


def price_tag(parent, loc, label="$40", s=1.0):
    """A white price tag dangling on a string (hangs along local -Z)."""
    root = empty("tag", loc, parent)
    root.scale = (s, s, s)
    box((0.004, 0.004, 0.08), (0, 0, -0.04), (0.95, 0.95, 0.95), root, bevel=0)
    box((0.11, 0.008, 0.07), (0, 0, -0.115), (0.98, 0.98, 0.94), root, bevel=0.005)
    t = text(label, (0, -0.006, -0.125), (0.85, 0.08, 0.08), size=0.04, parent=root, extrude=0.0)
    t.location = (0, -0.006, -0.125)
    return root


def doll(name="doll", loc=(0, 0, 0), rot_z=0.0, shirt=(0.92, 0.38, 0.6), pants=None, hair=(0.98, 0.82, 0.25),
         skin=DOLL_SKIN, wig=True, skirt=True, tag="$40", brow_missing=1):
    """A cheap, fully clothed, deeply unsettling doll: shiny plastic skin, fixed cross-eyed stare, painted smile,
    rosy cheek dots, a neck seam, a crooked synthetic wig, ONE eyebrow, and a price tag on the wrist."""
    p = Person(name, shirt=shirt, pants=pants or shirt, skin=skin, hair=hair, loc=loc)
    p.root.rotation_euler = (0, 0, rot_z)
    matte, shiny = mat(skin), mat(skin, rough=0.22)
    for o in _descendants(p.root):
        if o.type == "MESH" and o.data.materials and o.data.materials[0] == matte:
            o.data.materials[0] = shiny
    for side, e in zip((-1, 1), p.eyes):                       # fixed, slightly crossed stare
        e.scale = (1.35, 1.35, 1.35)
        e.location.x = side * 0.052
    if brow_missing is not None:
        p.brows[brow_missing].scale = (0, 0, 0)
    p.mouth.data.materials[0] = mat((0.85, 0.12, 0.2), rough=0.2)
    p.mouth.scale = (1.5, 1, 0.8)
    for side in (-1, 1):
        ball(0.028, (side * 0.1, -0.15, 0.08), (0.95, 0.4, 0.45), p.head, scale=(1, 0.4, 1))
    cyl(0.074, 0.008, (0, 0, -0.02), tuple(c * 0.75 for c in skin), p.head)          # neck seam
    if wig:
        w = empty("wig", (0.0, 0.02, 0.2), p.head)
        w.rotation_euler = (0, math.radians(9), math.radians(6))
        wm = mat(hair, rough=0.3)
        r = random.Random(len(name))
        for k in range(16):
            a = k / 16 * math.tau
            b = ball(0.075, (0.15 * math.cos(a), 0.05 + 0.13 * math.sin(a), r.uniform(-0.12, 0.05)), hair, w)
            b.data.materials[0] = wm
        b = ball(0.19, (0, 0.03, 0.02), hair, w, scale=(1.05, 1.0, 0.75))
        b.data.materials[0] = wm
    if skirt:
        cone(0.3, 0.17, 0.38, (0, 0, -0.12), shirt, p.torso)
    p.pose(1, {"shoulderR": (0, 0, -14), "shoulderL": (0, 0, 14), "elbowR": (-6, 0, 0), "elbowL": (-6, 0, 0)})
    if tag:
        p.tag = price_tag(p.hand("L"), (0.03, 0, -0.04), tag)
    return p


def fedora(head, color=(0.3, 0.22, 0.15)):
    root = empty("fedora", (0, 0.01, 0.27), head)
    cyl(0.25, 0.02, (0, 0, 0), color, root)
    cyl(0.155, 0.15, (0, 0, 0.08), color, root)
    cyl(0.158, 0.035, (0, 0, 0.03), (0.08, 0.06, 0.05), root)
    return root


def detective(loc=(0, 0, 0), rot_z=0.0):
    p = Person("detective", shirt=TRENCH, pants=(0.28, 0.28, 0.3), hair=(0.3, 0.3, 0.32), loc=loc)
    p.root.rotation_euler = (0, 0, rot_z)
    fedora(p.head)
    mustache(p)
    box((0.48, 0.28, 0.42), (0, 0, -0.18), TRENCH, p.torso, bevel=0.05)                 # coat tail
    box((0.03, 0.27, 0.62), (0, -0.005, 0.31), tuple(c * 0.8 for c in TRENCH), p.torso, bevel=0)  # coat split
    ball(0.035, (0.12, -0.14, 0.45), (0.95, 0.78, 0.2), p.torso, scale=(1, 0.3, 1.2), metal=0.8)  # badge
    p.pose(1, "stand")
    return p


def long_hair(p, color):
    ball(0.2, (0, 0.05, 0.15), color, p.head, scale=(1.05, 1.0, 1.1))
    box((0.34, 0.12, 0.42), (0, 0.1, -0.08), color, p.head, bevel=0.06)
    for side in (-1, 1):
        box((0.06, 0.1, 0.3), (side * 0.165, 0.0, 0.0), color, p.head, bevel=0.03)


def woman(name="woman", loc=(0, 0, 0), rot_z=0.0, shirt=(0.8, 0.15, 0.25), hair=(0.18, 0.1, 0.06)):
    p = Person(name, shirt=shirt, pants=(0.15, 0.15, 0.2), hair=hair, loc=loc)
    p.root.rotation_euler = (0, 0, rot_z)
    long_hair(p, hair)
    for side in (-1, 1):
        box((0.06, 0.01, 0.012), (side * 0.062, -0.175, 0.185), (0.05, 0.05, 0.05), p.head, bevel=0)
    p.mouth.data.materials[0] = mat((0.8, 0.1, 0.2))
    p.pose(1, "stand")
    return p


def evidence_bag(loc, size=(0.95, 0.75, 2.1), label="EVIDENCE"):
    """An oversized clear evidence bag (box) with a red label strip. Root at floor centre; scale z to 'zip it up'."""
    root = empty("evbag", loc)
    w, d, h = size
    b = box(size, (0, 0, h / 2), (0.85, 0.9, 0.95), root, bevel=0.04)
    b.data.materials[0] = clear_mat(alpha=0.22)
    box((w + 0.02, d + 0.02, 0.06), (0, 0, h - 0.03), (0.85, 0.1, 0.1), root, bevel=0.01)      # zip seal
    box((w * 0.8, 0.01, 0.34), (0, -d / 2 - 0.01, h * 0.62), (0.98, 0.98, 0.98), root, bevel=0)
    box((w * 0.8, 0.012, 0.09), (0, -d / 2 - 0.012, h * 0.62 + 0.12), (0.85, 0.1, 0.1), root, bevel=0)
    t = text(label, (0, -d / 2 - 0.02, h * 0.62 + 0.1), (1, 1, 1), size=0.075, parent=root, extrude=0.0)
    t.location = (0, -d / 2 - 0.02, h * 0.62 + 0.1)
    t2 = text("CASE #1-14\nDO NOT OPEN", (0, -d / 2 - 0.02, h * 0.62 - 0.06), (0.1, 0.1, 0.1), size=0.05,
              parent=root, extrude=0.0)
    t2.location = (0, -d / 2 - 0.02, h * 0.62 - 0.06)
    return root


def mini_doll_photo(parent, loc, s=1.0, missing=True):
    root = empty("dphoto", loc, parent)
    root.scale = (s, s, s)
    box((0.22, 0.01, 0.26), (0, 0, 0), (0.98, 0.98, 0.96), root, bevel=0)
    box((0.18, 0.01, 0.17), (0, -0.004, 0.025), (0.55, 0.6, 0.65), root, bevel=0)
    ball(0.05, (0, -0.012, 0.025), DOLL_SKIN, root, scale=(1, 0.3, 1))
    ball(0.06, (0, -0.008, 0.06), (0.98, 0.82, 0.25), root, scale=(1.2, 0.3, 0.7))
    for side in (-1, 1):
        ball(0.009, (side * 0.018, -0.03, 0.03), (0.05, 0.05, 0.05), root)
    if not missing:
        box((0.02, 0.005, 0.005), (-0.018, -0.03, 0.048), (0.2, 0.12, 0.06), root, bevel=0)
    box((0.02, 0.005, 0.005), (0.018 * -1 if missing else 0.018, -0.03, 0.048), (0.2, 0.12, 0.06), root, bevel=0)
    return root


def evidence_board(loc, n=14, w=2.4, h=1.4, seed=5):
    """Cork board facing -Y: n photos of the doll, CASE numbers, red string everywhere. Returns root."""
    root = empty("board", loc)
    box((w + 0.1, 0.04, h + 0.1), (0, 0.02, 0), (0.45, 0.3, 0.18), root, bevel=0.01)
    box((w, 0.03, h), (0, 0, 0), (0.75, 0.55, 0.35), root, bevel=0)
    r = random.Random(seed)
    pts = []
    cols = 5
    for k in range(n):
        cx = -w / 2 + 0.3 + (k % cols) * (w - 0.6) / (cols - 1) + r.uniform(-0.05, 0.05)
        cz = h / 2 - 0.25 - (k // cols) * 0.45 + r.uniform(-0.04, 0.04)
        ph = mini_doll_photo(root, (cx, -0.03, cz), s=0.9)
        ph.rotation_euler = (0, r.uniform(-0.15, 0.15), 0)
        t = text(f"#{k + 1}", (cx, -0.045, cz - 0.15), (0.8, 0.05, 0.05), size=0.05, parent=root, extrude=0.0)
        t.location = (cx, -0.045, cz - 0.15)
        pts.append((cx, cz))
    for k in range(n + 6):
        (x0, z0), (x1, z1) = r.sample(pts, 2)
        L = math.hypot(x1 - x0, z1 - z0)
        a = math.atan2(z1 - z0, x1 - x0)
        box((L, 0.004, 0.008), ((x0 + x1) / 2, -0.05, (z0 + z1) / 2), (0.85, 0.05, 0.05), root,
            rot=(0, -a, 0), bevel=0)
    return root


def police_station():
    """Exterior, overcast. Building front at y=2.0 with POLICE sign and doors at x=0; steps; a bench at (-1.6, 0.9)."""
    reset_scene(sky=(0.55, 0.6, 0.68), sky_strength=0.7, sun_energy=0.9, sun_angle=(55, 0, 30))
    ground((0.3, 0.45, 0.28), size=60)
    box((60, 4, 0.05), (0, -0.2, 0.025), (0.62, 0.62, 0.6), bevel=0)                 # sidewalk
    box((60, 4, 0.04), (0, -4.2, 0.02), (0.3, 0.3, 0.32), bevel=0)                  # road
    box((9, 5, 4.2), (0, 4.5, 2.1), (0.72, 0.7, 0.66), bevel=0.02)
    for x in (-3, -1.6, 1.6, 3):
        box((0.9, 0.05, 1.1), (x, 1.98, 2.6), (0.3, 0.4, 0.5), bevel=0, rough=0.15)
    box((1.6, 0.05, 2.2), (0, 1.98, 1.25), (0.2, 0.28, 0.4), bevel=0, rough=0.2)
    box((0.04, 0.06, 2.2), (0, 1.95, 1.25), (0.6, 0.6, 0.62), bevel=0)
    for k in range(3):
        box((2.6, 0.35, 0.12), (0, 1.8 - k * 0.35, 0.06 + 0.12 * (2 - k)), (0.7, 0.7, 0.68), bevel=0)
    box((3.4, 0.2, 0.7), (0, 1.9, 3.75), (0.1, 0.18, 0.45), bevel=0.02)
    t = text("POLICE", (0, 1.78, 3.62), (1, 1, 1), size=0.5, extrude=0.02)
    t.data.materials[0] = mat((1, 1, 1), emit=0.6)
    lamp = ball(0.16, (1.2, 1.85, 2.75), (0.3, 0.5, 1.0))
    lamp.data.materials[0] = unique_emit_mat((0.3, 0.5, 1.0), 4.0, "plamp")
    box((1.5, 0.45, 0.06), (-1.6, 0.9, 0.46), (0.45, 0.3, 0.18), bevel=0.01)          # bench
    box((1.5, 0.06, 0.4), (-1.6, 1.12, 0.72), (0.45, 0.3, 0.18), bevel=0.01)
    for x in (-2.2, -1.0):
        box((0.06, 0.4, 0.44), (-1.6 + (x + 1.6), 0.9, 0.22), (0.2, 0.2, 0.22), bevel=0)
    car((4.3, -2.6, 0), rot_z=math.radians(90), color=(0.95, 0.95, 0.97))
    _glow_light("ps_fill", (0, -4, 2.5), (0.95, 0.97, 1.0), 160, radius=2.0)


def spaghetti_plate(loc, parent=None, s=1.0):
    root = empty("spag", loc, parent)
    root.scale = (s, s, s)
    cyl(0.14, 0.015, (0, 0, 0.008), (0.98, 0.98, 0.96), root)
    noodle = (0.97, 0.85, 0.45)
    r = random.Random(7)
    for k in range(9):
        t = torus(0.05 + r.uniform(-0.01, 0.02), 0.006, (r.uniform(-0.03, 0.03), r.uniform(-0.03, 0.03),
                                                         0.022 + k * 0.006), noodle, root)
        t.rotation_euler = (r.uniform(-0.4, 0.4), r.uniform(-0.4, 0.4), 0)
    ball(0.045, (0, 0, 0.07), (0.75, 0.12, 0.08), root, scale=(1, 1, 0.5))
    for k in range(3):
        a = k * 2.1
        ball(0.022, (0.035 * math.cos(a), 0.035 * math.sin(a), 0.075), (0.4, 0.2, 0.12), root)
    return root


def fork_noodle(parent, loc=(0, 0, 0), rot=(0, 0, 0)):
    """A fork (along local -Z) with a dangling noodle."""
    root = empty("fork", loc, parent)
    root.rotation_euler = rot
    box((0.012, 0.006, 0.17), (0, 0, -0.085), (0.8, 0.8, 0.82), root, bevel=0.002, metal=0.8, rough=0.3)
    box((0.03, 0.006, 0.04), (0, 0, -0.18), (0.8, 0.8, 0.82), root, bevel=0.002, metal=0.8, rough=0.3)
    box((0.006, 0.006, 0.12), (0.01, -0.008, -0.25), (0.97, 0.85, 0.45), root, bevel=0.002)
    return root


def cardboard_box(loc, size=(0.7, 0.5, 1.0), label="FRAGILE\n(ISH)"):
    root = empty("cbox", loc)
    w, d, h = size
    for (sx, sy, x, y) in ((w, 0.02, 0, -d / 2), (w, 0.02, 0, d / 2), (0.02, d, -w / 2, 0), (0.02, d, w / 2, 0)):
        box((sx, sy, h), (x, y, h / 2), (0.72, 0.55, 0.35), root, bevel=0)
    box((w, d, 0.02), (0, 0, 0.01), (0.72, 0.55, 0.35), root, bevel=0)
    box((w * 0.9, 0.005, 0.06), (0, -d / 2 - 0.012, h * 0.85), (0.85, 0.8, 0.6), root, bevel=0)
    t = text(label, (0, -d / 2 - 0.015, h * 0.5), (0.1, 0.1, 0.1), size=0.07, parent=root, extrude=0.0)
    t.location = (0, -d / 2 - 0.015, h * 0.5)
    return root


def marketplace_screen(scr, title, price, cond="LIGHTLY USED", seller=None):
    """A generic second-hand listing (no real logo) on a laptop screen."""
    box((0.31, 0.001, 0.035), (0, -0.0022, 0.082), (0.2, 0.35, 0.75), scr, bevel=0)
    screen_label(scr, "MARKETPLACE", x=0, z=0.075, size=0.018, color=(1, 1, 1), emit=1.5)
    box((0.1, 0.001, 0.1), (-0.09, -0.0022, 0.0), (0.6, 0.65, 0.7), scr, bevel=0)
    mini_doll_photo(scr, (-0.09, -0.003, 0.0), s=0.42)
    screen_label(scr, title, x=0.06, z=0.03, size=0.016, color=(0.1, 0.1, 0.12), emit=0.6)
    screen_label(scr, price, x=0.06, z=0.0, size=0.03, color=(0.1, 0.55, 0.2), emit=0.8)
    screen_label(scr, "Condition: " + cond, x=0.06, z=-0.03, size=0.012, color=(0.3, 0.3, 0.32), emit=0.6)
    if seller:
        screen_label(scr, seller, x=0.06, z=-0.055, size=0.011, color=(0.5, 0.2, 0.2), emit=0.6)


def horror_bedroom(n):
    """Her bedroom seen from the hallway. Front wall y=-1.5 with a door hole x 0..0.9, door pivot at (0,-1.5).
    Corner chair at (-1.55, 2.3). Returns dict(door, spot, flash, hall)."""
    reset_scene(sky=(0.01, 0.01, 0.02), sky_strength=0.2, sun_energy=0.0)
    fl = box((12, 12, 0.1), (0, 0, -0.05), (0.35, 0.25, 0.2), bevel=0)
    fl.data.materials[0] = noise_mat((0.35, 0.25, 0.2), (0.28, 0.2, 0.16), scale=1.5)
    wall = (0.42, 0.36, 0.45)
    _wall("x", 3.0, (-2.5, 2.5), 2.8, color=wall)
    _wall("y", -2.5, (-1.5, 3.0), 2.8, color=wall)
    _wall("y", 2.5, (-1.5, 3.0), 2.8, color=wall)
    _wall("x", -1.5, (-2.5, 2.5), 2.8, hole=(0.0, 0.9, 0.0, 2.1), color=(0.78, 0.7, 0.6))
    _wall("y", -1.2, (-4.5, -1.5), 2.8, color=(0.78, 0.7, 0.6))                         # hallway walls
    _wall("y", 2.2, (-4.5, -1.5), 2.8, color=(0.78, 0.7, 0.6))
    box((12, 12, 0.1), (0, 0, 2.85), (0.2, 0.2, 0.22), bevel=0)
    door = empty("bdoor", (0.0, -1.5, 0))
    box((0.9, 0.05, 2.1), (0.45, 0, 1.05), (0.95, 0.95, 0.92), door, bevel=0.01)
    ball(0.035, (0.82, -0.05, 1.0), (0.85, 0.75, 0.3), door, metal=0.8)
    bed((1.3, 1.6, 0), blanket=(0.45, 0.12, 0.2))
    box((1.0, 0.05, 1.0), (0.3, 2.94, 1.7), (0.05, 0.07, 0.15), bevel=0, emit=0.4)       # window
    folding_chair((-1.55, 2.3, 0), rot_z=math.radians(35))
    hall = _glow_light("hall", (0.45, -2.9, 2.4), (1.0, 0.85, 0.65), 90, radius=0.5)
    spot = _spot("corner", (-1.2, 1.6, 2.7), 0, size_deg=40, soft=0.3, color=(0.75, 0.85, 1.0))
    sp = spot if hasattr(spot, "rotation_euler") else None
    if sp is not None:
        sp.rotation_euler = (math.radians(22), math.radians(12), 0)
    flash = _glow_light("lightning", (0.3, 3.4, 2.0), (0.8, 0.85, 1.0), 0, radius=1.0)
    fill = _glow_light("dim", (0.4, 0.5, 2.4), (0.45, 0.5, 0.8), 20, radius=1.0)
    del fill
    return dict(door=door, spot=spot, flash=flash, hall=hall)


def speed_dating_set():
    """Rows of little tables, a SPEED DATING banner, a bell. Your table at (0, 0.6). Returns nothing."""
    reset_scene(sky=(0.3, 0.25, 0.2), sky_strength=0.4, sun_energy=0.0)
    fl = box((12, 12, 0.1), (0, 0, -0.05), (0.45, 0.25, 0.18), bevel=0)
    fl.data.materials[0] = noise_mat((0.45, 0.25, 0.18), (0.38, 0.2, 0.14), scale=1.5)
    _wall("x", 3.2, (-5, 5), 3.0, color=(0.55, 0.2, 0.25))
    banner("SPEED DATING", (0, 3.05, 2.4), w=3.6, color=(0.95, 0.85, 0.4), text_color=(0.7, 0.1, 0.2))
    for x in (-2.4, 2.4):
        for y in (0.6, 2.0):
            cyl(0.3, 0.03, (x, y, 0.74), (0.95, 0.95, 0.92))
            cyl(0.04, 0.72, (x, y, 0.37), (0.2, 0.15, 0.12))
            for side in (-1, 1):
                mini_clone((x + side * 0.6, y, 0), rot_z=math.radians(-90 * side), s=0.95, seed=int(x * 10 + y),
                           shirt=random.Random(int(x * 7 + y * 3 + side)).choice(
                               [(0.3, 0.5, 0.8), (0.8, 0.3, 0.3), (0.3, 0.7, 0.4), (0.6, 0.4, 0.8)]))
    cyl(0.3, 0.03, (0, 0.6, 0.74), (0.95, 0.95, 0.92))
    cyl(0.04, 0.72, (0, 0.6, 0.37), (0.2, 0.15, 0.12))
    cyl(0.02, 0.18, (0, 0.6, 0.85), (0.98, 0.95, 0.85))
    f = ball(0.02, (0, 0.6, 0.97), (1.0, 0.7, 0.3), scale=(1, 1, 1.8))
    f.data.materials[0] = unique_emit_mat((1.0, 0.7, 0.3), 8.0, "sdflame")
    _glow_light("sd_main", (0, 0.0, 2.8), (1.0, 0.8, 0.6), 160, radius=1.5)
    _glow_light("sd_fill", (0, -3.0, 1.7), (1.0, 0.9, 0.85), 80, radius=1.5)
