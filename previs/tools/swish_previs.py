"""Swish previs helpers for Blender 4.x (run headless: blender -b -P script.py).
Grey-box blocking only: stand-in figures, set blocks, 9:16 cameras with real lenses.
Not a look reference; framing, staging, eyelines, timing and camera moves only."""
import bpy, math
from mathutils import Vector

FPS = 24

def reset(fps=FPS, frames=720):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.fps = fps
    sc.frame_start, sc.frame_end = 0, frames - 1
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920   # 9:16
    sc.render.resolution_percentage = 50
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = 12
    sc.cycles.use_denoising = False
    sc.view_settings.view_transform = 'Standard'
    world = bpy.data.worlds.new("World"); sc.world = world
    world.use_nodes = True
    return sc

def mat(name, color, emit=0.0, rough=0.6, metal=0.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*color, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m

def box(name, loc, size, material=None, parent=None):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object; o.name = name
    o.scale = (size[0]/2, size[1]/2, size[2]/2)
    if material: o.data.materials.append(material)
    if parent: o.parent = parent
    return o

def cyl(name, loc, r, depth, material=None, rot=(0,0,0), parent=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=16)
    o = bpy.context.object; o.name = name
    if material: o.data.materials.append(material)
    if parent: o.parent = parent
    return o

def sphere(name, loc, r, material=None, parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=16, ring_count=8)
    o = bpy.context.object; o.name = name
    if material: o.data.materials.append(material)
    if parent: o.parent = parent
    return o

def empty(name, loc=(0,0,0), parent=None):
    o = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(o)
    o.location = loc
    if parent: o.parent = parent
    return o

def figure(name, loc, height=1.75, color=(0.5,0.5,0.5), seated=False, facing=0.0):
    """Simple mannequin. Origin at floor between the feet (standing) or seat level (seated).
    facing: radians around Z (0 = facing +Y)."""
    root = empty(name, loc); root.rotation_euler = (0, 0, facing)
    m = mat(name + "_mat", color, rough=0.8)
    skin = mat(name + "_skin", (color[0]*0.9, color[1]*0.8, color[2]*0.7), rough=0.7)
    s = height / 1.75
    if seated:
        box(name+"_torso", (0, 0, 0.32*s), (0.42*s, 0.24*s, 0.58*s), m, root)
        sphere(name+"_head", (0, 0.02*s, 0.74*s), 0.115*s, skin, root)
        box(name+"_thighL", (-0.11*s, 0.25*s, 0.06*s), (0.15*s, 0.48*s, 0.15*s), m, root)
        box(name+"_thighR", ( 0.11*s, 0.25*s, 0.06*s), (0.15*s, 0.48*s, 0.15*s), m, root)
        box(name+"_shinL", (-0.11*s, 0.47*s, -0.22*s), (0.12*s, 0.12*s, 0.46*s), m, root)
        box(name+"_shinR", ( 0.11*s, 0.47*s, -0.22*s), (0.12*s, 0.12*s, 0.46*s), m, root)
        box(name+"_armL", (-0.25*s, 0.12*s, 0.25*s), (0.1*s, 0.4*s, 0.1*s), m, root)
        box(name+"_armR", ( 0.25*s, 0.12*s, 0.25*s), (0.1*s, 0.4*s, 0.1*s), m, root)
    else:
        box(name+"_torso", (0, 0, 1.18*s), (0.4*s, 0.24*s, 0.6*s), m, root)
        sphere(name+"_head", (0, 0, 1.62*s), 0.115*s, skin, root)
        box(name+"_legL", (-0.1*s, 0, 0.45*s), (0.14*s, 0.14*s, 0.9*s), m, root)
        box(name+"_legR", ( 0.1*s, 0, 0.45*s), (0.14*s, 0.14*s, 0.9*s), m, root)
        box(name+"_armL", (-0.26*s, 0, 1.15*s), (0.1*s, 0.1*s, 0.6*s), m, root)
        box(name+"_armR", ( 0.26*s, 0, 1.15*s), (0.1*s, 0.1*s, 0.6*s), m, root)
    return root

def camera(name, loc, target, lens=35, dof_target=None, fstop=2.0):
    cd = bpy.data.cameras.new(name); cd.lens = lens
    cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24   # vertical 9:16 framing on a 24mm-tall gate
    o = bpy.data.objects.new(name, cd); bpy.context.collection.objects.link(o)
    o.location = loc
    tr = empty(name + "_aim", target)
    c = o.constraints.new('TRACK_TO'); c.target = tr
    c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
    if dof_target is not None:
        cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop
        cd.dof.focus_object = dof_target
    return o

def key(obj, frame, **props):
    for p, v in props.items():
        setattr(obj, p, v); obj.keyframe_insert(data_path=p, frame=frame)

def shot(cam_obj, start_frame, label):
    m = bpy.context.scene.timeline_markers.new(label, frame=start_frame)
    m.camera = cam_obj

def sec(s): return int(round(s * FPS))
