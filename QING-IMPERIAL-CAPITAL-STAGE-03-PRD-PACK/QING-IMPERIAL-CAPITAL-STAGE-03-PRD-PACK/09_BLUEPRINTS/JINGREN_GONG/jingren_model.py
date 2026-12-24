"""Voxel model of the Jingren Gong compound, the single source for every drawing, list and structure file.
Local frame: x 0..78 east, z 0..94 south, y = world height; origin north-west-bottom (ADR-012); bounds are min-inclusive, max-exclusive; bodies follow the grid. All sizes are blocks."""
from jg_blocks import *
SIZE, YMIN, YMAX, MID, TILE = (79, 95), 57, 88, 39, (24, 16)                # work area, vertical envelope, axis column, offset inside the 128 x 128 test tile
PHASES = {1: 'Pondasi dan drainase', 2: 'Pelataran, teras, dan tangga', 3: 'Kolom, balok, dan rangka atap', 4: 'Dinding, sekat, pintu, dan jendela', 5: 'Genteng kuning dan ornamen atap', 6: 'Interior dan furnitur', 7: 'Pencahayaan dan taman'}
V, PARTS, CLASH, SIGNS, OPENINGS, ROOMS, STAIRS = {}, {}, [], {}, [], [], []; cur = [None, 1]; CUTS = []
R = dict(base='stone_bricks', wall='red_terracotta', col='stripped_mangrove_log', panel='mangrove_planks', glass='white_stained_glass', lattice='mangrove_trapdoor', floor='polished_tuff', edge='smooth_quartz', stone='smooth_stone', green='dark_prismarine', blue='lapis_block', gold='gold_block', soft='cyan_terracotta', wood='stripped_spruce_log', board='spruce_planks', rafter='warped_slab', ceil='warped_slab', medal='bamboo_mosaic_slab')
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
            for b in {-W, W}|{q for i, q in h.inner if i == a}: [h.p(a, y, b, S(R['col'], axis='y')) for y in range(f+1, c1+1)]
        for y in range(c1+1, h.wall):
            for a in range(L):
                for b in (-W, W): h.p(a, y, b, h.paint(a, y == c1+1))
            if h.hip: [h.p(a, y, b, h.paint(b+W, y == c1+1)) for a in (0, L-1) for b in range(-W+1, W)]
        mid = [a for a in h.cols if 0 < a < L-1]
        for a in mid: [h.p(a, c1+1, b, S(R['wood'], axis=h.ax(False))) for b in range(-W+1, W)]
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
                for b in range(-W+1, W): h.p(a, h.wall-1, b, S(R['medal'] if a % 4 == 0 and b % 4 == 0 else R['ceil'], type='bottom'), over=False)
        ph(4); h.walls(c1)
        ph(5); h.roof()
        return h
    def paint(h, a, low):
        """Painted beam: blue, green and gold on the two ranked halls (dragon-and-phoenix style), blue-grey and green elsewhere (whirl style)."""
        ks = h.cols; k = min(abs(a-(p+q)/2) for p, q in zip(ks, ks[1:]))
        if h.rank: return R['gold'] if low and k < 1 else R['blue'] if (k < 3) == low else R['green']
        return R['soft'] if k < 2 else R['green']
    def steps(h, s, edge):
        c = (h.L-1)//2 if h.door is None else h.door; w = h.stepw if hasattr(h, 'stepw') else 1+(h.L > 7)*1; f = h.floor
        for i in range(f-64):
            b = edge+s*(1+i); y = f-i
            for a in range(c-w, c+w+1): h.p(a, y, b, S('smooth_quartz_stairs', facing=h.D['B' if s > 0 else 'F'])); [h.p(a, q, b, R['base']) for q in range(63, y)]
        x, z = h.xz(c, edge+s); STAIRS.append((h.id, 'tangga', x, z, 2*w+1, f-64))
    def walls(h, c1):
        f, L, W, D = h.floor, h.L, h.W, h.D
        for a in (0, L-1):
            for b in range(-W+1, W): [h.p(a, y, b, R['base'] if y < f+3 else R['wall']) for y in range(f+1, (c1 if h.hip else h.wall-1)+1)]
            if not h.hip: [h.p(a, y, b, R['wall']) for b in range(-W+1, W) for y in range(h.wall, h.t[abs(b)])]
        for s, b in ((1, W), (-1, -W)):
            for p, q in zip(h.cols, h.cols[1:]):
                m = (p+q)//2; door = (s > 0 or h.rear_door) and h.door is not None and p < h.door < q; blank = (s < 0 and not door) or m in h.blank
                for a in range(p+1, q):
                    if blank: [h.p(a, y, b, R['base'] if y < f+3 else R['wall']) for y in range(f+1, c1+1)]; continue
                    for y in range(f+1, c1+1):
                        i = y-f
                        if door and abs(a-h.door) <= h.dw and i <= h.dh: continue
                        pane = i >= 2 if door else 3 <= i < h.colh
                        h.p(a, y, b, R['glass'] if pane else R['base'] if i == 1 and not door else R['panel'])
                        if pane: h.p(a, y, b+s, S(R['lattice'], facing=D['F' if s > 0 else 'B'], open='true'))
                if blank: continue
                x0, z0 = h.xz(p+1 if not door else h.door-h.dw, b); n = 2*h.dw+1 if door else q-p-1; OPENINGS.append([h.id, 'pintu' if door else 'jendela', D['F' if s > 0 else 'B'], x0, z0, f+1 if door else f+3, n, h.dh if door else h.colh-3])
                if door: [h.p(h.door+k, y, b-s, S(R['lattice'], facing=D['B' if s > 0 else 'F'], open='true')) for k in (-h.dw-1, h.dw+1) for y in range(f+1, f+h.dh+1)]
    def tile(h, a, b, d, up, eave=None, shape='straight'):
        y, k = h.t[d], h.kind[d]; sl = 'z' if up in ('north', 'south') else 'x'
        if eave: h.p(a, y, b, T('eave', facing=eave, shape=shape))
        elif k == 'L': h.p(a, y, b, T('tile_slab', axis=sl))
        elif k == 'H': h.p(a, y, b, T('tile', axis=sl))
        elif k == 'S': h.p(a, y, b, T('tile_stairs', facing=up))
        elif k == 'T': h.p(a, y-1, b, T('tile', axis=sl)); h.p(a, y, b, T('tile_stairs', facing=up))
        else: h.p(a, y, b, T('tile', axis=sl))
    def under(h, a, b, d, wall):
        y = h.t[d]-1-(h.kind[d] == 'T')
        if d < h.W: h.p(a, y, b, R['board'], over=False)
        elif d > h.W: h.p(a, y, b, S(R['rafter'], type='top'), over=False)
    PROF = dict(S='stairs', T='stairs', L='lower', H='upper')
    def roof(h):
        L, W, D = h.L, h.W, h.D; along = h.ax(True)
        if not h.hip:
            for a in range(L):
                for b in range(-h.Nr, h.Nf+1):
                    d = abs(b); up = D['B' if b > 0 else 'F']; edge = b in (-h.Nr, h.Nf)
                    h.tile(a, b, d, up, eave=OPP[up] if edge else None); h.under(a, b, d, None)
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
                            g = S('dark_prismarine_stairs', facing=up, half='top') if (a+b) % 2 == 0 else S('dark_prismarine_slab', type='top'); h.p(a, h.t[d1]-1, b, g)
                        else: h.under(a, b, d1, None)
                    elif d1 < W: h.under(a, b, d1, None)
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
        for y in (66, 67, 68): put(x, y, 82, 'chiseled_quartz_block' if x == 39 and y == 67 else R['edge'] if x in (35, 43) else 'calcite')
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
        for z in (Z-2, Z+2): [put(x, y, z, S(R['col'], axis='y')) for y in range(66, 70)]
    for x in range(X-2, X+3):
        for z in range(Z-2, Z+3):
            if max(abs(x-X), abs(z-Z)) == 2: put(x, 70, z, R['green'] if (x+z) % 2 else R['soft'])
    ph(5)
    for x in range(X-3, X+4):
        for z in range(Z-3, Z+4):
            dx, dz = x-X, z-Z; r = max(abs(dx), abs(dz))
            if r == 3:
                hx, hz = 'west' if dx < 0 else 'east', 'north' if dz < 0 else 'south'; c = abs(dx) == abs(dz); f = (hx if CW[hx] == hz else hz) if c else hx if abs(dx) == 3 else hz
                put(x, 71, z, T('eave', facing=f, shape='outer' if c else 'straight')); put(x, 70, z, S(R['rafter'], type='top'))
            elif r == 2: put(x, 71, z, T('tile', axis='x' if abs(dx) == 2 else 'z'))
            elif r == 1: put(x, 72, z, T('tile_slab', axis='x' if dx else 'z')); put(x, 71, z, R['board'])
