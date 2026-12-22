"""Blender -> GeckoLib converter. Run:  blender -b --python tools/convert_character_assets.py -- ID [ID ...]
Reads CHARACTER_PRODUCTION (never writes there), writes geo / animation / texture files plus a fidelity record per character.

1. The character is rebuilt in memory with the production scripts while every block is recorded.
2. The result is compared with the meshes stored in the original .blend; any difference stops the conversion.
3. Straight blocks become identical cubes. Tapered prisms, which the format cannot hold, become 2-6 stacked cubes.
4. Actions are sampled from the .blend itself. Files are re-read with GeckoLib's own maths and compared with Blender.
Axes: Blender (x, y, z) -> file (x, z, y); GeckoLib mirrors x on load, which restores the handedness."""
import bpy, sys, os, json, math, zlib, struct, re, time, traceback
import numpy as np
from mathutils import Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.dirname(HERE); PACK = os.path.dirname(MOD)
CP = os.path.join(PACK, "CHARACTER_PRODUCTION"); RES = os.path.join(MOD, "src", "main", "resources", "assets", "empires")
sys.dont_write_bytecode = True                                          # keep the read-only source tree untouched
sys.path.insert(0, os.path.join(CP, "SHARED_ASSETS", "SCRIPTS"))
import voxelkit as vk
BASE_PALETTE = dict(vk.PAL)                                              # the emperor predates the factory's extra colour ramps
import factory
FULL_PALETTE = dict(vk.PAL)
from roster import BY
U, FPS = vk.U, 24
P = np.array([[-1, 0, 0], [0, 0, 1], [0, 1, 0]], float)                 # Blender axes -> GeckoLib runtime axes
SIDE = {"front": "north", "back": "south", "left": "west", "right": "east", "top": "up", "bottom": "down"}
rid = lambda i: i.lower().replace("-", "_"); bn = lambda b: b.replace(".", "_")
r4 = lambda v: [round(float(x), 4)+0.0 for x in v]

# ------------------------------------------------------------ recording the production build
REC, CTX = [], {"block": None}
_block, _quad, _done = vk.Part.block, vk.Part.quad, vk.Part.done
def rect(s, tex):
    u0, v0, u1, v1 = s.ch.atlas.add(tex); n = s.ch.atlas.n
    return [u0*n, (1-v0)*n, (u1-u0)*n, (v0-v1)*n]
def quad(s, tl, tr, br, bl, tex, nu=1, nv=1):
    if CTX["block"] is not None: CTX["block"]["uv"].append(rect(s, tex))
    else: s.rec.append({"quad": [list(map(float, q)) for q in (tl, tr, br, bl)], "uv": [rect(s, tex)], "M": np.array(s.M)})
    return _quad(s, tl, tr, br, bl, tex, nu, nv)
def block(s, x, y, z, paint, top=None, skip=()):
    if not hasattr(s, "rec"): s.rec = []
    CTX["block"] = {"x": x, "y": y, "z": z, "top": top or (x, y), "taper": bool(top), "faces": [f for f in vk.FACES if f not in skip], "uv": [], "M": np.array(s.M)}
    _block(s, x, y, z, paint, top, skip); s.rec.append(CTX["block"]); CTX["block"] = None; return s
def done(s):
    o = _done(s); REC.append({"name": o.name, "bone": s.bone, "blocks": s.rec, "mesh": mesh_data(o)}); return o
vk.Part.block, vk.Part.quad, vk.Part.done = block, quad, done
def mesh_data(o):
    me = o.data; co = np.empty(len(me.vertices)*3); me.vertices.foreach_get("co", co)
    uv = np.empty(len(me.loops)*2); me.uv_layers[0].data.foreach_get("uv", uv); li = np.empty(len(me.loops), int); me.loops.foreach_get("vertex_index", li)
    return np.c_[co.reshape(-1, 3)[li], uv.reshape(-1, 2)]
