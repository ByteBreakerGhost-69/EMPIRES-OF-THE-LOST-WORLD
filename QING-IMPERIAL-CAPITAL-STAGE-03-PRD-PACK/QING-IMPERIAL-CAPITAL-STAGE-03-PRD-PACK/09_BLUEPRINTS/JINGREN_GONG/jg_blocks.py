"""Block states used by the Jingren Gong blueprint: full property lists, shapes in 1/16 block, and vanilla stair corner rules.
Property names and values of vanilla blocks come from the Minecraft 1.21.1 classes (BLOCK_FACTS.json); the empires:* blocks are specified in custom_blocks.py."""
import re
import palace_blocks as pb
DIRS = {'north': (0, -1), 'south': (0, 1), 'west': (-1, 0), 'east': (1, 0)}; OPP = dict(north='south', south='north', west='east', east='west'); CW = dict(north='east', east='south', south='west', west='north'); CCW = {v: k for k, v in CW.items()}
W = dict(waterlogged='false')
# defaults per family, first match wins; anything else has no properties
FAMILY = [(r'_trapdoor$', dict(facing='north', half='bottom', open='false', powered='false', **W)), (r'_stairs$', dict(facing='north', half='bottom', shape='straight', **W)), (r':yellow_glazed_tile_slab$', dict(axis='x', type='bottom', **W)), (r':yellow_glazed_tile$', dict(axis='x')), (r'_slab$', dict(type='bottom', **W)), (r'(_log|_wood)$', dict(axis='y')), (r':pink_petals$', dict(facing='north', flower_amount='4')), (r':lantern$', dict(hanging='false', **W)), (r':chain$', dict(axis='y', **W)), (r'candle$', dict(candles='1', lit='true', **W)), (r'_bed$', dict(facing='north', occupied='false', part='foot')), (r':barrel$', dict(facing='up', open='false')), (r':chest$', dict(facing='north', type='single', **W)), (r':(loom|decorated_pot)$', dict(facing='north')), (r':lectern$', dict(facing='north', has_book='false', powered='false')), (r':(smoker|furnace)$', dict(facing='north', lit='false')), (r'_wall_sign$', dict(facing='south', **W)), (r':water_cauldron$', dict(level='3')), (r':water$', dict(level='0')), (r'_leaves$', dict(distance='1', persistent='true', **W)),
          (r':grass_block$', dict(snowy='false')), (r':yellow_glazed_eave$', dict(facing='south', shape='straight')), (r':yellow_glazed_ridge$', dict(axis='x')), (r':yellow_glazed_ridge_end$', dict(facing='west')), (r':yellow_glazed_slope_ridge$', dict(facing='north', profile='stairs')), (r':yellow_glazed_hip_ridge$', dict(corner='ne', figure='0', profile='stairs'))]
EXTRA = {'decorated_pot': dict(cracked='false', **W), 'brewing_stand': dict(has_bottle_0='false', has_bottle_1='false', has_bottle_2='false'), 'composter': dict(level='0'), 'flower_pot': {}}
def S(name, **kw):
    """Canonical state string with every property written out."""
    n = name if ':' in name else 'minecraft:'+name; p = {}
    if n[8:] in pb.DEF and n.startswith('empires:'): p = dict(facing='north', **{k: d for k, (d, _) in pb.states(n[8:]).items()}); assert set(kw) <= set(p), (n, kw); p.update({k: str(v) for k, v in kw.items()}); return n+'['+','.join(f'{k}={p[k]}' for k in sorted(p))+']'
    for rx, d in FAMILY:
        if re.search(rx, n): p = dict(d); break
    p.update(EXTRA.get(n.split(':')[1], {})); bad = set(kw)-set(p); assert not bad, (n, bad); p.update({k: str(v) for k, v in kw.items()})
    return n+('['+','.join(f'{k}={p[k]}' for k in sorted(p))+']' if p else '')
