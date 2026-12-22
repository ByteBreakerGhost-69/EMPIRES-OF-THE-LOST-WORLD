"""Fast EEVEE renders of a character or asset file."""
import bpy, os
def shoot(out, views, res=(512, 768), smp=16, zoom=1):
    sc = bpy.context.scene; sc.render.engine = "BLENDER_EEVEE"; sc.eevee.taa_render_samples = smp; sc.render.resolution_x, sc.render.resolution_y = res; sc.render.resolution_percentage = 100
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE"); ad = arm.animation_data
    for v in views:
        cam, _, act = v.partition(":"); sc.camera = bpy.data.objects["CAM_"+cam]; tag = cam; o0 = sc.camera.data.ortho_scale; sc.camera.data.ortho_scale = o0*zoom
        if act:
            n, _, f = act.partition("@"); ac = next(x for x in bpy.data.actions if x.name.endswith("_"+n)); ad.action = ac; ad.action_slot = ac.slots[0]; sc.frame_set(int(f)); tag = f"action_{n.lower()}"
        else:
            ad.action = None
            for p in arm.pose.bones: p.rotation_quaternion = (1, 0, 0, 0); p.location = (0, 0, 0); p.scale = (1, 1, 1)
        sc.render.filepath = os.path.join(out, tag+".png"); bpy.ops.render.render(write_still=True); sc.camera.data.ortho_scale = o0
