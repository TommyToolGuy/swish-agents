"""Ep 2 Scene 1 "The Back Seat" previs. Run: blender -b -P previs/ep02/build_ep02_sc1.py
World: the SUV faces +Y; the camera looks back toward -Y, so FRAME LEFT = +X (car's right / curb side,
Dre's side) and FRAME RIGHT = -X (across the street, where the low sun comes from).
The car stays put; the street slides toward -Y to read as driving."""
import bpy, sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(bpy.data.filepath or __file__), "..", "tools"))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "tools")))
from swish_previs import *

sc = reset(frames=sec(30))
OUT = os.path.abspath(os.path.dirname(__file__))

# ---------- sky, sun ----------
nt = sc.world.node_tree
nt.nodes["Background"].inputs[0].default_value = (0.85, 0.72, 0.68, 1)   # pale peach haze
nt.nodes["Background"].inputs[1].default_value = 1.4
sc.view_settings.exposure = 0.0
sc.cycles.samples = 24
sc.cycles.use_denoising = False
bpy.ops.object.light_add(type='SUN', location=(0, 0, 10))
sun = bpy.context.object; sun.name = "Sun_low_frameRight"
sun.data.energy = 3.5; sun.data.color = (1.0, 0.82, 0.62)
sun.rotation_euler = (math.radians(78), 0, math.radians(-90))           # low, from -X (frame right)

# ---------- SUV interior (static) ----------
leather = mat("leather_black", (0.02, 0.02, 0.02), rough=0.45)
trim = mat("trim_black", (0.01, 0.01, 0.012), rough=0.8)
tint = mat("glass_tint", (0.05, 0.06, 0.07), rough=0.05)
tint.blend_method = 'BLEND' if hasattr(tint, "blend_method") else None
b = tint.node_tree.nodes["Principled BSDF"]
b.inputs["Base Color"].default_value = (0.4, 0.42, 0.45, 1)
b.inputs["Transmission Weight"].default_value = 0.92; b.inputs["Alpha"].default_value = 1.0
car = empty("SUV")
box("rear_seat_cushion", (0, -0.15, 0.45), (1.45, 0.55, 0.14), leather, car)
box("rear_seat_back", (0, -0.45, 0.78), (1.45, 0.14, 0.56), leather, car)
box("floor", (0, 0.2, 0.05), (1.6, 2.6, 0.05), trim, car)
box("roof", (0, 0, 1.62), (1.7, 4.5, 0.05), trim, car)
box("side_R_lower", (0.85, 0, 0.55), (0.05, 4.5, 0.9), trim, car)      # curb side (frame left)
box("side_L_lower", (-0.85, 0, 0.55), (0.05, 4.5, 0.9), trim, car)     # street side (frame right)
box("pillar_R", (0.85, -0.5, 1.2), (0.06, 0.15, 0.5), trim, car)
box("pillar_L", (-0.85, -0.5, 1.2), (0.06, 0.15, 0.5), trim, car)
box("folded_3rd_row", (0, -1.2, 0.35), (1.45, 0.9, 0.08), leather, car)  # folded flat: clear view
box("rear_glass", (0, -1.9, 1.2), (1.4, 0.02, 0.75), tint, car)
box("side_glass_R", (0.86, -0.1, 1.15), (0.02, 1.6, 0.45), tint, car)
box("side_glass_L", (-0.86, -0.1, 1.15), (0.02, 1.6, 0.45), tint, car)
box("front_seat_R_back", (0.45, 0.85, 0.8), (0.5, 0.12, 0.75), leather, car)   # Victor's seat
box("front_seat_L_back", (-0.45, 0.85, 0.8), (0.5, 0.12, 0.75), leather, car)  # driver
box("center_console", (0, 0.75, 0.55), (0.22, 0.5, 0.25), trim, car)

fill = bpy.data.lights.new("cabin_fill", 'AREA'); fill.energy = 8; fill.size = 1.2; fill.color = (0.75, 0.8, 0.9)
fo = bpy.data.objects.new("cabin_fill", fill); bpy.context.collection.objects.link(fo); fo.location = (0, 0.6, 1.5)
# ---------- people ----------
dre = figure("Dre17", (0.45, -0.15, 0.52), height=1.8, color=(0.015, 0.015, 0.018), seated=True, facing=0)
nia = figure("Nia17", (0, -8.0, 0), height=1.65, color=(0.92, 0.92, 0.9), facing=math.radians(180))
# Nia's beats (car fixed, she recedes = car pulling away): sprint 0-11s, stop 11s, step to curb 12-15s
key(nia, sec(0), location=(0.0, -7.0, 0))
key(nia, sec(3), location=(0.3, -14.0, 0))
key(nia, sec(7), location=(0.5, -26.0, 0))
key(nia, sec(11), location=(0.6, -38.0, 0))
key(nia, sec(12), location=(0.6, -38.5, 0))
key(nia, sec(15), location=(4.2, -40.0, 0))      # behind the parked cars at the curb
key(nia, sec(16), location=(4.6, -40.0, -2.0))   # gone (hidden)

