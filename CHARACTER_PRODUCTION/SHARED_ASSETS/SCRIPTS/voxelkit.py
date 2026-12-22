"""Shared builder for the Minecraft-style Qing NPC library (Blender 5.2 LTS).

Units: 1 u = 1 Minecraft model pixel. Body without hat is 32 u = 1.8 BU.
Axes: Z up, character faces -Y, character's left is +X, root at the ground between the feet.
Every surface is a block face painted at T texels per u into one nearest-filtered atlas.
"""
import bpy, bmesh, json, math, os
import numpy as np
from mathutils import Matrix, Vector

T = 6                      # texels per u, same on every character
U = 1.8 / 32               # Blender units per u
HERE = os.path.dirname(os.path.abspath(__file__))
PAL = {k: np.array([int(v[i:i+2], 16) for i in (1, 3, 5)], float)
       for k, v in json.load(open(os.path.join(HERE, "palette.json"))).items()}
def ramp(name, base, light=None, dark=None):
    """Register a cloth/metal colour with its light and dark tones (hex)."""
    b = np.array([int(base[i:i+2], 16) for i in (1, 3, 5)], float)
    PAL[name] = b; h = lambda v: np.array([int(v[i:i+2], 16) for i in (1, 3, 5)], float)
    PAL[name+"_LIGHT"] = h(light) if light else np.clip(b*1.1+14, 0, 255)
    PAL[name+"_DARK"] = h(dark) if dark else b*.74
COLLECTIONS = ["00_REFERENCE", "01_CHARACTER_MODEL", "02_CLOTHING", "03_ACCESSORIES", "04_RIG",
               "05_ANIMATION", "06_ENVIRONMENT", "07_CAMERAS_LIGHTS"]
FACES = ("front", "back", "left", "right", "top", "bottom")

# ---------------------------------------------------------------- pixel painting
def solid(w, h, c):
    a = np.empty((h, w, 3)); a[:] = PAL[c] if isinstance(c, str) else c
    return a

