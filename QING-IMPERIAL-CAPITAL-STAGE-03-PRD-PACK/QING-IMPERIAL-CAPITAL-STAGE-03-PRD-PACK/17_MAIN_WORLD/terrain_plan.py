#!/usr/bin/env python3
"""Terrain of the Qing region as the masterplan has it today: lowland, rivers, lakes, canals, the palace moat and Jingshan. It reads the shapes from the project data, so nothing is drawn twice.
This is a configuration. NOTHING of it has been put into a world: most water is Proposed (ADR-007), Jingshan is Proposed (ADR-008).
column(x, z) answers for every world block of the envelope: ground, water, bed and the feature that decides it. Usage: terrain_plan.py --out FOLDER"""
import hashlib, json, math, sys
from functools import lru_cache
from pathlib import Path
HERE = Path(__file__).resolve().parent; S3 = HERE.parent; ROOT = S3.parents[1]; sys.path[:0] = [str(S3/'14_NORTH_AXIS'), str(S3/'15_HYDROLOGY'), str(S3/'12_GRID_QUANTIZATION')]
import water_network as w, jingshan_checks as hill_data
CONFIG = json.loads((HERE/'WORLD-CONFIG.json').read_text(encoding='utf-8')); RULES = json.loads((ROOT/'WORLD_LAYOUT_MASTER.json').read_text(encoding='utf-8'))['global_lowland_terrain']; INFRA = json.loads((ROOT/'INFRASTRUCTURE_NETWORK_MASTER.json').read_text(encoding='utf-8'))
E = CONFIG['java_envelopes']['qing_empire']; ENVELOPE = (E['x_min'], E['z_min'], E['x_max'], E['z_max']); DX, DZ = 21500, -5000; CAPITAL = (DX, DZ, DX+5000, DZ+10000)          # local + (21500, -5000) = world, the Stage 03 transform; not canonical yet
Y = CONFIG['generator']['surface_block_y']; SEED = CONFIG['seed']; HILL = hill_data.HILL[18]; SWELL, WAVE, EDGE = 3, 384, 512               # low swells outside the capital: height, wave length, width of the strip in which they fade out
CANON, PROP, ASSUME = 'CANONICAL', 'PROPOSED', 'DESIGN_ASSUMPTION'
@lru_cache(None)
def corner(i, j): return int.from_bytes(hashlib.sha256(f'{SEED}/qing:terrain/lowland_swell/{i}/{j}'.encode()).digest()[:4], 'big')/2**32
def swell(x, z):
    """0 to 3 blocks above Y 64, smooth, the same for the same seed; 0 in the capital."""
    a, b, c, d = CAPITAL; far = math.hypot(max(a-x, x-c, 0), max(b-z, z-d, 0))
    if far == 0: return 0
    f = lambda t: t*t*(3-2*t); i, u = divmod(x/WAVE, 1); j, v = divmod(z/WAVE, 1); u, v = f(u), f(v); i, j = int(i), int(j); n = (corner(i, j)*(1-u)+corner(i+1, j)*u)*(1-v)+(corner(i, j+1)*(1-u)+corner(i+1, j+1)*u)*v
    return math.floor(SWELL*n*f(min(1, far/EDGE))+.5)
def line_distance(x, z, line): return min(math.hypot(x-a-t*(c-a), z-b-t*(d-b)) for (a, b), (c, d) in zip(line, line[1:]) for t in [max(0, min(1, ((x-a)*(c-a)+(z-b)*(d-b))/(((c-a)**2+(d-b)**2) or 1)))])
def features():
    """Every water body and hill with its shape in world blocks, levels, status and source."""
    out = []
    for q in INFRA['waterways']:
        if q['id'].startswith('qing'): out.append(dict(id=q['id'], name=q['name'], kind='river' if 'river' in q['kind'] else 'canal', shape='line', points=[[p['x'], p['z']] for p in q['polyline']], width=q['channel_width'], water_y=q['water_surface_y'], bed_y=q['bed_y'], status=CANON, source='INFRASTRUCTURE_NETWORK_MASTER.json'))
    for k, v in w.BASINS.items():
        if v[1]: a, b, c, d = v[1]; out.append(dict(id=f'qing:water/{k}', name=v[0], kind='lake', shape='box', box=[a+DX, c+DZ, b+DX, d+DZ], water_y=v[2], bed_y=v[3], status=PROP, source='ADR-007; 15_HYDROLOGY/water_network.py'))
    for k, c in w.CH.items(): out.append(dict(id=f'qing:water/{k}', name=c['name'], kind='canal', shape='line', points=[[a+DX, b+DZ] for a, b in c['line']], width=c['width'], water_y=c['surface'], bed_y=c['bed'], status=PROP, source='ADR-007; 15_HYDROLOGY/water_network.py'))
    M = w.n.MOAT; out.append(dict(id='qing:water/tongzihe', name='Moat Forbidden City (筒子河)', kind='moat', shape='rows', box=[min(a for a, _ in M.values())+DX, min(M)+DZ, max(b for _, b in M.values())+DX, max(M)+1+DZ], width=80, water_y=w.POOL, bed_y=w.BED, status=PROP, source='ADR-002 for the place; width 80 is a working value; 14_NORTH_AXIS'))
    xs, zs = zip(*HILL); out.append(dict(id='qing:hill/jingshan', name='Jingshan (景山)', kind='hill', shape='cells', box=[min(xs)+DX, min(zs)+DZ, max(xs)+1+DX, max(zs)+1+DZ], top_y=Y+max(HILL.values()), fill_blocks=sum(HILL.values()), status=PROP, source='ADR-008, height +18 and layout 2; 14_NORTH_AXIS/jingshan_checks.py'))
    out.append(dict(id='qing:terrain/lowland_swell', name='Gelombang dataran rendah di luar ibu kota', kind='lowland', shape='function', height_blocks=[0, SWELL], wave_length=WAVE, fades_out_within=EDGE, status=ASSUME, source='terrain_plan.swell; limits from WORLD_LAYOUT_MASTER.json')); return out
