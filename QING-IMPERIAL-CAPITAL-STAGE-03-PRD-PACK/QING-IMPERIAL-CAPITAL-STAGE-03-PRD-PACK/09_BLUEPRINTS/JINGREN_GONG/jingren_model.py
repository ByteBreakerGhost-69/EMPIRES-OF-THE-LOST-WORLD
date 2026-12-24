"""Voxel model of the Jingren Gong compound, the single source for every drawing, list and structure file.
Local frame: x 0..78 east, z 0..94 south, y = world height; origin north-west-bottom (ADR-012); bounds are min-inclusive, max-exclusive; bodies follow the grid. All sizes are blocks."""
from jg_blocks import *
SIZE, YMIN, YMAX, MID, TILE = (79, 95), 57, 88, 39, (24, 16)                # work area, vertical envelope, axis column, offset inside the 128 x 128 test tile
PHASES = {1: 'Pondasi dan drainase', 2: 'Pelataran, teras, dan tangga', 3: 'Kolom, balok, dan rangka atap', 4: 'Dinding, sekat, pintu, dan jendela', 5: 'Genteng kuning dan ornamen atap', 6: 'Interior dan furnitur', 7: 'Pencahayaan dan taman'}
V, PARTS, CLASH, SIGNS, OPENINGS, ROOMS, STAIRS = {}, {}, [], {}, [], [], []; cur = [None, 1]; CUTS = []
R = dict(base='stone_bricks', wall='red_terracotta', col=Q('palace_column'), panel=Q('lacquer_panel'), floor=Q('palace_floor'), edge='smooth_quartz', stone='smooth_stone', green='dark_prismarine', blue='lapis_block', gold='gold_block', soft='cyan_terracotta', wood='stripped_spruce_log', board='spruce_planks', ceil=Q('dragon_ceiling'))
def post(put_, f, c1):
    """A column from floor f to height c1: marble base, red lacquer, painted head."""
    [put_(y, Q('column_base') if y == f+1 else Q('palace_column_top') if y == c1 else R['col']) for y in range(f+1, c1+1)]
def part(i, name=None, phase=None):
    if name: PARTS[i] = name
    cur[0] = i
    if phase: cur[1] = phase
def ph(n): cur[1] = n
def put(x, y, z, s, over=True):
    """Set one block. A block that replaces a block of another part is recorded as a clash and must be on the short allowed list in the tests."""
    p = (x, y, z); assert 0 <= x < 79 and 0 <= z < 95 and YMIN <= y < YMAX, (p, s, cur)
    if ':' not in s: s = S(s)
    if p in V:
        if not over: return
        if cur[1] > 5 >= V[p][2] and V[p][2] > 2: CUTS.append((p, V[p][0], s))      # furniture or lamps cutting into the building
        if V[p][1] != cur[0]: CLASH.append((p, V[p][1], cur[0], V[p][0], s))
    V[p] = (s, cur[0], cur[1])
def fill(x0, y0, z0, x1, y1, z1, s, over=True):                              # max-exclusive
    for x in range(x0, x1):
        for y in range(y0, y1):
            for z in range(z0, z1): put(x, y, z, s, over)