# Dre's left hand flat on his left knee (his left = -X side of his body)
# ---------- street (moves -Y to read as driving) ----------
street = empty("Street")
asphalt = mat("asphalt", (0.18, 0.17, 0.17), rough=0.9)
curb = mat("curb", (0.55, 0.53, 0.5))
yellow = mat("house_yellow", (0.92, 0.82, 0.45))
white = mat("house_white", (0.85, 0.84, 0.8))
car_m = mat("parked_car", (0.25, 0.27, 0.3), rough=0.3, metal=0.4)
palm = mat("palm", (0.25, 0.2, 0.15))
frond = mat("frond", (0.15, 0.3, 0.12))
pole = mat("pole", (0.3, 0.25, 0.2))
red = mat("bike_red", (0.7, 0.05, 0.05))
box("road", (0, -150, -0.05), (12, 400, 0.1), asphalt, street)
box("curb_R", (4.0, -150, 0.05), (0.3, 400, 0.15), curb, street)
box("curb_L", (-4.0, -150, 0.05), (0.3, 400, 0.15), curb, street)
for i, y in enumerate(range(-6, -300, -14)):
    house = box(f"house_R{i}", (11, y, 2.0), (8, 10, 4.0), yellow if i == 1 else white, street)
    box(f"house_L{i}", (-11, y - 7, 2.0), (8, 10, 4.0), white, street)
    cyl(f"palm_R{i}", (5.5, y - 3, 5.0), 0.18, 10, palm, parent=street)
    sphere(f"frond_R{i}", (5.5, y - 3, 10.2), 1.2, frond, street)
    cyl(f"pole_L{i}", (-5.0, y - 9, 4.5), 0.12, 9, pole, parent=street)
    if i % 2 == 0:
        box(f"parked_R{i}", (3.1, y - 5, 0.75), (1.9, 4.5, 1.5), car_m, street)
for j, y in enumerate(range(-3, -320, -7)):        # trees on the sunny side: their shadows sweep the cabin
    box(f"tree_L{j}", (-6.5, y, 3.0), (0.5, 0.5, 6.0), palm, street)
bike = box("red_bike", (3.4, -12, 0.35), (0.15, 1.7, 0.7), red, street)
# drive: the street slides +Y? No: the car drives +Y, so the world moves -Y relative to the car.
# Nia is keyed in car space above, so keep her separate from the street group.
key(street, sec(0), location=(0, 0, 0))
key(street, sec(30), location=(0, -0.0, 0))
for fc in street.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
# NOTE: the street moving away (-Y) at ~11 m/s (25 mph):
key(street, sec(30), location=(0, -330, 0))
for fc in street.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
# Ep 1 continuity: the yellow house, the hoop and the bike are where she started.
# For previs simplicity Nia is animated in car space; the receding street sells the motion.

# ---------- phone + hand (inserts) ----------
screen_on = mat("phone_screen_call", (0.45, 0.2, 0.55), emit=6.0)        # plum call screen
phone_back = mat("phone_back_matte", (0.01, 0.01, 0.01), rough=0.85)
gold = mat("watch_gold", (1.0, 0.75, 0.25), rough=0.2, metal=1.0)
skin_l = mat("hand_light", (0.85, 0.66, 0.55), rough=0.6)
charcoal = mat("charcoal_sleeve", (0.12, 0.12, 0.13), rough=0.9)
phone = empty("Phone", (0.34, 0.12, 0.665))   # LEFT thigh (inboard), screen up
box("phone_body", (0, 0, 0), (0.072, 0.14, 0.008), phone_back, phone)
box("phone_screen_front", (0, 0, 0.0045), (0.066, 0.118, 0.001), screen_on, phone)   # ONE screen, front only
bpy.ops.object.text_add(location=(0, 0.035, 0.006)); t = bpy.context.object
t.data.body = "Nia"; t.data.size = 0.014; t.data.align_x = 'CENTER'; t.parent = phone
t.data.materials.append(mat("ui_white", (1, 1, 1), emit=4))
sphere("btn_decline", (-0.02, -0.04, 0.0055), 0.007, mat("ui_red", (0.9, 0.1, 0.1), emit=3), phone)
sphere("btn_accept", (0.02, -0.04, 0.0055), 0.007, mat("ui_green", (0.1, 0.8, 0.2), emit=3), phone)
glow = bpy.data.lights.new("phone_glow", 'AREA'); glow.energy = 0.0; glow.color = (0.85, 0.85, 1.0); glow.size = 0.1
glow_o = bpy.data.objects.new("phone_glow", glow); bpy.context.collection.objects.link(glow_o)
glow_o.parent = phone; glow_o.location = (0, 0, 0.02)
for t_, e_ in [(16.3, 0.0), (16.5, 6.0), (27.8, 6.0), (28.0, 0.0), (29.6, 0.0), (29.8, 6.0)]:  # rings, rings out under his fingers, relights
    key(glow, sec(t_), energy=e_)