def split(s): n, _, r = s.partition('['); return n, dict(q.split('=') for q in r[:-1].split(',')) if r else {}
def setp(s, **kw): n, p = split(s); p.update(kw); return n+'['+','.join(f'{k}={p[k]}' for k in sorted(p))+']'
T = lambda k='', **kw: S('empires:yellow_glazed_'+k, **kw)
Q = lambda k, facing='north', **kw: S('empires:'+k, facing=facing, **kw)                     # a palace block; its front looks to facing
palace = lambda s: pb.DEF.get(s.partition('[')[0][8:]) if s.startswith('empires:') else None
def turn(b, f):
    for _ in range(dict(north=0, east=1, south=2, west=3)[f]): b = (16-b[5], b[1], b[0], 16-b[2], b[4], b[3])+tuple(b[6:])
    return b
# --- shapes: lists of boxes (x0, y0, z0, x1, y1, z1) in sixteenths
FULL = [(0, 0, 0, 16, 16, 16)]; HALF = dict(north=(0, 0, 0, 16, 16, 8), south=(0, 0, 8, 16, 16, 16), west=(0, 0, 0, 8, 16, 16), east=(8, 0, 0, 16, 16, 16))
def cut(a, b): c = tuple(max(a[i], b[i]) for i in range(3))+tuple(min(a[i], b[i]) for i in range(3, 6)); return c if all(c[i] < c[i+3] for i in range(3)) else None
def stair_boxes(f, half, shape):
    side = CCW[f] if shape.endswith('left') else CW[f]; up = [HALF[f]] if shape == 'straight' else [cut(HALF[f], HALF[side])] if shape.startswith('outer') else [HALF[f], cut(HALF[OPP[f]], HALF[side])]
    lo, hi = ((0, 8), (8, 16)) if half == 'bottom' else ((8, 16), (0, 8)); return [(0, lo[0], 0, 16, lo[1], 16)]+[(a, hi[0], c, d, hi[1], f_) for a, _, c, d, _, f_ in up]