FACE = dict(south=dict(F='south', B='north', L='west', R='east'), east=dict(F='east', B='west', L='north', R='south'), west=dict(F='west', B='east', L='north', R='south'))
class Hall:
    """One timber hall with its ridge along a and its depth along b (b grows towards the front). W = half depth of the body, Nf and Nr = roof rows in front and behind."""
    def __init__(h, id, name, front, a0, ridge, L, W, Nf, Nr, floor, colh, cols, door, pairs=2, plates=1, steep=0, inner=(), rank=0, hip=False, rear_door=False, plat=(0, 1), ceiling=False, purlins=(0,), blank=(), side=0, front_steps=True, dw=1, dh=3):
        h.__dict__.update(locals()); h.D = FACE[front]; h.wall = floor+colh+plates+1; f = h.wall  # layer of the tile above the wall line
        over = Nf-W; h.e = f if over == 1 else f-1; h.t = {}; h.kind = {}; y = h.e
        for d in range(Nf, 0, -1):
            i = Nf-d
            if i < 2*pairs: h.t[d], h.kind[d] = h.e+i//2, 'H' if i % 2 else 'L'; y = h.t[d]
            else: y += 1; h.kind[d] = 'S'; h.t[d] = y
            if d <= steep: y += 1; h.t[d] = y; h.kind[d] = 'T'
        h.top = y+1; h.t[0] = h.top; h.kind[0] = 'R'; assert h.t[W] == h.wall, (id, h.t, h.wall)
    def xz(h, a, b): return dict(south=(h.a0+a, h.ridge+b), east=(h.ridge+b, h.a0+a), west=(h.ridge-b, h.a0+a))[h.front]
    def p(h, a, y, b, s, over=True): x, z = h.xz(a, b); put(x, y, z, s, over)
    def ax(h, along): return ('x' if along else 'z') if h.front == 'south' else ('z' if along else 'x')
    def build(h):
        D, L, W, f = h.D, h.L, h.W, h.floor; c1 = f+h.colh; part(h.id, h.name)
        ph(1); pr, pf = h.plat
        for a in range(-h.side, L+h.side):
            for b in range(-W-pr, W+pf+1): h.p(a, 63, b, R['base']); [h.p(a, y, b, R['base']) for y in range(64, f)]
        for a in h.cols+[]:
            for b in {-W, W}|{q for i, q in h.inner if i == a}: [h.p(a, y, b, 'polished_andesite') for y in (61, 62)]
        ph(2)
        for a in range(-h.side, L+h.side):
            for b in range(-W-pr, W+pf+1):
                ring = b in (-W-pr, W+pf) and abs(b) > W or not 0 < a < L-1 or abs(b) == W; h.p(a, f, b, R['edge'] if ring else R['floor'])
                if b in (-W-pr, W+pf) and abs(b) > W or not 0 <= a < L: [h.p(a, y, b, R['edge']) for y in range(65, f)]
        if h.front_steps: h.steps(1, W+pf)
        if h.rear_door: h.steps(-1, -W-pr)
        ph(3)                                                               # columns, beams, frame
        for a in h.cols:
            for b in {-W, W}|{q for i, q in h.inner if i == a}: post(lambda y, s: h.p(a, y, b, s), f, c1)
        for y in range(c1+1, h.wall):
            for a in range(L):
                for b in (-W, W): h.p(a, y, b, h.paint(a, y == c1+1))
            if h.hip: [h.p(a, y, b, h.paint(b+W, y == c1+1)) for a in (0, L-1) for b in range(-W+1, W)]
        mid = [a for a in h.cols if 0 < a < L-1]
        for a in mid: [h.p(a, c1+1, b, Q('beam_dragon_end' if abs(b) in (1, W-1) else 'beam_dragon', D['R']) if h.rank else S(R['wood'], axis=h.ax(False))) for b in range(-W+1, W)]
        pur = {d: h.t[d]-2 if d else h.top-1 for d in h.purlins}; last = {a: (c1+1, W) for a in mid}
        ends = (6-2, L-1-4) if h.hip else (1, L-2)
        for d in sorted(pur, reverse=True):
            y = pur[d]
            for a in range(ends[0], ends[1]+1): [h.p(a, y, b, S(R['wood'], axis=h.ax(True))) for b in {-d, d}]
            for a in mid:
                base = last[a][0]; tie = y-1 if d else y; [h.p(a, q, b, S(R['wood'], axis='y')) for q in range(base+1, tie) for b in {-d, d}]
                if d and tie > base: [h.p(a, tie, b, S(R['wood'], axis=h.ax(False))) for b in range(-d, d+1)]
                last[a] = (max(tie, base), d)
        if h.ceiling:
            for a in range(1, L-1):
                for b in range(-W+1, W): h.p(a, h.wall-1, b, R['ceil'], over=False)
        ph(4); h.walls(c1)
        ph(5); h.roof()
        return h
    def paint(h, a, low):
        """Painted beam: blue, green and gold on the two ranked halls (dragon-and-phoenix style), blue-grey and green elsewhere (whirl style)."""
        ks = h.cols; k = min(abs(a-(p+q)/2) for p, q in zip(ks, ks[1:]))
        e = min(abs(a-p) for p in ks) < 1.5; f = h.D['F']
        return Q(('beam_dragon_end' if e else 'beam_phoenix' if k < 1.6 else 'beam_dragon') if h.rank else 'beam_whirl_end' if e else 'beam_whirl', f)
    def steps(h, s, edge):
        c = (h.L-1)//2 if h.door is None else h.door; w = h.stepw if hasattr(h, 'stepw') else 1+(h.L > 7)*1; f = h.floor
        for i in range(f-64):
            b = edge+s*(1+i); y = f-i
            for a in range(c-w, c+w+1): h.p(a, y, b, S('smooth_quartz_stairs', facing=h.D['B' if s > 0 else 'F'])); [h.p(a, q, b, R['base']) for q in range(63, y)]
        x, z = h.xz(c, edge+s); STAIRS.append((h.id, 'tangga', x, z, 2*w+1, f-64))
    def inner_wall(h, y, f, end, out):
        """Red plaster over brick outside, wallpaper over timber panels inside."""
        return Q('hall_wall_base' if y < f+3 else 'hall_wall_border' if y == end else 'hall_wall', out)
    def walls(h, c1):
        f, L, W, D = h.floor, h.L, h.W, h.D
        for a in (0, L-1):
            out = D['L' if a == 0 else 'R']; end = c1 if h.hip else h.wall-1
            for b in range(-W+1, W): [h.p(a, y, b, h.inner_wall(y, f, end, out)) for y in range(f+1, end+1)]
            if not h.hip: [h.p(a, y, b, Q('hall_wall', out)) for b in range(-W+1, W) for y in range(h.wall, h.t[abs(b)])]
        for s, b in ((1, W), (-1, -W)):
            for p, q in zip(h.cols, h.cols[1:]):
                m = (p+q)//2; door = (s > 0 or h.rear_door) and h.door is not None and p < h.door < q; blank = (s < 0 and not door) or m in h.blank
                for a in range(p+1, q):
                    if blank: [h.p(a, y, b, h.inner_wall(y, f, c1, D['F' if s > 0 else 'B'])) for y in range(f+1, c1+1)]; continue
                    for y in range(f+1, c1+1):
                        i = y-f
                        if door and abs(a-h.door) <= h.dw and i <= h.dh: h.p(a, y, b, Q('palace_door_lower' if i == 1 else 'palace_door', D['F' if s > 0 else 'B'])); continue      # open: seen as leaves beside the opening
                        pane = i >= 2 if door else 3 <= i < h.colh
                        out = D['F' if s > 0 else 'B']; h.p(a, y, b, Q('palace_window', out) if pane else Q('palace_door_skirt', out) if door else R['base'] if i == 1 else R['panel'])
                if blank: continue
                x0, z0 = h.xz(p+1 if not door else h.door-h.dw, b); n = 2*h.dw+1 if door else q-p-1; OPENINGS.append([h.id, 'pintu' if door else 'jendela', D['F' if s > 0 else 'B'], x0, z0, f+1 if door else f+3, n, h.dh if door else h.colh-3])
                if door: [h.p(h.door+k, y, b-s, Q('palace_door_leaf_skirt' if y == f+1 else 'palace_door_leaf', D['B' if s > 0 else 'F'])) for k in (-h.dw-1, h.dw+1) for y in range(f+1, f+h.dh+1)]
    def tile(h, a, b, d, up, eave=None, shape='straight'):
        y, k = h.t[d], h.kind[d]; sl = 'z' if up in ('north', 'south') else 'x'
        if eave: h.p(a, y, b, T('eave', facing=eave, shape=shape))
        elif k == 'L': h.p(a, y, b, T('tile_slab', axis=sl))
        elif k == 'H': h.p(a, y, b, T('tile', axis=sl))
        elif k == 'S': h.p(a, y, b, T('tile_stairs', facing=up))
        elif k == 'T': h.p(a, y-1, b, T('tile', axis=sl)); h.p(a, y, b, T('tile_stairs', facing=up))
        else: h.p(a, y, b, T('tile', axis=sl))
    def under(h, a, b, d, out):
        y = h.t[d]-1-(h.kind[d] == 'T')
        if d < h.W: h.p(a, y, b, R['board'], over=False)
        elif d > h.W: h.p(a, y, b, Q('eave_rafters', out), over=False)
    PROF = dict(S='stairs', T='stairs', L='lower', H='upper')
    def roof(h):
        L, W, D = h.L, h.W, h.D; along = h.ax(True)
        if not h.hip:
            for a in range(L):
                for b in range(-h.Nr, h.Nf+1):
                    d = abs(b); up = D['B' if b > 0 else 'F']; edge = b in (-h.Nr, h.Nf)
                    h.tile(a, b, d, up, eave=OPP[up] if edge else None); h.under(a, b, d, OPP[up])
                    if a in (0, L-1) and d: h.p(a, h.t[d]+1, b, T('slope_ridge', facing=up, profile='lower' if edge else h.PROF[h.kind[d]]))
                h.p(a, h.top+1, 0, T('ridge_end', facing=D['L' if a == 0 else 'R']) if a in (0, L-1) else T('ridge', axis=along))
            return
        N = h.Nf; o = N-W; G = 5                                             # hip-and-gable: side slopes of G rows, then an upright gable
        for a in range(-o, L+o):
            ex = min(a+o, L-1+o-a); side = D['R' if a < L/2 else 'L']
            for b in range(-N, N+1):
                d = abs(b); q = N-ex if ex < G else -1; d1 = max(d, q); up = side if q > d else D['B' if b > 0 else 'F']; corner = q == d
                if ex >= G or d1 == q or d > q:
                    ev = OPP[up] if d1 == N else None; sh = 'straight'
                    if corner and ev: o2 = OPP[side]; sh = 'outer'; ev = ev if CW[ev] == o2 else o2
                    h.tile(a, b, d1, up, eave=ev, shape=sh)
                    if d1 > W: 
                        if d1 == W+1 and h.rank:                             # bracket sets under the eaves
                            h.p(a, h.t[d1]-1, b, Q('dougong', OPP[up]))
                        else: h.under(a, b, d1, OPP[up])
                    elif d1 < W: h.under(a, b, d1, OPP[up])
                if corner:
                    c = ('n' if D['F' if b > 0 else 'B'] == 'north' else 's')+('w' if side == 'east' else 'e'); h.p(a, h.t[d1]+1, b, T('hip_ridge', corner=c, figure=ex+1, profile=h.PROF[h.kind[d1]]))
            if ex >= G: h.p(a, h.top+1, 0, T('ridge_end', facing=OPP[side]) if ex == G else T('ridge', axis=along))
            if ex == G:
                for b in range(-G, G+1):
                    d = abs(b)
                    if d: h.p(a, h.t[d]+1, b, T('slope_ridge', facing=D['B' if b > 0 else 'F'], profile=h.PROF[h.kind[d]]))
                    if d < G: h.p(a, h.t[G]-1, b, T('tile')); h.p(a, h.t[G], b, T('ridge', axis=h.ax(False)))
                    if d < G-1: h.p(a, h.t[d]-1-(h.kind[d] == 'T'), b, R['panel'])        # bargeboard
            if ex == G+1:
                for b in range(-G+1, G):
                    for y in range(h.t[G]-1, h.t[abs(b)]-1): h.p(a, y, b, R['gold'] if (abs(b) == 1 and y == h.t[2]) or (b == 0 and y in (h.t[2]-1, h.t[2]+1)) else R['wall'])