# Production scripts changed while the collection was being made. Files not rebuilt afterwards match the earlier revision,
# so both are tried; the comparison with the .blend decides which one is right.
REVISIONS = [(), (("(max(3.4, zlo+.6 if not under else 0), 12.6)", "(3.4, 12.6)"),)]
def body_of(revision):
    if not revision: return factory.body
    src = open(factory.__file__, encoding="utf8").read()
    for new, old in revision: assert src.count(new) == 1; src = src.replace(new, old)
    g = {"__file__": factory.__file__, "__name__": "factory_earlier"}; exec(compile(src, "factory_earlier.py", "exec"), g); return g["body"]
def rebuild(cid, out, revision=()):
    REC.clear(); s = BY[cid]; vk.PAL.clear(); vk.PAL.update(BASE_PALETTE if s.get("prebuilt") else FULL_PALETTE)
    if s.get("prebuilt"):                                               # the emperor has his own build script; stop before rig and save
        src = open(os.path.join(out, "scripts", "build.py"), encoding="utf8").read().split("# ================================================================ rig, actions, stage")[0]
        g = {"__file__": os.path.join(out, "scripts", "build.py"), "__name__": "emperor"}; exec(compile(src, "build.py", "exec"), g); return g["C"]
    s = dict(s); s.setdefault("_n", sum(map(ord, s["id"])) % 97); C = vk.Character(s["id"], out)
    for f in (factory.head, factory.headwear, body_of(revision), factory.collar, factory.beads, factory.extras): f(C, s)
    return C

# ------------------------------------------------------------ geometry
def euler(R):
    """R (runtime axes) = Rz Ry Rx -> file rotation in degrees."""
    ry = math.asin(max(-1, min(1, -R[2, 0]))); rx = math.atan2(R[2, 1], R[2, 2]); rz = math.atan2(R[1, 0], R[0, 0])
    return np.degrees([-rx, -ry, rz])
def rot(e):
    x, y, z = np.radians([-e[0], -e[1], e[2]]); c, s = math.cos, math.sin
    return np.array([[c(z), -s(z), 0], [s(z), c(z), 0], [0, 0, 1]]) @ np.array([[c(y), 0, s(y)], [0, 1, 0], [-s(y), 0, c(y)]]) @ np.array([[1, 0, 0], [0, c(x), -s(x)], [0, s(x), c(x)]])
def cube(x, y, z, faces, M):
    R, t = M[:3, :3], M[:3, 3]; q = R.T @ t
    c = {"origin": r4((x[0]+q[0], z[0]+q[2], y[0]+q[1])), "size": r4((x[1]-x[0], z[1]-z[0], y[1]-y[0]))}
    if np.abs(R-np.eye(3)).max() > 1e-6: c["pivot"] = [0, 0, 0]; c["rotation"] = r4(euler(P @ R @ P.T))
    c["uv"] = {SIDE[f]: {"uv": r4(v[:2]), "uv_size": r4(v[2:])} for f, v in faces.items()}; return c