def partition(h, a, opening, c1):
    """Timber screen across the hall at column line a with a 3-wide opening centred at b = opening."""
    part(h.id); ph(4); f = h.floor
    for b in range(-h.W+1, h.W):
        for y in range(f+1, c1+1):
            x, z = h.xz(a, b)
            if (x, y, z) in V or (abs(b-opening) <= 1 and y <= f+3): continue
            h.p(a, y, b, R['glass'] if 3 <= y-f <= 4 and abs(b-opening) > 1 else R['panel'])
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
            for y in range(f+1, f+6): h.p(a, y, b, S(R['col'], axis='y') if col else R['base'] if y < f+3 else R['wall'])
    for a in range(L):                                                      # closes the wall line in front of and behind the gatehouse body
        for b in (-3, 3):
            if not 3 <= a <= 7: ph(1); [h.p(a, y, b, R['base']) for y in (63, 64)]
    for a in range(L):
        for b in range(-W, W+1): ph(3); h.p(a, f+6, b, (R['soft'] if a in (4, 5, 6) else R['green']) if abs(b) == W else S(R['wood'], axis='z') if a in (2, 8) else R['wall'] if a in (0, 10) else S(R['ceil'], type='bottom') if a not in (1, 9) else R['board'])
    for a in range(1, L-1): h.p(a, h.top-1, 0, S(R['wood'], axis='x'))
    for a in (2, 8): h.p(a, h.top-2, 0, S(R['wood'], axis='y'))
    for a in (0, L-1): [h.p(a, y, b, R['wall']) for b in range(-W+1, W) for y in range(h.wall, h.t[abs(b)])]
    h.steps(1, W); h.steps(-1, -W); ph(4)
    for a, face in ((3, 'east'), (7, 'west')):                               # open leaves folded against the passage wall
        for b in (-1, 0): [h.p(a, y, b, S(R['lattice'], facing=face, open='true')) for y in range(f+1, f+5)]
    OPENINGS.append([h.id, 'gerbang', 'selatan', 37, 93, f+1, 5, 5]); ph(5); h.roof()
