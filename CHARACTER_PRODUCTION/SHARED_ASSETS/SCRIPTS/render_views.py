"""blender -b CHAR.blend --python render_views.py -- OUT_DIR SCALE% SAMPLES VIEW[:ACTION@FRAME] ...   (transparent PNGs)"""
import bpy, sys, os
a = sys.argv[sys.argv.index("--")+1:]; out = os.path.abspath(a[0]); sc = bpy.context.scene
sc.render.resolution_percentage = int(a[1]); sc.cycles.samples = int(a[2])
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE"); ad = arm.animation_data
for v in a[3:]:
    cam, _, act = v.partition(":"); sc.camera = bpy.data.objects["CAM_"+cam]; tag = cam
    if act:
        n, _, f = act.partition("@"); ac = next(x for x in bpy.data.actions if x.name.endswith("_"+n))
        ad.action = ac; ad.action_slot = ac.slots[0]; sc.frame_set(int(f)); tag = f"action_{n.lower()}_{f}" + ("" if cam == "threequarter" else "_"+cam)
    else: ad.action = None; [setattr(p, "rotation_quaternion", (1,0,0,0)) or setattr(p, "location", (0,0,0)) for p in arm.pose.bones]
    sc.render.filepath = os.path.join(out, tag+".png"); bpy.ops.render.render(write_still=True)