def ridge_box(facing, a, b, y0, y1): return dict(north=(a, y0, 0, b, y1, 16), south=(a, y0, 0, b, y1, 16), west=(0, y0, a, 16, y1, b), east=(0, y0, a, 16, y1, b))[facing]
def boxes(s):
    n, p = split(s); k = n.split(':')[1]
    if palace(s): return FULL if pb.DEF[k]['full'] else [turn(b, p['facing'])[:6] for b in pb.look(k, p)[1]]
    if k == 'pink_petals': return [(0, 0, 0, 16, 2, 16)]
    if k.endswith('_slab'): return FULL if p['type'] == 'double' else [(0, 0, 0, 16, 8, 16) if p['type'] == 'bottom' else (0, 8, 0, 16, 16, 16)]
    if k.endswith('_stairs'): return stair_boxes(p['facing'], p['half'], p['shape'])
    if k.endswith('_trapdoor'):
        if p['open'] == 'false': return [(0, 0, 0, 16, 3, 16) if p['half'] == 'bottom' else (0, 13, 0, 16, 16, 16)]
        return [dict(north=(0, 0, 13, 16, 16, 16), south=(0, 0, 0, 16, 16, 3), west=(13, 0, 0, 16, 16, 16), east=(0, 0, 0, 3, 16, 16))[p['facing']]]
    if k == 'yellow_glazed_eave': return [(0, 0, 0, 16, 8, 16)]
    if k == 'yellow_glazed_ridge': return [(4, 0, 0, 12, 14, 16) if p['axis'] == 'z' else (0, 0, 4, 16, 14, 12)]
    if k == 'yellow_glazed_ridge_end': f = p['facing']; return [ridge_box(f, 4, 12, 0, 14), cut((3, 0, 3, 13, 24, 13), (0, 0, 0, 16, 24, 16))]
    if k == 'yellow_glazed_slope_ridge':
        f = p['facing']; q = p['profile']; r = lambda y0, y1: ridge_box(f, 5, 11, y0, y1)
        if q != 'stairs': return [r(-8, -2) if q == 'lower' else r(0, 6)]
        a, c = r(-8, -2), r(0, 6); lo, hi = HALF[OPP[f]], HALF[f]; return [(max(a[0], lo[0]), -8, max(a[2], lo[2]), min(a[3], lo[3]), -2, min(a[5], lo[5])), (max(c[0], hi[0]), 0, max(c[2], hi[2]), min(c[3], hi[3]), 6, min(c[5], hi[5]))]
    if k == 'yellow_glazed_hip_ridge': y = 0 if p['profile'] == 'upper' else -8; return [(4, y, 4, 12, y+6, 12)]+([(6, y+6, 6, 10, y+15, 10)] if p['figure'] != '0' else [])
    if k.endswith('carpet'): return [(0, 0, 0, 16, 1, 16)]
    if k == 'lantern': y = 1 if p['hanging'] == 'true' else 0; return [(5, y, 5, 11, y+7, 11), (6, y+7, 6, 10, y+9, 10)]
    if k == 'chain': return [(6.5, 0, 6.5, 9.5, 16, 9.5)]
    if k.endswith('candle'): return [(6, 0, 6, 10, 6, 10)]
    if k.endswith('_bed'): return [(0, 0, 0, 16, 9, 16)]
    if k.startswith('potted_') or k == 'flower_pot': return [(5, 0, 5, 11, 6, 11), (4, 6, 4, 12, 15, 12)] if k != 'flower_pot' else [(5, 0, 5, 11, 6, 11)]
    if k == 'decorated_pot': return [(1, 0, 1, 15, 16, 15), (4, 16, 4, 12, 20, 12)]
    if k in ('chest',): return [(1, 0, 1, 15, 14, 15)]
    if k == 'lectern': return [(0, 0, 0, 16, 2, 16), (4, 2, 4, 12, 14, 12), (1, 13, 1, 15, 16, 15)]
    if k.endswith('_wall_sign'): return [dict(north=(0, 4, 14, 16, 12, 16), south=(0, 4, 0, 16, 12, 2), west=(14, 4, 0, 16, 12, 16), east=(0, 4, 0, 2, 12, 16))[p['facing']]]
    if k == 'brewing_stand': return [(1, 0, 1, 15, 2, 15), (7, 2, 7, 9, 14, 9)]
    if k.endswith('cauldron'): return [(0, 3, 0, 16, 16, 16)]
    return FULL
def solid(s): q = palace(s); return q['full'] if q else solid_vanilla(s)
def solid_vanilla(s): n = s.partition('[')[0]; return boxes(s) == FULL and not any(q in n for q in ('water', '_leaves', 'glass', ':air'))     # opaque full cube
def passable(s): return bool(palace(s) and (palace(s)['soft'] or not palace(s)['full'] and not boxes(s))) or 'pink_petals' in s or s.endswith('carpet') or 'air' == s.split(':')[1] or '_wall_sign' in s
def fix_stairs(V):
    """Corner shape of every stair block, the same rule as StairBlock.getStairsShape in the game, so nothing changes when neighbours update."""
    st = {k: split(v[0])[1] for k, v in V.items() if '_stairs[' in v[0]}; n = 0
    def take(p, q, f): o = st.get((p[0]+DIRS[f][0], p[1], p[2]+DIRS[f][1])); return not o or o['facing'] != q['facing'] or o['half'] != q['half']
    for p, q in st.items():
        f = q['facing']; sh = 'straight'; a = st.get((p[0]+DIRS[f][0], p[1], p[2]+DIRS[f][1])); b = st.get((p[0]-DIRS[f][0], p[1], p[2]-DIRS[f][1])); side = (CW[f], CCW[f])
        if a and a['half'] == q['half'] and a['facing'] in side and take(p, q, OPP[a['facing']]): sh = 'outer_left' if a['facing'] == CCW[f] else 'outer_right'
        elif b and b['half'] == q['half'] and b['facing'] in side and take(p, q, b['facing']): sh = 'inner_left' if b['facing'] == CCW[f] else 'inner_right'
        if sh != q['shape']: V[p] = (setp(V[p][0], shape=sh),)+V[p][1:]; n += 1
    return n