def room(id, name, box, use, anchors=''): ROOMS.append([id, name, *box, use])
def F(items, phase=6):
    ph(phase)
    for x, y, z, s in items: put(x, y, z, s)
def lamps(pts):
    """Hanging lanterns: a chain from the ceiling or timber above, then the lantern. pts = (x, y of the lantern, z, chain length); length -1 = a small lantern standing on a tie beam in the roof space."""
    ph(7)
    for x, y, z, n in pts: put(x, y, z, S('lantern', hanging='true' if n >= 0 else 'false')); [put(x, y+1+i, z, S('chain', axis='y')) for i in range(n)]
def interiors():
    st = lambda f: S('dark_oak_stairs', facing=f); tb = S('dark_oak_slab', type='top'); cab = lambda f: S('barrel', facing=f); pot = S('potted_azalea_bush'); cd = S('candle', candles='3'); kang = 'mangrove_planks'
    # main hall: reception in the three middle bays, study west, tea room east
    part('main'); y = 67; room('MH-1', 'Ruang tengah, singgasana', (28, 41, 51, 56), 'Penerimaan tamu dan upacara keluarga'); room('MH-2', 'Kamar barat', (20, 41, 27, 56), 'Ruang baca dan menulis'); room('MH-3', 'Kamar timur', (52, 41, 59, 56), 'Ruang teh dan duduk')
    F([(x, q, 44, 'bamboo_mosaic' if x in (37, 38, 39, 40, 41) and q < 70 else 'dark_oak_planks') for x in range(36, 43) for q in range(y, 71)]+[(x, y, z, 'dark_oak_planks') for x in range(37, 42) for z in (45, 46)]+[(39, 68, 45, st('north')), (37, 68, 45, 'potted_azalea_bush'), (41, 68, 45, 'potted_azalea_bush'), (36, 67, 46, S('decorated_pot', facing='south')), (42, 67, 46, S('decorated_pot', facing='south'))])
    F([(x, y, 47, S('dark_oak_stairs', facing='north')) for x in (38, 39, 40)]+[(x, y, z, S('red_carpet')) for x in (38, 39, 40) for z in range(48, 56)])
    F([(x, 71, 44, 'dark_oak_planks') for x in range(37, 42)]+[(x, 72, 44, 'dark_oak_planks') for x in range(37, 42)]); put(39, 71, 45, S('dark_oak_wall_sign', facing='south')); SIGNS[(39, 71, 45)] = '闈宮德贊'
    for x, f in ((31, 'west'), (47, 'east')): F([(x, y, z, st(f)) for z in (49, 51, 53)]+[(x, y, z, tb) for z in (50, 52)]+[(x, 68, 50, pot), (x, 68, 52, cd)])
    F([(29, y, 42, S('decorated_pot', facing='south')), (49, y, 42, S('decorated_pot', facing='south'))])
    F([(20, q, z, 'bookshelf') for z in range(43, 47) for q in (67, 68, 69)]+[(x, y, z, kang) for x in range(20, 27) for z in (54, 55)]+[(x, 68, z, S('yellow_carpet')) for x in range(20, 27) for z in (54, 55) if x != 23]+[(23, 68, 54, tb), (23, 69, 54, cd), (23, 68, 55, S('yellow_carpet'))]+[(20, y, 49, tb), (20, y, 50, tb), (20, y, 51, tb), (20, 68, 50, cd), (21, y, 50, st('east')), (24, y, 41, cab('south')), (25, y, 41, cab('south')), (22, y, 41, S('lectern', facing='south'))])
    F([(x, y, z, kang) for x in range(52, 59) for z in (54, 55)]+[(x, 68, z, S('yellow_carpet')) for x in range(52, 59) for z in (54, 55) if x != 55]+[(55, 68, 54, tb), (55, 69, 54, pot), (55, 68, 55, S('yellow_carpet'))]+[(58, y, z, tb) for z in (47, 48, 49)]+[(58, 68, 47, S('decorated_pot', facing='west')), (58, 68, 49, cd), (57, y, 48, st('west')), (53, y, 41, cab('south')), (54, y, 41, cab('south')), (57, y, 41, S('decorated_pot', facing='south'))])
    lamps([(x, 72, z, 2) for x in (23, 31, 39, 47, 55) for z in (43, 48, 53)]+[(x, 77, z, -1) for x in (27, 35, 43, 51) for z in (47, 49)])
    # rear hall: living quarters
    part('rear'); room('RH-1', 'Ruang duduk', (36, 12, 43, 21), 'Ruang keluarga harian'); room('RH-2', 'Kamar tidur selir', (20, 12, 35, 21), 'Tidur dan berias'); room('RH-3', 'Ruang pakaian dan kerja tangan', (44, 12, 59, 21), 'Pakaian, menjahit, bersantai')
    F([(38, y, 12, tb), (39, y, 12, tb), (40, y, 12, tb), (39, 68, 12, S('decorated_pot', facing='south')), (38, 68, 12, cd), (37, y, 12, st('north')), (41, y, 12, st('north'))])
    F([(x, y, z, kang) for x in range(20, 27) for z in (19, 20)]+[(x, 68, z, S('yellow_carpet')) for x in range(20, 27) for z in (19, 20)]+[(22, y, 13, S('red_bed', facing='north', part='foot')), (22, y, 12, S('red_bed', facing='north', part='head')), (21, y, 12, cab('up')), (23, y, 12, cab('up')), (21, 68, 12, cd), (20, y, 12, 'dark_oak_planks'), (20, 68, 12, 'dark_oak_planks'), (24, y, 12, 'dark_oak_planks'), (24, 68, 12, 'dark_oak_planks'), (30, y, 12, tb), (31, y, 12, tb), (31, 68, 12, cd), (30, y, 13, st('south')), (33, y, 12, S('chest', facing='south')), (28, y, 12, cab('south')), (34, y, 20, S('decorated_pot', facing='north'))])
    F([(x, y, z, kang) for x in range(52, 59) for z in (19, 20)]+[(x, 68, z, S('yellow_carpet')) for x in range(52, 59) for z in (19, 20)]+[(46, y, 12, S('loom', facing='south')), (48, y, 12, S('loom', facing='south')), (50, y, 12, S('chest', facing='south')), (52, y, 12, cab('south')), (53, y, 12, cab('south')), (54, y, 12, cab('south')), (57, y, 12, tb), (58, y, 12, tb), (58, 68, 12, cd), (57, y, 13, st('south')), (44, y, 20, S('decorated_pot', facing='north'))])
    lamps([(x, 72, z, 1) for x in (23, 31, 39, 47, 55) for z in (14, 18)]+[(x, 75, 17, -1) for x in (27, 35, 43, 51)])
    def side(s, m, front):
        o, i = ('west', 'east') if s == 'B' else ('east', 'west'); w = dict(B='B', T='T')[s]; y = 66; X = m; f = lambda *q: F([(X(x), a, z, t) for x, a, z, t in q])
        bx = lambda x0, z0, x1, z1: (min(X(x0), X(x1-1)), z0, max(X(x0), X(x1-1))+1, z1)
        part('front_'+s); room('SD-'+w, 'Ruang makan' if s == 'B' else 'Ruang lukis dan kaligrafi', bx(5, 64, 14, 83), 'Makan bersama' if s == 'B' else 'Melukis dan menulis')
        for z in (67, 79): f(*[(x, y, q, tb) for x in (8, 9) for q in (z-1, z, z+1)], (7, y, z, st(o)), (10, y, z, st(i)), (8, 67, z, cd), (9, 67, z, pot))
        f(*[(5, y, z, cab(i)) for z in (72, 73, 74)], (5, y, 65, S('decorated_pot', facing=i)), (5, y, 81, S('decorated_pot', facing=i)), *([(5, y, z, 'bookshelf') for z in (69, 70, 76, 77)]+[(5, 67, z, 'bookshelf') for z in (69, 70, 76, 77)] if s == 'T' else [(5, y, 70, S('chest', facing=i)), (5, y, 76, S('chest', facing=i))]))
        lamps([(X(9), 70, z, 0) for z in (69, 77)]+[(X(x), 71, z, 0) for x in (7, 11) for z in (66, 73, 80)])
        part('back_'+s); room('SB-'+w, 'Kamar dayang' if s == 'B' else 'Ruang tekstil', bx(5, 22, 14, 39), 'Tidur dan istirahat dayang' if s == 'B' else 'Menjahit dan menyimpan kain')
        if s == 'B': f(*[(5, y, z, S('white_bed', facing=o, part='head')) for z in (24, 27, 33, 36)], *[(6, y, z, S('white_bed', facing=o, part='foot')) for z in (24, 27, 33, 36)], *[(5, y, z, S('chest', facing=i)) for z in (25, 28, 34, 37)], (5, y, 30, tb), (5, 67, 30, cd), (12, y, 23, S('decorated_pot', facing='south')))
        else: f(*[(5, y, z, S('loom', facing=i)) for z in (24, 27, 33, 36)], *[(5, y, z, cab(i)) for z in (25, 28, 34, 37)], *[(9, y, z, tb) for z in (24, 25, 35, 36)], (9, 67, 25, cd), (9, 67, 36, cd), (5, y, 30, S('chest', facing=i)))
        lamps([(X(9), 70, z, 0) for z in (27, 33)]+[(X(x), 71, z, 0) for x in (7, 11) for z in (24, 30, 36)])
        part('north_'+s); room('KU-'+w, 'Dapur teh' if s == 'B' else 'Ruang obat', bx(5, 53, 10, 62), 'Air panas, teh, makanan ringan' if s == 'B' else 'Menyiapkan obat')
        if s == 'B': f((5, y, 54, S('smoker', facing=i)), (5, y, 55, S('furnace', facing=i)), (5, y, 56, 'crafting_table'), (5, y, 58, S('water_cauldron')), (5, y, 60, cab(i)), (5, y, 61, cab(i)), (8, y, 53, S('chest', facing='south')))
        else: f((5, y, 54, tb), (5, 67, 54, S('brewing_stand')), (5, y, 55, tb), (5, 67, 55, cd), *[(5, q, z, cab(i)) for z in (58, 59, 60) for q in (66, 67)], (8, y, 53, S('chest', facing='south')), (6, y, 61, S('decorated_pot', facing='north')))
        lamps([(X(7), 69, z, 0) for z in (55, 59)])
        part('south_'+s); room('KS-'+w, 'Ruang jaga kasim' if s == 'B' else 'Gudang perlengkapan', bx(5, 85, 10, 90), 'Jaga gerbang siang dan malam' if s == 'B' else 'Alat kebersihan dan persediaan')
        if s == 'B': f((5, y, 85, S('white_bed', facing='north', part='head')), (5, y, 86, S('white_bed', facing='north', part='foot')), (5, y, 89, tb), (5, 67, 89, cd), (6, y, 89, st(i)))
        else: f(*[(5, q, z, cab('up')) for z in (85, 86, 87) for q in (66, 67)], (5, y, 89, S('chest', facing=i)), (7, y, 89, S('composter')))
        lamps([(X(7), 69, 87, 3)])
        part('ear_'+s); room('KB-'+w, 'Ruang mandi' if s == 'B' else 'Gudang pakaian', bx(5, 11, 18, 16), 'Mandi dan mencuci' if s == 'B' else 'Peti pakaian musiman')
        if s == 'B': f((6, y, 11, S('water_cauldron')), (7, y, 11, S('water_cauldron')), (14, y, 11, tb), (15, y, 11, tb), (15, 67, 11, cd), (17, y, 11, cab('south')), (17, y, 12, cab('west')), (5, y, 15, S('decorated_pot', facing='north')))
        else: f(*[(x, y, 11, S('chest', facing='south')) for x in (5, 7, 15, 17)], *[(x, q, 11, cab('south')) for x in (6, 16) for q in (66, 67)])
        lamps([(X(x), 69, 13, 0) for x in (9, 13)]+[(X(x), 69, 13, 3) for x in (6, 16)])
    pair(side)
    room('GB', 'Gerbang Jingrenmen', (37, 89, 42, 94), 'Satu-satunya jalan masuk'); part('gate'); lamps([(39, 70, 91, 0)])