def cubes(b, st):
    M = b["M"]
    if "quad" in b:                                                     # flat faces of the hollow hat rim -> one-sided flat cubes
        q = np.array(b["quad"]); lo, hi = q.min(0), q.max(0); n = np.cross(q[1]-q[0], q[3]-q[0]); ax = int(np.abs(n).argmax())
        f = {(0, 1): "left", (0, -1): "right", (1, 1): "back", (1, -1): "front", (2, 1): "top", (2, -1): "bottom"}[(ax, int(-np.sign(n[ax])))]
        if ax == 2:
            e = [np.linalg.norm(q[1]-q[0]), np.linalg.norm(q[2]-q[3])]
            if abs(e[0]-e[1]) > 1e-3 and hi[1]-lo[1] > hi[0]-lo[0]:     # mitred lip: shorten the two side strips so corners do not overlap
                lo[1], hi[1] = -min(e)/2, min(e)/2
            st["lip"] += int(abs(e[0]-e[1]) > 1e-3)
        st["flat"] += 1; return [cube((lo[0], hi[0]), (lo[1], hi[1]), (lo[2], hi[2]), {f: b["uv"][0]}, M)]
    x, y, z, (tx, ty) = b["x"], b["y"], b["z"], b["top"]; uv = dict(zip(b["faces"], b["uv"])); st["blocks"] += 1
    d = max(abs(tx[0]-x[0]), abs(tx[1]-x[1]), abs(ty[0]-y[0]), abs(ty[1]-y[1]))
    if d < 1e-6: return [cube(x, y, z, uv, M)]
    n = max(2, min(6, round(d/.22)+1)); st["tapered"] += 1; st["slices"] += n; out = []
    sec = [[a*(1-t)+c*t for a, c in zip((*x, *y), (*tx, *ty))] for t in np.linspace(0, 1, n)]
    for i, (x0, x1, y0, y1) in enumerate(sec):
        f = {}; v0, v1 = 1-(i+1)/n, 1-i/n                               # share of the side texture, from the top
        for k in ("front", "back", "left", "right"):
            if k in uv: u = uv[k]; f[k] = [u[0], u[1]+u[3]*v0, u[2], u[3]*(v1-v0)]
        grow = lambda a, c: c[0] < a[0]-1e-6 or c[1] > a[1]+1e-6 or c[2] < a[2]-1e-6 or c[3] > a[3]+1e-6
        ref = uv.get("front") or next(iter(uv.values()))
        if i == n-1:
            if "top" in uv: f["top"] = uv["top"]
        elif grow(sec[i+1], sec[i]): f["top"] = [ref[0], ref[1]+ref[3]*v0, ref[2], 1]          # ledge takes the colour of its edge
        if i == 0:
            if "bottom" in uv: f["bottom"] = uv["bottom"]
        elif grow(sec[i-1], sec[i]): f["bottom"] = [ref[0], ref[1]+ref[3]*v1-1, ref[2], 1]
        out.append(cube((x0, x1), (y0, y1), (z[0]+(z[1]-z[0])*i/n, z[0]+(z[1]-z[0])*(i+1)/n), f, M))
    st["max_step_u"] = max(st["max_step_u"], round(d/(n-1), 3)); return out
def runtime_vertices(c):
    """What GeckoLib builds from a cube, mapped back to Blender axes (u)."""
    o, s = np.array(c["origin"]), np.array(c["size"]); o = np.array([-(o[0]+s[0]), o[1], o[2]])
    v = np.array([[o[0]+s[0]*i, o[1]+s[1]*j, o[2]+s[2]*k] for i in (0, 1) for j in (0, 1) for k in (0, 1)])
    if "rotation" in c: v = v @ rot(c["rotation"]).T
    return v @ P                                                        # P is orthogonal: inverse = transpose

# ------------------------------------------------------------ files
def png(path, a):
    h, w = a.shape[:2]; raw = b"".join(b"\0"+a[j].tobytes() for j in range(h)); ch = lambda t, d: struct.pack(">I", len(d))+t+d+struct.pack(">I", zlib.crc32(t+d))
    open(path, "wb").write(b"\x89PNG\r\n\x1a\n"+ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))+ch(b"IDAT", zlib.compress(raw, 9))+ch(b"IEND", b""))
def reduce(t, v, tol):
    keep = {0, len(t)-1}; stack = [(0, len(t)-1)]
    while stack:
        a, b = stack.pop()
        if b-a < 2: continue
        w = (t[a+1:b]-t[a])/(t[b]-t[a]); e = np.abs(v[a]+(v[b]-v[a])*w[:, None]-v[a+1:b]).max(1); i = int(e.argmax())
        if e[i] > tol: i += a+1; keep.add(i); stack += [(a, i), (i, b)]
    return sorted(keep)
