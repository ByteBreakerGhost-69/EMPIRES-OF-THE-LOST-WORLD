"""blender -b --python assets.py : shared companion assets required by the briefs (MISS-043 mount, MISS-018/027 artillery). Not characters."""
import sys, os, math; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import bpy, voxelkit, factory, produce_lib
from voxelkit import *
from factory import pl, X, cloth
OUT = os.path.abspath(os.path.join(H, "..", "PROPS"))
def save(C, d): 
    bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(d, C.id+".blend")); bpy.ops.file.make_paths_relative(); bpy.ops.wm.save_mainfile()
def folder(i):
    d = os.path.join(OUT, i); [os.makedirs(os.path.join(d, k), exist_ok=True) for k in ("textures", "exports", "renders")]; return d
def horse():
    B = [("root",None,(0,0,0),(0,0,3)),("body","root",(0,0,18),(0,-6,18)),("neck","body",(0,-8,21),(0,-12,28)),("head","neck",(0,-12,28),(0,-18,26)),("tail","body",(0,9.8,22),(0,12,14)),("socket_saddle","body",(0,.5,23),(0,.5,26))]
    legs = {"FL": (1,-7), "FR": (-1,-7), "BL": (1,7.2), "BR": (-1,7.2)}
    for n, (k, y) in legs.items(): B += [(f"leg.{n}","body",(k*2.9,y,14.5),(k*2.9,y,7.5)), (f"shin.{n}",f"leg.{n}",(k*2.9,y,7.5),(k*2.9,y,1.6)), (f"foot.{n}",f"shin.{n}",(k*2.9,y,1.6),(k*2.9,y-1.5,.5))]
    voxelkit.BONES[:] = B; d = folder("AST-MOUNT-HORSE"); C = Character("AST-MOUNT-HORSE", d); coat, mane = pl("RUST", 3, 4, .72), pl("BLACK", 4, 2, .75, .8); M = "01_CHARACTER_MODEL"
    C.part("BODY", "COAT", "body", M).block((-4.6,4.6), (-9.6,9.8), (13.2,22.6), coat).block((-4.2,4.2), (-10.4,-9.4), (14.2,22), coat).block((-4.2,4.2), (9.6,10.4), (15,22), coat).done()
    C.part("NECK", "COAT", "neck", M).turn(32, "X", (0,-8,20)).block((-2.4,2.4), (-10.6,-4.4), (17.5,31), coat, top=((-1.9,1.9),(-9.6,-5.2))).done()
    C.part("MANE", "HAIR", "neck", M).turn(32, "X", (0,-8,20)).block((-.8,.8), (-5.0,-3.6), (20,32.4), mane).done()
    def face(f, w, h):
        a = coat(f, w, h)
        if f == "top": a[:, w//2-3:w//2+3] = PAL["CREAM"]
        if f in ("left", "right"): x = round(w*(.72 if f == "left" else .28)); a[5:11, x-3:x+3] = PAL["EYE"]; a[6:8, x-1:x+1] = PAL["EYE_WHITE"]
        return a
    p = C.part("HEAD", "COAT", "head", M).turn(24, "X", (0,-14,31)); p.block((-2.3,2.3), (-19,-11.5), (28.4,33.6), face).block((-2.0,2.0), (-22.5,-18.9), (28.4,32.4), pl("BLACK", 5, 3, .72))
    for k in (-1,1): p.block(X(k,1.0,2.1), (-12.8,-11.8), (33.4,36), coat)
    p.block((-.8,.8), (-16,-12), (33.5,34.2), mane).done()
    p = C.part("BRIDLE", "LEATHER", "head", "03_ACCESSORIES").turn(24, "X", (0,-14,31)); L = pl("CRIMSON", 2, 2, .7); p.block((-2.5,2.5), (-19.6,-18.8), (28.2,33.8), L).block((-2.5,2.5), (-13.3,-12.7), (28.2,33.9), L)
    for k in (-1,1): p.block(X(k,2.3,2.55), (-19,-13), (30.6,31.2), L)
    p.done()
    t = C.part("TAIL", "HAIR", "tail", M).turn(14, "X", (0,10,22)); t.block((-1,1), (10,11.8), (12,22), mane).block((-.7,.7), (10.2,11.6), (8.5,12), mane).done()
    def blanket(f, w, h): a = cloth(w, h, "CRIMSON", 3); a[-3:] = PAL["GOLD"]; a[:, :3] = a[:, -3:] = PAL["GOLD"]; return a
    C.part("SADDLE_BLANKET", "CLOTH", "body", "02_CLOTHING").block((-4.95,4.95), (-3.6,5.2), (14.6,22.95), blanket).done()
    p = C.part("SADDLE", "LEATHER", "body", "02_CLOTHING"); S = pl("LEATHER", 3, 3, .7); p.block((-3.4,3.4), (-2.4,4), (22.9,23.8), S).block((-2.6,2.6), (-3,-1.9), (23.4,26), S).block((-3,3), (3.2,4.4), (23.4,25.6), S)
    for k in (-1,1): p.block(X(k,4.9,5.3), (-.5,.1), (11.6,20), S).block(X(k,4.7,6.1), (-1.2,.8), (11,11.6), pl("BRASS", 1))
    p.block((-4.9,4.9), (-6.6,-6), (17.6,18.6), pl("CRIMSON", 2)) .done()
    for n, (k, y) in legs.items():
        C.part("LEG_"+n, "COAT", "leg."+n, M).block(X(k,1.3,4.5), (y-2,y+2), (7.2,15), coat, top=(X(k,1.0,4.6),(y-2.6,y+2.4))).done()
        C.part("SHIN_"+n, "COAT", "shin."+n, M).block(X(k,1.5,4.2), (y-1.5,y+1.5), (1.4,7.6), pl("BLACK" if n[0] == "F" else "RUST", 6, 3, .72)).done()
        C.part("HOOF_"+n, "HOOF", "foot."+n, M).block(X(k,1.3,4.4), (y-2,y+1.7), (0,1.8), pl("DARKGREY", 2, 3, .7)).done()
    C.finish_materials(()); C.rig()
    def walk(t):
        k = {"neck": dict(rx=2*math.sin(2*t)), "tail": dict(rz=6*math.sin(t))}
        for n, o in (("FL",0),("BR",.2*math.pi),("FR",math.pi),("BL",1.2*math.pi)): q = math.sin(t+o); k["leg."+n] = dict(rx=-18*q); k["shin."+n] = dict(rx=16*max(0,-q)); k["foot."+n] = dict(rx=-6*max(0,q))
        return k
    C.action("WALK", {1+3*i: walk(2*math.pi*i/8) for i in range(9)}); C.action("IDLE", {1: {}, 31: {"neck": dict(rx=4), "tail": dict(rz=8)}, 61: {}})
    C.stage(2.75); save(C, d); return d
def cannon():
    voxelkit.BONES[:] = [("root",None,(0,0,0),(0,0,3)),("carriage","root",(0,0,5),(0,-3,5)),("barrel","carriage",(0,1,10),(0,-6,10)),("foot.wheels","carriage",(0,0,5),(0,-2,5))]
    d = folder("AST-CANNON"); C = Character("AST-CANNON", d); br, wd, ir = pl("BRASS", 2, 3, .68), pl("DARKWOOD", 3, 3, .7), pl("IRON", 4, 3, .7); M = "01_CHARACTER_MODEL"
    p = C.part("BARREL", "GOLD", "barrel", M).turn(-5, "X", (0,1,10)); p.block((-1.7,1.7), (-13,8), (8.6,12), br).block((-1.4,1.4), (-13,8), (8.2,12.4), br)
    for y0, y1, r in ((-14,-12.6,2.3),(-7,-6.2,2.1),(-1,-.2,2.2),(4.6,5.4,2.35),(7.4,8.6,2.4)): p.block((-r,r), (y0,y1), (10.3-r,10.3+r), br)
    p.block((-.9,.9), (-14.1,-14), (9.4,11.2), pl("BLACK", 1)).block((-.7,.7), (8.6,10), (9.6,11), br).block((-3.4,3.4), (-.2,1.2), (9.4,10.8), br).done()
    p = C.part("CARRIAGE", "WOOD", "carriage", M)
    for k in (-1,1): p.block(X(k,2.3,3.3), (-5,11), (5,9.2), wd).block(X(k,2.2,3.4), (-5.2,-4.4), (5,9.4), ir).block(X(k,2.2,3.4), (10.4,11.2), (4.8,9), ir)
    p.block((-2.4,2.4), (-4,10), (5,6.2), wd).block((-5.4,5.4), (-2.6,-1.6), (4.4,5.4), ir).block((-5.4,5.4), (6.6,7.6), (2.6,3.6), ir).done()
    p = C.part("WHEELS", "WOOD", "foot.wheels", M)
    for y, r in ((-2.1,4.9),(7.1,3.1)):
        for k in (-1,1):
            for a, b in ((1,.42),(.92,.62),(.76,.8),(.5,.94)): p.block(X(k,3.7,4.8), (y-r*a,y+r*a), (r-r*b,r+r*b), wd)
            p.block(X(k,4.7,5.1), (y-r*.3,y+r*.3), (r*.7,r*1.3), ir).block(X(k,4.75,4.95), (y-r*.85,y+r*.85), (r-.3,r+.3), pl("WOOD", 2)).block(X(k,4.75,4.95), (y-.3,y+.3), (r*.15,r*1.85), pl("WOOD", 2))
    p.done(); C.finish_materials(("GOLD",)); C.rig(); C.action("RECOIL", {1: {}, 4: {"root": dict(loc=(0,4,0)), "barrel": dict(rx=4)}, 24: {}}); C.stage(1.9); save(C, d); return d
for f, acts in ((horse, ["threequarter:WALK@7"]), (cannon, [])):
    d = f(); produce_lib.shoot(os.path.join(d, "renders"), ["front", "back", "left", "right", "threequarter"]+acts, res=(768, 768)); print("ASSET", d, flush=True)
    bpy.ops.wm.open_mainfile(filepath=os.path.join(d, os.path.basename(d)+".blend")); import qa_export; r = qa_export.check(d); r["issues"] = [x for x in r["issues"] if x != "missing_bones"]; import json; json.dump(r, open(os.path.join(d, "qa.json"), "w"), indent=1); print("ASSETQA", r["issues"], r["rest_bounds_u"], flush=True)
sys.stdout.flush(); os._exit(0)