def mirror(x): return 2*MID-x
def pair(fn):
    for s in ('B', 'T'): fn(s, (lambda x: x) if s == 'B' else mirror, 'east' if s == 'B' else 'west')     # B = west side, T = east side
def perimeter():
    part('wall', 'Tembok keliling')
    cells = {(x, z) for x in range(79) for z in range(8, 95) if x < 3 or x > 75 or z > 91}-{(x, z) for x in range(34, 45) for z in range(88, 95)}
    for x, z in cells:
        ph(1); [put(x, y, z, R['base']) for y in (62, 63, 64)]
        ph(4); [put(x, y, z, R['base'] if y < 67 else R['wall']) for y in range(65, 70)]; put(x, 70, z, 'polished_andesite')
        ph(5); m = min(x, 78-x, 94-z); w = x < 3 and x <= 94-z and x == m or (x < 3 and z < 92); e = x > 75 and (z < 92 or 78-x == m)
        k = (x if w else 78-x if e else 94-z); f = ('east' if k == 0 else 'west') if w else ('west' if k == 0 else 'east') if e else ('north' if k == 0 else 'south')
        put(x, 71, z, T('tile', axis='x' if w or e else 'z') if k == 1 else T('tile_stairs', facing=f))
        if k == 1: end = z == 8 or x in (33, 45) and z == 93; put(x, 72, z, T('ridge_end', facing='north' if z == 8 else 'east' if x == 33 else 'west') if end else T('ridge', axis='z' if w or e else 'x'))
    part('rear_closure', 'Penutup celah belakang')
    for x in (3, 75):
        ph(1); [put(x, y, 10, R['base']) for y in (63, 64)]; ph(4); [put(x, y, 10, R['base'] if y < 67 else R['wall']) for y in range(65, 70)]; put(x, 70, 10, 'polished_andesite')
def court():
    part('court', 'Halaman, jalan poros, dan lorong utara')
    for x in range(79):
        for z in range(3, 92):
            if (x < 3 or x > 75) and z > 7: continue
            ph(1); put(x, 63, z, 'gravel', over=False); ph(2)
            if (x, 64, z) not in V: put(x, 64, z, 'polished_andesite' if (36 <= x <= 42 and z > 58) or z < 10 and 3 <= z <= 4 else R['base'])
    part('drain', 'Saluran drainase dan lubang keluar'); ph(1)
    for x, z0 in ((3, 11), (75, 11), (17, 24), (61, 24)):
        for z in range(z0, 95):
            q = any(a <= z <= b for a, b in ((28, 32), (56, 58), (71, 75), (86, 88))) and x in (17, 61); put(x, 64, z, S('stone_brick_slab', type='top' if q else 'bottom'))
def terrace():
    part('terrace', 'Teras depan aula utama')
    for x in range(25, 54):
        for z in range(58, 69):
            ph(1); [put(x, y, z, R['base']) for y in (63, 64, 65)]; ph(2); e = x in (25, 53) or z == 68; put(x, 66, z, R['edge'] if e else 'polished_andesite' if 36 <= x <= 42 else R['stone'])
            if e: put(x, 65, z, R['edge'])
    for i, z in enumerate((69, 70)):
        for x in range(35, 44): put(x, 66-i, z, S('smooth_quartz_stairs', facing='north')); [put(x, y, z, R['base']) for y in range(63, 66-i)]
    STAIRS.append(('terrace', 'tangga', 39, 69, 9, 2))
def screen():
    part('screen', 'Tembok layar batu'); ph(4)
    for x in range(35, 44):
        put(x, 63, 82, R['base']); put(x, 65, 82, R['base'])
        for y in (66, 67, 68): put(x, y, 82, Q('marble_relief', 'south') if x in (37, 39, 41) and y == 67 else Q('marble_cloud', 'south'))
        put(x, 69, 82, S('smooth_quartz_slab'))