def blocky(w, h, base, light=None, dark=None, cell=3, seed=0, amount=.35):
    """Minecraft-like tone patches made of `cell`-texel squares."""
    r = np.random.default_rng(seed); a = solid(w, h, base)
    g = np.kron(r.random((h//cell+1, w//cell+1)), np.ones((cell, cell)))[:h, :w]
    if light: a[g > 1-amount/2] = PAL[light]
    if dark: a[g < amount/2] = PAL[dark]
    return a

def edge(a, k=.68, n=1):
    a = a.copy(); a[:n] *= k; a[-n:] *= k; a[n:-n, :n] *= k; a[n:-n, -n:] *= k
    return a

def load_png(path):
    im = bpy.data.images.load(path); w, h = im.size
    a = np.array(im.pixels[:]).reshape(h, w, 4)[::-1, :, :3]*255
    bpy.data.images.remove(im); return a.copy()

def stamp(a, m, x, y, skip=()):
    """Paste m on a at texel (x, y); texels coloured like a name in skip stay clear."""
    h, w = m.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x+w, a.shape[1]), min(y+h, a.shape[0])
    if x1 <= x0 or y1 <= y0: return a
    s = m[y0-y:y1-y, x0-x:x1-x]; k = np.ones(s.shape[:2], bool)
    for c in skip: k &= np.abs(s-PAL[c]).max(-1) > 3
    a[y0:y1, x0:x1][k] = s[k]; return a

def fit(m, w, h):
    """Centre-crop or edge-pad a motif to w x h, keeping texel size."""
    H, W = m.shape[:2]
    ix = np.clip(np.arange(w)+(W-w)//2, 0, W-1); iy = np.clip(np.arange(h)+(H-h)//2, 0, H-1)
    return m[iy][:, ix].copy()

class Atlas:
    def __init__(s, size=1024): s.n = size; s.px = np.zeros((size, size, 3)); s.x = s.y = 1; s.row = 0; s.seen = {}
    def add(s, a):
        key = (a.shape, a.tobytes())
        if key in s.seen: return s.seen[key]
        h, w = a.shape[:2]
        if s.x+w+1 > s.n: s.x = 1; s.y += s.row+2; s.row = 0
        if s.y+h+1 > s.n: raise RuntimeError("atlas full")
        p = np.pad(a, ((1, 1), (1, 1), (0, 0)), "edge")
        s.px[s.y-1:s.y+h+1, s.x-1:s.x+w+1] = p
        r = (s.x/s.n, 1-s.y/s.n, (s.x+w)/s.n, 1-(s.y+h)/s.n)   # u0, vTop, u1, vBottom
        s.x += w+2; s.row = max(s.row, h); s.seen[key] = r; return r
    def save(s, path, name):
        im = bpy.data.images.new(name, s.n, s.n, alpha=False)
        buf = np.ones((s.n, s.n, 4)); buf[..., :3] = np.clip(s.px, 0, 255)[::-1]/255
        im.pixels = buf.ravel().tolist(); im.filepath_raw = path; im.file_format = "PNG"; im.save()
        bpy.data.images.remove(im)
        im = bpy.data.images.load(path); im.name = name; return im

# ---------------------------------------------------------------- geometry
class Part:
    """One mesh object made of blocks, rigidly bound to one bone."""
    def __init__(s, ch, name, material, bone, coll="02_CLOTHING"):
        s.ch, s.name, s.mat, s.bone, s.coll = ch, name, material, bone, coll
        s.v, s.f, s.uv, s.M = [], [], [], Matrix()
    def quad(s, tl, tr, br, bl, tex, nu=1, nv=1):
        u0, v0, u1, v1 = s.ch.atlas.add(tex); b = len(s.v)
        tl, tr, br, bl = map(Vector, (tl, tr, br, bl))
        for j in range(nv+1):
            for i in range(nu+1):
                a, c = i/nu, j/nv
                s.v.append(s.M @ ((tl*(1-a)+tr*a)*(1-c)+(bl*(1-a)+br*a)*c))
        P = lambda i, j: b+j*(nu+1)+i
        t = lambda i, j: (u0+(u1-u0)*i/nu, v0+(v1-v0)*j/nv)
        for j in range(nv):
            for i in range(nu):
                q = [(i, j+1), (i+1, j+1), (i+1, j), (i, j)]
                s.f.append([P(*k) for k in q]); s.uv.append([t(*k) for k in q])
    def block(s, x, y, z, paint, top=None, skip=()):
        """Box over x, y, z ranges (u). `top` = (x range, y range) at the top makes a tapered prism."""
        (x0, x1), (y0, y1), (z0, z1) = x, y, z; (a0, a1), (b0, b1) = top or (x, y)
        c = {"front": ((a0,b0,z1),(a1,b0,z1),(x1,y0,z0),(x0,y0,z0)), "back": ((a1,b1,z1),(a0,b1,z1),(x0,y1,z0),(x1,y1,z0)),
             "left": ((a1,b0,z1),(a1,b1,z1),(x1,y1,z0),(x1,y0,z0)), "right": ((a0,b1,z1),(a0,b0,z1),(x0,y0,z0),(x0,y1,z0)),
             "top": ((a0,b1,z1),(a1,b1,z1),(a1,b0,z1),(a0,b0,z1)), "bottom": ((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0))}
        nz = max(3, round(z1-z0)) if top else 1; nx = 4 if top else 1
        W, D, H = max(x1-x0, a1-a0), max(y1-y0, b1-b0), z1-z0; px = lambda d: max(1, round(d*T))
        for f in FACES:
            if f in skip: continue
            w, h = (px(W), px(H)) if f in ("front", "back") else (px(D), px(H)) if f in ("left", "right") else (px(W), px(D))
            s.quad(*c[f], paint(f, w, h), nx, nx if f in ("top", "bottom") else nz)
        return s
    def turn(s, deg, axis, pivot):
        p = Matrix.Translation(Vector(pivot)); s.M = p @ Matrix.Rotation(math.radians(deg), 4, axis) @ p.inverted(); return s
    def done(s):
        me = bpy.data.meshes.new(f"{s.ch.id}_{s.name}")
        me.from_pydata([v*U for v in s.v], [], s.f)
        l = me.uv_layers.new(name="UVMap")
        for i, uv in enumerate(q for f in s.uv for q in f): l.data[i].uv = uv
        bm = bmesh.new(); bm.from_mesh(me)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new(me.name, me); bpy.data.collections[s.coll].objects.link(o)
        me.materials.append(s.ch.material(s.mat))
        o.vertex_groups.new(name=s.bone).add(range(len(me.vertices)), 1.0, "REPLACE")
        s.ch.objects.append(o); return o

# ---------------------------------------------------------------- character
BONES = [("root",None,(0,0,0),(0,0,3)),("pelvis","root",(0,0,12),(0,0,14)),("spine","pelvis",(0,0,14),(0,0,18)),
         ("chest","spine",(0,0,18),(0,0,23)),("neck","chest",(0,0,23),(0,0,24)),("head","neck",(0,0,24),(0,0,32)),
         ("socket_head","head",(0,0,32),(0,0,34)),("socket_back","chest",(0,3,20),(0,5,20)),("socket_waist","pelvis",(3,-3,13),(3,-5,13))]
for _s, _k in ((".L", 1), (".R", -1)):
    BONES += [("clavicle"+_s,"chest",(_k*1,0,23),(_k*5.5,0,23)),("upper_arm"+_s,"clavicle"+_s,(_k*6,0,22.5),(_k*6.1,0,18)),
              ("forearm"+_s,"upper_arm"+_s,(_k*6.1,0,18),(_k*6.2,0,12.3)),("hand"+_s,"forearm"+_s,(_k*6.2,0,12.3),(_k*6.2,0,10.4)),
              ("socket_hand"+_s,"hand"+_s,(_k*6.2,0,11),(_k*6.2,-2,11)),
              ("thigh"+_s,"pelvis",(_k*2.4,0,12),(_k*2.4,0,7)),("shin"+_s,"thigh"+_s,(_k*2.4,0,7),(_k*2.4,0,1.9)),
              ("foot"+_s,"shin"+_s,(_k*2.4,0,1.9),(_k*2.4,-1.9,.6)),("toe"+_s,"foot"+_s,(_k*2.4,-1.9,.6),(_k*2.4,-3,.6))]

class Character:
    def __init__(s, cid, out, seed=1):
        s.id, s.out, s.objects, s.atlas, s.mats = cid, out, [], Atlas(), {}
        bpy.ops.wm.read_factory_settings(use_empty=True)
        for c in COLLECTIONS: bpy.context.scene.collection.children.link(bpy.data.collections.new(c))
        s.image = None
    def part(s, *a, **k): return Part(s, *a, **k)
    def material(s, name):
        if name not in s.mats:
            m = bpy.data.materials.new("MAT_QING_"+name); m.use_nodes = True; s.mats[name] = m
        return s.mats[name]
    def finish_materials(s, metals=("GOLD",)):
        s.image = s.atlas.save(os.path.join(s.out, "textures", s.id+"_atlas.png"), s.id+"_atlas")
        for n, m in s.mats.items():
            nt = m.node_tree; b = next(x for x in nt.nodes if x.type == "BSDF_PRINCIPLED")
            t = nt.nodes.new("ShaderNodeTexImage"); t.image = s.image; t.interpolation = "Closest"; t.location = (-320, 300)
            nt.links.new(t.outputs[0], b.inputs["Base Color"])
            b.inputs["Roughness"].default_value = .5 if n in metals else .95
            b.inputs["Specular IOR Level"].default_value = .5 if n in metals else .15
    def rig(s, extra=()):
        ad = bpy.data.armatures.new(s.id+"_ARMATURE"); arm = bpy.data.objects.new(s.id+"_ARMATURE", ad)
        bpy.data.collections["04_RIG"].objects.link(arm); bpy.context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode="EDIT")
        for n, p, h, t in BONES+list(extra):
            b = ad.edit_bones.new(n); b.head = Vector(h)*U; b.tail = Vector(t)*U
            if p: b.parent = ad.edit_bones[p]
            b.use_deform = not n.startswith(("socket", "root"))
        bpy.ops.object.mode_set(mode="OBJECT"); ad.display_type = "STICK"; arm.show_in_front = True
        for pb in arm.pose.bones: pb.rotation_mode = "QUATERNION"
        for o in s.objects:
            o.parent = arm; m = o.modifiers.new("Armature", "ARMATURE"); m.object = arm
        s.arm = arm; return arm
    def pose(s, bone, rx=0, ry=0, rz=0, loc=None):
        """Rotate a bone about character axes (degrees, applied X, Y, Z); loc in u."""
        pb = s.arm.pose.bones[bone]; R = pb.bone.matrix_local.to_3x3()
        M = (Matrix.Rotation(math.radians(rz), 3, "Z") @ Matrix.Rotation(math.radians(ry), 3, "Y") @ Matrix.Rotation(math.radians(rx), 3, "X"))
        pb.rotation_quaternion = (R.inverted() @ M @ R).to_quaternion()
        pb.location = R.inverted() @ (Vector(loc)*U) if loc else (0, 0, 0)
    def rest(s):
        for pb in s.arm.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
    def plant(s, everything=False):
        """Move the root so the lowest boot corner (or, for kneeling poses, the lowest body corner) is on the ground."""
        bpy.context.view_layer.update(); lo = 9; s.vc = getattr(s, "vc", {})
        for o in s.objects:
            n = o.vertex_groups[0].name
            if n.startswith(("foot", "toe")) or (everything and not n.startswith("prop")):
                if o.name not in s.vc: s.vc[o.name] = np.array([(*q.co, 1) for q in o.data.vertices])
                M = np.array(s.arm.pose.bones[n].matrix @ s.arm.data.bones[n].matrix_local.inverted())
                lo = min(lo, float((s.vc[o.name] @ M[2]).min()))
        pb = s.arm.pose.bones["root"]
        pb.location = pb.location - pb.bone.matrix_local.to_3x3().inverted() @ Vector((0, 0, lo))
    def action(s, name, keys, everything=False, hide_props=False):
        """keys = {frame: {bone: kwargs for pose()}}; every bone is keyed on every frame."""
        s.rest(); ad = s.arm.animation_data or s.arm.animation_data_create()
        act = bpy.data.actions.new(f"ACT_{s.id}_{name}"); act.use_fake_user = True; ad.action = act
        used = [b.name for b in s.arm.data.bones if not b.name.startswith("socket")]   # key everything: no pose leaks between actions
        for fr, k in keys.items():
            s.rest()
            for b, kw in k.items(): s.pose(b, **kw)
            s.plant(everything)
            for b in used:
                if b.startswith("prop"):
                    s.arm.pose.bones[b].scale = (.001,)*3 if hide_props else (1,)*3
                    s.arm.pose.bones[b].keyframe_insert("scale", frame=fr)
                pb = s.arm.pose.bones[b]
                pb.keyframe_insert("rotation_quaternion", frame=fr); pb.keyframe_insert("location", frame=fr)
        act.use_frame_range = True; act.frame_start, act.frame_end = min(keys), max(keys)
        ad.action = None; s.rest(); return act
    def stage(s, height=2.3):
        sc = bpy.context.scene; col = bpy.data.collections["07_CAMERAS_LIGHTS"]
        c = Vector((0, 0, height/2-.08))
        for n, d, scale in (("front",(0,-1,0),1),("back",(0,1,0),1),("left",(1,0,0),1),("right",(-1,0,0),1),
                            ("threequarter",(.62,-1,.32),1.06),("threequarter_back",(-.62,1,.32),1.06),
                            ("head",(.62,-1,.25),.42),("head_back",(-.62,1,.5),.42)):
            cd = bpy.data.cameras.new("CAM_"+n); cd.type = "ORTHO"; cd.ortho_scale = height*scale
            o = bpy.data.objects.new(cd.name, cd); col.objects.link(o); d = Vector(d).normalized()
            t = Vector((0, 0, 1.72)) if n.startswith("head") else c
            o.location = t+d*6; o.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
        for n, d, e in (("KEY",(.7,-1,1.2),2.4),("FILL",(-1,-.7,.5),.9),("RIM",(-.4,1,1),1.6)):
            ld = bpy.data.lights.new("LIGHT_"+n, "SUN"); ld.energy = e; ld.angle = .25
            o = bpy.data.objects.new(ld.name, ld); col.objects.link(o)
            o.rotation_euler = (-Vector(d)).to_track_quat("-Z", "Y").to_euler()
        me = bpy.data.meshes.new("STUDIO_GROUND"); me.from_pydata([(-4,-4,0),(4,-4,0),(4,4,0),(-4,4,0)], [], [(0,1,2,3)])
        g = bpy.data.objects.new("STUDIO_GROUND", me); bpy.data.collections["06_ENVIRONMENT"].objects.link(g); g.is_shadow_catcher = True
        w = bpy.data.worlds.new("WORLD_PROJECT"); sc.world = w; w.use_nodes = True
        bg = next(x for x in w.node_tree.nodes if x.type == "BACKGROUND"); bg.inputs[0].default_value = (1,1,1,1); bg.inputs[1].default_value = .55
        sc.camera = bpy.data.objects["CAM_threequarter"]; sc.render.engine = "CYCLES"
        sc.cycles.samples = 32; sc.cycles.use_denoising = True; sc.render.film_transparent = True
        sc.view_settings.view_transform = "Standard"; sc.render.resolution_x, sc.render.resolution_y = 1024, 1536
        sc.unit_settings.system = "METRIC"
