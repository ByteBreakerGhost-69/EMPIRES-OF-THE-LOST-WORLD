"""Physical checks on the voxel model: support, light, dark floors, and routes a character of 0.6 x 1.95 blocks can walk without jumping."""
import collections, json
from pathlib import Path
from jg_blocks import *
import jingren_model as m
FACTS = json.loads(Path(__file__).with_name('BLOCK_FACTS.json').read_text(encoding='utf-8'))['blocks']; AIR = 'minecraft:air'
def cells(): return {p: v[0] for p, v in m.build().items() if v[0] != AIR}
def light(s):
    if palace(s): return 0 if 'lit=false' in s else palace(s)['light']
    n, p = split(s); k = FACTS.get(n, {}).get('light', 0); return 3*int(p['candles']) if n.endswith('candle') and p['lit'] == 'true' else k
def clear(s): return not s or bool(palace(s) and palace(s)['clear']) or 'pink_petals' in s or 'glass' in s or '_trapdoor' in s or 'carpet' in s or any(k in s for k in ('lantern', 'chain', 'candle', 'potted', '_bed[', '_sign', 'decorated_pot', 'brewing', 'lectern', 'cauldron', ':chest', 'water['))
def lightmap(C):
    """Block light by flood fill. Slabs, stairs and roof pieces count as opaque, so the result is never too bright."""
    X, Z = m.SIZE; L = {}; q = collections.deque()
    for p, s in C.items():
        if light(s): L[p] = light(s); q.append(p)
    q = collections.deque(sorted(q, key=lambda p: -L[p]))
    while q:
        p = q.popleft(); v = L[p]-1
        if v < 1: continue
        for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            n = (p[0]+d[0], p[1]+d[1], p[2]+d[2])
            if 0 <= n[0] < X and 0 <= n[2] < Z and m.YMIN <= n[1] < m.YMAX and L.get(n, 0) < v and clear(C.get(n)): L[n] = v; q.append(n)
    return L
def floating(C):
    """Blocks without a chain of touching blocks down to the ground (y 64 or lower)."""
    seen = {p for p in C if p[1] <= 64}; q = collections.deque(seen)
    while q:
        x, y, z = q.popleft()
        for n in ((x+1, y, z), (x-1, y, z), (x, y+1, z), (x, y-1, z), (x, y, z+1), (x, y, z-1)):
            if n in C and n not in seen: seen.add(n); q.append(n)
    return sorted(set(C)-seen)
def hanging(C):
    bad = []
    for (x, y, z), s in C.items():
        n, p = split(s); up, dn = C.get((x, y+1, z)), C.get((x, y-1, z)); face = lambda t, side: t and (solid(t) or any(b[0] <= 7 and b[3] >= 9 and b[2] <= 7 and b[5] >= 9 and b[1 if side == 'under' else 4] == (0 if side == 'under' else 16) for b in boxes(t)))
        if n.endswith(':lantern') and not (face(up, 'under') if p['hanging'] == 'true' else face(dn, 'top')): bad.append(((x, y, z), s, up if p['hanging'] == 'true' else dn))
        if any(k in n for k in ('carpet', 'potted', 'candle')) and not dn: bad.append(((x, y, z), s, dn))
        if palace(s) and not palace(s)['full']:
            k = n[8:]; f = DIRS[OPP[p['facing']]]; back = C.get((x+f[0], y, z+f[1])); lean = k.startswith(('board_', 'painting_', 'calligraphy', 'hanging_herbs', 'gate_leaf', 'palace_door_leaf', 'broom_rack')); hang = k.startswith(('palace_lantern', 'tablet_', 'gate_board_', 'dougong', 'eave_rafters'))
            if hang and not up or lean and not back or k == 'palace_lantern' and not face(up, 'under') or not hang and not lean and k not in ('palace_window', 'palace_door_skirt', 'dragon_ceiling', 'well_winch', 'palace_door', 'palace_door_lower', 'gate_door', 'palace_mirror_crown') and not k.startswith('bed_canopy') and not (dn and face(dn, 'top')): bad.append(((x, y, z), s, up if hang else back if lean else dn))
        if palace(s): continue
        if '_wall_sign' in n: f = DIRS[OPP[p['facing']]]; b = C.get((x+f[0], y, z+f[1])); bad += [] if b and solid(b) else [((x, y, z), s, b)]
        if n.endswith('_bed'): f = DIRS[p['facing']]; k = 1 if p['part'] == 'foot' else -1; o = C.get((x+k*f[0], y, z+k*f[1]), ''); bad += [] if o.startswith(n) and split(o)[1]['part'] != p['part'] and split(o)[1]['facing'] == p['facing'] else [((x, y, z), s, o)]
    return bad
