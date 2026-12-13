"""Ep 2 Scene 1, "Dre looks down" (about 4s, scene 16-20s): a close-up on Dre's face as Nia's call
lights the phone on his left thigh. His eyes and head drop to it after the first ring.
Run after build_ep02_sc1.py:
blender -b previs/ep02/ep02_sc1_previs.blend -P previs/ep02/build_ep02_lookdown.py"""
import bpy, os, math, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(bpy.data.filepath), "..", "tools")))
from swish_previs import *
sc = bpy.context.scene
head = bpy.data.objects["Dre17_head"]
skin = head.data.materials[0]
# a face marker so the gaze reads in grey-box: nose + brow line, parented to the head
nose = box("Dre17_nose", (0, 0.11, -0.01), (0.03, 0.05, 0.04), skin, head)
brow = box("Dre17_brow", (0, 0.1, 0.035), (0.13, 0.02, 0.015), mat("brow_dark", (0.01, 0.01, 0.01)), head)
# head pivot: tip down toward the phone on his left thigh (his left = -X)
head.rotation_mode = 'XYZ'
key(head, sec(16.0), rotation_euler=(0, 0, 0))
key(head, sec(16.6), rotation_euler=(0, 0, 0))                                   # first buzz
key(head, sec(17.4), rotation_euler=(math.radians(-28), 0, math.radians(12)))    # eyes/head drop to it
key(head, sec(20.0), rotation_euler=(math.radians(-30), 0, math.radians(12)))
# close-up from between the front seats, slightly low, 50mm, shallow focus
camD = camera("CAM_D_dre_looks_down", (0.28, 0.75, 1.1), (0.43, -0.13, 1.12), lens=35, dof_target=head, fstop=2.0)
sc.frame_start, sc.frame_end = sec(16), sec(20)
for m in list(sc.timeline_markers): sc.timeline_markers.remove(m)
m = sc.timeline_markers.new("D Dre looks down (scene 16-20s)", frame=sec(16)); m.camera = camD
sc.camera = camD
out = os.path.join(os.path.dirname(bpy.data.filepath), "ep02_lookdown_previs.blend")
bpy.ops.wm.save_as_mainfile(filepath=out); print("SAVED", out)