F = features(); LINES = [q for q in F if q['shape'] == 'line']; BOXES = [q for q in F if q['shape'] == 'box']
PALACE = w.n.PALACE if isinstance(w.n.PALACE, dict) else None
def moat(x, z):
    """In the water ring: between the outer edge of the moat and the 20-block strip around the palace wall."""
    r = w.n.MOAT.get(z-DZ)
    if not r or not r[0] <= x-DX < r[1]: return False
    n = math.sqrt(677); a, b = x-DX+.5-2378.5, z-DZ+.5-3033.5; return not (abs((a*26-b)/n) < 1201/2+20 and abs((a+b*26)/n) < 1551/2+20)
def column(x, z):
    """What the plan wants at one world block. Water goes before hill, hill before plain."""
    for q in LINES:
        if line_distance(x, z, q['points']) < q['width']/2: return dict(ground=q['bed_y'], water=q['water_y'], feature=q['id'], status=q['status'])
    for q in BOXES:
        a, b, c, d = q['box']
        if a <= x < c and b <= z < d: return dict(ground=q['bed_y'], water=q['water_y'], feature=q['id'], status=q['status'])
    if moat(x, z): return dict(ground=w.BED, water=w.POOL, feature='qing:water/tongzihe', status=PROP)
    h = HILL.get((x-DX, z-DZ), 0)
    if h: return dict(ground=Y+h, water=None, feature='qing:hill/jingshan', status=PROP)
    s = swell(x, z); return dict(ground=Y+s, water=None, feature='qing:terrain/lowland_swell' if s else 'baseline', status=ASSUME if s else 'BASELINE')
OPEN = ['Sungai Timur di data kanonis berhenti di Z -4.500 dan Z 4.500; ruasnya sampai batas envelope belum ada', 'Arti "muka air Y 62": blok air teratas di Y 62 atau di Y 61 (ADR-007)', 'Danau dan kanal masih berbentuk kotak dan garis lurus; tepi alami belum digambar', 'Puncak Jingshan Y 82 melebihi batas pad Y 72; memerlukan pengecualian di ADR-008', 'Lebar moat 80 masih nilai kerja', 'Bioma per kawasan belum ditentukan']
def write(P):
    P = Path(P); (P/'TERRAIN_PLAN.json').write_text(json.dumps(dict(schema_version=1, applied_to_world=False, note='Configuration only; made by terrain_plan.py from the project data. Coordinates are world blocks, minimum inclusive and maximum exclusive.', seed=SEED, baseline_ground_y=Y, envelope=dict(zip(('x_min', 'z_min', 'x_max', 'z_max'), ENVELOPE)), capital=dict(zip(('x_min', 'z_min', 'x_max', 'z_max'), CAPITAL)), limits={k: RULES[k] for k in ('ordinary_ground_y_min', 'ordinary_ground_y_max', 'local_exception_y_min', 'local_exception_y_max', 'maximum_natural_relief_in_128_block_window', 'maximum_natural_relief_in_512_block_window')}, order_of_precedence=['water', 'hill', 'lowland', 'baseline'], features=F, open_questions=OPEN), ensure_ascii=False, indent=1)+'\n', encoding='utf-8', newline='\n'); (P/'TERRAIN-PLAN-MAP.svg').write_text(draw(), encoding='utf-8', newline='\n')
