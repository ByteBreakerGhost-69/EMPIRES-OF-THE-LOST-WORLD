"""The yellow glazed roof tile family (empires:yellow_glazed_*): specification, blockstates, models, textures, loot, tags and names.
Writes a draft resource tree under custom_blocks/ for review; nothing is copied into mod-java. Usage: custom_blocks.py --out FOLDER"""
import json, sys
from pathlib import Path
from PIL import Image
from jg_blocks import *
NS, PRE = 'empires', 'yellow_glazed_'; FACES = ('down', 'up', 'north', 'south', 'west', 'east')
SPEC = dict(
 tile=('Genteng penuh', 'Yellow Glazed Roof Tile', 'Blok penuh pada baris landai, di bawah bubungan, dan pada puncak tembok', dict(axis=['x', 'z']), 'GlazedTileBlock'),
 tile_stairs=('Tangga genteng', 'Yellow Glazed Roof Tile Stairs', 'Baris curam; sudutnya mengikuti aturan tangga biasa', dict(facing=list(DIRS), half=['top', 'bottom'], shape=['straight', 'inner_left', 'inner_right', 'outer_left', 'outer_right'], waterlogged=['true', 'false']), 'StairBlock'),
 tile_slab=('Pelat genteng', 'Yellow Glazed Roof Tile Slab', 'Baris landai di dekat tepi atap, sehingga lereng melengkung', dict(axis=['x', 'z'], type=['top', 'bottom', 'double'], waterlogged=['true', 'false']), 'GlazedTileSlabBlock'),
 eave=('Tepi atap', 'Yellow Glazed Eave Tile', 'Baris paling luar dengan ujung genteng bundar dan lidah tetesan air; outer = sudut antara facing dan sisi searah jarum jam', dict(facing=list(DIRS), shape=['straight', 'outer']), 'GlazedEaveBlock'),
 ridge=('Bubungan utama', 'Yellow Glazed Ridge', 'Garis puncak atap, pangkal segitiga atap, dan puncak tembok', dict(axis=['x', 'z']), 'GlazedRidgeBlock'),
 ridge_end=('Ujung bubungan', 'Yellow Glazed Ridge Ornament', 'Ornamen ujung bubungan (zhengwen); facing mengarah ke luar', dict(facing=list(DIRS)), 'GlazedRidgeEndBlock'),
 slope_ridge=('Bubungan lereng', 'Yellow Glazed Slope Ridge', 'Bubungan yang turun di sepanjang tepi samping atap; facing mengarah naik', dict(facing=list(DIRS), profile=['stairs', 'lower', 'upper']), 'GlazedSlopeRidgeBlock'),
 hip_ridge=('Bubungan sudut', 'Yellow Glazed Hip Ridge', 'Bubungan diagonal di sudut atap; figure 1–5 = patung kecil, 1 di ujung luar', dict(corner=['ne', 'nw', 'se', 'sw'], figure=[str(i) for i in range(6)], profile=['stairs', 'lower', 'upper']), 'GlazedHipRidgeBlock'))
ROT = dict(east=0, south=90, west=180, north=270)
def el(b, side, top, front=None, rot=None):
    """One model box with explicit texture coordinates, valid also outside 0..16."""
    x0, y0, z0, x1, y1, z1 = b; w = lambda a, c: [0, min(16, c-a)]; v = lambda a, c: [16-min(16, c-a), 16]; uv = lambda p, q: [p[0], q[0], p[1], q[1]]
    f = {k: dict(texture=side, uv=uv(w(x0, x1) if k in ('north', 'south') else w(z0, z1), v(y0, y1))) for k in FACES[2:]}; f.update({k: dict(texture=top, uv=uv(w(x0, x1), w(z0, z1))) for k in FACES[:2]})
    for k in front or (): f[k]['texture'] = '#front'
    d = {'from': [x0, y0, z0], 'to': [x1, y1, z1], 'faces': f}
    if rot: d['rotation'] = dict(origin=[8, 8, 8], axis='y', angle=rot, rescale=False)
    return d
