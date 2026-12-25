"""Writes every machine-readable file of the blueprint from the voxel model. Usage: jingren_outputs.py --out FOLDER"""
import collections, csv, gzip, hashlib, io, json, struct, sys
from pathlib import Path
from jg_blocks import *
import jingren_model as m, jg_checks as k
ID, REV = 'qing:forbidden_city/inner/jingrengong', 3; PLACE = next(q for q in json.loads((Path(__file__).resolve().parents[2]/'08_DATA/FORBIDDEN_CITY_PLACEMENT_MANIFEST.json').read_text(encoding='utf-8'))['placements'] if q['structure_id'] == ID)
HALL_LOCAL, HALL_WORLD = tuple(PLACE['anchor']['capital_local']), (PLACE['anchor']['x'], PLACE['anchor']['z'])          # centre block of the main hall, fixed by ADR-018
TX, TZ = m.TILE; LX, LZ = HALL_LOCAL[0]-39, HALL_LOCAL[1]-48; WX, WZ = HALL_WORLD[0]-39, HALL_WORLD[1]-48
AIR = 'minecraft:air'; RESERVE = 3                                          # z 0..2 belongs to the south wall of the neighbouring Chengqian Gong and is left untouched
def expected():
    """State of every cell the blueprint controls: all listed blocks, and air for every other cell from y 65 up."""
    V = m.build(); E = {p: v[0] for p, v in V.items()}
    for x in range(79):
        for z in range(RESERVE, 95):
            for y in range(65, m.YMAX): E.setdefault((x, y, z), AIR)
    return E
def digest(E): h = hashlib.sha256(); [h.update(f'{p[0]},{p[1]},{p[2]}={E[p]}\n'.encode()) for p in sorted(E)]; return h.hexdigest()
def voxels():
    V = m.build(); pal = sorted({v[0] for v in V.values()}); parts = sorted(m.PARTS); pi, qi = {s: i for i, s in enumerate(pal)}, {s: i for i, s in enumerate(parts)}; layers = {}
    for y in range(m.YMIN, m.YMAX):
        runs = []
        for z in range(95):
            r = None
            for x in range(80):
                v = V.get((x, y, z)); key = (pi[v[0]], qi[v[1]], v[2]) if v else None
                if r and key == r[1]: r[2] += 1; continue
                if r and r[1]: runs.append([z, r[0], r[2], *r[1]])
                r = [x, key, 1]
        if runs: layers[str(y)] = runs
    return dict(schema='empires.voxel_blueprint/1', structure_id=ID, geometry_revision=REV, quantization='ADR-012', status='OWNER_APPROVED_REFERENCE', minecraft=dict(edition='java', version='1.21.1', data_version=3955), frame=dict(origin='north-west-bottom', x='east', y='up, world height', z='south', bounds='min-inclusive, max-exclusive', rotation='GRID'), bounds=dict(x=[0, 79], y=[m.YMIN, m.YMAX], z=[0, 95]), test_tile=dict(size=[128, 128], offset=[TX, TZ]),
        rules=dict(unlisted_cells_from_y65='minecraft:air', unlisted_cells_below_y65='leave untouched', reserved_cells='z 0..2 (neighbouring wall): leave untouched at every height'), block_entities=[dict(pos=list(p), text=t, colour='yellow', glowing=True) for p, t in sorted(m.SIGNS.items())], phases={str(a): b for a, b in m.PHASES.items()}, parts={i: m.PARTS[i] for i in parts}, part_order=parts, run_format='[z, x, length, palette, part, phase]', palette=pal, block_count=sum(v[0] != AIR for v in V.values()), sha256_expected=digest(expected()), layers=layers)
# --- vanilla structure files (NBT)
def nbt(v):
    """(type id, payload) of a Python value: int, str, list or dict."""
    if isinstance(v, bool): return 1, struct.pack('>b', v)
    if isinstance(v, int): return 3, struct.pack('>i', v)
    if isinstance(v, str): b = v.encode('utf-8'); return 8, struct.pack('>H', len(b))+b
    if isinstance(v, list): q = [nbt(e) for e in v]; return 9, struct.pack('>bi', q[0][0] if q else 0, len(q))+b''.join(e[1] for e in q)
    o = b''
    for a, e in v.items(): t, b = nbt(e); n = a.encode(); o += struct.pack('>bH', t, len(n))+n+b
    return 10, o+b'\0'