def draw():
    t = []; T = lambda x, y, s, z=13, c='#1d1d1d', an='start', b=0: t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" text-anchor="{an}"{" font-weight=%s700%s" % (chr(34), chr(34)) if b else ""}>{s}</text>'); col = {CANON: '#1f6fb2', PROP: '#7fb4dc'}
    def panel(box, k, ox, oy, small):
        X, Z = lambda x: ox+(x-box[0])*k, lambda z: oy+(z-box[1])*k; t.append(f'<clipPath id="c{ox}"><rect x="{ox}" y="{oy}" width="{(box[2]-box[0])*k}" height="{(box[3]-box[1])*k}"/></clipPath><rect x="{ox}" y="{oy}" width="{(box[2]-box[0])*k}" height="{(box[3]-box[1])*k}" fill="#e6ebd3" stroke="#555"/><g clip-path="url(#c{ox})">')
        a, b, c, d = CAPITAL; t.append(f'<rect x="{X(a)}" y="{Z(b)}" width="{(c-a)*k}" height="{(d-b)*k}" fill="#f6f2e4" stroke="#8a7a4a" stroke-dasharray="6 4"/>')
        for q in sorted(F, key=lambda q: q['status'] == CANON):
            if q['shape'] == 'line': t.append('<path d="M'+'L'.join(f'{X(p):.1f} {Z(r):.1f}' for p, r in q['points'])+f'" fill="none" stroke="{col[q["status"]]}" stroke-width="{max(1.4, q["width"]*k):.1f}"/>')
            elif q['shape'] == 'box': e = q['box']; t.append(f'<rect x="{X(e[0]):.1f}" y="{Z(e[1]):.1f}" width="{(e[2]-e[0])*k:.1f}" height="{(e[3]-e[1])*k:.1f}" fill="{col[q["status"]]}"/>')
        n = math.sqrt(677); P = lambda hw, hd: ' '.join(f'{X(DX+2378.5+(u*26+v)/n):.1f},{Z(DZ+3033.5+(-u+v*26)/n):.1f}' for u, v in ((-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd)))
        t.append(f'<polygon points="{P(700.5, 875.5)}" fill="{col[PROP]}"/><polygon points="{P(620.5, 795.5)}" fill="#f6f2e4"/><polygon points="{P(600.5, 775.5)}" fill="#f0c9a0" stroke="#9a2f1f" stroke-width="{1 if small else 2}"/>'); e = next(q for q in F if q['kind'] == 'hill')['box']; t.append(f'<ellipse cx="{X((e[0]+e[2])/2):.1f}" cy="{Z((e[1]+e[3])/2):.1f}" rx="{max(3, (e[2]-e[0])*k/2):.1f}" ry="{max(2, (e[3]-e[1])*k/2):.1f}" fill="#6f8f3f"/>'); x, z = 24009, -2359; t.append(f'<circle cx="{X(x):.1f}" cy="{Z(z):.1f}" r="{3 if small else 5}" fill="#b0007a"/></g>'); return X, Z
    T(40, 40, 'Rencana medan kawasan Qing, belum diterapkan ke dunia', 22, b=1); T(40, 64, 'Koordinat dunia, utara di atas. Dunia kandidat sekarang rata di Y 64 di seluruh peta ini.', 14, '#5a5a5a')
    X, Z = panel(ENVELOPE, .025, 60, 110, 1); T(60, 102, 'Seluruh envelope, 10.000 x 30.000', 14, b=1); [T(54, Z(z)+4, f'{z}', 11, '#5a5a5a', 'end') for z in range(-15000, 15001, 5000)]; [T(X(x), 110+750+16, f'{x}', 11, '#5a5a5a', 'middle') for x in (19000, 24000, 29000)]
    X, Z = panel(CAPITAL, .075, 400, 110, 0); T(400, 102, 'Ibu kota, 5.000 x 10.000', 14, b=1); [T(394, Z(z)+4, f'{z}', 11, '#5a5a5a', 'end') for z in range(-5000, 5001, 2500)]; [T(X(x), 110+750+16, f'{x}', 11, '#5a5a5a', 'middle') for x in (21500, 24000, 26500)]
    y = 132
    for c, h, l in ((col[CANON], 'Air kanonis', 'Sungai Timur dan kanal Taman Timur'), (col[PROP], 'Air usulan', 'ADR-007, belum Accepted'), ('#6f8f3f', 'Jingshan, usulan', f'ADR-008, puncak Y {Y+18}'), ('#f0c9a0', 'Forbidden City', 'Lokasi Accepted, ADR-002'), ('#b0007a', 'Jingren Gong', 'Titik kandidat'), ('#f6f2e4', 'Ibu kota', 'Rata di Y 64'), ('#e6ebd3', 'Luar ibu kota', 'Gelombang 0-3 blok, asumsi desain')): t.append(f'<rect x="808" y="{y-14}" width="26" height="19" fill="{c}" stroke="#777"/>'); T(844, y, h, 14, b=1); T(844, y+18, l, 13, '#5a5a5a'); y += 50
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1110 900" width="1110" height="900" font-family="Segoe UI, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/>'+''.join(t)+'</svg>\n'
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); write(sys.argv[sys.argv.index('--out')+1]); import collections; print(collections.Counter((q['kind'], q['status']) for q in F)); print([q for q in F if q['kind'] in ('hill', 'moat')])
    for n, x, z in (('Jingren', 24009, -2359), ('sungai', 26150, -2200), ('Beihai', 22980, -2600), ('moat barat', 23200, -1967), ('Jingshan', 23841, -2936), ('luar', 20000, 9000), ('jalur tembok', 23260, -1967)): print(n, column(x, z))