def well():
    part('well', 'Paviliun sumur'); X, Z = 21, 34
    for x in range(X-3, X+4):
        for z in range(Z-3, Z+4):
            r = max(abs(x-X), abs(z-Z)); ph(1); [put(x, y, z, R['base']) for y in range(63, 65)]; ph(2); put(x, 65, z, R['edge'] if r == 3 else R['stone'])
            if r == 1: ph(1); [put(x, y, z, R['base']) for y in range(59, 65)]; ph(2); put(x, 65, z, R['base']); put(x, 66, z, R['edge'])
    ph(1); put(X, 59, Z, R['base']); [put(X, y, Z, 'water') for y in (60, 61, 62)]; [V.pop((X, y, Z), None) for y in (63, 64, 65)]; [V.__setitem__((X, y, Z), (S('air'), 'well', 1)) for y in (63, 64, 65)]
    ph(2); [put(X+4, 65, z, S('smooth_quartz_stairs', facing='west')) for z in range(Z-1, Z+2)]; STAIRS.append(('well', 'tangga', X+4, Z, 3, 1))
    ph(3)
    for x in (X-2, X+2):
        for z in (Z-2, Z+2): post(lambda y, s: put(x, y, z, s), 65, 69)
    for x in range(X-2, X+3):
        for z in range(Z-2, Z+3):
            if max(abs(x-X), abs(z-Z)) == 2: put(x, 70, z, Q('beam_whirl_end' if abs(x-X) == abs(z-Z) else 'beam_whirl', 'south'))
    ph(5)
    for x in range(X-3, X+4):
        for z in range(Z-3, Z+4):
            dx, dz = x-X, z-Z; r = max(abs(dx), abs(dz))
            if r == 3:
                hx, hz = 'west' if dx < 0 else 'east', 'north' if dz < 0 else 'south'; c = abs(dx) == abs(dz); f = (hx if CW[hx] == hz else hz) if c else hx if abs(dx) == 3 else hz
                put(x, 71, z, T('eave', facing=f, shape='outer' if c else 'straight')); put(x, 70, z, Q('eave_rafters', f))
            elif r == 2: put(x, 71, z, T('tile', axis='x' if abs(dx) == 2 else 'z'))
            elif r == 1: put(x, 72, z, T('tile_slab', axis='x' if dx else 'z')); put(x, 71, z, R['board'])
def winch(): part('well'); ph(6); put(21, 67, 33, Q('well_winch', 'north'))
def partition(h, a, opening, c1):
    """Timber screen across the hall at column line a with a 3-wide opening centred at b = opening."""
    part(h.id); ph(4); f = h.floor
    for b in range(-h.W+1, h.W):
        for y in range(f+1, c1+1):
            x, z = h.xz(a, b)
            if (x, y, z) in V or (abs(b-opening) <= 1 and y <= f+3): continue
            i = y-f; h.p(a, y, b, Q('palace_door_skirt' if i == 1 else 'palace_window', h.D['R']))
    x, z = h.xz(a, opening); OPENINGS.append([h.id, 'bukaan dalam', 'samping', x if h.front == 'south' else x-1, z-1 if h.front == 'south' else z, f+1, 3, 3])
H = {}
def halls():
    H['gate'] = g = Hall('gate', 'Gerbang Jingrenmen (景仁门)', 'south', 34, 91, 11, 2, 3, 3, 65, 5, [0, 2, 8, 10], None, pairs=1, plat=(0, 0)); g.stepw = 2; g.rear_door = True; build_gate(g)
    H['main'] = Hall('main', 'Aula utama Jingren Gong (景仁宫)', 'south', 19, 48, 41, 8, 10, 10, 66, 7, [0, 8, 16, 24, 32, 40], 20, plates=2, steep=1, inner=[(a, b) for a in (8, 16, 24, 32) for b in (-4, 4)], rank=1, hip=True, rear_door=True, plat=(1, 1), ceiling=True, purlins=(0, 2, 4), side=1, front_steps=False, dw=2, dh=4).build()
    H['rear'] = Hall('rear', 'Aula belakang', 'south', 19, 16, 41, 5, 7, 7, 66, 6, [0, 8, 16, 24, 32, 40], 20, plates=2, rank=1, plat=(1, 1), ceiling=True, purlins=(0, 2), dw=2, dh=4).build()
    def side(s, m, front):
        w = dict(B='barat', T='timur')[s]; r = lambda x: m(x)
        H['front_'+s] = Hall('front_'+s, f'Sayap depan {w}', front, 63, r(9), 21, 5, 7, 6, 65, 5, [0, 6, 14, 20], 10, purlins=(0, 2)).build()
        H['back_'+s] = Hall('back_'+s, f'Sayap belakang {w}', front, 21, r(9), 19, 5, 7, 6, 65, 5, [0, 6, 12, 18], 9, purlins=(0, 2)).build()
        H['north_'+s] = Hall('north_'+s, f'Kamar samping utara {w}', front, 52, r(7), 11, 3, 4, 4, 65, 4, [0, 3, 7, 10], 5, pairs=1).build()
        H['south_'+s] = Hall('south_'+s, f'Kamar samping selatan {w}', front, 84, r(7), 7, 3, 4, 4, 65, 4, [0, 1, 5, 6], 3, pairs=1).build()
        H['ear_'+s] = Hall('ear_'+s, f'Kamar samping aula belakang {w}', 'south', 4 if s == 'B' else 60, 13, 15, 3, 4, 4, 65, 4, [0, 5, 9, 14], 7, pairs=1).build()
    pair(side)
    partition(H['main'], 8, 0, 73); partition(H['main'], 32, 0, 73); partition(H['rear'], 16, 0, 72); partition(H['rear'], 24, 0, 72)