def files():
    out = {}; tx = lambda n: f'{NS}:block/{PRE}{n}'; J = lambda p, d: out.__setitem__(p, json.dumps(d, indent=1)+'\n'); A = f'assets/{NS}/'
    st = lambda n, v: J(A+f'blockstates/{PRE}{n}.json', dict(variants=v)); md = lambda n, d: J(A+f'models/block/{PRE}{n}.json', d); ref = lambda n, y=0, x=0: dict(model=f'{NS}:block/{PRE}{n}', **({'x': x} if x else {}), **({'y': y} if y else {}))
    tri = dict(bottom=tx('tile_side'), top=tx('tile_top'), side=tx('tile_side'), particle=tx('tile_side'))
    md('tile', dict(parent='minecraft:block/cube_bottom_top', textures=tri)); st('tile', {'axis=x': ref('tile'), 'axis=z': ref('tile', 90)})
    for k, p in (('tile_slab', 'slab'), ('tile_slab_top', 'slab_top')): md(k, dict(parent=f'minecraft:block/{p}', textures=tri))
    st('tile_slab', {f'axis={a},type={t}': ref(m, 90 if a == 'z' else 0) for a in 'xz' for t, m in (('bottom', 'tile_slab'), ('top', 'tile_slab_top'), ('double', 'tile'))})
    for k, p in (('tile_stairs', 'stairs'), ('tile_stairs_inner', 'inner_stairs'), ('tile_stairs_outer', 'outer_stairs')): md(k, dict(parent=f'minecraft:block/{p}', textures=tri))
    v = {}
    for f in DIRS:
        for h in ('bottom', 'top'):
            for s in SPEC['tile_stairs'][3]['shape']:
                y = (ROT[f]+(270 if h == 'bottom' and s.endswith('left') else 90 if h == 'top' and s.endswith('right') else 0)) % 360; v[f'facing={f},half={h},shape={s}'] = ref('tile_stairs'+('_inner' if 'inner' in s else '_outer' if 'outer' in s else ''), y, 180 if h == 'top' else 0)
    st('tile_stairs', v); ftx = dict(front=tx('eave_front'), side=tx('tile_side'), top=tx('tile_top'), particle=tx('eave_front')); tp = lambda f, r: f['faces']['up'].__setitem__('rotation', r) or f
    slab = lambda fr: tp(el((0, 0, 0, 16, 8, 16), '#side', '#top', fr), 90); md('eave', dict(parent='minecraft:block/block', textures=ftx, elements=[slab(['north'])])); md('eave_outer', dict(parent='minecraft:block/block', textures=ftx, elements=[slab(['north', 'east'])]))
    NR = dict(north=0, east=90, south=180, west=270); st('eave', {f'facing={f},shape={s}': ref('eave'+('_outer' if s == 'outer' else ''), NR[f]) for f in DIRS for s in ('straight', 'outer')})
    rt = dict(side=tx('ridge_side'), top=tx('tile_side'), particle=tx('ridge_side')); sh = lambda s: [el(b, '#side', '#top') for b in boxes(s)]
    md('ridge', dict(parent='minecraft:block/block', textures=rt, elements=sh(T('ridge', axis='x')))); st('ridge', {'axis=x': ref('ridge'), 'axis=z': ref('ridge', 90)})
    md('ridge_end', dict(parent='minecraft:block/block', textures=dict(rt, orn=tx('ornament')), elements=[el(boxes(T('ridge_end', facing='north'))[0], '#side', '#top'), el(boxes(T('ridge_end', facing='north'))[1], '#orn', '#top')])); st('ridge_end', {f'facing={f}': ref('ridge_end', NR[f]) for f in DIRS})
    for q in ('stairs', 'lower', 'upper'):
        md('slope_ridge_'+q, dict(parent='minecraft:block/block', textures=rt, elements=sh(T('slope_ridge', facing='north', profile=q))))
        y = 0 if q == 'upper' else -8
        for g in range(6): md(f'hip_ridge_{q}_{g}', dict(parent='minecraft:block/block', textures=dict(rt, orn=tx('ornament')), elements=[el((5, y, -3, 11, y+6, 19), '#side', '#top', rot=-45)]+([el((6, 0, 14, 10, 8, 18), '#side', '#top', rot=-45)] if q == 'stairs' else [])+([el((6, y+6, 6, 10, y+(17 if g == 1 else 15), 10), '#orn', '#top', rot=-45)] if g else [])))
    st('slope_ridge', {f'facing={f},profile={q}': ref('slope_ridge_'+q, NR[f]) for f in DIRS for q in ('stairs', 'lower', 'upper')}); CR = dict(ne=0, se=90, sw=180, nw=270); st('hip_ridge', {f'corner={c},figure={g},profile={q}': ref(f'hip_ridge_{q}_{g}', CR[c]) for c in CR for g in range(6) for q in ('stairs', 'lower', 'upper')})
    inv = dict(slope_ridge='slope_ridge_upper', hip_ridge='hip_ridge_upper_2'); data = f'data/{NS}/'
    for n, q in SPEC.items():
        J(A+f'models/item/{PRE}{n}.json', dict(parent=f'{NS}:block/{PRE}{inv.get(n, n)}')); e = dict(type='minecraft:item', name=f'{NS}:{PRE}{n}')
        if n == 'tile_slab': e['functions'] = [dict(function='minecraft:set_count', add=False, count=2, conditions=[dict(condition='minecraft:block_state_property', block=f'{NS}:{PRE}{n}', properties=dict(type='double'))])]
        J(data+f'loot_table/blocks/{PRE}{n}.json', dict(type='minecraft:block', pools=[dict(rolls=1, entries=[e], conditions=[dict(condition='minecraft:survives_explosion')])]))
    ids = [f'{NS}:{PRE}{n}' for n in SPEC]; J('data/minecraft/tags/block/mineable/pickaxe.json', dict(replace=False, values=ids)); J('data/minecraft/tags/block/stairs.json', dict(replace=False, values=[ids[1]])); J('data/minecraft/tags/block/slabs.json', dict(replace=False, values=[ids[2]]))
    J('LANG_ADDITIONS.json', dict(id_id={f'block.{NS}.{PRE}{n}': 'Genteng Kaca Kuning: '+q[0] for n, q in SPEC.items()}, en_us={f'block.{NS}.{PRE}{n}': q[1] for n, q in SPEC.items()}))
    J('SPECIFICATION.json', dict(status='DRAFT, not in the mod', namespace=NS, minecraft='1.21.1', common=dict(hardness=1.8, blast_resistance=6.0, sound='minecraft:deepslate_tiles', tool='pickaxe', map_colour='gold', light=0, monsters_can_spawn=False, occludes='only the full tile'), blocks={f'{NS}:{PRE}{n}': dict(name_id=q[0], name_en=q[1], use=q[2], java_class=q[4], properties=q[3], states=__import__('math').prod(len(v) for v in q[3].values())) for n, q in SPEC.items()}))
    return out
