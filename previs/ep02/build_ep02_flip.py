"""Ep 2 Scene 1, "The Flip" only (8s standalone = Scene 1 16-24s). Run after build_ep02_sc1.py:
blender -b previs/ep02/ep02_sc1_previs.blend -P previs/ep02/build_ep02_flip.py"""
import bpy, os
sc = bpy.context.scene
sc.frame_start, sc.frame_end = 16*24, 24*24
for m in list(sc.timeline_markers): sc.timeline_markers.remove(m)
cam = bpy.data.objects["CAM_B_insert_flip"]; sc.camera = cam
m = sc.timeline_markers.new("The Flip (standalone 0-8s = scene 16-24s)", frame=16*24); m.camera = cam
out = os.path.join(os.path.dirname(bpy.data.filepath), "ep02_flip_previs.blend")
bpy.ops.wm.save_as_mainfile(filepath=out); print("SAVED", out)