def gardens():
    part('well'); lamps([(21, 69, 32, 0), (21, 69, 36, 0)])
    part('yard', 'Lampu batu, tempayan air, dan pohon'); ph(7)
    for x, z in ((26, 73), (31, 86), (22, 86), (13, 46), (14, 55), (27, 30), (30, 35), (15, 18), (4, 5), (15, 5), (27, 5), (5, 46), (18, 77), (14, 91), (6, 19), (34, 26), (34, 76)):
        for q in (x, mirror(x)): put(q, 65, z, 'chiseled_stone_bricks'); put(q, 66, z, S('lantern'))
    for x, z in ((39, 6), (55, 36)): put(x, 65, z, 'chiseled_stone_bricks'); put(x, 66, z, S('lantern'))
    for q in (28, 50): put(q, 67, 60, S('water_cauldron'))
    for x, z in ((33, 60), (26, 67), (34, 67)):
        for q in (x, mirror(x)): put(q, 67, z, 'chiseled_stone_bricks'); put(q, 68, z, S('lantern'))
    for q in (32, 46): put(q, 65, 27, S('decorated_pot', facing='south'))
    for q in (25, 53):                                                       # two small trees in the front court
        for x in range(q-1, q+2):
            for z in range(77, 80): put(x, 64, z, 'grass_block' if (x, z) != (q, 78) else 'dirt')
        [put(q, y, 78, S('oak_log', axis='y')) for y in range(65, 70)]
        for y in (68, 69, 70, 71):
            r = 2 if y < 70 else 1
            for x in range(q-r, q+r+1):
                for z in range(78-r, 79+r):
                    if abs(x-q)+abs(z-78) < 2*r: put(x, y, z, S('oak_leaves', distance=max(1, min(7, abs(x-q)+abs(z-78)+max(0, y-69)))), over=False)
def build():
    if V: return V
    halls(); terrace(); perimeter(); screen(); well(); interiors(); gardens(); court(); fix_stairs(V); return V
if __name__ == '__main__':
    build(); import collections; print(len(V), 'blok', len({v[0] for v in V.values()}), 'keadaan', len(PARTS), 'bagian'); print(collections.Counter((a, b) for _, a, b, *_ in CLASH).most_common(20), 'memotong', CUTS[:9], len(CUTS)); print('y', min(p[1] for p in V), max(p[1] for p in V)); [print(h.id, h.t, h.kind, h.top) for h in H.values() if not h.id.endswith('_T')]