def chunks():
    """Cells grouped by the 16 x 16 chunk of the test tile."""
    out = collections.defaultdict(dict)
    for (x, y, z), s in expected().items(): out[(x+TX)//16, (z+TZ)//16][x, y, z] = s
    return dict(sorted(out.items()))
def template(cells):
    lo = [min(p[i] for p in cells) for i in range(3)]; hi = [max(p[i] for p in cells) for i in range(3)]; pal = sorted(set(cells.values())); ix = {s: i for i, s in enumerate(pal)}; bl = []
    for p in sorted(cells, key=lambda p: (p[1], p[2], p[0])):
        e = dict(pos=[p[i]-lo[i] for i in range(3)], state=ix[cells[p]])
        if p in m.SIGNS: e['nbt'] = dict(id='minecraft:sign', front_text=dict(messages=['""', json.dumps(m.SIGNS[p], ensure_ascii=False), '""', '""'], color='yellow', has_glowing_text=True), is_waxed=True)
        bl.append(e)
    P = []
    for s in pal: n, q = split(s); P.append(dict(Name=n, Properties=q) if q else dict(Name=n))
    raw = b'\x0a\0\0'+nbt(dict(DataVersion=3955, size=[hi[i]-lo[i]+1 for i in range(3)], palette=P, blocks=bl, entities=[]))[1]; b = io.BytesIO()
    with gzip.GzipFile(fileobj=b, mode='wb', mtime=0, filename='') as g: g.write(raw)
    return lo, hi, b.getvalue(), hashlib.sha256(raw).hexdigest()
# --- characters
ANCHORS = [  # id, character, room, x, foot height, z, facing, activity, time
 ('A01', 'CHR-B2D3E956', 'MH-1', 39, 67, 49, 'south', 'Menerima tamu', 'pagi'), ('A02', 'CHR-B2D3E956', 'RH-2', 29, 67, 16, 'south', 'Berias dan beristirahat', 'malam'), ('A03', 'CHR-B2D3E956', 'MH-3', 55, 67, 51, 'west', 'Minum teh', 'sore'),
 ('A04', 'GEN-PAL-01', 'MH-1', 34, 67, 48, 'east', 'Mengatur audiensi', 'pagi'), ('A05', 'GEN-PAL-02', 'GB', 39, 66, 90, 'south', 'Menjaga gerbang', 'siang'), ('A06', 'GEN-PAL-02', 'KS-B', 8, 66, 87, 'east', 'Jaga malam', 'malam'),
 ('A07', 'GEN-PAL-04', 'KU-B', 7, 66, 56, 'west', 'Menyiapkan teh', 'pagi'), ('A08', 'GEN-PAL-04', 'SD-B', 12, 66, 70, 'west', 'Menyajikan makanan', 'siang'), ('A09', 'GEN-PAL-05', 'SB-B', 9, 66, 30, 'east', 'Beristirahat', 'malam'), ('A10', 'GEN-PAL-05', 'RH-3', 48, 67, 14, 'north', 'Menenun', 'siang'), ('A11', 'GEN-PAL-05', 'KB-B', 9, 66, 13, 'north', 'Menyiapkan air mandi', 'sore'),
 ('A12', 'GEN-PAL-06', 'KS-T', 70, 66, 87, 'east', 'Memeriksa persediaan', 'siang'), ('A13', 'GEN-OTH-04', 'KU-B', 7, 66, 55, 'west', 'Memasak makanan ringan', 'siang'), ('A14', 'GEN-OTH-07', 'KU-T', 71, 66, 56, 'east', 'Meracik obat', 'pagi'), ('A15', 'GEN-PAL-05', 'well', 26, 65, 34, 'west', 'Mengambil air sumur', 'pagi'), ('A16', 'GEN-PAL-04', 'court', 39, 65, 75, 'north', 'Menyapu halaman', 'pagi'), ('A17', 'GEN-PAL-05', 'RH-1', 41, 67, 15, 'south', 'Merapikan ruang duduk', 'pagi')]
ROUTES = [('J1', 'Tamu menuju singgasana', 'GATE', 'A01'), ('J2', 'Teh dari dapur ke ruang tengah', 'A07', 'A04'), ('J3', 'Makanan ke ruang makan', 'A13', 'A08'), ('J4', 'Dayang ke kamar tidur', 'A09', 'A02'), ('J5', 'Air sumur ke ruang mandi', 'A15', 'A11'), ('J6', 'Tabib ke kamar tidur', 'A14', 'A02'), ('J7', 'Jaga malam ke gerbang', 'A06', 'A05'), ('J8', 'Persediaan ke ruang pakaian', 'A12', 'A10'), ('J9', 'Dari singgasana ke ruang teh', 'A01', 'A03'), ('J10', 'Lewat pintu belakang ke ruang duduk', 'A01', 'A17')]
def stand(P, x, foot, z):
    for y in (foot-1, foot):
        if (x, z, y) in P: return x, z, y
def routes():
    P = k.surfaces(k.cells()); A = {a[0]: stand(P, a[3], a[4], a[5]) for a in ANCHORS}; A['GATE'] = (39, 94, 65); out = []
    for i, n, a, b in ROUTES:
        r = k.path(P, A[a], A[b]) if A[a] and A[b] else None; w = [q for j, q in enumerate(r) if j in (0, len(r)-1) or (r[j+1][0]-q[0], r[j+1][1]-q[1]) != (q[0]-r[j-1][0], q[1]-r[j-1][1])] if r else []; out.append((i, n, a, b, len(r)-1 if r else None, w))
    return out
# --- tables
def item_of(n): return dict(water='water_bucket', water_cauldron='cauldron', dark_oak_wall_sign='dark_oak_sign').get(n.split(':')[1], n.split(':')[1])
def materials():
    c = collections.defaultdict(collections.Counter)
    for v in m.build().values():
        if v[0] != AIR: c[v[0].partition('[')[0]][v[2]] += 1
    rows = []
    for n in sorted(c, key=lambda n: (-sum(c[n].values()), n)):
        t = sum(c[n].values()); it = t//2 if n.endswith('_bed') and n.startswith('minecraft') else t
        if n.endswith('potted_azalea_bush'): name = 'flower_pot + azalea'
        else: name = item_of(n)
        rows.append([n, 'kustom' if n.startswith('empires') else 'vanilla', t, name, it, -(-it//64), *[c[n][q] for q in m.PHASES]])
    return rows
def coordinates():
    V = m.build(); rows = []; f = lambda t, i, n, b: rows.append([t, i, n, *b, b[1]-b[0], b[5]-b[4], b[3]-b[2], b[0]+TX, b[4]+TZ, b[0]+LX, b[4]+LZ, b[0]+WX, b[4]+WZ])
    for i in m.PARTS: q = [p for p, v in V.items() if v[1] == i]; f('bagian', i, m.PARTS[i], [min(p[0] for p in q), max(p[0] for p in q)+1, min(p[1] for p in q), max(p[1] for p in q)+1, min(p[2] for p in q), max(p[2] for p in q)+1])
    for h in m.H.values(): a, b = h.xz(0, -h.W), h.xz(h.L-1, h.W); f('badan', h.id, 'Badan '+h.name, [min(a[0], b[0]), max(a[0], b[0])+1, h.floor, h.top+2, min(a[1], b[1]), max(a[1], b[1])+1])
    for r in m.ROOMS: y = next(h.floor for h in m.H.values() if h.id in dict(MH='main', RH='rear').get(r[0][:2], '') or h.id == 'gate') if r[0][:2] in ('MH', 'RH') else 65; y = 66 if r[0][:2] in ('MH', 'RH') else 65; f('ruang', r[0], r[1], [r[2], r[4], y, y+1, r[3], r[5]])
    for i, o in enumerate(m.OPENINGS): hz = o[2] in ('north', 'south', 'selatan'); f(o[1], f'{o[0]}#{i:02d}', f'Menghadap {o[2]}', [o[3], o[3]+(o[6] if hz else 1), o[5], o[5]+o[7], o[4], o[4]+(1 if hz else o[6])])
    for i, _, x, z, w, n in m.STAIRS: f('tangga', i, f'Lebar {w}, naik {n} blok', [x-(w//2), x+w//2+1, 65, 65+n, z, z+1])
    for h in m.H.values():
        for a in h.cols:
            for b in sorted({-h.W, h.W}|{q for i, q in h.inner if i == a}): x, z = h.xz(a, b); f('kolom', h.id, f'Kolom {a}/{b}', [x, x+1, h.floor+1, h.floor+h.colh+1, z, z+1])
    return rows
def batches():
    V = m.build(); rows, files = [], {}
    for (cx, cz), c in chunks().items():
        lo, hi, data, sha = template(c); n = f'jingren_c{cx}_{cz}.nbt'; files[n] = data; ph = collections.Counter(V[p][2] for p in c if p in V and V[p][0] != AIR)
        rows.append([f'JRG-R{REV}-C{cx}{cz}', cx, cz, lo[0]+TX, lo[1], lo[2]+TZ, hi[0]+TX+1, hi[1]+1, hi[2]+TZ+1, len(c), sum(ph.values()), *[ph[q] for q in m.PHASES], sum(s.startswith('empires:') for s in c.values()), n, sha, 'PLANNED'])
    return rows, files
def rooms():
    C = k.cells(); L = k.lightmap(C); P = k.surfaces(C); D = k.distances(P, (39, 94, 65)); rows = []
    for i, n, x0, z0, x1, z1, use in m.ROOMS:
        q = [(x, z, y) for x, z, y in P if x0 <= x < x1 and z0 <= z < z1 and (x, z, y) in D and y < 68]; fl = 66 if i[:2] in ('MH', 'RH') else 65; up = [next((y for y in range(fl+1, 88) if (s := C.get((x, y, z))) and not (palace(s) and passable(s)) and not any(t in s for t in ('lantern', 'chain', 'candle', 'carpet', 'door_leaf', 'gate_leaf', 'painting', 'calligraphy', 'hanging_herbs'))), 88)-fl-1 for x, z, _ in q]
        rows.append([i, n, use, x1-x0, z1-z0, (x1-x0)*(z1-z0), len(q), fl, min(u for u in up), min(L.get((x, y+1, z), 0) for x, z, y in q), 'asumsi desain'])
    return rows
def tables(P):
    def w(f, h, r):
        with open(P/f, 'w', encoding='utf-8-sig', newline='') as o: q = csv.writer(o); q.writerow(h); q.writerows(r)
    w('MATERIALS.csv', ['block', 'kind', 'blocks', 'item', 'items', 'stacks', *[f'phase_{i}' for i in m.PHASES]], materials()); w('COORDINATES.csv', ['type', 'id', 'name', 'x0', 'x1', 'y0', 'y1', 'z0', 'z1', 'size_x', 'size_z', 'size_y', 'tile_x', 'tile_z', 'capital_x', 'capital_z', 'world_x', 'world_z'], coordinates())
    w('ROOMS.csv', ['id', 'name', 'use', 'size_x', 'size_z', 'area', 'walkable', 'floor_y', 'min_clear_height', 'min_light', 'basis'], rooms()); b, files = batches(); w('BATCHES.csv', ['batch_id', 'chunk_x', 'chunk_z', 'x0', 'y0', 'z0', 'x1', 'y1', 'z1', 'cells', 'blocks', *[f'phase_{i}' for i in m.PHASES], 'custom_blocks', 'file', 'sha256_uncompressed', 'state'], b)
    w('NPC_ANCHORS.csv', ['id', 'character', 'place', 'x', 'foot_y', 'z', 'facing', 'activity', 'time', 'tile_x', 'tile_z'], [[*a, a[3]+TX, a[5]+TZ] for a in ANCHORS]); w('NPC_ROUTES.csv', ['id', 'name', 'from', 'to', 'steps', 'waypoints_x_z_floor'], [[*r[:5], ' '.join(f'{x}/{z}/{y}' for x, z, y in r[5])] for r in routes()])
    (P/'nbt').mkdir(exist_ok=True); [(P/'nbt'/n).write_bytes(d) for n, d in files.items()]; d = voxels(); lay = d.pop('layers'); t = json.dumps(d, ensure_ascii=False, indent=1)[:-2]+',\n "layers": {\n'+',\n'.join(f'  "{y}": '+json.dumps(r, separators=(',', ':')) for y, r in lay.items())+'\n }\n}\n'; (P/'jingren_gong.voxels.json').write_text(t, encoding='utf-8', newline='\n')
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); P = Path(sys.argv[sys.argv.index('--out')+1]); tables(P); [print(*r) for r in rooms()]; [print(r[:5], len(r[5])) for r in routes()]; q = materials(); print(len(q), sum(r[2] for r in q), sum(r[2] for r in q if r[1] == 'kustom')); [print(*r[:6]) for r in q[:14]]