def spans(C):
    """Largest horizontal distance (blocks) from a roof tile to the nearest purlin, beam or wall under the same roof, measured down the slope."""
    out = {}
    for h in m.H.values(): k = sorted({0, h.W, *h.purlins}); out[h.id] = max(b-a-1 for a, b in zip(k, k[1:]))
    return out
# --- walking
def tops(s):
    """Heights (0..1) at which each side of the cell can be entered; None = blocked."""
    n, p = split(s)
    if passable(s): return {d: 0 for d in DIRS}
    if n.endswith('_trapdoor') and p['open'] == 'true': return 'thin'
    if n.endswith('_slab') and p['type'] == 'bottom': return {d: .5 for d in DIRS}
    if n.endswith('_stairs') and p['half'] == 'bottom': return {d: 1 if d == p['facing'] else .5 if d == OPP[p['facing']] else (.5, 1) for d in DIRS}
    return {d: 1 for d in DIRS} if boxes(s)[0][4] == 16 or not solid(s) else {d: 1 for d in DIRS}
FURN = ('barrel', 'chest', 'bookshelf', 'loom', 'smoker', 'furnace', 'cauldron', 'pot', '_bed', 'lectern', 'crafting', 'lantern', 'candle', 'brewing', 'composter', 'dark_oak', 'leaves', 'yellow_glazed', 'chiseled_stone', 'stairs[facing=south,half=top', 'half=top')
def surfaces(C):
    """Standing places: (x, z, floor cell y) -> entry heights per side, where 2 blocks of head room are free."""
    P = {}; free = lambda x, y, z: (lambda s: not s or passable(s) or '_trapdoor[' in s and 'open=true' in s)(C.get((x, y, z)))
    for (x, y, z), s in C.items():
        if not 63 <= y <= 70 or palace(s) and not palace(s)['full'] or any(k in s for k in FURN) or 'glass' in s or passable(s) or '_trapdoor' in s: continue
        t = tops(s); half = isinstance(t, dict) and any(v == .5 or isinstance(v, tuple) for v in t.values())
        if free(x, y+1, z) and free(x, y+2, z): P[x, z, y] = t
        elif half and '_slab' in s and free(x, y+1, z) and C.get((x, y+2, z), '').endswith('type=top,waterlogged=false]'): P[x, z, y] = t
    return P
def neighbours(P, n):
    x, z, y = n; t = P[n]; L = lambda v: v if isinstance(v, tuple) else (v,)
    for d, (dx, dz) in DIRS.items():
        for yy in (y, y+1, y-1):
            q = P.get((x+dx, z+dz, yy))
            if q and min(abs((yy+b)-(y+a)) for a in L(t[d]) for b in L(q[OPP[d]])) <= .5: yield (x+dx, z+dz, yy)
def distances(P, start):
    D = {start: 0}; q = collections.deque([start])
    while q:
        n = q.popleft()
        for k in neighbours(P, n):
            if k not in D: D[k] = D[n]+1; q.append(k)
    return D
def path(P, a, b):
    D = distances(P, a); r = [b]
    if b not in D: return None
    while r[-1] != a: r.append(min((k for k in neighbours(P, r[-1]) if k in D), key=lambda k: (D[k], k)))
    return r[::-1]
def spawn_floors(C):
    """Cells whose top can carry a monster: a full, sturdy top face with two empty cells above. The custom roof tiles are specified as never spawnable. Checked against BlockState.isValidSpawn in minecraft_check."""
    e = lambda p: p not in C or '_wall_sign' in C[p] or bool(palace(C[p]) and passable(C[p]) and 'carpet' not in C[p]) or 'pink_petals' in C[p]; N = ('minecraft:water', '_leaves', 'yellow_glazed', 'glass', 'composter')     # a carpet keeps monsters away
    return sorted((x, y, z) for (x, y, z), s in C.items() if z >= 3 and e((x, y+1, z)) and e((x, y+2, z)) and not any(n in s for n in N) and light(s) < 14 and not (palace(s) and not palace(s)['full']) and (boxes(s) == FULL or 'type=top' in s or 'half=top' in s and '_stairs' in s))
def dark(C, L):
    """Floors where monsters could appear at night: spawnable and without block light."""
    return [p for p in spawn_floors(C) if not L.get((p[0], p[1]+1, p[2]))]