def build_gate(h):
    """Gatehouse with an open passage of 5 x 5 blocks through the wall."""
    part(h.id, h.name); f = h.floor; L, W = h.L, h.W
    for a in range(L):
        for b in range(-W, W+1):
            ph(1); [h.p(a, y, b, R['base']) for y in (63, 64)]; ph(2); h.p(a, f, b, R['edge'] if abs(b) == W else R['stone'])
            if 3 <= a <= 7: continue
            col = a in h.cols and abs(b) == W; ph(3 if col else 4)
            if col: post(lambda y, s: h.p(a, y, b, s), f, f+5); continue
            for y in range(f+1, f+6): h.p(a, y, b, R['base'] if y < f+3 else R['wall'])
    for a in range(L):                                                      # closes the wall line in front of and behind the gatehouse body
        for b in (-3, 3):
            if not 3 <= a <= 7: ph(1); [h.p(a, y, b, R['base']) for y in (63, 64)]
    for a in range(L):
        for b in range(-W, W+1): ph(3); h.p(a, f+6, b, Q('beam_whirl_end' if a in (0, 2, 3, 7, 8, 10) else 'beam_whirl', 'south') if abs(b) == W else S(R['wood'], axis='z') if a in (2, 8) else R['wall'] if a in (0, 10) else R['ceil'] if a not in (1, 9) else R['board'])
    for a in range(1, L-1): h.p(a, h.top-1, 0, S(R['wood'], axis='x'))
    for a in (2, 8): h.p(a, h.top-2, 0, S(R['wood'], axis='y'))
    for a in (0, L-1): [h.p(a, y, b, R['wall']) for b in range(-W+1, W) for y in range(h.wall, h.t[abs(b)])]
    h.steps(1, W); h.steps(-1, -W); ph(4)
    for a, face in ((3, 'east'), (7, 'west')):                               # open leaves folded against the passage wall
        for b in (-2, -1): [h.p(a, y, b, Q('gate_leaf', face)) for y in range(f+1, f+6)]
    [h.p(a, y, 0, Q('gate_door', 'south')) for a in range(3, 8) for y in range(f+1, f+6)]
    OPENINGS.append([h.id, 'gerbang', 'selatan', 37, 93, f+1, 5, 5]); ph(5); h.roof()
def room(id, name, box, use, anchors=''): ROOMS.append([id, name, *box, use])
def F(items, phase=6):
    ph(phase)
    for x, y, z, s in items: put(x, y, z, s)
def lamps(pts):
    """Hanging lanterns: a chain from the ceiling or timber above, then the lantern. pts = (x, y of the lantern, z, chain length); length -1 = a small lantern standing on a tie beam in the roof space."""
    ph(7)
    for x, y, z, n in pts: put(x, y, z, Q('palace_lantern') if n >= 0 else S('lantern')); [put(x, y+1+i, z, S('chain', axis='y')) for i in range(n)]
