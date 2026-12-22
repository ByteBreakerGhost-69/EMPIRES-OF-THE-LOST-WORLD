"""Data-driven builder for the Qing character collection. build(spec, out) makes one character from a roster entry.
Same proportions, texel density, bones and block style as the reference character CHR-47D84D76 (Emperor Qianlong)."""
import os, math
import bpy, numpy as np
from mathutils import Matrix
from voxelkit import *
import props as PR

MOT = os.path.join(HERE, "..", "TEXTURES", "motifs")
for n, *c in PR.RAMPS: ramp(n, *c)
for n in [k for k in PAL if not k.endswith(("_LIGHT", "_DARK"))]:       # complete the base palette's missing tones
    PAL.setdefault(n+"_LIGHT", np.clip(PAL[n]*1.1+14, 0, 255)); PAL.setdefault(n+"_DARK", PAL[n]*.76)

# ------------------------------------------------------------------ painters
def pl(c, seed=0, cell=3, k=.72, amt=.35):
    return lambda f, w, h: edge(blocky(w, h, c, c+"_LIGHT", c+"_DARK", cell, seed+len(f), amt), k)
def flat(c, k=.72): return lambda f, w, h: edge(solid(w, h, c), k)
def cloth(w, h, c, seed=0):
    a = blocky(w, h, c, None, None, 4, seed); r = np.random.default_rng(seed+w)
    g = np.kron(r.random((h//4+1, w//4+1)), np.ones((4, 4)))[:h, :w]
    a[g > .86] = PAL[c]*.55+PAL[c+"_LIGHT"]*.45; a[g < .2] = PAL[c]*.6+PAL[c+"_DARK"]*.4; return a
SCR = ["..###...", ".#...#..", ".#.#.#.#", "..##..#.", "......##", "##...#..", "..###..."]
def scroll(w, h, bg, fg, seed=9, dy=8):
    a = cloth(w, h, bg, seed)
    for y0 in range(-1, h, dy):
        for x0 in range(0, w//2+8, 9):
            for j, row in enumerate(SCR):
                for i, ch in enumerate(row):
                    y, x = y0+j+(x0//9 % 2)*3, x0+i
                    if ch == "#" and 0 <= y < h and x < w/2: a[y, x] = a[y, w-1-x] = PAL[fg]
    return a
def studs(a, c="GOLD_LIGHT", s=6):
    h, w = a.shape[:2]
    for j, y in enumerate(range(3, h-2, s)):
        for x in range(3+(j % 2)*(s//2), w-2, s): a[y:y+2, x:x+2] = PAL[c]; a[y+1, x+1] = PAL["GOLD_DARK"]
    return a
def waves(a, y0, light="WAVE_LIGHT", mid="WAVE", dark="WAVE_DARK"):
    """Rolling-sea hem from row y0 down."""
    h, w = a.shape[:2]
    for x in range(w):
        d = abs(x-(w-1)/2); c = 3.2*abs(math.cos(d*math.pi/11)); t = int(y0+3.4-c)
        for y in range(max(t, 0), h):
            k = y-t; a[y, x] = PAL["FOAM" if k < 1 else light if k < 2 else mid if (k+int(d)//3) % 3 else dark]
    return a
def dragon():
    m = load_png(os.path.join(MOT, "emperor_chest.png")); m[:, 14:] = m[:, :14][:, ::-1]; return m
_D = {}
def dragon_on(bg, w=28):
    """The approved Emperor dragon recoloured in gold on another cloth, inside a gold ring."""
    if "d" not in _D: _D["d"] = dragon()
    m = _D["d"]; o = solid(30, 30, bg); yy, xx = np.mgrid[:30, :30]; r = np.hypot(xx-14.5, yy-14.5)
    o[(r < 15) & (r > 13.4)] = PAL["GOLD"]; o[(r < 13.4) & ((xx//2+yy//2) % 9 == 0) & (r > 11.5)] = PAL["GOLD_DARK"]
    H, W = m.shape[:2]; y0 = max(0, (H-26)//2)
    for j in range(min(26, H)):
        for i in range(W):
            c = m[y0+j, i]; q = "GOLD_DARK" if np.abs(c-PAL["DRAGON_DARK"]).max() < 4 else "GOLD" if np.abs(c-PAL["DRAGON"]).max() < 4 else "GOLD_LIGHT" if np.abs(c-PAL["GOLD_CLOTH_DARK"]).max() < 4 else None
            y, x = 2+j, 1+i
            if q and x < 30 and r[y, x] < 12.6: o[y, x] = PAL[q]
    return o
def badge(kind, n=26, frame="GOLD"):
    """Square rank badge: crane | bird (gold) | beast | lion | geo."""
    bg = {"crane": "BADGE", "bird": "NAVY", "beast": "NAVY", "lion": "BADGE", "geo": "NAVY"}[kind]
    a = solid(n, n, bg); a[:2] = a[-2:] = PAL[frame]; a[:, :2] = a[:, -2:] = PAL[frame]
    c = (n-1)/2; body, tip = ("FOAM", "SHOE_LIGHT") if kind == "crane" else ("GOLD", "GOLD_DARK")
    def px(x, y, col):
        if 2 <= y < n-2 and 2 <= x < n-2: a[int(y), int(x)] = PAL[col]
    for x in range(2, n-2):                                              # sea at the foot
        for y in range(n-5-(int(abs(x-c)) % 5 < 2), n-2): px(x, y, "FOAM" if (y+int(abs(x-c))) % 4 == 0 else "WAVE" if y < n-3 else "WAVE_DARK")
    for x, y in ((4, 4), (6, 3), (5, 5), (9, 4)): px(x, y, "GOLD_DARK"); px(n-1-x, y, "GOLD_DARK")
    if kind in ("crane", "bird"):
        for i in range(9):                                              # spread wings, feather tips dark
            for s in (-1, 1):
                x = c+s*(i+1.5); top = 10-(i if i < 5 else 9-i)*.75; ln = 7-abs(i-3)*.75
                for k in range(int(ln)): px(x, top+k, tip if k >= int(ln)-2 and i > 1 else body)
        for y in range(9, 19):
            for d in range(-(2 if 11 < y < 17 else 1), (2 if 11 < y < 17 else 1)+1): px(c+d+.5*(d == 0), y, body)
        for y in range(5, 10): px(c, y, body); px(c+.6, y, body)
        px(c, 4, "RED"); px(c+.6, 4, "RED"); px(c+1.6, 6, "GOLD_LIGHT"); px(c, 18, tip); px(c+.6, 18, tip)
    elif kind in ("beast", "lion"):
        yy, xx = np.mgrid[:n, :n]; r = np.hypot((xx-c)*1.0, (yy-11.5)*1.05)
        q = (r < 8.2) & ((np.floor(np.arctan2(yy-11.5, xx-c)*6/math.pi) % 2 == 0) | (r < 7)); a[q] = PAL["GOLD_DARK"]
        a[r < 5.6] = PAL["GOLD" if kind == "beast" else "FOAM"]
        for s in (-1, 1):
            for d in (2, 3): px(c+s*(d), 10, "EYE"); px(c+s*d, 9, "GOLD_LIGHT")
            px(c+s*4.6, 6, "GOLD_LIGHT"); px(c+s*5.5, 5, "GOLD_LIGHT"); px(c+s*2, 14, "FOAM")
        for d in (-1.5, -.5, .5, 1.5): px(c+d, 13, "RED"); px(c+d, 12, "GOLD_DARK")
        for d in (-.5, .5): px(c+d, 11, "GOLD_DARK")
    else:
        for y in range(3, n-3):
            for x in range(3, n-3):
                d = abs(x-c)+abs(y-c)
                if int(d) % 4 == 0: a[y, x] = PAL["GOLD"]
                elif int(d) % 4 == 2 and (x+y) % 2: a[y, x] = PAL["GOLD_DARK"]
    return a
GLYPH = {"勇": ["#######", "....#..", "#####..", "#.#.#..", "#####..", "#.#.#..", "#####..", ".######", "..#..#.", ".#...#.", "#..##.."],
         "兵": ["...###.", ".##....", ".#.....", ".####..", ".#..#..", ".#..#..", "#######", ".......", ".#...#.", "#.....#"],
         "汛": ["#..####", ".#...#.", "....##.", "##..#..", "..####.", "...##..", "..#.#..", ".#..#.#", "#....##"],
         "驿": ["##.####", ".#..##.", "##.#..#", "#...#..", "##.###.", ".#..#..", "##.####", "....#.."]}
def roundel(g, bg="FOAM", ring="RED", fg="SHOE", n=24):
    a = np.full((n, n, 3), -1.); yy, xx = np.mgrid[:n, :n]; r = np.hypot(xx-(n-1)/2, yy-(n-1)/2)
    a[r < n/2] = PAL[ring]; a[r < n/2-2] = PAL[bg]; G = GLYPH.get(g)
    if G:
        for j, row in enumerate(G):
            for i, ch in enumerate(row):
                if ch == "#": y, x = (n-len(G)-2)//2+j+1, (n-14)//2+i*2; a[y, x:x+2] = PAL[fg]
    return a
def paste(a, m, x, y):
    h, w = m.shape[:2]; H, W = a.shape[:2]
    for j in range(h):
        for i in range(w):
            if 0 <= y+j < H and 0 <= x+i < W and m[j, i, 0] >= 0: a[y+j, x+i] = m[j, i]
    return a

# ------------------------------------------------------------------ head
def head(C, s):
    hr, el, fem = s.get("hair", "HAIR"), s.get("elder", 0), s.get("female"); bald = s.get("cap") not in ("bare", "bun", "scarf")
    sk = s.get("skin", "SKIN"); by = .35 if s.get("glasses") else 0; br = s.get("brow", "flat")
    HL = hr+"_LIGHT"
    def tex(f, w, h):
        a = blocky(w, h, sk, sk+"_LIGHT", None, 6, 11+len(f), .5)
        def r(x0, x1, z0, z1, c):
            x0, x1 = sorted((x0, x1)); a[round((8-z1)*T):round((8-z0)*T), round((x0+4)*T):round((x1+4)*T)] = PAL[c]
        if f == "front":
            r(-.5, .5, 2.05 if not fem else 2.3, 2.45 if not fem else 2.55, sk+"_DARK")
            for k in (-1, 1):
                r(k*3, k*2, 3, 3.85, "EYE_WHITE"); r(k*2, k*1, 3, 3.85, "EYE")
                if fem: r(k*3.2, k*.95, 3.7, 3.95, "HAIR"); r(k*3.2, k*3, 3.5, 3.95, "HAIR"); r(k*3, k*1.1, 4.5, 4.8, "HAIR"); r(k*3.6, k*2.4, 1.6, 2.4, "BLUSH")
                else:
                    for i, x in enumerate((1, 1.67, 2.33)):
                        d = {"flat": 0, "angry": .3*i, "soft": -.17*i, "thick": 0}[br]+by
                        r(k*x, k*(x+.67), 3.85+d, (4.35 if br != "thick" else 4.85)+d+(.17 if br == "angry" else 0), hr)
                    r(k*4, k*3.5, 4.4, 8, hr)
                if el: r(k*3.3, k*1.2, 2.5, 2.67, sk+"_DARK"); r(k*2.6, k*2.3, 1.2, 2.2, sk+"_DARK"); r(k*2.4, 0, 5.1+by, 5.27+by, sk+"_DARK")
            if s.get("scar"): 
                for i in range(5): r(2+.17*i, 2.34+.17*i, 4.9-.4*i, 5.3-.4*i, "SCAR")
            if s.get("cheek"): r(-3.4, -2.5, 1.5, 1.7, sk+"_DARK"); r(2.5, 3.4, 1.5, 1.7, sk+"_DARK")
            if s.get("freckle"): [r(x, x+.17, z, z+.17, sk+"_DARK") for x, z in ((-3, 2.2), (-2.5, 1.9), (-2.1, 2.3), (2, 2.2), (2.5, 1.9), (2.9, 2.3))]
            if fem: r(-.67, .67, 1.15, 1.5, "LIP"); r(-.34, .34, 1.0, 1.15, "LIP")
            elif s.get("beard", "none") in ("none", "stubble"): r(-.84, .84, 1.2, 1.4, "LIPM")
            if s.get("beard") == "stubble": [r(x, x+.17, z, z+.17, sk+"_DARK") for x in np.arange(-3, 3, .5) for z in (.2, .5, .8)]
            if fem or not bald:                                         # parted hair / shaved forehead
                for i in range(w):
                    x = abs((i+.5)/T-4); q = math.floor(x*2)/2
                    z = 6.6-(q*.62 if fem else 0)+(.0 if fem else 0)
                    if fem or x > 3.4: a[:max(0, round((8-(z if fem else 4.6))*T)), i] = PAL[hr if (i//3) % 4 else HL]
            elif bald: r(-4, 4, 5.6+by, 8, sk+"_DARK")
        elif f in ("left", "right"):
            for i in range(w):
                yf = (i+.5)/T; yf = yf if f == "left" else 8-yf
                for j in range(h):
                    z = 8-(j+.5)/T; q = math.floor(yf*2)/2
                    m = (yf > .3 and z > 5.4-q*.5) or yf > 3.6 and z > 1.2 or yf > 5 if fem else (yf > 1.7 and z > 4.3) or (2.3 < yf < 3.2 and z > 3) or (yf > 4.6 and z > 2.9-(q-4.5)*.62)
                    if m: a[j, i] = PAL[HL if (i//3*7+j//3*5) % 6 == 0 else hr]
        elif f == "back":
            for i in range(w):
                q = math.floor(abs((i+.5)/T-4)*2)/2
                for j in range(h):
                    if fem or 8-(j+.5)/T > max(0, .2+(q-1)*.5): a[j, i] = PAL[HL if (i//3*7+j//3*5) % 6 == 0 else hr]
        elif f == "top":
            if fem: a[:] = PAL[hr]
            else: a[:int(h*.55)] = blocky(w, int(h*.55), hr, HL, None, 3, 4)      # shaved front, hair behind (top row = back)
        return edge(a, .85)
    C.part("HEAD", "SKIN", "head", "01_CHARACTER_MODEL").block((-4, 4), (-4, 4), (24, 32), tex).done()
    p = C.part("EARS", "SKIN", "head", "01_CHARACTER_MODEL")
    for k in (-1, 1): p.block(X(k, 4, 4.55), (-.7, .6), (26.4, 28.4), pl(sk, 3, 6, .8))
    p.done()
    if fem:
        p = C.part("EARRINGS", "JADE", "head", "03_ACCESSORIES")
        for k in (-1, 1): p.block(X(k, 4.15, 4.65), (-.35, .2), (25.0, 26.4), pl(s.get("earring", "JADE"), 1))
        p.done()
    beard(C, s)
    if s.get("glasses"):
        p = C.part("GLASSES", "SHOE", "head", "03_ACCESSORIES"); c = flat(s.get("frame", "FRAME"), .9); rd = s["glasses"] == "round"; y = (-4.42, -4.12)
        for k in (-1, 1):
            i = .35 if rd else 0
            p.block(X(k, .75+i, 3.35-i), y, (28.05, 28.3), c).block(X(k, .75+i, 3.35-i), y, (26.35, 26.6), c)
            p.block(X(k, .6, .85), y, (26.35+i, 28.3-i), c).block(X(k, 3.25, 3.5), y, (26.35+i, 28.3-i), c)
            p.block(X(k, 3.5, 4.3), y, (27.3, 27.55), c).block(X(k, 4.05, 4.3), (-4.2, -.4), (27.3, 27.55), c)
        p.block((-.6, .6), y, (27.35, 27.6), c).done()
    if not fem and s.get("queue", 1): queue(C, hr, s.get("tie", "RED"), "helmet" if s.get("cap") == "helmet" else "tuck" if any(b[0] != "quiver" for b in s.get("back", ())) else "")
    if s.get("braid"): queue(C, hr, "RED", "")
def X(k, a, b): return tuple(sorted((k*a, k*b)))
def beard(C, s):
    b = s.get("beard", "none"); c = s.get("bcol", s.get("hair", "HAIR"))
    if b in ("none", "stubble"): return
    p = C.part("FACIAL_HAIR", "HAIR", "head", "01_CHARACTER_MODEL"); h = pl(c, 2, 3, .8)
    y = (-4.28, -3.9); yb = (-4.55, -3.9)
    if b == "circle":
        p.block((-1.33, 1.33), y, (25.5, 26.1), h)
        for k in (-1, 1): p.block(X(k, 1.33, 1.9), y, (24, 25.6), h)
        p.block((-1, 1), yb, (23.2, 24.75), h).block((-1.33, 1.33), (-4.45, -3.9), (23.3, 24.2), h).block((-.7, .7), (-4.4, -3.8), (22.6, 23.3), h)
        if s.get("blong"): p.block((-.85, .85), (-4.5, -3.7), (21.8, 23.3), h).block((-.5, .5), (-4.4, -3.8), (20.9, 21.9), h)
    else:
        thin = b in ("thin", "goatee_s"); wd = 1.25 if thin else 1.75
        p.block((-wd, wd), y, (25.65, 25.95 if thin else 26.2), h)
        for k in (-1, 1):
            if b == "droop": p.block(X(k, 1.7, 2.3), y, (22.9, 25.9), h).block(X(k, 1.85, 2.2), y, (21.9, 23), h)
            elif b == "fu": p.block(X(k, 1.7, 2.15), y, (23.4, 25.9), h)
            elif b != "full": p.block(X(k, wd-.1, wd+.35), y, (25.3 if thin else 24.95, 25.8), h)
        if b == "goatee_s": p.block((-.5, .5), yb, (23.4, 24.8), h).block((-.25, .25), yb, (23, 23.5), h)
        if b == "goatee": p.block((-.95, .95), yb, (23.3, 24.8), h).block((-.55, .55), yb, (22.5, 23.4), h)
        if b == "square": p.block((-1.2, 1.2), yb, (22.9, 24.9), h)
        if b == "goatee_l" or b == "fu": p.block((-.85, .85), yb, (23.1, 24.8), h).block((-.6, .6), yb, (22, 23.2), h).block((-.3, .3), yb, (21, 22.1), h)
        if b == "droop": p.block((-1.25, 1.25), yb, (22.9, 24.9), h).block((-.9, .9), yb, (21.4, 23), h).block((-.45, .45), yb, (20, 21.5), h)
        if b == "full":
            p.block((-3.9, 3.9), yb, (23.5, 24.7), h).block((-3, 3), yb, (22.8, 23.6), h).block((-1.7, 1.7), yb, (22, 22.9), h)
            for k in (-1, 1): p.block(X(k, 2.6, 4.15), (-4.4, -2.6), (24, 25.5), h).block(X(k, 3.4, 4.15), (-4.3, -1.6), (25.4, 27.2), h)
    p.done()
def queue(C, hr, tie, mode):
    def plait(f, w, h):
        a = solid(w, h, hr)
        for j in range(h):
            for i in range(w):
                if (i//2+j//2) % 2: a[j, i] = PAL[hr+"_LIGHT"]
        return edge(a, .7)
    zs = [26.6, 24.9, 23.3, 21.7, 20.1, 18.5, 16.9]; hair = pl(hr, 2)
    for n, seg in enumerate((zs[:3], zs[2:5], zs[4:])):
        p = C.part(f"QUEUE_{n+1}", "HAIR", f"queue.{n+1}", "01_CHARACTER_MODEL")
        for i in range(len(seg)-1):
            m = zs.index(seg[i])
            if mode == "helmet" and m == 0: continue                    # hidden by the neck guard
            d = .12*(m % 2); yb = 3.95 if m < 1 else 3.55
            p.block((-.9+d, .9-d), (yb, yb+1.3-d), (seg[i+1], seg[i]), plait)
        if n == 2:
            p.block((-.6, .6), (3.75, 4.75), (16.35, 16.95), pl(tie, 5))
            p.block((-.9, .9), (3.55, 4.95), (13.9, 16.4), hair).block((-.55, .55), (3.85, 4.65), (12.9, 13.95), hair)
        if mode == "tuck" and n == 0: p.block((-1.5, 1.5), (3.9, 5.3), (24.6, 27.2), plait)
        p.done()
        if mode == "tuck": return                                       # coiled at the nape under a back load

# ------------------------------------------------------------------ headwear
def fringe(c):
    def t(f, w, h):
        a = solid(w, h, c); r = np.random.default_rng(w*7+h+len(f))
        if f in ("top", "bottom"):
            for j in range(h):
                for i in range(w):
                    g = math.atan2(j-h/2+.5, i-w/2+.5); a[j, i] = PAL[(c, c, c+"_LIGHT", c, c+"_DARK")[int((g+math.pi)*14/math.pi) % 5]]
            return a
        for i in range(0, w, 2): a[:, i:i+2] = PAL[r.choice([c, c+"_LIGHT", c, c+"_DARK"])]
        a[-1] *= .75; return a
    return t
def rings(p, lst, tex):
    for r, z0, z1 in lst: p.block((-r, r), (-r, r), (z0, z1), tex)
    return p
def headwear(C, s):
    cap = s.get("cap", "court"); tilt = -5 if cap in ("court", "fur") else 0
    def hat(name, mat="RED"): return C.part(name, mat, "head", "03_ACCESSORIES").turn(tilt, "X", (0, 0, 30))
    gold = pl("GOLD", 3, 2, .62)
    if cap in ("court", "fur"):
        br = s.get("brim", "NAVY" if cap == "court" else "FUR"); t = pl(br, 4, 4 if cap == "court" else 2, .6, .3 if cap == "court" else .9)
        p = hat("HAT_BRIM", "NAVY"); z0, z1, zf, r0, o = (29.1, 32.4, 31.5, 4.5, 5.6) if cap == "court" else (29.0, 32.0, 31.2, 4.9, 5.3)
        p.block((-r0, r0), (-r0, r0), (z0, z1), t, top=((-o, o), (-o, o)), skip=("top",)); i = o-.75
        c4 = lambda r, z: [(-r, -r, z), (r, -r, z), (r, r, z), (-r, r, z)]
        for k in range(4):
            a, b = c4(o, z1)[k], c4(o, z1)[(k+1) % 4]; a2, b2 = c4(i, z1)[k], c4(i, z1)[(k+1) % 4]; a3, b3 = c4(i, zf)[k], c4(i, zf)[(k+1) % 4]
            p.quad(a2, b2, b, a, edge(solid(round(2*o*T), 5, br+"_LIGHT"), .75), 4); p.quad(b2, a2, a3, b3, solid(round(2*i*T), 5, br+"_DARK"), 4)
        q = c4(i, zf); p.quad(q[3], q[2], q[1], q[0], solid(round(2*i*T), round(2*i*T), br+"_DARK"), 4, 4); p.done()
        rings(hat("HAT_DOME"), [(4.3, 31.5, 32.7), (3.9, 32.7, 33.3), (3.3, 33.3, 33.85), (2.5, 33.85, 34.3), (1.6, 34.3, 34.6)], fringe(s.get("dome", "RED"))).done()
        zt = 34.5
    elif cap == "summer":                                               # conical summer hat, straw with red silk fringe
        rings(hat("HAT_CONE", "STRAW"), [(6.0, 30.6, 31.2), (5.4, 31.2, 31.8), (4.7, 31.8, 32.4)], pl("STRAW", 6, 2, .75, .6)).done()
        rings(hat("HAT_FRINGE"), [(4.45, 32.0, 32.75), (3.7, 32.7, 33.35), (2.8, 33.35, 33.9), (1.8, 33.9, 34.4)], fringe(s.get("dome", "RED"))).done(); zt = 34.3
    elif cap == "helmet":
        m = s.get("helm", "STEEL"); t = pl(m, 5, 3, .65); g = s.get("robe")
        rings(hat("HELMET", "STEEL"), [(4.6, 28.9, 31.4), (4.2, 31.4, 32.6), (3.4, 32.6, 33.5), (2.3, 33.5, 34.2), (1.2, 34.2, 35)], t).done()
        p = hat("HELMET_TRIM", "GOLD"); rings(p, [(4.8, 28.7, 29.4)], gold)
        p.block((-4.4, 4.4), (-5.7, -4.5), (29.1, 29.5), gold).block((-.45, .45), (-4.75, -4.3), (29.4, 32.5), gold).block((-.45, .45), (4.3, 4.75), (29.4, 32.5), gold)
        for k in (-1, 1): p.block(X(k, 4.3, 4.75), (-.45, .45), (29.4, 32.5), gold)
        rings(p, [(.45, 35, 36.4)], gold); p.done()
        pc = s.get("plume", "RED"); rings(hat("HELMET_PLUME"), [(1.0, 36.2, 36.8), (1.35, 36.8, 37.6), (1.0, 37.6, 38.3), (.5, 38.3, 38.9)], fringe(pc)).done()
        def flap(f, w, h): a = studs(cloth(w, h, g, 5)); a[-2:] = PAL["GOLD"]; a[:, :1] = a[:, -1:] = PAL["GOLD"]; return a
        p = hat("HELMET_NECKGUARD", "ROBE").block((-4.9, 4.9), (4.1, 4.8), (24.3, 29), flap)
        for k in (-1, 1): p.block(X(k, 4.35, 4.95), (-1.6, 4.2), (24.6, 29), flap)
        p.done(); zt = None
    elif cap == "turban":
        c = s.get("capcol", "NAVY"); t = pl(c, 4, 3, .7)
        p = rings(hat("TURBAN", "NAVY"), [(4.4, 28.9, 29.9), (4.75, 29.9, 31.2), (4.5, 31.2, 32.3)], t)
        p.block((-4.9, 1), (-4.95, -4), (30, 30.7), t).block((-1.2, 1.4), (-5.1, -4.4), (30.3, 31.4), t)
        p.block((3.6, 5.2), (1.8, 3), (27.3, 30.5), t).done(); zt = None
    elif cap == "skull":
        c = s.get("capcol", "SHOE")
        def seg(f, w, h):
            a = solid(w, h, c)
            for i in range(0, w, 9): a[:, i:i+1] = PAL[c+"_LIGHT"]
            return edge(a, .8)
        rings(hat("SKULLCAP", "SHOE"), [(4.35, 29.4, 30.2)], pl(s.get("band", "GOLD_CLOTH"), 2, 2, .75)).done()
        rings(hat("SKULLCAP_CROWN", "SHOE"), [(4.25, 30.2, 32.12), (3.7, 32.12, 32.75), (2.6, 32.75, 33.2)], seg).done()
        rings(hat("SKULLCAP_KNOB"), [(.6, 33.2, 34.1)], pl(s.get("knob", "RED"), 2)).done()
        hat("SKULLCAP_JADE", "JADE").block((-.5, .5), (-4.55, -4.2), (29.45, 30.35), pl("JADE", 1)).done() if s.get("capjade") else 0; zt = None
    elif cap == "straw":
        rings(hat("STRAW_HAT", "STRAW"), [(8.2, 30.7, 31.1), (6.9, 31.1, 31.7), (5.6, 31.7, 32.4), (4.2, 32.4, 33.2), (2.7, 33.2, 34), (1.2, 34, 34.7)], pl("STRAW", 6, 2, .75, .7)).done(); zt = None
    elif cap == "cloth":
        c = s.get("capcol", "WHITE"); rings(hat("CLOTH_CAP", "CLOTH"), [(4.4, 29.3, 30.3), (4.65, 30.3, 32.4), (4.0, 32.4, 33.4)], pl(c, 4, 4, .8)).done(); zt = None
    elif cap == "scholar":
        c = s.get("capcol", "SHOE"); p = rings(hat("SCHOLAR_CAP", "SHOE"), [(4.35, 29.4, 32.4)], pl(c, 4, 4, .7)); p.block((-4.35, 4.35), (.2, 4.35), (32.4, 34.6), pl(c, 5, 4, .7)).block((-3.4, 3.4), (4.3, 4.7), (26, 33.6), pl(c, 6, 4, .7)).done(); zt = None
    elif cap == "scarf":
        c = s.get("capcol", "INDIGO"); p = hat("HEADSCARF", "CLOTH"); p.block((-4.35, 4.35), (-4.4, 4.4), (29.7, 32.6), pl(c, 4, 4, .75)).block((-4.35, 4.35), (1.5, 4.5), (25.6, 30.2), pl(c, 5, 4, .75)).block((-1, 1), (4.4, 5.6), (24.6, 26.6), pl(c, 6, 4, .75)).done(); zt = None
    elif cap == "bun": 
        h = pl("HAIR", 2); p = hat("HAIR_BUN", "HAIR"); p.block((-4.25, 4.25), (-3.6, 4.3), (31.2, 32.6), h).block((-3, 3), (-1.8, 3.4), (32.6, 33.2), h)
        if s.get("bunstyle") == "maid": p.block((-1.1, 1.1), (3.9, 5.4), (24.8, 27.2), h)
        else: p.block((-1.7, 1.7), (.4, 3.8), (33.1, 35.2), h)
        p.done(); zt = None
        c = s.get("flower", "RED"); q = hat("HAIR_ORNAMENT", c); flower(q, 2.7, -2.4, 32.7, c, .7); q.done()
        hat("HAIR_PIN", "GOLD").block((-3, 3), (1.8, 2.2), (34, 34.4), gold).done() if s.get("bunstyle") != "maid" else 0
    elif cap == "liangbatou": liangbatou(C, s); zt = None
    else: zt = None
    fin = s.get("finial")
    if zt and fin:
        p = hat("HAT_FINIAL_BASE", "GOLD"); rings(p, [(.95, zt, zt+.5), (.6, zt+.5, zt+.85)], gold).done()
        rings(hat("HAT_FINIAL", "GOLD" if fin == "GOLD" else "JADE"), [(.8, zt+.85, zt+2.0), (.5, zt+2.0, zt+2.35)], pl(fin, 1, 2, .7)).done()
    if zt and s.get("feather"):
        p = hat("HAT_CHAIN", "GOLD"); y1 = 5.3 if cap != "summer" else 5.7
        for i in range(8): q = i/7; y = 1.1+(y1-1.1)*q; z = zt+.35-(zt+.35-(32.75 if cap != "summer" else 31.5))*q**1.3; p.block((-.28, .28), (y-.33, y+.33), (z-.28, z+.28), gold)
        p.done(); fe = s["feather"]; b = "FEATHER" if fe != "plain" else "PLUME"
        def vane(f, w, h):
            a = solid(w, h, b)
            for j in range(h):
                for i in range(w): q = (j+abs(i-w//2)) % 4; a[j, i] = PAL[b+("_LIGHT" if q == 0 else "_DARK" if q == 2 else "")]
            return a
        dz = 0 if cap != "summer" else -.8
        p = C.part("HAT_FEATHER", "FEATHER", "feather", "03_ACCESSORIES").turn(24, "X", (0, 5.55, 32.2+dz)); z = 32.5+dz
        for r in (.35, .7, 1.0, .75, 1.15, .9, 1.25, 1.05, 1.35, 1.35, 1.35, 1.15, .85, .5): p.block((-r, r), (5.45, 5.8), (z-.46, z), vane); z -= .46
        if b == "FEATHER":
            e = 27.2+dz
            for q in range(3 if fe == "triple" else 1): 
                z = e+q*1.6; p.block((-.7, .7), (5.8, 5.9), (z, z+1.5), flat("FEATHER_EYE", .9)).block((-.45, .45), (5.9, 5.98), (z+.25, z+1.25), flat("FEATHER_BLUE", .9)).block((-.22, .22), (5.98, 6.05), (z+.5, z+1), flat("FEATHER_CORE", 1))
        p.done()
def flower(p, x, y, z, c, r=1.0):
    t = pl(c, 4, 2, .8, .8); d = r*.95
    for a, b in ((d, 0), (-d, 0), (0, d), (0, -d)): p.block((x+a-r*.55, x+a+r*.55), (y-.2, y+.35), (z+b-r*.55, z+b+r*.55), t)
    p.block((x-r*.75, x+r*.75), (y-.3, y+.3), (z-r*.75, z+r*.75), t).block((x-r*.35, x+r*.35), (y-.5, y), (z-r*.35, z+r*.35), pl("GOLD_CLOTH", 2))
def liangbatou(C, s):
    P = lambda n, m: C.part(n, m, "head", "03_ACCESSORIES"); h = pl("HAIR", 2, 3, .75); gold = pl("GOLD", 3, 2, .62)
    p = P("HAIR_CAP", "HAIR"); p.block((-4.3, 4.3), (-3.7, 4.3), (31.0, 32.7), h).block((-4.25, 4.25), (1.2, 4.35), (25.4, 31.2), h).block((-1.7, 1.7), (4.2, 5.9), (24, 26.6), h).block((-1.2, 1.2), (5.7, 6.3), (24.5, 26.1), h).done()
    p = P("HEADDRESS_WING", "HAIR"); p.block((-6.3, 6.3), (-.6, 1.9), (32.6, 34), h).block((-7.1, 7.1), (-.6, 1.9), (34, 35.6), h).block((-6.4, 6.4), (-.6, 1.9), (35.6, 36.4), h).done()
    fc, sc = s.get("crown", ("RED", "peony")), s.get("sidef", "RED"); p = P("HEADDRESS_CROWN", fc[0])
    if fc[1] == "peony":
        flower(p, 0, -1.1, 35.2, fc[0], 1.25); [p.block((x-.6, x+.6), (-1.3, -.7), (z-.6, z+.6), pl(fc[0], 3, 2, .75)) for x, z in ((-1.3, 36.3), (1.3, 36.3), (-1.3, 34.1), (1.3, 34.1))]
        [p.block(X(k, 2.6+i*.55, 3.0+i*.55), (-1.0, -.6), (34.3+i*.45, 34.8+i*.45), pl("PEARL", 1)) for k in (-1, 1) for i in range(3)]
    elif fc[1] == "lotus":
        for d, z in ((0, 37.3), (.9, 37), (1.8, 36.4), (2.6, 35.6)): [p.block(X(k, d-.35 if d else 0, d+.4), (-1.3, -.7), (33.8, z), gold) for k in (-1, 1)]
        flower(p, 0, -1.4, 34.9, fc[0], .75)
    else:                                                               # kingfisher fan
        for i in range(-4, 5): p.block((i*.72-.3, i*.72+.3), (-1.3, -.7), (33.8, 37.7-abs(i)*.42), pl("KING", 3+i, 2, .7, .8)); p.block((i*.72-.36, i*.72+.36), (-1.4, -.6), (37.7-abs(i)*.42, 38.1-abs(i)*.42), gold)
        p.block((-.5, .5), (-1.6, -1.1), (34.2, 35.1), pl("RED", 1))
    p.done(); p = P("HEADDRESS_FLOWERS", sc)
    for k in (-1, 1): flower(p, k*4.6, -.9, 34.4, sc, .85)
    p.done(); p = P("HEADDRESS_GOLD", "GOLD")
    for k in (-1, 1):
        p.block(X(k, 6.4, 7.3), (-.9, 0), (35.4, 36.2), gold).block(X(k, 6.0, 6.4), (.4, .9), (30.8, 32.6), gold)
        for i in range(4): p.block(X(k, 3.2+i*.75, 3.8+i*.75), (1.85, 2.2), (33.3+i*.5, 34.2+i*.6), gold)
    p.block((-1.2, 1.2), (4.3, 4.7), (28.4, 29.6), gold).block((-2.1, 2.1), (4.3, 4.6), (28.8, 29.2), gold).done()
    p = P("HEADDRESS_TASSELS", "SILK"); t = s.get("tassel", "JADE")
    for k in (-1, 1): p.block(X(k, 5.9, 6.5), (.35, .95), (27.3, 30.9), fringe(t))
    p.done(); q = P("HAIR_BACK_FLOWER", sc); q.block((-.6, .6), (4.6, 5), (28.5, 29.5), pl(s.get("backf", sc), 2)).done()

# ------------------------------------------------------------------ body
def body(C, s):
    rb = s["robe"]; sty = s.get("style", "official"); fem = s.get("female"); arm = s.get("armor"); long = s.get("length", "long") == "long"
    low = s.get("lower", rb); zlo = s.get("zlo", {"official": 4.6, "lady": 3.0}.get(sty, 3.6) if long else 8.6); under = s.get("under")
    trim = s.get("trim", "GOLD"); slv = s.get("sleeve", rb)
    front_m = s.get("chest"); lap = s.get("lapel", "none"); num = s["_n"]
    motif = None if not front_m else dragon_on(rb) if front_m == "dragon" else badge(front_m, frame=s.get("bframe", "GOLD")) if front_m in ("crane", "bird", "beast", "lion", "geo") else roundel(front_m, *s.get("rnd", ("FOAM", "RED")))
    lady = None
    if s.get("motif"): lady = {k: load_png(os.path.join(MOT, f"{k}_{s['motif']:03d}.png")) for k in ("wback", "wskirt", "wsleeve")}
    def clear(m):                                                       # sheet base colour -> model base colour keeps panels seamless
        c, n = np.unique(m.reshape(-1, 3).round(), axis=0, return_counts=True); b = c[n.argmax()]; o = m.copy(); o[np.abs(m-b).max(-1) < 14] = PAL[rb]; return o
    if lady:
        lady = {k: clear(v) for k, v in lady.items()}
        if s["motif"] in (16, 17): lady["wback"][:, 15:33] = PAL[rb]
    def torso(f, w, h=62):
        a = cloth(w, h, rb, 30+num+len(f))
        if s.get("pattern"): pattern(a, *s["pattern"])
        if arm: studs(a); a[:2] = PAL[trim]
        c = w//2
        if lady:
            if f == "back": paste(a, lady["wback"], (w-48)//2, 10)
            if f == "front": [paste(a, lady["wsleeve"][18:], x, 34) for x in (3, w-23)]
        if f == "front" and lap == "center":
            a[:, c-1:c+1] = PAL[rb]*.62
            if s.get("edge"): a[:, c-3:c-1] = a[:, c+1:c+3] = PAL[s["edge"]]
            for y in range(6, h-4, 11): a[y:y+2, c-4:c+4] = PAL[s.get("button", trim)]
        if f == "front" and lap == "cross":
            e = PAL[s.get("edge", trim)]
            for y in range(0, 34): x = int(c-9+y*.95); a[y, max(0, x-3):x+3] = e; a[y, x+3:x+4] = a[y, x+3:x+4]*.6
            a[34:, c+18:c+20] = PAL[rb]*.62
            for y in range(0, 10): a[y, c+int(9-y):c+int(13-y)] = e
        if f == "front" and lap == "pipa":                              # asymmetric Manchu closing
            e = PAL[s.get("edge", trim)]; g = PAL[s.get("edge2", trim)]
            for x in range(w):
                y = 9 if x > c-8 else 9+int((c-8-x)*1.0); y = min(y, h)
                if x > 3: a[max(0, y-6):y, x] = e; a[y:y+1, x] = g
            a[8:, :5] = e; a[8:, 5:6] = g; a[:5] = e
        if motif is not None and f in ("front", "back") and not (f == "back" and s.get("chest1")):
            m = motif; paste(a, m, (w-m.shape[1])//2, 17 if front_m != "dragon" else 14)
            if f == "front" and sty in ("official", "officer"): a[:, c-1:c] = a[:, c-1:c]*.55
        return a
    tt = lambda z1, z0: (lambda f, w, h: edge(torso(f, w), .72)[round((24-z1)*T):round((24-z1)*T)+h] if f in FACES[:4] else cloth(w, h, rb))
    g = s.get("girth", 0)
    C.part("ROBE_TORSO", "ROBE", "chest").block((-4.35, 4.35), (-2.65-g, 2.65), (18, 24), tt(24, 18)).done()
    C.part("ROBE_WAIST", "ROBE", "spine").block((-4.35, 4.35), (-2.65-g, 2.65), (12.9, 18), tt(18, 12.9)).block((-4.1, 4.1), (-2.4, 2.4), (17.5, 20.3), pl(rb, 3)).done()
    C.part("NECK", "ROBE" if not fem else "SKIN", "chest").block((-2.9, 2.9), (-2.75, 2.9), (23.8, 24.45), pl(s.get("neck", "NAVY"), 3)).done()
    # belt
    bl = s.get("belt")
    if bl:
        p = C.part("BELT", "BELT", "pelvis", "03_ACCESSORIES").block((-4.55, 4.55), (-2.85-g, 2.85), (12.7, 14.1), pl(bl, 7, 3, .65))
        bk = s.get("buckle")
        if bk: p.block((-.85, .85), (-3.1-g, -2.8-g), (12.8, 14.0), pl(bk, 1, 2, .65))
        if s.get("sash"): 
            for x in ((-1.9, -.8), (.0, 1.1)): p.block(x, (-3.55-g, -3.15-g), (8.6+x[1], 13.2), pl(bl, 8, 3, .65), top=(x, (-3.2-g, -2.75-g)))
        p.done()
    C.part("ROBE_JOINT", "ROBE", "pelvis").block((-4.15, 4.15), (-2.45, 2.45), (12.4, 15.5), lambda f, w, h: cloth(w, h, rb, 3)).done()
    # skirts
    hem = s.get("hem"); H = 12.7-zlo; ux = 5.15 if long else 4.95; uy = 3.65 if long else 3.2; fl = s.get("flare", 1)
    def skirt(side):
        def tex(f, w, h):
            if f in ("top", "bottom"): return solid(w, h, rb+"_DARK")
            main = f == ("front" if side < 0 else "back"); a = cloth(w, h, low, 70+num+len(f)); c = (w-1)/2
            if s.get("pattern"): pattern(a, *s["pattern"])
            if arm: studs(a)
            if lady:
                if main: paste(a, lady["wskirt"], (w-42)//2, h-36-9)
                e = PAL[s["edge"]]; k = 7; a[-k:] = e; a[-k-1] = PAL["GOLD"]; a[-1] = PAL["GOLD"]; a[-4, ::3] = PAL["GOLD_LIGHT"]; a[-5, 1::3] = PAL["GOLD"]
                q = a[h//3:]
                if main: q[:, :4] = q[:, -4:] = e; q[:, 4:5] = q[:, -5:-4] = PAL["GOLD"]
                return edge(a, .75)
            tk = 2
            if hem == "wave": waves(a, h-13, *s.get("wavec", ("WAVE_LIGHT", "WAVE", "WAVE_DARK")))
            if hem == "scroll": sc = scroll(w, 9, low, trim, 5, 20); a[-11:-2] = sc
            if hem == "band": a[-9:-2] = PAL[s.get("hemc", trim)]; a[-10] = PAL[trim]
            if hem in ("wave", "scroll", "band", "trim") : a[-tk:] = PAL[trim]; a[-1] = PAL[trim]*.75
            if s.get("slit") and main:                                  # inverted-V opening shows the under-robe
                y0 = int(h*.18)
                for y in range(y0, h):
                    d = 1+(y-y0)/(h-y0)*w*.13
                    for x in range(w):
                        q = abs(x-c)
                        if q < d: a[y, x] = PAL[s.get("slitc", under or low+"_DARK")]*(1 if q > 1 else .8)
                        elif q < d+2: a[y, x] = PAL[trim]
                a[y0-2:y0, int(c-2):int(c+3)] = PAL[trim]
            elif main and lap in ("center",): a[:, int(c):int(c)+2] *= .62
            if s.get("edge") and lap in ("cross", "center") and not hem: a[-3:] = PAL[s["edge"]]
            return edge(a, .7)
        return tex
    ytop = 2.8+g*.8; w0 = 4.5
    for nm, bn, sd in (("F", "skirt.F", -1), ("B", "skirt.B", 1)):
        yr = lambda a, b: tuple(sorted((sd*a, sd*b))); e = g if sd < 0 else 0
        C.part("ROBE_SKIRT_"+nm, "ROBE", bn).block((-ux, ux), yr(.75 if long else .3, uy+e), (zlo, 12.75), skirt(sd), top=((-w0, w0), yr(.12, 2.8+e))).done()
        if under and long:
            zu = s.get("zund", 2.9 if not fem else 2.0)
            def ut(f, w, h):
                a = cloth(w, h, under, 9); c = (w-1)/2
                if s.get("ustripe"):
                    for y in range(h):
                        for x in range(w):
                            if int(abs(x-c)+(h-y)*1.0) % 6 < 2: a[y, x] = PAL[s["ustripe"]]
                return edge(a, .72)
            C.part("UNDERROBE_"+nm, "CLOTH", bn).block((-4.95, 4.95), yr(.8, 3.45+e), (zu, 7.6), ut, top=((-4.7, 4.7), yr(.5, 3.05+e))).done()
    if long: C.part("ROBE_INNER", "NAVY", "pelvis").block((-4.2, 4.2), (-1.2, 1.2), (max(3.4, zlo+.6 if not under else 0), 12.6), pl(under or "NAVY", 3)).done()
    # arms, hands, legs
    cu = s.get("cuff"); wide = s.get("wide", sty in ("official", "lady")); cp = s.get("cuffp", "GOLD"); sh = s.get("shoulder")
    x1, x2, y1 = (7.75, 8.15, 2.2) if wide else (7.45, 7.55, 1.95)
    def sleeve(z1, seed):
        def t(f, w, h):
            if f in ("top", "bottom"): return pl(slv)(f, w, h)
            a = cloth(w, 64, slv, 50+num+len(f)); 
            if s.get("pattern"): pattern(a, *s["pattern"])
            if arm: studs(a)
            if lady: paste(a, lady["wsleeve"], (w-20)//2, 6)
            if sh and f in ("left", "right", "front"):
                yy, xx = np.mgrid[:64, :w]; r = np.hypot(xx-(w-1)/2, yy-13)
                a[(r < 8) & (r > 6.2)] = PAL[sh]; a[(r < 5) & ((xx+yy) % 3 > 0)] = PAL[sh]; a[r < 2] = PAL[slv]
            y = round((24-z1)*T); return edge(a[y:y+h], .72)
        return t
    def cufft(f, w, h):
        if f in ("top", "bottom"): return solid(w, h, cu)
        if s.get("cuffs") == "plain": a = blocky(w, h, cu, cu+"_LIGHT", cu+"_DARK", 3, 5)
        else:
            a = cloth(w, h, cu, 60)
            for i in range(2, w-2):
                for j in range(3):
                    if ["##...##.##..", ".###..#..##.", "...##.###..#"][j][i % 12] == "#": a[5+j*2:7+j*2, i] = PAL[cp]
            a[-2:] = PAL[cp]
        a[:3] = PAL[trim if not s.get("cufft") else s["cufft"]]; return edge(a, .7)
    for sd, k in ((".L", 1), (".R", -1)):
        n = sd[1]
        C.part("SLEEVE_UPPER_"+n, "ROBE", "upper_arm"+sd).block(X(k, 4.4, x1), (-y1+.1, y1-.1), (18, 23.9), sleeve(23.9, 1), top=(X(k, 4.4, 7.05), (-1.95, 1.95))).block(X(k, 4.6, x1-.2), (-1.4, 1.4), (16.75, 18.05), pl(slv, 5)).done()
        roll = s.get("roll")                                            # rolled sleeves show the forearm
        zc = 12.2 if cu else 12.5
        p = C.part("SLEEVE_LOWER_"+n, "ROBE", "forearm"+sd)
        if roll: p.block(X(k, 4.4, x2+.15), (-y1-.1, y1+.1), (15.6, 18), pl(slv, 4), top=(X(k, 4.4, x1), (-y1+.1, y1-.1))).done(); C.part("FOREARM_"+n, "SKIN", "forearm"+sd, "01_CHARACTER_MODEL").block(X(k, 4.65, 7.2), (-1.6, 1.6), (12.3, 15.8), pl(s.get("skin", "SKIN"), 8, 6, .8)).done()
        else: p.block(X(k, 4.4, x2), (-y1, y1), (14.6 if cu else zc, 18), sleeve(18, 2), top=(X(k, 4.4, x1), (-y1+.1, y1-.1))).done()
        if cu and not roll: C.part("CUFF_"+n, "CUFF", "forearm"+sd).block(X(k, 4.3, x2+.35), (-y1-.2, y1+.2), (zc, 14.75), cufft, top=(X(k, 4.35, x2+.05), (-y1-.1, y1+.1))).done()
        if s.get("undercuff"): C.part("UNDERCUFF_"+n, "CLOTH", "forearm"+sd).block(X(k, 4.45, x2+.05), (-y1, y1), (11.6, 12.4), pl(s["undercuff"], 2)).done()
        if arm: 
            p = C.part("PAULDRON_"+n, "ROBE", "upper_arm"+sd, "03_ACCESSORIES")
            def pa(f, w, h): a = studs(cloth(w, h, rb, 8)); a[-3:] = PAL[trim]; a[:2] = PAL[trim]; return edge(a, .7)
            p.block(X(k, 4.45, 8.35), (-2.45, 2.45), (20.3, 24.1), pa, top=(X(k, 4.45, 7.6), (-2.2, 2.2))).done()
        zk = 13 if k else 13; C.part("HAND_"+n, "SKIN", "hand"+sd, "01_CHARACTER_MODEL").block(X(k, 4.65, 8.05 if wide else 7.35), (-1.7, 1.7), (10.4, 12.9), pl(s.get("skin", "SKIN"), 8, 6, .8)).done()
        tr = s.get("trouser", "SHOE"); bt = s.get("boot", "SHOE"); wrap = s.get("wrap")
        C.part("LEG_UPPER_"+n, "CLOTH", "thigh"+sd, "01_CHARACTER_MODEL").block(X(k, .3, 4.15), (-1.95, 1.95), (6.8, 12.4), pl(tr, 70)).done()
        def shin(f, w, h):
            a = cloth(w, h, wrap or bt, 71)
            if wrap: a[::4] *= .72
            return edge(a, .72)
        C.part("LEG_LOWER_"+n, "CLOTH", "shin"+sd, "01_CHARACTER_MODEL").block(X(k, .5, 4.05), (-1.8, 1.8), (1.8, 7), shin).done()
        def boot(f, w, h):
            a = edge(blocky(w, h, bt, bt+"_LIGHT", None, 3, 72, .3), .6); so = s.get("sole", "SOLE")
            if f in FACES[:4]: m = 5; a[-m-1:-1] = PAL[so]; a[-1] = PAL[so]*.5; a[-m-1:, 0] = a[-m-1:, -1] = PAL[so]*.5
            return a
        def heel(f, w, h): return edge(blocky(w, h, "SOLE", None, "PEARL_DARK", 4, 3, .2), .7)
        if fem and s.get("cap") == "liangbatou":
            C.part("SHOE_"+n, "SHOE", "foot"+sd).block(X(k, .6, 4.1), (-1.7, 1.7), (1.3, 2.6), pl(bt, 2)).block(X(k, 1.2, 3.5), (-1.2, 1.2), (0, 1.35), heel).done()
            C.part("SHOE_TOE_"+n, "SHOE", "toe"+sd).block(X(k, .6, 4.1), (-2.9, -1.68), (1.3, 2.2), pl(bt, 3)).done()
        else:
            C.part("BOOT_"+n, "SHOE", "foot"+sd).block(X(k, .45, 4.45), (-1.9, 1.95), (0, 1.9), boot).done()
            C.part("BOOT_TOE_"+n, "SHOE", "toe"+sd).block(X(k, .45, 4.45), (-3.0, -1.88), (0, 1.75), boot).done()
def pattern(a, kind, c):
    h, w = a.shape[:2]
    for y in range(h):
        for x in range(w):
            if kind == "coin" and ((x % 12-6)**2+(y % 12-6)**2 in range(9, 17)): a[y, x] = PAL[c]
            if kind == "stripe" and x % 6 == 0: a[y, x] = PAL[c]
            if kind == "check" and (x % 8 == 0 or y % 8 == 0): a[y, x] = PAL[c]
            if kind == "flower" and (abs(x % 14-6)+abs((y+(x//14 % 2)*7) % 14-6)) in (1, 2): a[y, x] = PAL[c]
            if kind == "patch" and ((x//9)*5+(y//9)*3) % 11 == 0: a[y, x] = PAL[c]

# ------------------------------------------------------------------ collars, beads, extras
def collar(C, s):
    k = s.get("collar"); rb = s["robe"]
    def yoke(name, sy, rows, bg, fg, tr="GOLD", y=3.05, bone="chest"):
        p = C.part(name, "CLOTH", bone); full = scroll(round(2*max(r for *_, r in rows)*T), 26, bg, fg); zt = rows[0][0]
        for n, (z1, z0, r) in enumerate(rows):
            nx = rows[n+1][2] if n+1 < len(rows) else 0; last = n+1 == len(rows)
            def tex(f, w, h, z1=z1, r=r, nx=nx, last=last, n=n):
                if f in ("front", "back"):
                    yy = round((zt-z1)*T); x = full.shape[1]//2-w//2; a = full[yy:yy+h, x:x+w].copy(); e = round((r-nx)*T)+2 if not last else 3
                    if last: a[-2:] = PAL[tr]
                    a[:, :e] = a[:, w-e:] = PAL[tr]; a[-1, :e] = a[-1, w-e:] = PAL[tr+"_DARK"]; a[:, 0] = a[:, -1] = PAL[tr+"_DARK"]; return a
                if f == "top" and n == 0: a = scroll(w, h, bg, fg); a[:, :3] = a[:, -3:] = PAL[tr]; return a
                return edge(solid(w, h, tr), .65)
            p.block((-r, r), (-y, .02) if sy < 0 else (.02, y), (z0, z1), tex)
        return p
    if k == "stepped":
        bg, fg = s.get("collarc", ("SKYF", "FOAM"))
        yoke("COLLAR_FRONT", -1, [(24.35, 23.5, 7.2), (23.5, 23.0, 6.5), (23.0, 22.5, 5.7), (22.5, 22.0, 4.7)], bg, fg).done()
        yoke("COLLAR_BACK", 1, [(24.35, 23.5, 7.2), (23.5, 23.0, 6.7), (23.0, 22.5, 6.2), (22.5, 21.9, 5.5), (21.9, 21.2, 4.6)], bg, fg).done()
    if k == "pointed":                                                  # wide gold shoulder collar, red-lined raised tips
        bg, fg = s.get("collarc", (rb, "GOLD"))
        yoke("COLLAR_FRONT", -1, [(24.4, 23.6, 7.7), (23.6, 23.0, 6.6), (23.0, 22.4, 5.0)], bg, fg).done()
        yoke("COLLAR_BACK", 1, [(24.4, 23.6, 7.7), (23.6, 20.9, 6.3)], bg, fg).done()
        p = C.part("COLLAR_TIPS", "CLOTH", "chest")
        for d in (-1, 1):
            p.turn(d*28, "Y", (d*7.4, 0, 24.2)); rl = s.get("tipc", "RED")
            p.block(X(d, 7.3, 9.4), (-2.2, 2.2), (24.0, 24.4), pl("GOLD", 2, 3, .65), top=(X(d, 7.3, 9.3), (-2.1, 2.1))).block(X(d, 7.3, 9.1), (-2.0, 2.0), (23.2, 24.0), pl(rl, 2)); p.M = Matrix()
        p.done()
    if k == "scallop":
        yoke("COLLAR_FRONT", -1, [(24.3, 23.6, 7.0), (23.6, 23.1, 6.0)], rb, "GOLD_DARK").done(); yoke("COLLAR_BACK", 1, [(24.3, 23.6, 7.0), (23.6, 23.0, 6.4), (23.0, 22.5, 5.2)], rb, "GOLD_DARK").done()
    if k == "epaulette":
        p = yoke("COLLAR_FRONT", -1, [(24.3, 23.75, 7.3)], rb, rb+"_LIGHT"); 
        for d in (-1, 1): p.block(X(d, 5.6, 8.2), (-2.5, 2.5), (23.5, 24.25), pl("GOLD", 4, 2, .6))
        p.done(); yoke("COLLAR_BACK", 1, [(24.3, 23.75, 7.3), (23.75, 23.0, 6.2)], rb, rb+"_LIGHT").done()
    if k == "round":                                                    # women's round embroidered collar
        c = s["edge"]; yoke("COLLAR_BACK", 1, [(24.3, 23.6, 4.6), (23.6, 22.9, 3.9)], c, "GOLD", "GOLD", 2.95).done(); yoke("COLLAR_FRONT", -1, [(24.3, 23.7, 4.4)], c, "GOLD", "GOLD", 2.95).done()
    if k == "plain": yoke("COLLAR", -1, [(24.35, 23.6, 3.9)], "WAVE", "WAVE_LIGHT", "WAVE").done()
    if k == "cape":                                                     # short shoulder cape for field officers
        c = s.get("capec", "RED"); p = C.part("CAPE", "CLOTH", "chest").block((-5.6, 5.6), (2.7, 3.3), (11.5, 24), pl(c, 4, 4, .7), top=((-4.6, 4.6), (2.7, 3.2))); p.block((-4.8, 4.8), (-2.9, 3.2), (23.6, 24.3), pl(c, 5, 4, .7)).done()
def beads(C, s):
    b = s.get("beads")
    if not b: return
    fem = s.get("female"); alt = s.get("beads2"); g = s.get("girth", 0)
    def tx(c):
        def t(f, w, h): a = edge(solid(w, h, c), .72); a[1:2, 1:3] = PAL[c+"_LIGHT"]; return a
        return t
    p = C.part("COURT_BEADS", "BEAD", "chest", "03_ACCESSORIES"); pts = []; zl = 17.35 if not fem else 19.6; y = -3.0-g
    for k in (-1, 1):
        pts += [(k*3.05 if not fem else k*2.5, -3.35-g if z > 21.8 else y, z) for z in np.arange(23.6, zl+.3, -.78)]
        q = 1 if not fem else .82; pts += [(k*2.9*q, y, zl), (k*2.55*q, y, zl-.7), (k*2.0*q, y, zl-1.3), (k*1.35*q, y, zl-1.75), (k*.62*q, y, zl-2)]
        pts += [(k*3.05, yy, 24.75) for yy in (-2.9, -2.15)]
        if not fem: pts += [(k*x, 3.4, z) for x, z in ((3.7, 23.9), (3.1, 23.35), (2.45, 22.95), (1.75, 22.7), (1.05, 22.55))]+[(k*3.55, yy, 24.75) for yy in (2.4, 3.1)]
    for i, (x, yy, z) in enumerate(pts): p.block((x-.34, x+.34), (yy-.34, yy+.34), (z-.34, z+.34), tx(alt if alt and i % 7 == 6 else b))
    p.done()
    t = s.get("pendant")
    if t: C.part("BEAD_PENDANT", "SILK", "chest", "03_ACCESSORIES").block((-.5, .5), (y-.35, y+.3), (zl-3.1, zl-2.3), pl("JADE", 1)).block((-.4, .4), (y-.3, y+.2), (zl-6.2, zl-3.1), fringe(t)).done()
def extras(C, s):
    """waist items, held props, back items and garments listed in the roster entry."""
    g = s.get("girth", 0)
    for i, it in enumerate(s.get("waist", ())): PR.make(C, f"WAIST_{i+1}_{it[0]}", PR.WAIST[it[0]], it[2:] , (it[1], -3.15-g, 12.9), 1, "skirt.F" if it[0] != "sabre" and it[0] != "sword" else "pelvis", it[0])
    for h, k in (("right", -1), ("left", 1)):
        it = s.get(h)
        if it: it = (it,) if isinstance(it, str) else it; PR.make(C, "PROP_"+it[0], PR.HELD[it[0]], it[1:], (k*6.2, 0, 11.5), k, "prop."+("R" if k < 0 else "L"), it[0])
    for it in s.get("back", ()): PR.make(C, "BACK_"+it[0], PR.BACK[it[0]], it[1:], (0, 2.7, 19), 1, "chest", it[0])
    ap = s.get("apron")
    if ap:
        t = pl(ap, 5, 4, .75); C.part("APRON", "CLOTH", "skirt.F").block((-3.9, 3.9), (-4.05, -3.6), (4.4, 12.9), t, top=((-3.9, 3.9), (-3.25, -2.75))).done()
        if s.get("bib"): C.part("APRON_BIB", "CLOTH", "chest").block((-2.9, 2.9), (-3.0, -2.6), (14, 22), t).done()
    v = s.get("vest")
    if v:
        def vt(f, w, h):
            a = cloth(w, h, v, 6); e = PAL[s.get("vestc", "GOLD")]
            if f in ("front", "back"):
                a[:2] = a[-2:] = e; a[:, :2] = a[:, -2:] = e
                if f == "front" and not s.get("vestm"): a[:, w//2-2:w//2+2] = e; a[:, w//2] = PAL[v+"_DARK"]
                if s.get("vestm"): m = roundel(*s["vestm"]); paste(a, m, (w-m.shape[1])//2, 8)
            return edge(a, .75)
        C.part("VEST", "CLOTH", "chest").block((-4.75, 4.75), (-3.0-g, 3.0), (17.2, 24.15), vt).done(); C.part("VEST_LOWER", "CLOTH", "spine").block((-4.75, 4.75), (-2.98-g, 2.98), (13.4 if not s.get("belt") else 14.1, 17.3), lambda f, w, h: edge(cloth(w, h, v, 7), .75)).done()

# ------------------------------------------------------------------ actions
LONG = {"spear", "halberd", "banner", "bow", "matchlock", "crook", "staff", "broom", "hoe", "ramrod", "umbrella", "oar", "sign", "lanternpole", "ruler"}
TILT = {"spear", "halberd", "matchlock", "axe", "mace", "sabre", "ramrod", "linstock", "hammer", "ladle", "cleaver", "brush", "baton", "whip", "mallet", "duster", "plane", "horsebrush", "whisk", "fan"}
HALF = {"hoe", "broom", "oar", "crook", "umbrella", "ruler"}             # these lean with the arm; everything else is carried level
def actions(C, s):
    nm = lambda h: (s[h] if isinstance(s[h], str) else s[h][0]) if s.get(h) else None
    R, L = nm("right"), nm("left"); stiff = {".R": R in LONG, ".L": L in LONG}; long = s.get("length", "long") == "long"
    lev = lambda n: 0 if n in TILT or not n else .6 if n in HALF else 1
    def level(k):
        for sd, n in ((".R", R), (".L", L)):
            if lev(n): k["prop"+sd] = dict(rx=-lev(n)*(k.get("upper_arm"+sd, {}).get("rx", 0)+k.get("forearm"+sd, {}).get("rx", 0)))
        return k
    sk = lambda f, b: {"skirt.F": dict(rx=-f), "skirt.B": dict(rx=b)}; Q = lambda v: {"queue.1": dict(rx=v)}
    def step(t):
        q = math.sin(t); f = lambda x: max(0, x); a = 20 if not s.get("female") else 12
        k = {"chest": dict(rz=3*q), "head": dict(rz=-3*q), **sk((13 if long else 9)+6*abs(q), (10 if long else 7)+6*abs(q)), **Q(2+2*abs(q)), "feather": dict(rx=3*abs(q))}
        for b, g in ((".L", q), (".R", -q)):
            k["thigh"+b] = dict(rx=-1.1*a*g); k["shin"+b] = dict(rx=.7*a*f(-g)+4); k["foot"+b] = dict(rx=-4*f(g)); o = -1 if b == ".L" else 1
            k["upper_arm"+b] = dict(rx=0 if stiff[b] else a*g, ry=5*o); k["forearm"+b] = dict(rx=0 if stiff[b] else -14)
        return level(k)
    C.action("WALK", {1+3*i: step(2*math.pi*i/8) for i in range(9)})
    idle = lambda q: {"chest": dict(rx=.8*q), "head": dict(rx=-1.2*q, rz=2*q), "upper_arm.L": dict(ry=-3-q*(not stiff[".L"])), "upper_arm.R": dict(ry=3+q*(not stiff[".R"])), "queue.2": dict(rx=1.5*q), "feather": dict(rx=2*q)}
    C.action("IDLE", {1: idle(0), 31: idle(1), 61: idle(0)})
    bow = lambda q: {"spine": dict(rx=20*q), "chest": dict(rx=18*q), "head": dict(rx=12*q), "upper_arm.L": dict(rx=-38*q), "upper_arm.R": dict(rx=-38*q), "forearm.L": dict(rx=-40*q, rz=-34*q), "forearm.R": dict(rx=-40*q, rz=34*q), **sk(4*q, 2*q), **Q(-22*q)}
    C.action("BOW", {1: bow(0), 13: bow(1), 31: bow(1), 45: bow(0)}, hide_props=True)
    if s.get("female"):
        c = lambda q: {**{f"thigh{b}": dict(rx=-34*q) for b in (".L", ".R")}, **{f"shin{b}": dict(rx=60*q) for b in (".L", ".R")}, **{f"foot{b}": dict(rx=-26*q) for b in (".L", ".R")}, "head": dict(rx=12*q), "upper_arm.L": dict(rx=-14*q), "upper_arm.R": dict(rx=-14*q), "forearm.L": dict(rx=-46*q, rz=-42*q), "forearm.R": dict(rx=-46*q, rz=42*q), **sk(26*q, 20*q)}
        C.action("CURTSY", {1: c(0), 7: c(.5), 13: c(1), 31: c(1), 38: c(.5), 45: c(0)}, hide_props=True)
    elif s.get("greet") == "one_knee":
        c = lambda q: {"thigh.L": dict(rx=-88*q), "shin.L": dict(rx=88*q), "thigh.R": dict(rx=4*q), "shin.R": dict(rx=86*q), "foot.R": dict(rx=0), "chest": dict(rx=12*q), "head": dict(rx=12*q), "upper_arm.R": dict(rx=-12*q), "forearm.R": dict(rx=-12*q), "upper_arm.L": dict(rx=-36*q), "forearm.L": dict(rx=-28*q), **sk(62*q, 44*q), **Q(-12*q)}
        C.action("SALUTE_KNEEL", {1: c(0), 4: c(.25), 7: c(.5), 10: c(.75), 13: c(1), 37: c(1), 40: c(.75), 43: c(.5), 46: c(.25), 49: c(0)}, everything=True, hide_props=True)
    else:
        kn = lambda q, b=0: {**{f"thigh{x}": dict(rx=(-4-22*b)*q) for x in (".L", ".R")}, **{f"shin{x}": dict(rx=(92+20*b)*q) for x in (".L", ".R")}, "pelvis": dict(rx=14*b), "spine": dict(rx=34*b), "chest": dict(rx=30*b), "head": dict(rx=8*b), "upper_arm.L": dict(rx=-12*q-62*b), "upper_arm.R": dict(rx=-12*q-62*b), "forearm.L": dict(rx=-46*q+16*b, rz=-40*q*(1-b)), "forearm.R": dict(rx=-46*q+16*b, rz=40*q*(1-b)), **sk(56*q+22*b, 58*q-14*b), **Q(-34*b)}
        C.action("KOWTOW", {1: kn(0), 4: kn(.25), 7: kn(.5), 10: kn(.75), 13: kn(1), 25: kn(1), 29: kn(1, .25), 33: kn(1, .5), 37: kn(1, .75), 41: kn(1, 1), 53: kn(1, 1), 57: kn(1, .75), 61: kn(1, .5), 65: kn(1, .25), 69: kn(1), 72: kn(.75), 75: kn(.5), 78: kn(.25), 81: kn(0)}, everything=True, hide_props=True)
    A = lambda r=(0, 0), l=(0, 0), **k: level({"upper_arm.R": dict(rx=r[0]), "forearm.R": dict(rx=r[1], rz=k.pop("rin", 0)), "upper_arm.L": dict(rx=l[0]), "forearm.L": dict(rx=l[1], rz=-k.pop("lin", 0)), **k})
    act = s.get("act", "PRESENT")
    if act == "PRESENT": C.action(act, {1: A((-20, -52), (-20, -52), rin=30, lin=30), 25: A((-24, -58), (-24, -58), rin=30, lin=30, head=dict(rx=5)), 49: A((-20, -52), (-20, -52), rin=30, lin=30)})
    if act == "WORK": C.action(act, {1: A((-30, -40), (-28, -50), lin=25, spine=dict(rx=6)), 13: A((-62, -52), (-28, -50), lin=25, spine=dict(rx=2)), 25: A((-30, -40), (-28, -50), lin=25, spine=dict(rx=6))})
    if act == "GUARD": C.action(act, {1: A(), 13: A((-34, -44), (-24, -48), lin=30, chest=dict(rz=8)), 31: A((-34, -44), (-24, -48), lin=30, chest=dict(rz=8)), 45: A()})
    if act == "STRIKE": C.action(act, {1: A((-20, -30)), 9: A((-120, -20), chest=dict(rz=-8)), 17: A((-46, -10), chest=dict(rz=8, rx=6)), 33: A((-20, -30))})
    if act == "DRAW": C.action(act, {1: A(l=(-20, 0)), 13: A((-78, -10), (-84, 0), rin=20), 29: A((-80, -86), (-86, 0), rin=48, chest=dict(rz=-14), head=dict(rz=14)), 41: A((-78, -10), (-84, 0), rin=20), 53: A(l=(-20, 0))})
    if act == "AIM": C.action(act, {1: A(), 13: A((-60, -30), (-66, -18), lin=34), 37: A((-60, -30), (-66, -18), lin=34, head=dict(rz=-4, rx=4)), 49: A()})
    if act == "POINT": C.action(act, {1: A(), 13: A((-8, -14), (-88, 0), chest=dict(rz=-8)), 31: A((-8, -14), (-92, 0), chest=dict(rz=-8)), 45: A()})
    if act == "GREET": C.action(act, {1: A(), 13: A((-34, -72), (-34, -72), rin=44, lin=44, head=dict(rx=6)), 31: A((-38, -78), (-38, -78), rin=44, lin=44, chest=dict(rx=8), head=dict(rx=8)), 45: A()}, hide_props=True)
    if act == "RIDE":
        r = lambda q: {**A((-26, -44+3*q), (-26, -44+3*q), rin=20, lin=20), **{f"thigh{b}": dict(rx=-62, rz=22*o) for b, o in ((".L", 1), (".R", -1))}, **{f"shin{b}": dict(rx=62) for b in (".L", ".R")}, "spine": dict(rx=4+3*q), **sk(60, 34)}
        C.action(act, {1: r(0), 13: r(1), 25: r(0)}, hide_props=False)
def extra_bones(s):
    b = [("skirt.F","pelvis",(0,-1.4,12.6),(0,-2.2,3)), ("skirt.B","pelvis",(0,1.4,12.6),(0,2.2,3)), ("queue.1","head",(0,4.4,26.5),(0,4.3,23.3)), ("queue.2","queue.1",(0,4.3,23.3),(0,4.3,20.1)),
         ("queue.3","queue.2",(0,4.3,20.1),(0,4.3,13)), ("feather","head",(0,5.5,32.4),(0,7.7,27))]
    return b+[("prop.L","hand.L",(6.2,0,11.5),(6.2,-2,11.5)), ("prop.R","hand.R",(-6.2,0,11.5),(-6.2,-2,11.5))]

def build(s, out):
    for d in ("textures", "exports", "renders", "scripts"): os.makedirs(os.path.join(out, d), exist_ok=True)
    s = dict(s); s.setdefault("_n", sum(map(ord, s["id"])) % 97)
    C = Character(s["id"], out); head(C, s); headwear(C, s); body(C, s); collar(C, s); beads(C, s); extras(C, s)
    C.finish_materials(("GOLD", "STEEL")); C.rig(extra=extra_bones(s)); actions(C, s); C.stage()
    bpy.context.preferences.filepaths.save_version = 0
    bpy.context.scene["character_id"] = s["id"]; bpy.context.scene["display_name"] = s["name"]
    f = os.path.join(out, s["id"]+".blend"); bpy.ops.wm.save_as_mainfile(filepath=f); bpy.ops.file.make_paths_relative(); bpy.ops.wm.save_mainfile(); return C
