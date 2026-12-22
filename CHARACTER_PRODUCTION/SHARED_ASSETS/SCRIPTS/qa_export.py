"""blender -b CHAR.blend --python qa_export.py -- CHAR_DIR : checks the saved file, exports GLB, re-imports it, writes qa.json."""
import bpy, sys, os, json, math
from mathutils import Vector

def check(D):
    D = os.path.abspath(D)
    U = 1.8/32; cid = os.path.basename(D); 
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE"); ms = [o for o in bpy.data.objects if o.type == "MESH" and o.parent == arm]
    need = {"root","pelvis","spine","chest","neck","head"} | {b+s for b in ("clavicle","upper_arm","forearm","hand","thigh","shin","foot","toe") for s in (".L",".R")}
    R = {"blender": bpy.app.version_string, "meshes": len(ms), "bones": len(arm.data.bones), "missing_bones": sorted(need-{b.name for b in arm.data.bones})}
    import numpy as np
    def bounds():
        """World bounds in u from the evaluated armature (every vertex is bound 100% to one bone)."""
        lo, hi = [], []; ab = arm.data.bones
        for o in ms:
            if o.name not in cache:
                a = np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get("co", a); cache[o.name] = np.c_[a.reshape(-1, 3), np.ones(len(a)//3)], o.vertex_groups[0].name
            v, n = cache[o.name]; M = np.array(arm.matrix_world @ arm.pose.bones[n].matrix @ ab[n].matrix_local.inverted() @ arm.matrix_world.inverted() @ o.matrix_world); p = v @ M.T
            lo.append(p[:, :3].min(0)); hi.append(p[:, :3].max(0))
        return [round(float(x)/U, 2) for x in np.min(lo, 0)], [round(float(x)/U, 2) for x in np.max(hi, 0)]
    cache = {}
    arm.animation_data.action = None
    for pb in arm.pose.bones: pb.rotation_quaternion = (1,0,0,0); pb.location = (0,0,0); pb.scale = (1,1,1)
    bpy.context.view_layer.update(); R["rest_bounds_u"] = bounds()
    R["faces"] = sum(len(o.data.polygons) for o in ms); R["tris"] = sum(len(p.vertices)-2 for o in ms for p in o.data.polygons)
    R["zero_area_faces"] = sum(p.area < 1e-9 for o in ms for p in o.data.polygons)
    R["bad_weights"] = sum(1 for o in ms for v in o.data.vertices if len(v.groups) != 1 or abs(v.groups[0].weight-1) > 1e-6)
    R["smooth_faces"] = sum(p.use_smooth for o in ms for p in o.data.polygons)
    R["default_names"] = [o.name for o in bpy.data.objects if o.name.startswith(("Cube", "Armature"))]
    R["missing_images"] = [i.name for i in bpy.data.images if i.source == "FILE" and not os.path.exists(bpy.path.abspath(i.filepath))]
    R["absolute_paths"] = [i.name for i in bpy.data.images if i.source == "FILE" and not i.filepath.startswith("//")]
    R["actions"] = {}
    for a in bpy.data.actions:
        arm.animation_data.action = a; arm.animation_data.action_slot = a.slots[0]; lo = []
        s, e = map(int, a.frame_range); pose = {}
        for f in sorted({s+round((e-s)*i/8) for i in range(9)}):
            bpy.context.scene.frame_set(f); lo.append(bounds()[0][2])
            pose[f] = [tuple(round(x, 4) for x in q) for pb in arm.pose.bones for q in pb.matrix_basis]
        R["actions"][a.name] = {"frames": [s, e], "loops": pose[s] == pose[e], "lowest_point_u": [min(lo), max(lo)]}
    arm.animation_data.action = None
    for pb in arm.pose.bones: pb.rotation_quaternion = (1,0,0,0); pb.location = (0,0,0); pb.scale = (1,1,1)
    bpy.ops.object.select_all(action="DESELECT")
    for o in ms+[arm]: o.select_set(True)
    g = os.path.join(D, "exports", cid+".glb"); n0 = sorted(o.name for o in ms); acts = sorted(R["actions"]); f0, t0 = R["rest_bounds_u"], R["tris"]
    bpy.ops.export_scene.gltf(filepath=g, export_format="GLB", use_selection=True, export_animation_mode="ACTIONS")
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=g)
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE"); ms = [o for o in bpy.data.objects if o.type == "MESH" and o.name in n0]
    if arm.animation_data: arm.animation_data.action = None
    for pb in arm.pose.bones: pb.rotation_quaternion = (1,0,0,0); pb.location = (0,0,0); pb.scale = (1,1,1)
    bpy.context.view_layer.update(); cache.clear(); b = bounds()
    R["glb"] = {"bytes": os.path.getsize(g), "meshes_match": sorted(o.name for o in ms) == n0, "max_bounds_error_u": max(abs(x-y) for p, q in zip(b, f0) for x, y in zip(p, q)),
                "tris_match": sum(len(p.vertices)-2 for o in ms for p in o.data.polygons) == t0, "actions": sorted(a.name for a in bpy.data.actions), "images": len([i for i in bpy.data.images if i.size[0]])}
    iss = R["issues"] = []
    for k in ("missing_bones", "zero_area_faces", "bad_weights", "smooth_faces", "default_names", "missing_images", "absolute_paths"):
        if R[k]: iss.append(k)
    for n, a in R["actions"].items():
        if not a["loops"]: iss.append(n+" does not loop")
        if a["lowest_point_u"][0] < -.35 or a["lowest_point_u"][1] > .35: iss.append(f"{n} ground contact {a['lowest_point_u']}")
    g_ = R["glb"]
    if not (g_["meshes_match"] and g_["tris_match"] and g_["max_bounds_error_u"] < .05 and len(g_["actions"]) == len(R["actions"]) and g_["images"] >= 1): iss.append("GLB round trip")
    json.dump(R, open(os.path.join(D, "qa.json"), "w"), indent=1)
    return R
if "qa_export.py" in " ".join(sys.argv): print("QA", json.dumps(check(sys.argv[sys.argv.index("--")+1]), indent=1))
