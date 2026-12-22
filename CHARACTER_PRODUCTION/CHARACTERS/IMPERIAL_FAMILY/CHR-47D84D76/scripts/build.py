"""Emperor Qianlong (CHR-47D84D76), Minecraft-style, from reference SOURCE_013.
Run: blender -b --python CHARACTER_PRODUCTION/CHARACTERS/IMPERIAL_FAMILY/CHR-47D84D76/scripts/build.py
"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
sys.path.insert(0, os.path.abspath(os.path.join(OUT, "..", "..", "..", "SHARED_ASSETS", "SCRIPTS")))
import bpy, numpy as np
from voxelkit import *
from mathutils import Matrix

C = Character("CHR-47D84D76", OUT)
M = {n: load_png(os.path.join(OUT, "textures", "motifs", n+".png")) for n in ("skirt", "chest", "back", "sleeve", "skirtside")}
CLOTH = ("GOLD_CLOTH", "GOLD_CLOTH_LIGHT", "GOLD_CLOTH_DARK")
plain = lambda c, l=None, d=None, seed=0, cell=3, k=.72: (lambda f, w, h: edge(blocky(w, h, c, l, d, cell, seed+len(f)), k))
cloth = lambda f, w, h, seed=0: edge(blocky(w, h, "GOLD_CLOTH_LIGHT", "GOLD_CLOTH_LIGHT", "GOLD_CLOTH", 4, seed+len(f), .5), .6)
gold = plain("GOLD", "GOLD_LIGHT", "GOLD_DARK", 3, 2, .62)
red = plain("RED", "RED_LIGHT", "RED_DARK", 5, 4, .62)
hair = plain("HAIR", "HAIR_LIGHT", None, 2, 3, .8)
skin = plain("SKIN", "SKIN_LIGHT", "SKIN_DARK", 8, 6, .8)
navy = plain("NAVY", "NAVY_LIGHT", None, 4, 3, .7)

# ================================================================ head
def head_tex(f, w, h):
    a = blocky(w, h, "SKIN", "SKIN_LIGHT", None, 6, 11+len(f), .5)
    if f in ("front",):
        def r(x0, x1, z0, z1, c):                       # x from face centre, z from chin, in u
            a[round((8-z1)*T):round((8-z0)*T), round((x0+4)*T):round((x1+4)*T)] = PAL[c]
        r(-1, 1, 2, 3, "SKIN_LIGHT"); r(-.5, .5, 2, 2.5, "SKIN_DARK")
        r(-4, -3.5, 0, 1, "SKIN_DARK"); r(3.5, 4, 1, 2, "SKIN_DARK")
        for k in (-1, 1):
            r(*sorted((k*3, k*1)), 3.85, 4.6, "HAIR")               # brow
            r(*sorted((k*3, k*2)), 3, 3.85, "EYE_WHITE"); r(*sorted((k*2, k*1)), 3, 3.85, "EYE")
            r(*sorted((k*4, k*3.5)), 4.4, 8, "HAIR")
        r(-4, 4, 5.2, 8, "SKIN_DARK")
    elif f in ("left", "right"):
        for i in range(w):
            yf = (i+.5)/T; yf = yf if f == "left" else 8-yf          # distance behind the face
            for j in range(h):
                z = 8-(j+.5)/T; q = math.floor(yf*2)/2
                hr = (yf > 1.7 and z > 4.3) or (2.3 < yf < 3.2 and z > 3) or (yf > 4.6 and z > 2.9-(q-4.5)*.62)
                if hr: a[j, i] = PAL["HAIR_LIGHT" if (i//3*7+j//3*5) % 6 == 0 else "HAIR"]
        x = slice(round(3.7*T), round(4.3*T)) if f == "left" else slice(round(3.7*T), round(4.3*T))
        a[round(5.6*T):round(6.1*T), x] = PAL["SKIN_DARK"]           # ear shade
    elif f == "back":
        for i in range(w):
            q = math.floor(abs((i+.5)/T-4)*2)/2
            for j in range(h):
                if 8-(j+.5)/T > max(0, .2+(q-1)*.5): a[j, i] = PAL["HAIR_LIGHT" if (i//3*7+j//3*5) % 6 == 0 else "HAIR"]
    elif f == "top": a[:] = PAL["HAIR"]
    return edge(a, .85)
C.part("HEAD", "SKIN", "head", "01_CHARACTER_MODEL").block((-4, 4), (-4, 4), (24, 32), head_tex).done()

p = C.part("FACIAL_HAIR", "HAIR", "head", "01_CHARACTER_MODEL")
p.block((-1.33, 1.33), (-4.25, -3.9), (25.5, 26.1), hair)
for k in (-1, 1): p.block(tuple(sorted((k*1.9, k*1.33))), (-4.25, -3.9), (24, 25.6), hair)
p.block((-1, 1), (-4.5, -3.9), (23.2, 24.75), hair).block((-1.33, 1.33), (-4.45, -3.9), (23.3, 24.2), hair).block((-.7, .7), (-4.4, -3.8), (22.6, 23.3), hair)
p.done()

# ---- queue: plaited blocks, red tie, tassel end
def plait(f, w, h):
    a = solid(w, h, "HAIR")
    for j in range(h):
        for i in range(w):
            if (i//2+j//2) % 2: a[j, i] = PAL["HAIR_LIGHT"]
    return edge(a, .7)
zs = [26.6, 24.9, 23.3, 21.7, 20.1, 18.5, 16.9]
for n, seg in enumerate((zs[:3], zs[2:5], zs[4:])):
    p = C.part(f"QUEUE_{n+1}", "HAIR", f"queue.{n+1}", "01_CHARACTER_MODEL")
    for i in range(len(seg)-1):
        m = zs.index(seg[i]); d = .12*(m % 2); yb = 3.95 if m < 1 else 3.55
        p.block((-.9+d, .9-d), (yb, yb+1.3-d), (seg[i+1], seg[i]), plait)
    if n == 2:
        p.block((-.6, .6), (3.75, 4.75), (16.35, 16.95), red)
        p.block((-.9, .9), (3.55, 4.95), (13.9, 16.4), hair).block((-.55, .55), (3.85, 4.65), (12.9, 13.95), hair)
    p.done()

# ================================================================ court hat (all blocks share the reference's back tilt)
PIV = (0, 0, 30)
def hat(name, mat): p = C.part(name, mat, "head", "03_ACCESSORIES").turn(-8, "X", PIV); p.M = Matrix.Translation((0, 0, .4)) @ p.M; return p
hat("HAT_BRIM", "GOLD").block((-5.7, 5.7), (-5.7, 5.7), (28.6, 30.0), lambda f, w, h: edge(solid(w, h, "GOLD_DARK"), .8) if f == "bottom" else gold(f, w, h), top=((-4.7, 4.7), (-4.7, 4.7))).done()
def crown_tex(f, w, h):
    a = blocky(w, h, "RED", "RED_LIGHT", "RED_DARK", 6, 21+len(f), .3); a[-3:] = PAL["RED_DARK"]; return edge(a, .62)
p = hat("HAT_CROWN", "RED")
p.block((-4.8, 4.8), (-4.8, 4.8), (30.0, 32.5), crown_tex, top=((-5.55, 5.55), (-5.55, 5.55)), skip=("top",))
o, i, zt, zf = 5.55, 4.85, 32.5, 31.6
rim = lambda n: edge(solid(round(n*T), round(.7*T), "RED_LIGHT"), .7); inn = lambda: solid(round(2*i*T), round(.9*T), "RED_DARK")
c4 = lambda r, z: [(-r, -r, z), (r, -r, z), (r, r, z), (-r, r, z)]
for k in range(4):                                                   # hollow rim: flat lip, inner wall
    a, b = c4(o, zt)[k], c4(o, zt)[(k+1) % 4]; a2, b2 = c4(i, zt)[k], c4(i, zt)[(k+1) % 4]; a3, b3 = c4(i, zf)[k], c4(i, zf)[(k+1) % 4]
    p.quad(a2, b2, b, a, rim(2*o), 4); p.quad(b2, a2, a3, b3, inn(), 4)
q = c4(i, zf); p.quad(q[3], q[2], q[1], q[0], solid(round(2*i*T), round(2*i*T), "RED_DARK"), 4, 4); p.done()
def fringe(f, w, h):
    a = solid(w, h, "RED"); r = np.random.default_rng(w*7+h+len(f))
    if f in ("top", "bottom"):
        for j in range(h):
            for i_ in range(w):
                ang = math.atan2(j-h/2+.5, i_-w/2+.5); a[j, i_] = PAL[("RED", "RED", "RED_LIGHT", "RED", "RED_DARK")[int((ang+math.pi)*14/math.pi) % 5]]
        return a
    for i_ in range(0, w, 2): a[:, i_:i_+2] = PAL[r.choice(["RED", "RED_LIGHT", "RED", "RED_DARK"])]
    a[-1] *= .75; return a
p = hat("HAT_DOME", "RED")
for r, z0, z1 in ((4.35, 31.6, 32.7), (3.95, 32.7, 33.2), (3.4, 33.2, 33.7), (2.7, 33.7, 34.15), (1.9, 34.15, 34.45)):
    p.block((-r, r), (-r, r), (z0, z1), fringe)
p.done()
p = hat("HAT_FINIAL", "GOLD")
for r, z0, z1 in ((1.1, 34.4, 34.9), (.8, 34.9, 36.2), (.5, 36.2, 37.3)): p.block((-r, r), (-r, r), (z0, z1), gold)
p.done()
def plaque(f, w, h):
    a = gold(f, w, h)
    if f == "front":
        a[2:-2, 2:-2] = PAL["GOLD_LIGHT"]; a[3:-3, 3:-3] = PAL["GOLD"]; c = w//2
        for j in (4, 7, 10): a[j:j+2, c-1:c+1] = PAL["EYE_WHITE"] if j == 7 else PAL["GOLD_LIGHT"]
    return a
hat("HAT_PLAQUE", "GOLD").block((-1.17, 1.17), (-5.3, -4.7), (29.9, 32.4), plaque, top=((-1.17, 1.17), (-6.05, -5.4))).block((-.67, .67), (-6.05, -5.45), (32.4, 32.9), gold).done()
p = hat("HAT_CHAIN", "GOLD")
for y, z in ((1.35, 34.75), (2.0, 34.6), (2.65, 34.25), (3.3, 33.85), (3.9, 33.4), (4.5, 33.05), (5.1, 32.75), (5.65, 32.45)): p.block((-.28, .28), (y-.3, y+.3), (z-.28, z+.28), gold)
p.done()
# ---- peacock feather: rows of stepped blocks, eye raised on the outer face
def vane(f, w, h):
    a = solid(w, h, "FEATHER")
    for j in range(h):
        for i_ in range(w):
            s_ = (j+abs(i_-w//2)) % 4; a[j, i_] = PAL["FEATHER_LIGHT" if s_ == 0 else "FEATHER_DARK" if s_ == 2 else "FEATHER"]
    if f in ("front", "back"): a[:, w//2-1:w//2+1] = PAL["FEATHER_LIGHT"]
    return a
FP = (0, 5.55, 32.2)
p = C.part("HAT_FEATHER", "FEATHER", "feather", "03_ACCESSORIES").turn(24, "X", FP); z = 32.3
for r in (.35, .7, 1.0, .75, 1.15, .9, 1.25, 1.05, 1.35, 1.35, 1.35, 1.15, .85, .5):
    p.block((-r, r), (5.6, 5.95), (z-.46, z), vane); z -= .46
def col(c): return lambda f, w, h: solid(w, h, c)
p.block((-.7, .7), (5.95, 6.05), (27.0, 28.5), col("FEATHER_EYE")).block((-.45, .45), (6.05, 6.13), (27.25, 28.25), col("FEATHER_BLUE")).block((-.22, .22), (6.13, 6.2), (27.5, 28.0), col("FEATHER_CORE")).done()

# ================================================================ robe torso
def chest_motif():
    m = M["chest"].copy(); m[:, 14:] = m[:, :14][:, ::-1]                # frontal dragon made symmetrical
    for x, y in ((0, 0), (0, 31)):                                      # sheet outlines caught in the corners
        pass
    k = np.abs(m-PAL["DRAGON_DARK"]).max(-1) < 3; m[k] = PAL["GOLD_CLOTH_DARK"]; return m
def torso_tex(f, w, h):
    a = cloth(f, w, h, 30)
    if f == "front":
        m = chest_motif(); stamp(a, m, (w-28)//2, 20, ("GOLD_CLOTH_LIGHT", "GOLD_CLOTH"))
    if f == "back":
        b = M["back"].copy(); b[:, 18:32] = PAL["GOLD_CLOTH_LIGHT"]; b[:3] = b[-2:] = PAL["GOLD_CLOTH_LIGHT"]; b[:, :7] = b[:, -7:] = PAL["GOLD_CLOTH_LIGHT"]
        stamp(a, b, (w-50)//2, 22, ("GOLD_CLOTH_LIGHT",))
    return a
C.part("ROBE_TORSO", "ROBE", "chest").block((-4.35, 4.35), (-2.65, 2.65), (18, 24), lambda f, w, h: torso_tex(f, w, 2*h)[:h] if f in FACES[:4] else cloth(f, w, h)).done()
C.part("ROBE_WAIST", "ROBE", "spine").block((-4.35, 4.35), (-2.65, 2.65), (13.6, 18), lambda f, w, h: torso_tex(f, w, 72)[36:36+h] if f in FACES[:4] else cloth(f, w, h)).done()
C.part("INNER_COLLAR", "NAVY", "chest").block((-2.9, 2.9), (-2.7, 2.9), (23.8, 24.4), navy).done()

# ---- shoulder collar (piling): navy with olive cloud scrolls, stepped gold trim
def scroll(w, h, seed):
    a = blocky(w, h, "NAVY", "NAVY_LIGHT", None, 3, seed, .3)
    S = ["..###...", ".#...#..", ".#.#.#.#", "..##..#.", "......##", "##...#..", "..###..."]
    for y0 in range(-2, h, 8):
        for x0 in range(0, w//2+8, 9):
            for j, row in enumerate(S):
                for i_, ch in enumerate(row):
                    y, x = y0+j+(x0//9 % 2)*3, x0+i_
                    if ch == "#" and 0 <= y < h and x < w//2: a[y, x] = a[y, w-1-x] = PAL["OLIVE"]
    return a
def yoke(name, sy, rows):
    p = C.part(name, "NAVY", "chest"); full = scroll(round(14.4*T), 24, 9); zt = rows[0][0]
    for n, (z1, z0, r) in enumerate(rows):
        nx = rows[n+1][2] if n+1 < len(rows) else 0
        def tex(f, w, h, z1=z1, r=r, nx=nx, last=n+1 == len(rows)):
            if f in ("front", "back"):
                y = round((zt-z1)*T); x = full.shape[1]//2-w//2; a = full[y:y+h, x:x+w].copy()
                e = round((r-nx)*T)+2 if not last else 0
                if last: a[-2:] = PAL["GOLD"]; a[-1] = PAL["GOLD_DARK"]; e = 3
                a[:, :e] = a[:, w-e:] = PAL["GOLD"]; a[-1, :e] = a[-1, w-e:] = PAL["GOLD_DARK"]; a[:, 0] = a[:, -1] = PAL["GOLD_DARK"]; return a
            if f == "top" and n_top[0] == z1:
                a = scroll(w, h, 9); a[:, :3] = a[:, -3:] = PAL["GOLD"]; return a
            return edge(solid(w, h, "GOLD"), .65)
        n_top = [rows[0][0]]
        p.block((-r, r), (-3.05, .02) if sy < 0 else (.02, 3.05), (z0, z1), tex)
    p.done()
yoke("COLLAR_FRONT", -1, [(24.35, 23.5, 7.2), (23.5, 23.0, 6.5), (23.0, 22.5, 5.7), (22.5, 22.0, 4.7)])
yoke("COLLAR_BACK", 1, [(24.35, 23.5, 7.2), (23.5, 23.0, 6.7), (23.0, 22.5, 6.2), (22.5, 21.9, 5.5), (21.9, 21.2, 4.6)])

# ---- court beads
def bead(f, w, h): a = edge(solid(w, h, "BEAD"), .72); a[1:2, 1:3] = PAL["BEAD_LIGHT"]; return a
p = C.part("COURT_BEADS", "BEAD", "chest", "03_ACCESSORIES"); pts = []
for k in (-1, 1):
    pts += [(k*3.05, -3.3 if z > 21.8 else -2.98, z) for z in np.arange(23.6, 17.6, -.78)]
    pts += [(k*2.9, -2.98, 17.35), (k*2.55, -2.98, 16.65), (k*2.0, -2.98, 16.05), (k*1.35, -2.98, 15.6), (k*.62, -2.98, 15.35)]
    pts += [(k*3.05, y, 24.7) for y in (-2.9, -2.15)] + [(k*x, 3.35, z) for x, z in ((3.7, 23.9), (3.1, 23.35), (2.45, 22.95), (1.75, 22.7), (1.05, 22.55))]
    pts += [(k*3.55, y, 24.7) for y in (2.4, 3.1)]
for x, y, z in pts: p.block((x-.34, x+.34), (y-.34, y+.34), (z-.34, z+.34), bead)
p.done()

# ================================================================ belt and skirt
def belt(f, w, h):
    a = blocky(w, h, "GOLD_CLOTH", "GOLD_CLOTH_LIGHT", "GOLD_CLOTH_DARK", 4, 40+len(f), .5); a[0] = a[-1] = PAL["DRAGON_DARK"]; return a
C.part("BELT", "ROBE", "pelvis", "03_ACCESSORIES").block((-4.55, 4.55), (-2.85, 2.85), (12.6, 14.2), belt).done()
C.part("BELT_JADE", "JADE", "pelvis", "03_ACCESSORIES").block((-.6, .6), (-3.05, -2.8), (13.0, 13.8), plain("TEAL", None, None, k=.75)).done()
def strap(f, w, h):
    a = edge(solid(w, h, "GOLD_CLOTH"), .6)
    if h > 12: a[-6:-1, 1:-1] = PAL["COPPER"]; a[-4, 1:-1] = PAL["GOLD_LIGHT"]
    return a
C.part("BELT_STRAP", "ROBE", "skirt.F", "03_ACCESSORIES").block((-3.7, -2.7), (-3.5, -3.08), (8.9, 13.3), strap, top=((-3.7, -2.7), (-3.2, -2.7))).done()
def skirt_tex(side):
    def tex(f, w, h):
        if f == ("front" if side < 0 else "back"): return fit(M["skirt"], w, h)
        if f in ("left", "right"):
            m = fit(M["skirt"], 60, h); outer_left = (f == "left") == (side < 0)      # outer edge of the panel on image left?
            a = m[:, 4:4+w].copy() if outer_left else m[:, 56-w:56].copy()
            return edge(a, .68)
        return solid(w, h, "NAVY")
    return tex
C.part("ROBE_SKIRT_F", "ROBE", "skirt.F").block((-5.15, 5.15), (-3.65, -.75), (2.9, 12.7), skirt_tex(-1), top=((-4.5, 4.5), (-2.8, -.12))).done()
C.part("ROBE_SKIRT_B", "ROBE", "skirt.B").block((-5.15, 5.15), (.75, 3.65), (2.9, 12.7), skirt_tex(1), top=((-4.5, 4.5), (.12, 2.8))).done()
C.part("ROBE_INNER", "NAVY", "pelvis").block((-4.3, 4.3), (-1.2, 1.2), (3.3, 12.6), navy).done()

# ================================================================ arms
SL = M["sleeve"]; 
def coiled_dragon(n=25):
    """Side-on coiled dragon for the sleeve, redrawn: the sheet shows it only ~13 px wide."""
    a = solid(n, n, "GOLD_CLOTH_LIGHT"); yy, xx = np.mgrid[:n, :n]; c = (n-1)/2
    def dot(x, y, r, col): a[(xx-x)**2+(yy-y)**2 <= r*r] = PAL[col]
    path = [(c+math.cos(q)*(8.3-.9*k/60), c+1+math.sin(q)*(8.0-.9*k/60), 2.3-1.3*k/60) for k, q in enumerate(np.linspace(-1.2, 3.75, 61))]
    for x, y, r_ in path: dot(x, y, r_+.35, "DRAGON_DARK")
    for k, (x, y, r_) in enumerate(path): dot(x, y, r_-.35, "DRAGON" if k//4 % 2 else "GOLD_CLOTH_DARK")
    for q, s in ((.2, 1), (1.5, 1), (2.9, 1)):                          # legs with three claws
        x, y = c+math.cos(q)*5.4, c+1+math.sin(q)*5.2
        for d in range(4): dot(x-math.cos(q)*d*.7, y-math.sin(q)*d*.7, .8, "DRAGON_DARK")
        x -= math.cos(q)*2.8; y -= math.sin(q)*2.8
        for w_ in (-.9, 0, .9): dot(x-math.cos(q+w_)*1.6, y-math.sin(q+w_)*1.6, .5, "DRAGON")
    H = [".D...D...", "..D.D.DD.", ".DDDDDDD.", "DGGGGGGDD", "DWDGGWDG.", "DGGGGGGD.", "DGFFFFGD.", ".DRRRRD..", "..DDDD..."]
    m = {"D": "DRAGON_DARK", "G": "DRAGON", "W": "FOAM", "F": "GOLD_CLOTH_LIGHT", "R": "RED"}
    for j, row in enumerate(H):
        for i_, ch in enumerate(row):
            if ch in m: a[j+1, i_+7] = PAL[m[ch]]
    return a
dragon = coiled_dragon()
def sleeve_tex(z_top):
    def tex(f, w, h):
        if f in ("top", "bottom"): return cloth(f, w, h, 50)
        a = blocky(w, 64, "GOLD_CLOTH_LIGHT", None, "GOLD_CLOTH", 4, 50+len(f), .4)           # whole sleeve, z 24 -> 13.4
        d = dragon if f in ("left", "front") else dragon[:, ::-1]
        stamp(a, d, (w-25)//2, 9, ("GOLD_CLOTH_LIGHT", "GOLD_CLOTH"))
        stamp(a, SL[25:31], (w-24)//2, 37, ("GOLD_CLOTH_LIGHT", "GOLD_CLOTH", "GOLD_CLOTH_DARK", "DRAGON", "DRAGON_DARK"))
        y = round((24-z_top)*T); a = a[y:y+h].copy(); a[:, 0] *= .6; a[:, -1] *= .6; return a
    return tex
def cuff(f, w, h):
    if f in ("top", "bottom"): return solid(w, h, "NAVY")
    a = blocky(w, h, "NAVY", "NAVY_LIGHT", None, 3, 60, .3); a[:3] = PAL["GOLD_CLOTH"]; a[3] = PAL["DRAGON_DARK"]
    G = ["##...##.##..", ".###..#..##.", "...##.###..#"]
    for i_ in range(2, w-2):
        for j in range(3):
            if G[j][(i_//1) % 12] == "#": a[6+j*2:8+j*2, i_] = PAL["GOLD"]
    return edge(a, .7)
for s_, k in ((".L", 1), (".R", -1)):
    X = lambda a, b: tuple(sorted((k*a, k*b)))
    n = s_[1]
    C.part("SLEEVE_UPPER_"+n, "ROBE", "upper_arm"+s_).block(X(4.4, 7.75), (-2.1, 2.1), (18, 23.9), sleeve_tex(23.9), top=(X(4.4, 7.05), (-2.0, 2.0))).done()
    C.part("SLEEVE_ELBOW_"+n, "ROBE", "upper_arm"+s_).block(X(4.6, 7.6), (-1.45, 1.45), (16.75, 18.05), cloth).done()
    C.part("SLEEVE_LOWER_"+n, "ROBE", "forearm"+s_).block(X(4.4, 8.15), (-2.2, 2.2), (14.6, 18), sleeve_tex(18), top=(X(4.4, 7.75), (-2.1, 2.1))).done()
    C.part("CUFF_"+n, "NAVY", "forearm"+s_, "02_CLOTHING").block(X(4.3, 8.5), (-2.4, 2.4), (12.2, 14.75), cuff, top=(X(4.35, 8.2), (-2.3, 2.3))).done()
    C.part("HAND_"+n, "SKIN", "hand"+s_, "01_CHARACTER_MODEL").block(X(4.65, 8.05), (-1.75, 1.75), (10.4, 13), skin).done()
    C.part("LEG_UPPER_"+n, "SHOE", "thigh"+s_, "01_CHARACTER_MODEL").block(X(.45, 4.1), (-1.8, 1.8), (7, 12.4), plain("SHOE", "SHOE_LIGHT", None, 70)).done()
    C.part("LEG_LOWER_"+n, "SHOE", "shin"+s_, "01_CHARACTER_MODEL").block(X(.5, 4.05), (-1.9, 1.9), (1.8, 7), plain("SHOE", "SHOE_LIGHT", None, 71)).done()
    def boot(f, w, h):
        a = edge(blocky(w, h, "SHOE", "SHOE_LIGHT", None, 3, 72, .3), .6)
        if f in FACES[:4]: a[-6:-1] = PAL["SOLE"]; a[-1] = PAL["SHOE"]; a[-6:, 0] = a[-6:, -1] = PAL["SHOE"]
        return a
    C.part("BOOT_"+n, "SHOE", "foot"+s_).block(X(.45, 4.45), (-1.9, 1.95), (0, 1.9), boot).done()
    C.part("BOOT_TOE_"+n, "SHOE", "toe"+s_).block(X(.45, 4.45), (-3.0, -1.88), (0, 1.75), boot).done()

# ================================================================ rig, actions, stage
C.finish_materials()
C.rig(extra=[("skirt.F","pelvis",(0,-1.4,12.6),(0,-2.2,3)), ("skirt.B","pelvis",(0,1.4,12.6),(0,2.2,3)),
             ("queue.1","head",(0,4.4,26.5),(0,4.3,23.3)), ("queue.2","queue.1",(0,4.3,23.3),(0,4.3,20.1)), ("queue.3","queue.2",(0,4.3,20.1),(0,4.3,13)),
             ("feather","head",(0,5.5,32.4),(0,7.7,27))])
def step(t):
    s = math.sin(t); f = lambda x: max(0, x)
    k = {"chest": dict(rz=4*s), "head": dict(rz=-4*s), "skirt.F": dict(rx=-13-6*abs(s)), "skirt.B": dict(rx=10+6*abs(s)),
         "queue.1": dict(rx=2+2*abs(s)), "feather": dict(rx=3*abs(s))}
    for b, g in ((".L", s), (".R", -s)):
        k["thigh"+b] = dict(rx=-22*g); k["shin"+b] = dict(rx=14*f(-g)+4); k["foot"+b] = dict(rx=-4*f(g))
        k["upper_arm"+b] = dict(rx=20*g, ry=(-5 if b == ".L" else 5)); k["forearm"+b] = dict(rx=-14)
    return k
C.action("WALK", {1+3*i: step(2*math.pi*i/8) for i in range(9)})
idle = lambda q: {"chest": dict(rx=.8*q), "head": dict(rx=-1.2*q, rz=2*q), "upper_arm.L": dict(ry=-3-q), "upper_arm.R": dict(ry=3+q), "queue.2": dict(rx=1.5*q), "feather": dict(rx=2*q)}
C.action("IDLE", {1: idle(0), 31: idle(1), 61: idle(0)})
court = lambda q: {"upper_arm.L": dict(rx=-20, ry=-2), "upper_arm.R": dict(rx=-20, ry=2), "forearm.L": dict(rx=-52-3*q, rz=-52), "forearm.R": dict(rx=-52-3*q, rz=52),
                   "head": dict(rx=4+3*q), "chest": dict(rx=2*q), "queue.1": dict(rx=-4)}
C.action("COURT_AUDIENCE", {1: court(0), 25: court(1), 49: court(0)})
C.stage()
e = bpy.data.objects.new("REF_SOURCE_013", None); e.empty_display_type = "IMAGE"
src = os.path.join(OUT, "reference", "SOURCE_013.jpeg")            # copy: the original path exceeds Windows' 260 limit
e.data = bpy.data.images.load(src); e.empty_display_size = 3; e.location = (0, 3, 1); e.rotation_euler = (math.pi/2, 0, 0); e.hide_render = True
bpy.data.collections["00_REFERENCE"].objects.link(e)
bf = os.path.join(OUT, C.id+".blend"); bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=bf); bpy.ops.file.make_paths_relative(); bpy.ops.wm.save_mainfile()
print("BUILD_OK", len(C.objects), "objects", sum(len(o.data.polygons) for o in C.objects), "faces; atlas rows used", C.atlas.y+C.atlas.row)