def animations(cid, st):
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE"); sc = bpy.context.scene; ad = arm.animation_data; out = {}; order = list(arm.data.bones); B = {b.name: np.array(b.matrix_local.to_3x3()) for b in order}; err = 0.0; info = {}
    for act in sorted(bpy.data.actions, key=lambda a: a.name):
        name = act.name.split(cid+"_", 1)[1].lower(); ad.action = act; ad.action_slot = act.slots[0]; f0, f1 = map(int, act.frame_range); fr = sorted(set(range(f0, f1+1, 2)) | {f1})
        t = np.array([(f-f0)/FPS for f in fr]); rots = {b.name: [] for b in order}; pos = {b.name: [] for b in order}; scl = {b.name: [] for b in order}; pose = []
        for f in fr:
            sc.frame_set(f); pose.append({b.name: np.array(arm.pose.bones[b.name].matrix @ b.matrix_local.inverted()) for b in order})
            for b in order:
                m = arm.pose.bones[b.name].matrix_basis; l, q, s = m.decompose(); R = B[b.name] @ np.array(q.to_matrix()) @ B[b.name].T
                rots[b.name].append(euler(P @ R @ P.T)); L = B[b.name] @ np.array(l)/U; pos[b.name].append([L[0], L[2], L[1]]); scl[b.name].append(list(s))
        bones = {}; fmt = lambda x: format(round(float(x), 4), "g")
        for b in order:
            e = {}
            for key, src, zero, tol, nd in (("rotation", rots, 0, .12, 2), ("position", pos, 0, .012, 3), ("scale", scl, 1, .002, 3)):
                v = np.array(src[b.name])
                if key == "rotation": v = np.degrees(np.unwrap(np.radians(v), axis=0))
                if np.abs(v-zero).max() < tol/2: continue
                k = [0] if np.abs(v-v[0]).max() < tol/2 else reduce(t, v, tol)
                e[key] = {fmt(t[i]): [round(float(x), nd)+0.0 for x in v[i]] for i in k}
            if e: bones[bn(b.name)] = e
        loop = name in ("idle", "walk", "ride"); out[name] = {**({"loop": True} if loop else {}), "animation_length": round(float(t[-1]), 4), "bones": bones}
        info[name] = {"seconds": round(float(t[-1]), 3), "loop": loop, "bones": len(bones), "keys": sum(len(c) for e in bones.values() for c in e.values())}
        # play the file back with GeckoLib's transform order and compare with the Blender pose
        for ti, want in zip(t, pose):
            W = {}
            for b in order:
                e = bones.get(bn(b.name), {}); val = lambda key, d: np.array([np.interp(ti, [float(x) for x in e[key]], [v[i] for v in e[key].values()]) for i in range(3)]) if key in e else np.array(d, float)
                R, p, s = rot(val("rotation", (0, 0, 0))), val("position", (0, 0, 0)), val("scale", (1, 1, 1)); h = P @ np.array(b.head_local)/U
                M = np.eye(4); M[:3, :3] = R*s; M[:3, 3] = h-M[:3, :3] @ h+np.array([-p[0], p[1], p[2]]); W[b.name] = (W[b.parent.name] if b.parent else np.eye(4)) @ M
                g = W[b.name]; w = want[b.name]
                if s.min() < .5: continue                               # hidden prop
                tip = P @ np.array(b.tail_local)/U; err = max(err, np.abs((g[:3, :3] @ tip+g[:3, 3])-P @ ((w[:3, :3] @ np.array(b.tail_local)+w[:3, 3])/U)).max())
    st["animation_max_error_u"] = round(float(err), 3); st["actions"] = info; return out, order
def differs(rec):
    """Compares the recorded build with the open .blend: objects, vertices, UVs and bones."""
    meshes = {o.name: o for o in bpy.data.objects if o.type == "MESH" and o.parent and o.parent.type == "ARMATURE"}
    if set(meshes) != {r["name"] for r in rec}: return f"objects differ from the .blend: {set(meshes) ^ {r['name'] for r in rec}}"
    for r in rec:
        a, b = r["mesh"], mesh_data(meshes[r["name"]])
        if a.shape != b.shape or np.abs(a-b).max() > 1e-4: return "mesh differs from the .blend: "+r["name"]
        if meshes[r["name"]].vertex_groups[0].name != r["bone"]: return "bone differs: "+r["name"]