def textures():
    """Original 16 x 16 textures drawn by formula; no third-party art."""
    P = dict(d=(134, 86, 14), m=(196, 138, 28), l=(228, 172, 46), h=(250, 212, 104)); mk = lambda f: (lambda im: ([im.putpixel((x, y), f(x, y)) for x in range(16) for y in range(16)], im)[1])(Image.new('RGB', (16, 16)))
    j = lambda c, x, y: tuple(max(0, min(255, v+((x*31+y*17+x*y*7) % 9)-4)) for v in c); row = [P['d'], P['m'], P['l'], P['h'], P['l'], P['m'], P['m'], P['d']]
    top = lambda x, y: j(P['m'] if x % 8 == 0 and row[y % 8] != P['d'] else row[y % 8], x, y); side = lambda x, y: j(P['l'] if y % 8 in (1, 2) else P['d'] if y % 8 == 7 else P['m'], x, y)
    def front(x, y):
        if y < 8: return side(x, y)
        r = ((x % 8-3.5)**2+(y-11.5)**2)**.5; return j(P['h'] if r < 1.2 else P['d'] if r < 2 else P['l'] if r < 3.3 else P['d'] if r < 4.1 else P['m'], x, y)
    ridge = lambda x, y: j(P['h'] if y in (2, 3) else P['d'] if y in (0, 5, 12) else P['l'] if (x+y) % 8 in (0, 1) and 5 < y < 12 else P['m'], x, y); orn = lambda x, y: j(P['h'] if (x-8)**2+(y-6)**2 < 9 else P['d'] if (x*3+y*5) % 11 < 3 else P['m'], x, y)
    return {PRE+k: mk(f) for k, f in dict(tile_top=top, tile_side=side, eave_front=front, ridge_side=ridge, ornament=orn).items()}
def write(P):
    P = Path(P)
    for f, t in files().items(): (P/f).parent.mkdir(parents=True, exist_ok=True); (P/f).write_text(t, encoding='utf-8', newline='\n')
    d = P/f'assets/{NS}/textures/block'; d.mkdir(parents=True, exist_ok=True)
    for k, im in textures().items(): im.save(d/(k+'.png'), optimize=True)
if __name__ == '__main__': write(sys.argv[sys.argv.index('--out')+1]); print(len(files()), 'berkas JSON,', len(textures()), 'tekstur')