def carpet(x0, z0, x1, z1, y):
    """A carpet with border, corners and a dragon in the middle; bounds are max-exclusive."""
    for x in range(x0, x1):
        for z in range(z0, z1):
            w, e, n, s = x == x0, x == x1-1, z == z0, z == z1-1; c = w+e+n+s
            k, f = ('corner', 'north' if n and w else 'east' if n else 'south' if e else 'west') if c == 2 else ('edge', 'north' if n else 'south' if s else 'west' if w else 'east') if c else ('center' if (x-(x0+x1-1)//2) % 3 == 0 and (z-(z0+z1-1)//2) % 3 == 0 else 'field', 'south'); put(x, y, z, Q('dragon_carpet_'+k, f))
def interiors():
    E, W_, N, S_ = 'east', 'west', 'north', 'south'; A = lambda *q: F([(x, y, z, Q(n, f)) for x, y, z, n, f in q])
    both = lambda x, y, z, n, f: A((x, y, z, n, f), (x, y+1, z, n+'_upper' if n in ('curio_shelf', 'wardrobe') else n, f))
    def table(cells, y, f, on=()):
        """A long table over a straight row of cells, with things on it."""
        for i, (x, z) in enumerate(cells): A((x, y, z, 'rosewood_table_end' if i in (0, len(cells)-1) else 'rosewood_table_middle', f if i < len(cells)-1 else OPP[f]))
        for (x, z), (n, g) in zip(cells, on): n and A((x, y+1, z, n, g))
    def kang(x0, x1, y, front, tea):
        """The heated couch below the windows: two rows deep, cushions against the window, a low table in the middle."""
        a, b = front; mid = (x0+x1)//2
        for x in range(x0, x1+1): A((x, y, a, 'silk_couch', N), (x, y, b, 'silk_couch_cushion' if (x-x0) % 2 == 0 else 'silk_couch', N))
        A((mid, y+1, a, tea, N))
    def big_bed(x0, z0, y):
        """The great bed: four sleeping places side by side, heads against the north wall, a canopy with curtains three blocks up, a step in front."""
        for i, n in enumerate(('left', 'middle', 'middle', 'right')):
            x = x0+i; F([(x, y, z0, Q('imperial_bed_'+n, N, part='head')), (x, y, z0+1, Q('imperial_bed_'+n, N, part='foot')), (x, y+2, z0, Q('bed_canopy_rear', N)), (x, y+2, z0+1, Q('bed_canopy_'+n, N)), (x, y, z0+2, Q('bed_step', N))])
    # --- main hall: throne room in the three middle bays, study west, tea and music room east
    part('main'); y = 67; room('MH-1', 'Ruang tengah, singgasana', (28, 41, 51, 56), 'Penerimaan tamu dan upacara keluarga'); room('MH-2', 'Kamar barat', (20, 41, 27, 56), 'Ruang baca dan menulis'); room('MH-3', 'Kamar timur', (52, 41, 59, 56), 'Ruang teh dan musik')
    A(*[(x, y, z, 'lacquer_panel', S_) for x in range(37, 42) for z in (44, 45, 46)], (39, 68, 45, 'dragon_throne', S_), (38, 68, 44, 'folding_screen_left', S_), (39, 68, 44, 'folding_screen_middle', S_), (40, 68, 44, 'folding_screen_right', S_), (37, 68, 44, 'plum_vase', S_), (41, 68, 44, 'plum_vase', S_), (37, 68, 46, 'crane_candlestick', S_), (41, 68, 46, 'crane_candlestick', S_), (36, y, 46, 'cloisonne_vase', S_), (42, y, 46, 'cloisonne_vase', S_), (36, y, 48, 'incense_burner', S_), (42, y, 48, 'incense_burner', S_))
    F([(x, y, 47, S('dark_oak_stairs', facing=N)) for x in (38, 39, 40)]); A(*[(x, 73, 44, 'beam_phoenix' if x == 39 else 'beam_dragon_end' if x in (36, 42) else 'beam_dragon', S_) for x in range(36, 43)], (37, 72, 44, 'tablet_wei', S_), (38, 72, 44, 'tablet_gong', S_), (39, 72, 44, 'tablet_de', S_), (40, 72, 44, 'tablet_zan', S_)); ph(6); carpet(37, 48, 42, 56, 67)
    for x, f in ((31, E), (47, W_)): A(*[(x, y, z, 'official_chair', f) for z in (49, 51, 53)], *[(x, y, z, 'rosewood_table', f) for z in (50, 52)], (x, 68, 50, 'tea_set', f), (x, 68, 52, 'fruit_plate', f))
    for x in (29, 30, 31, 47, 48, 49): both(x, y, 41, 'curio_shelf', S_)
    A((33, 68, 41, 'painting_landscape', S_), (45, 68, 41, 'painting_flowers', S_), (33, y, 41, 'scroll_jar', S_), (45, y, 41, 'plum_vase', S_), (34, y, 44, 'palace_floor_lamp', S_), (44, y, 44, 'palace_floor_lamp', S_), (29, y, 55, 'flower_tub', N), (49, y, 55, 'flower_tub', N), (33, y, 55, 'charcoal_brazier', N), (45, y, 55, 'charcoal_brazier', N))
    for z in range(43, 47): both(20, y, z, 'book_cabinet', E)
    A((20, y, 42, 'cloisonne_vase', E), (20, 68, 50, 'painting_landscape', E), (20, y, 48, 'scroll_jar', E), (20, y, 52, 'palace_floor_lamp', E), (22, y, 50, 'official_chair', E), (25, y, 52, 'charcoal_brazier', S_), (22, y, 41, 'bonsai', S_)); table([(23, 49), (23, 50), (23, 51)], y, E, (('writing_set', E), ('open_scroll', E), ('bonsai', E))); both(24, y, 41, 'curio_shelf', S_); both(25, y, 41, 'curio_shelf', S_); kang(20, 26, y, (54, 55), 'kang_go_table')
    for z in (43, 44, 45): both(58, y, z, 'curio_shelf', W_)
    table([(57, 47), (57, 48), (57, 49)], y, E, ((None, 0), ('guqin', W_), (None, 0))); A((56, y, 48, 'drum_stool', E), (58, 68, 51, 'painting_flowers', W_), (58, y, 52, 'plum_vase', W_), (54, y, 44, 'rosewood_table', S_), (54, 68, 44, 'tea_set', S_), (53, y, 44, 'drum_stool', E), (55, y, 44, 'drum_stool', W_), (52, y, 41, 'palace_floor_lamp', S_), (54, y, 41, 'rosewood_table', S_), (54, 68, 41, 'table_clock', S_), (56, 68, 41, 'painting_landscape', S_), (56, y, 41, 'lacquer_chest', S_)); kang(52, 58, y, (54, 55), 'kang_tea_table')
    lamps([(x, 72, z, 2) for x in (23, 31, 39, 47, 55) for z in (48, 53)]+[(x, 72, 42, 2) for x in (23, 31, 47, 55)]+[(x, 77, z, -1) for x in (27, 35, 43, 51) for z in (47, 49)])
    # --- rear hall: living quarters
    part('rear'); room('RH-1', 'Ruang duduk', (36, 12, 43, 21), 'Ruang keluarga harian'); room('RH-2', 'Kamar tidur selir', (20, 12, 35, 21), 'Tidur dan berias'); room('RH-3', 'Ruang pakaian dan kerja tangan', (44, 12, 59, 21), 'Pakaian, menjahit, bersantai')
    ph(6); table([(38, 12), (39, 12), (40, 12)], y, N, (('bonsai', S_), ('table_clock', S_), ('fruit_plate', S_))); A((39, 70, 12, 'calligraphy_fu', S_), (37, y, 12, 'official_chair', S_), (41, y, 12, 'official_chair', S_), (36, y, 12, 'plum_vase', S_), (42, y, 12, 'plum_vase', S_), (36, y, 19, 'palace_floor_lamp', E), (42, y, 19, 'palace_floor_lamp', W_)); carpet(37, 14, 42, 19, y)
    A((24, y, 12, 'lacquer_chest', S_), (25, y, 12, 'palace_floor_lamp', S_), (27, y, 12, 'rosewood_table', S_), (27, 68, 12, 'mirror_stand', S_), (27, y, 13, 'drum_stool', N), (28, y, 12, 'lacquer_chest', S_), (29, 68, 12, 'painting_flowers', S_), (33, y, 12, 'palace_mirror', S_), (33, 69, 12, 'palace_mirror_crown', S_), (34, y, 15, 'charcoal_brazier', W_), (34, y, 20, 'plum_vase', N), (25, y, 15, 'folding_screen_left', E), (25, y, 14, 'folding_screen_middle', E), (25, y, 13, 'folding_screen_right', E), (28, y, 20, 'flower_tub', N)); big_bed(20, 12, y); both(30, y, 12, 'wardrobe', S_); both(31, y, 12, 'wardrobe', S_); kang(20, 26, y, (19, 20), 'kang_tea_table'); carpet(28, 14, 33, 19, y)
    A((45, y, 12, 'spinning_wheel', S_), (46, y, 13, 'embroidery_frame', S_), (46, y, 14, 'drum_stool', N), (55, 68, 12, 'painting_flowers', S_), (55, y, 12, 'lacquer_chest', S_), (56, y, 12, 'robe_rack', S_), (58, y, 12, 'robe_rack', S_), (44, y, 20, 'plum_vase', N), (50, y, 20, 'flower_tub', N), (58, y, 16, 'palace_floor_lamp', W_), (46, y, 20, 'wicker_basket', N)); F([(48, y, 12, S('loom', facing=S_)), (49, y, 12, S('loom', facing=S_))]); both(51, y, 12, 'silk_shelf', S_); both(52, y, 12, 'silk_shelf', S_); both(53, y, 12, 'wardrobe', S_); both(54, y, 12, 'wardrobe', S_); kang(52, 58, y, (19, 20), 'kang_go_table'); carpet(49, 14, 54, 18, y)
    lamps([(x, 72, z, 1) for x in (23, 31, 39, 47, 55) for z in (14, 18)]+[(x, 75, 17, -1) for x in (27, 35, 43, 51)])
    # --- the wings and small rooms; west and east have different contents
    def side(s, m, front):
        west = s == 'B'; o, i = (W_, E) if west else (E, W_); y = 66; X = m; f = lambda *q: A(*[(X(x), a, z, n, g) for x, a, z, n, g in q]); two = lambda x, z, n, g: both(X(x), y, z, n, g); long = lambda x, zs, on=(): table([(X(x), z) for z in zs], y, E, on)
        bx = lambda x0, z0, x1, z1: (min(X(x0), X(x1-1)), z0, max(X(x0), X(x1-1))+1, z1)
        part('front_'+s); room('SD-'+s, 'Ruang makan' if west else 'Ruang lukis dan kaligrafi', bx(5, 64, 14, 83), 'Makan bersama' if west else 'Melukis dan menulis'); ph(6)
        if west:
            for z in (67, 79): long(9, (z-1, z, z+1), (('food_dishes', i), ('fruit_plate', i), ('food_dishes', i))); f(*[(x, y, q, 'drum_stool', i) for x in (8, 10) for q in (z-1, z, z+1)], (9, y, z-2, 'official_chair', S_), (9, y, z+2, 'official_chair', N))
            long(5, (72, 73, 74), (('plum_vase', i), ('table_clock', i), ('tea_set', i))); two(5, 70, 'crockery_shelf', i); two(5, 76, 'crockery_shelf', i); f((5, 68, 73, 'painting_flowers', i), (5, y, 81, 'cloisonne_vase', i), (5, y, 65, 'cloisonne_vase', i), (5, y, 71, 'water_jar', i), (5, y, 75, 'charcoal_brazier', i), (13, y, 65, 'palace_floor_lamp', i), (13, y, 81, 'palace_floor_lamp', i))
        else:
            long(9, (71, 72, 73, 74, 75), (('writing_set', i), ('open_scroll', i), ('bonsai', i), ('open_scroll', i), ('writing_set', i))); f(*[(8, y, z, 'official_chair', i) for z in (72, 74)], *[(5, 68, z, n, i) for z, n in ((71, 'painting_landscape'), (73, 'painting_flowers'), (75, 'painting_landscape'), (80, 'painting_flowers'))], (5, y, 72, 'scroll_jar', i), (5, y, 74, 'scroll_jar', i), (5, y, 81, 'cloisonne_vase', i), (13, y, 65, 'palace_floor_lamp', i), (13, y, 81, 'palace_floor_lamp', i), (9, 68, 82, 'calligraphy_fu', N), (7, y, 78, 'drum_stool', S_), (5, y, 65, 'plum_vase', i)); long(9, (78, 79, 80), ((None, 0), ('guqin', o), (None, 0))); f((8, y, 79, 'drum_stool', i))
            for z in (66, 67, 68, 69): two(5, z, 'book_cabinet', i)
            two(5, 77, 'curio_shelf', i); two(5, 78, 'curio_shelf', i)
        lamps([(X(9), 70, z, 0) for z in (69, 77)]+[(X(x), 71, z, 0) for x in (7, 11) for z in (66, 73, 80)])
        part('back_'+s); room('SB-'+s, 'Kamar dayang' if west else 'Ruang tekstil', bx(5, 22, 14, 39), 'Tidur dan istirahat dayang' if west else 'Menjahit dan menyimpan kain'); ph(6)
        if west: f(*[(5, y, z, 'lacquer_chest', i) for z in (24, 27, 33, 36)], (5, y, 30, 'rosewood_table', i), (5, 67, 30, 'mirror_stand', i), (6, y, 30, 'drum_stool', o), (5, y, 29, 'basin_stand', i), (5, 68, 32, 'painting_flowers', i), (12, y, 23, 'wicker_basket', i), (12, y, 37, 'palace_floor_lamp', i), (10, y, 24, 'rosewood_table', i), (10, 67, 24, 'tea_set', i), (9, y, 24, 'drum_stool', i), (11, y, 24, 'drum_stool', o), (9, y, 36, 'embroidery_frame', i), (9, y, 35, 'drum_stool', S_)); F([(X(x), y, z, Q('maid_bed', o, part=t)) for z in (23, 26, 34, 37) for x, t in ((5, 'head'), (6, 'foot'))])
        else:
            F([(X(5), y, z, S('loom', facing=i)) for z in (23, 24)]); f((5, y, 26, 'spinning_wheel', i), (9, y, 25, 'embroidery_frame', i), (8, y, 25, 'drum_stool', i), (9, y, 27, 'embroidery_frame', i), (8, y, 27, 'drum_stool', i), (12, y, 23, 'wicker_basket', i), (12, y, 24, 'wicker_basket', i), (12, y, 37, 'palace_floor_lamp', i), (5, y, 37, 'robe_rack', i), (5, 68, 28, 'painting_flowers', i), (8, y, 35, 'drum_stool', i)); long(9, (34, 35, 36), (('open_scroll', i), (None, 0), ('open_scroll', i)))
            for z in (30, 31, 32, 33): two(5, z, 'silk_shelf', i)
            two(5, 35, 'wardrobe', i)
        lamps([(X(9), 70, z, 0) for z in (27, 33)]+[(X(x), 71, z, 0) for x in (7, 11) for z in (24, 30, 36)])
        part('north_'+s); room('KU-'+s, 'Dapur teh' if west else 'Ruang obat', bx(5, 53, 10, 62), 'Air panas, teh, makanan ringan' if west else 'Menyiapkan obat'); ph(6)
        if west: f((5, y, 54, 'kitchen_stove', i), (5, y, 55, 'clay_stove', i), (5, y, 53, 'storage_jar', i), (5, y, 56, 'water_jar', i), (5, y, 58, 'chopping_table', i), (5, y, 61, 'wicker_basket', i), (8, y, 53, 'steamer_stack', S_), (9, y, 53, 'storage_jar', S_), (5, 68, 58, 'hanging_herbs', i), (8, y, 61, 'storage_jar', N), (9, y, 61, 'storage_jar', N)); two(5, 59, 'crockery_shelf', i); two(5, 60, 'crockery_shelf', i)
        else:
            [F([(X(5), q, z, Q('medicine_cabinet', i)) for q in (66, 67, 68)]) for z in (58, 59, 60)]; long(5, (54, 55), (('mortar', i), ('writing_set', i))); f(*[(5, 68, z, 'hanging_herbs', i) for z in (54, 55, 56)], (6, y, 61, 'charcoal_brazier', N), (8, y, 53, 'storage_jar', S_), (9, y, 53, 'storage_jar', S_), (5, y, 53, 'water_jar', i), (9, y, 61, 'scroll_jar', N), (6, y, 54, 'drum_stool', o))
        lamps([(X(7), 69, z, 0) for z in (55, 59)])
        part('south_'+s); room('KS-'+s, 'Ruang jaga kasim' if west else 'Gudang perlengkapan', bx(5, 85, 10, 90), 'Jaga gerbang siang dan malam' if west else 'Alat kebersihan dan persediaan'); ph(6)
        if west: f((5, y, 89, 'rosewood_table', i), (5, 67, 89, 'go_board', i), (6, y, 89, 'drum_stool', o), (8, y, 89, 'watch_gong', N), (7, y, 85, 'lacquer_chest', S_), (8, y, 85, 'palace_floor_lamp', S_)); F([(X(5), y, z, Q('maid_bed', N, part=t)) for z, t in ((85, 'head'), (86, 'foot'))])
        else: f((5, y, 85, 'storage_jar', i), (5, y, 86, 'storage_jar', i), (5, y, 87, 'broom_rack', i), (5, y, 88, 'wicker_basket', i), (5, y, 89, 'wicker_basket', i), (7, y, 89, 'lacquer_chest', N))
        lamps([(X(7), 69, 87, 3)])
        part('ear_'+s); room('KB-'+s, 'Ruang mandi' if west else 'Gudang pakaian', bx(5, 11, 18, 16), 'Mandi dan mencuci' if west else 'Peti pakaian musiman'); ph(6)
        if west: A((5, y, 12, 'bathtub', N), (6, y, 12, 'bathtub', S_), (5, y, 14, 'folding_screen_right', N), (6, y, 14, 'folding_screen_middle', N), (7, y, 14, 'folding_screen_left', N), (8, y, 11, 'basin_stand', S_), (14, y, 11, 'rosewood_table', S_), (14, 67, 11, 'mirror_stand', S_), (14, y, 12, 'drum_stool', N), (16, y, 11, 'water_jar', S_), (17, y, 11, 'water_jar', S_), (17, y, 15, 'wicker_basket', N), (13, y, 11, 'charcoal_brazier', S_), (17, y, 13, 'robe_rack', W_), (15, 68, 11, 'painting_flowers', S_))
        else:
            for x in (5, 6, 7, 8): two(x, 11, 'wardrobe', S_)
            for x in (14, 15): two(x, 11, 'silk_shelf', S_)
            f((9, y, 11, 'robe_rack', S_), (13, y, 11, 'robe_rack', S_), (11, y, 11, 'palace_mirror', S_), (11, 68, 11, 'palace_mirror_crown', S_), (17, y, 11, 'lacquer_chest', S_), (16, y, 11, 'lacquer_chest', S_), (17, y, 15, 'wicker_basket', N), (5, y, 15, 'lacquer_chest', N), (6, y, 15, 'lacquer_chest', N))
        lamps([(X(x), 69, 13, 0) for x in (9, 13)]+[(X(x), 69, 13, 3) for x in (6, 16)])
    pair(side)
    room('GB', 'Gerbang Jingrenmen', (37, 89, 42, 94), 'Satu-satunya jalan masuk'); part('gate'); lamps([(37, 70, 92, 0), (41, 70, 92, 0)])
    # --- name boards outside
    ph(6); A((38, 70, 93, 'gate_board_men', S_), (39, 70, 93, 'gate_board_ren', S_), (40, 70, 93, 'gate_board_jing', S_)); part('main'); A((39, 73, 57, 'board_jing', S_), (39, 72, 57, 'board_ren', S_), (39, 71, 57, 'board_gong', S_)); part('well'); lamps([(21, 69, 32, 0), (21, 69, 36, 0)])
def gardens():
    part('yard', 'Lentera batu, tempayan, bunga, dan pohon'); ph(7)
    lamp = lambda x, y, z: put(x, y, z, Q('stone_lantern', 'south'))
    for x, z in ((26, 73), (31, 86), (22, 86), (13, 46), (14, 55), (27, 30), (30, 35), (15, 18), (4, 5), (15, 5), (27, 5), (5, 46), (18, 77), (14, 91), (6, 19), (34, 26), (34, 76)):
        for q in (x, mirror(x)): lamp(q, 65, z)
    for x, z in ((39, 6), (55, 36)): lamp(x, 65, z)
    for x, z in ((33, 60), (26, 67), (34, 67)):
        for q in (x, mirror(x)): lamp(q, 67, z)
    for s in (0, 1):
        m = mirror if s else (lambda x: x)
        put(m(28), 67, 60, Q('gilt_vat', 'south')); put(m(30), 67, 65, Q('bronze_tripod', 'south')); put(m(20), 65, 68, Q('gilt_vat', 'south'))
        for x, z in ((33, 71), (35, 24), (24, 25), (35, 37), (18, 70), (33, 83)): put(m(x), 65, z, Q('flower_tub', 'south'))
        for x, z in ((24, 60),): put(m(x), 65, z, Q('flower_tub', 'south'))
        q = m(25)                                                           # a blossoming tree in a marble kerb
        for x in range(q-2, q+3):
            for z in range(76, 81):
                e = max(abs(x-q), abs(z-78)); put(x, 64, z, S('grass_block') if e < 2 and (x, z) != (q, 78) else 'dirt' if e < 2 else 'smooth_quartz')
                if e == 1: put(x, 65, z, S('pink_petals', facing=('north', 'east', 'south', 'west')[(x+z) % 4], flower_amount=2+(x*z) % 3))
        [put(q, y, 78, S('cherry_log', axis='y')) for y in range(65, 71)]
        for x, y, z in ((q-1, 69, 78), (q+1, 70, 78), (q, 70, 77)): put(x, y, z, S('cherry_log', axis='x' if z == 78 else 'z'))
        for y, w in ((69, 2), (70, 3), (71, 3), (72, 2), (73, 1)):
            for x in range(q-w, q+w+1):
                for z in range(78-w, 79+w):
                    d = abs(x-q)+abs(z-78); k = w*w+(1 if (x*7+z*3+y) % 3 else 0)
                    if (x-q)**2+(z-78)**2 <= k and not (y == 69 and d < 2): put(x, y, z, S('cherry_leaves', distance=max(1, min(7, d+max(0, y-70)))), over=False)
def build():
    if V: return V
    halls(); terrace(); perimeter(); screen(); well(); winch(); interiors(); gardens(); court(); fix_stairs(V); return V
if __name__ == '__main__':
    build(); import collections; print(len(V), 'blok', len({v[0] for v in V.values()}), 'keadaan', len(PARTS), 'bagian'); print(collections.Counter((a, b) for _, a, b, *_ in CLASH).most_common(20), 'memotong', CUTS[:9], len(CUTS)); print('y', min(p[1] for p in V), max(p[1] for p in V)); [print(h.id, h.t, h.kind, h.top) for h in H.values() if not h.id.endswith('_T')]