def convert(cid):
    s = BY[cid]; src = os.path.join(CP, "CHARACTERS", s["cat"], cid); why = None
    for n_rev, revision in enumerate(REVISIONS):
        st = dict(blocks=0, tapered=0, slices=0, flat=0, lip=0, max_step_u=0.0, script_revision=n_rev); rebuild(cid, src, revision); rec = [dict(r) for r in REC]
        bpy.ops.wm.open_mainfile(filepath=os.path.join(src, cid+".blend")); why = differs(rec)
        if not why: break
    if why: raise RuntimeError(why)
    im = bpy.data.images.load(os.path.join(src, "textures", cid+"_atlas.png")); n = im.size[0]; px = np.empty(n*n*4, np.float32); im.pixels.foreach_get(px); tex = (px.reshape(n, n, 4)[::-1, :, :3]*255).round().astype(np.uint8)
    used = 0; by = {}; err = 0.0; lo, hi = [], []
    for r in rec:
        for b in r["blocks"]:
            cs = cubes(b, st); by.setdefault(r["bone"], []).extend(cs); used = max(used, max(u[1]+u[3] for u in b["uv"]))
            v = np.concatenate([runtime_vertices(c) for c in cs]); lo.append(v.min(0)); hi.append(v.max(0))
            if "quad" not in b:                                         # compare corners with the source block
                (x, y, z), (tx, ty), M = (b["x"], b["y"], b["z"]), b["top"], b["M"]; w = np.array([[X, Y, z[0], 1] for X in x for Y in y]+[[X, Y, z[1], 1] for X in tx for Y in ty]) @ M.T
                err = max(err, max(np.abs(v-q[:3]).max(1).min() for q in w))
    h = min(n, int(math.ceil((used+1)/16)*16)); tex = tex[:h]
    allv = np.concatenate([m["mesh"][:, :3] for m in rec])/U; st["corner_max_error_u"] = round(float(err), 4)
    st["bounds_error_u"] = round(float(max(np.abs(np.min(lo, 0)-allv.min(0)).max(), np.abs(np.max(hi, 0)-allv.max(0)).max())), 4); st["bounds_u"] = [r4(np.min(lo, 0)), r4(np.max(hi, 0))]
    anim, order = animations(cid, st); R = rid(cid)
    bones = [{"name": bn(b.name), **({"parent": bn(b.parent.name)} if b.parent else {}), "pivot": r4((b.head_local[0]/U, b.head_local[2]/U, b.head_local[1]/U)), **({"cubes": by[b.name]} if b.name in by else {})} for b in order]
    if set(by)-{b.name for b in order}: raise RuntimeError("cubes on unknown bones")
    ext = np.array(st["bounds_u"]); geo = {"format_version": "1.12.0", "minecraft:geometry": [{"description": {"identifier": "geometry.empires."+R, "texture_width": n, "texture_height": h, "visible_bounds_width": 4, "visible_bounds_height": 4, "visible_bounds_offset": [0, 1, 0]}, "bones": bones}]}
    dump = lambda p, d: open(os.path.join(RES, p), "w", encoding="utf8", newline="\n").write(json.dumps(d, separators=(",", ":"))+"\n")
    for d in ("geo", "animations", "textures/entity"): os.makedirs(os.path.join(RES, d), exist_ok=True)
    dump(f"geo/{R}.geo.json", geo); dump(f"animations/{R}.animation.json", {"format_version": "1.8.0", "animations": anim}); png(os.path.join(RES, "textures", "entity", R+".png"), tex)
    st.update(id=cid, resource=R, category=s["cat"], cubes=sum(map(len, by.values())), faces=sum(len(c["uv"]) for v in by.values() for c in v), bones=len(order), texture=[n, h], source_blend=f"CHARACTER_PRODUCTION/CHARACTERS/{s['cat']}/{cid}/{cid}.blend", converted=time.strftime("%Y-%m-%d %H:%M:%S"))
    os.makedirs(os.path.join(MOD, "QA", "conversion"), exist_ok=True); json.dump(st, open(os.path.join(MOD, "QA", "conversion", R+".json"), "w"), indent=1); return st
if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--")+1:]; ids = list(BY) if a == ["ALL"] else a
    for i in ids:
        t = time.time()
        try: st = convert(i); print("CONVERTED", i, {k: st[k] for k in ("cubes", "faces", "tapered", "texture", "corner_max_error_u", "bounds_error_u", "animation_max_error_u")}, round(time.time()-t, 1), "s", flush=True)
        except Exception: print("FAILED", i, traceback.format_exc()[-700:], flush=True)