# screen dark before the call
s_in = screen_on.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
s_in.default_value = 0.0; s_in.keyframe_insert("default_value", frame=sec(16.0))
s_in.default_value = 6.0; s_in.keyframe_insert("default_value", frame=sec(16.5))
s_in.default_value = 6.0; s_in.keyframe_insert("default_value", frame=sec(27.8))
s_in.default_value = 0.0; s_in.keyframe_insert("default_value", frame=sec(28.0))
s_in.default_value = 0.0; s_in.keyframe_insert("default_value", frame=sec(29.6))
s_in.default_value = 6.0; s_in.keyframe_insert("default_value", frame=sec(29.8))
# RESCRIPT (Will, Dec 13): phone screen up on Dre's LEFT thigh. 19s he picks it up with both hands to answer;
# 22s the man's hand pushes Dre's hands and the phone back down and holds; 26.5s it lets go. Never flipped.
dskin = mat("Dre17_hand", (0.045, 0.028, 0.02), rough=0.6)
handL = box("Dre17_handL", (0.30, 0.3, 0.67), (0.08, 0.15, 0.03), dskin)
handR = box("Dre17_handR", (0.58, 0.3, 0.67), (0.08, 0.15, 0.03), dskin)
for o, rest, grab, up in [(handL, (0.30, 0.3, 0.67), (0.29, 0.12, 0.68), (0.29, 0.14, 0.79)),
                          (handR, (0.58, 0.3, 0.67), (0.40, 0.12, 0.68), (0.40, 0.14, 0.79))]:
    key(o, sec(19.0), location=rest)
    key(o, sec(19.8), location=grab)        # hands to the phone
    key(o, sec(21.0), location=up)          # lifted, thumb toward Accept
    key(o, sec(22.2), location=up)
    key(o, sec(23.0), location=(grab[0], grab[1], 0.685))   # pushed back down onto the thigh, and they stay
    key(o, sec(30.0), location=(grab[0], grab[1], 0.685))
key(phone, sec(19.8), location=(0.34, 0.12, 0.665))
key(phone, sec(21.0), location=(0.34, 0.14, 0.775))
key(phone, sec(22.2), location=(0.34, 0.14, 0.775))
key(phone, sec(23.0), location=(0.34, 0.12, 0.665))
key(phone, sec(30.0), location=(0.34, 0.12, 0.665))
# the man's hand: from the front passenger seat (frame left), over the console, lands on top of Dre's hands
arm = empty("VictorHand", (1.15, 0.85, 0.85)); arm.rotation_euler = (0, 0, math.radians(-40))
cyl("forearm", (0, -0.15, 0), 0.04, 0.3, charcoal, rot=(math.radians(90), 0, 0), parent=arm)
cyl("cuff", (0, -0.3, 0), 0.042, 0.02, mat("cuff_black", (0.02, 0.02, 0.02)), rot=(math.radians(90), 0, 0), parent=arm)
cyl("watch", (0, -0.33, 0), 0.045, 0.025, gold, rot=(math.radians(90), 0, 0), parent=arm)
box("hand", (0, -0.42, 0), (0.1, 0.15, 0.03), skin_l, arm)
key(arm, sec(21.3), location=(1.2, 0.9, 0.88))
key(arm, sec(22.2), location=(0.62, 0.42, 0.83))   # arrives above Dre's raised hands
key(arm, sec(23.0), location=(0.62, 0.42, 0.72))   # presses them down
key(arm, sec(26.4), location=(0.62, 0.42, 0.72))   # holds through the line
key(arm, sec(27.2), location=(1.2, 0.9, 0.88))     # lets go, out of frame
# ---------- cameras ----------
# A: hero oner 0-16s, low between the front seats at headrest height, looking straight back
focus = empty("focus_target", (0, -8, 1.2))
key(focus, sec(0), location=(0, -7.0, 1.2))
key(focus, sec(3), location=(0.3, -14.0, 1.2))
key(focus, sec(5), location=(0.45, -0.1, 1.27))        # rack to Dre's face 3-7s
camA = camera("CAM_A_hero_oner", (0.15, 0.85, 1.27), (0.15, -30, 0.2), lens=16, dof_target=focus, fstop=2.0)
key(camA, sec(0), location=(0.15, 0.85, 1.27))
key(camA, sec(16), location=(0.15, 0.78, 1.27))       # faint push-in
# B: insert 16-24s, low on Dre's lap
camB = camera("CAM_B_insert_flip", (0.38, 0.55, 1.05), (0.36, 0.1, 0.64), lens=20, dof_target=phone, fstop=5.6)
# C: seat-height 24-30s, phone face down on the middle cushion, Dre's hand on his knee
camC = camera("CAM_C_seat_height", (0.2, 0.75, 0.78), (0.2, 0.05, 0.55), lens=24, dof_target=phone, fstop=5.6)
shot(camA, sec(0), "A 0-16s oner")
shot(camB, sec(16), "B 16-24s the flip")
shot(camC, sec(24), "C 24-30s face down")
sc.camera = camA

for o in bpy.data.objects:
    if o.type == 'LIGHT': o.visible_camera = False
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "ep02_sc1_previs.blend"))
print("SAVED", os.path.join(OUT, "ep02_sc1_previs.blend"))
