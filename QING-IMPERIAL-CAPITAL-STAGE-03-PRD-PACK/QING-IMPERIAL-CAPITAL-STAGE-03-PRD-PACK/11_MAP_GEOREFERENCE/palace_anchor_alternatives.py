#!/usr/bin/env python3
"""ADR-002 study: compares palace anchors A, B and C with every legacy Qing site, tests a rigid move of the legacy vault,
and checks hall sizes at the monumental scale. Reads canonical data, never writes it.
Usage: palace_anchor_alternatives.py [--theta 2.5] [--search] [--svg FILE]"""
import json, math, sys
import evaluate_palace_anchor as e
GAP, MOAT, K = 32, e.MOAT, 1.6                                   # GAP: SITE_PLACEMENT_MASTER minimum between districts
VAULT, GARDEN = 'imperial_treasure_vault', 'district_garden'
WUMEN = (601.0, 1594.8, 304.3, 176.9); DEPTH = 39*K     # bounding box of the U-shaped Wumen outline; Duanmen and Tian'anmen depth
CAND = {'A': dict(a=(2600, 3275), z=(1750, 4700)), 'B': dict(a=(2583, 3462), z=(1750, 4700)), 'C': dict(a=(2378, 3033), z=(1400, 4550))}
AX = ((-1, -1), (1, -1), (1, 1), (-1, 1))

def legacy():
    d = e.legacy()
    for s in json.loads((e.ROOT/'blueprints/json/structure_registry.json').read_text(encoding='utf-8'))['structures']:
        if s['id'] == 'qing:palace/forbidden_city_compound': b = s['bounding_box_world']; d['legacy_forbidden_city'] = (b['x_min']-e.OX, b['x_max_exclusive']-e.OX, b['z_min']-e.OZ, b['z_max_exclusive']-e.OZ)
    return d
LEG = legacy()
def rect(a, u, v, w, l, o=0): return [e.place(a, u+i*(w/2+o), v+j*(l/2+o)) for i, j in AX]
def grow(b, g): return b[0]-g, b[1]+g, b[2]-g, b[3]+g
def shapes(a): return e.ring(a, MOAT), rect(a, *WUMEN)
def hits(a, gap=GAP, leg=None): return [k for k, b in (leg or LEG).items() if any(e.clip(p, grow(b, gap)) > 0 for p in shapes(a))]
def axis_x(a, z): return a[0] + (z-a[1])*math.tan(math.radians(e.THETA))
def parts(a):
    out = {'south wall': rect(a, 600, 1550, 1200, 12), 'moat (any side)': None}
    for r in e.POS:
        w, l = (float(x)*K for x in r['modern_size_m_ew_x_ns'].split('x')); out[r['name_en']] = rect(a, float(r['u_fraction_from_west'])*e.W, float(r['v_fraction_from_north'])*e.L, w, l)
    return out
def vault_site(a):
    """On-axis site for the unchanged 301 x 241 vault, as close as possible to the north moat with GAP kept."""
    others = {k: v for k, v in LEG.items() if k != VAULT}
    for z in range(a[1], 400, -1):
        x = round(axis_x(a, z)); b = (x-150, x+151, z-120, z+121)
        if z < a[1]-e.L/2 and all(e.clip(p, grow(b, GAP)) == 0 for p in shapes(a)) and all(b[1]+GAP <= o[0] or o[1]+GAP <= b[0] or b[3]+GAP <= o[2] or o[3]+GAP <= b[2] for o in others.values()): return (x, z), b

def report():
    for n, c in CAND.items():
        a, (z0, z1) = c['a'], c['z']; p, m, wu = e.box(e.ring(a)), e.box(e.ring(a, MOAT)), e.box(rect(a, *WUMEN)); N, S = p[2]-z0, z1-p[3]
        print(f'\n== {n} local {a} world {(a[0]+e.OX, a[1]+e.OZ)}; Inner City z {z0}..{z1}, depth {z1-z0}, width/depth {3800/(z1-z0):.2f} (map about 1.22)')
        print(f'   palace x {p[0]:.0f}..{p[1]:.0f} z {p[2]:.0f}..{p[3]:.0f}; with moat x {m[0]:.0f}..{m[1]:.0f} z {m[2]:.0f}..{m[3]:.0f}; Wumen south edge z {wu[3]:.0f}')
        print(f'   free north {N:.0f}, south {S:.0f}, north share {N/(N+S):.2f} (map 0.68); open ceremonial length {z1-wu[3]-2*DEPTH:.0f}; axis at south wall x {axis_x(a, z1):.0f}')
        print('   sites closer than 32:', hits(a) or 'none', '| overlapping:', hits(a, 0) or 'none')
        for k in (VAULT, GARDEN):
            b = LEG[k]; i, j = e.clip(e.ring(a), b), e.clip(e.ring(a, MOAT), b); t = (b[1]-b[0])*(b[3]-b[2]); print(f'   {k}: inside walls {i:.0f} ({100*i/t:.0f}%), with moat {j:.0f} ({100*j/t:.0f}%)')
        print('   on the vault:', [k for k, q in parts(a).items() if q and e.clip(q, LEG[VAULT]) > 0] or 'nothing')
        band = (500, 4501, 3400, 3411); print(f'   legacy outer wall, north run: {max(e.clip(s, band) for s in shapes(a))/11:.0f} blocks of its length cross palace and moat')
        c2, b2 = vault_site(a); print(f'   rigid vault move: centre local {c2} world {(c2[0]+e.OX, c2[1]+e.OZ)} bounds {b2}; shift {(c2[0]-2500, c2[1]-4100)}')
    print('\n== halls: modern outline x 1.6 against legacy registry')
    leg = {s['id'].split('/')[-1]: s for s in json.loads((e.ROOT/'blueprints/json/structure_registry.json').read_text(encoding='utf-8'))['structures']}
    pair = {'Meridian Gate': 'meridian_gate', 'Hall of Supreme Harmony': 'hall_supreme_harmony', 'Hall of Central Harmony': 'hall_central_harmony', 'Hall of Preserving Harmony': 'hall_preserving_harmony', 'Palace of Heavenly Purity': 'palace_heavenly_purity', 'Hall of Union': None, 'Palace of Earthly Tranquility': None, 'Gate of Supreme Harmony': None}
    odd = lambda x: 2*round((x-1)/2)+1; ax = []
    for r in e.POS:
        if r['name_en'] in pair:
            w, l = (float(x) for x in r['modern_size_m_ew_x_ns'].split('x')); s = leg.get(pair[r['name_en']] or ''); W, L = odd(w*K), odd(l*K); ax.append((float(r['v_fraction_from_north'])*e.L, r['name_en'], L, s and s['length_z']))
            print(f"   {r['name_en']}: {w:.0f}x{l:.0f} m -> {W}x{L}" + (f"; legacy {s['width_x']}x{s['length_z']} = {s['width_x']/W:.2f} x {s['length_z']/L:.2f}" if s else '; not in legacy registry'))
    ax.sort(); print('   clear gap between neighbours on the axis, scaled / with legacy sizes')
    for (v0, n0, l0, g0), (v1, n1, l1, g1) in zip(ax, ax[1:]): print(f'   {n0} - {n1}: {v1-v0-(l0+l1)/2:.0f} / {v1-v0-((g0 or l0)+(g1 or l1))/2:.0f}')

def search():
    free = []; tested = 0
    for x in range(700, 4300, 10):
        for z in range(1600, 5400, 10):
            m = e.box(sum(shapes((x, z)), []))
            if m[0] < 100 or m[1] > 4900 or m[2] < 100 or m[3] > 9900: continue
            tested += 1
            if not hits((x, z)): free.append((x, z))
    print(f'search: {tested} anchors, {len(free)} keep {GAP} blocks from every legacy parcel')
    for n in 'AB': q = CAND[n]['a']; b = min(free, key=lambda p: math.dist(p, q)); print(f'  nearest to {n}: {b}, {math.dist(b, q):.0f} blocks away')

def svg(path):
    X0, Z0, X1, Z1, F, G = 450, 1250, 4650, 5600, .13, 30; PW, PH = (X1-X0)*F, (Z1-Z0)*F; o = []
    T = {'A': 'A · paket (2600, 3275)', 'B': 'B · proporsi peta (2583, 3462)', 'C': 'C · PROVISIONAL (2378, 3033)'}
    def clipped(poly, b):
        for ax, lim, sg in ((0, b[0], 1), (0, b[1], -1), (1, b[2], 1), (1, b[3], -1)):
            out = []
            for p, q in zip(poly, poly[-1:]+poly[:-1]):
                i, j = (p[ax]-lim)*sg >= 0, (q[ax]-lim)*sg >= 0
                if i != j: k = (lim-q[ax])/(p[ax]-q[ax]); out.append((q[0]+k*(p[0]-q[0]), q[1]+k*(p[1]-q[1])))
                if i: out.append(p)
            poly = out
            if not poly: return []
        return poly
    for i, (n, c) in enumerate(CAND.items()):
        a, ox = c['a'], 20+i*(PW+G); P = lambda x, z: (ox+(x-X0)*F, 80+(z-Z0)*F)
        poly = lambda ps, st: o.append('<polygon points="'+' '.join('%.1f,%.1f' % P(*p) for p in ps)+f'" {st}/>') if ps else None
        bx = lambda b: [(b[0], b[2]), (b[1], b[2]), (b[1], b[3]), (b[0], b[3])]
        txt = lambda x, z, s, sz=11, col='#2b2b2b', an='middle': o.append('<text x="%.1f" y="%.1f" font-size="%d" fill="%s" text-anchor="%s">%s</text>' % (*P(x, z), sz, col, an, s))
        o.append(f'<text x="{ox+PW/2:.0f}" y="66" font-size="16" font-weight="bold" text-anchor="middle" fill="#2b2b2b">{T[n]}</text>')
        poly(bx((X0, X1, Z0, Z1)), 'fill="#faf8f3" stroke="#999"'); poly(bx((600, 4400, *c['z'])), 'fill="#f0e8d6" stroke="#6b5836" stroke-width="2"'); txt(650, c['z'][0]+120, 'Inner City (usulan)', 11, '#6b5836', 'start')
        poly(e.ring(a, MOAT), 'fill="#a9cbdc" stroke="#4b7f98"'); poly(e.ring(a), 'fill="#e2b9a6" stroke="#8f3b2a" stroke-width="2"'); poly(rect(a, *WUMEN), 'fill="#8f3b2a"')
        for k, b in LEG.items():
            if b[2] >= Z1: continue
            col = {VAULT: '#7a2fa0', GARDEN: '#2f7d3b'}.get(k, '#777'); poly(bx(b), f'fill="{col}" fill-opacity="{.18 if k in (VAULT, GARDEN) else .08}" stroke="{col}" stroke-width="1.5"')
            name = {VAULT: 'Vault lama', GARDEN: 'Taman Timur lama', 'great_imperial_history_hall': 'History Hall lama', 'legacy_forbidden_city': 'Forbidden City lama', 'district_military': 'Militer', 'district_admin': 'Administrasi'}.get(k)
            if name: txt((b[0]+b[1])/2, b[3]+70 if k == VAULT else (b[2]+b[3])/2+25, name, 10, col)
        for k in (VAULT, GARDEN):
            for s in shapes(a): poly(clipped(s, LEG[k]), 'fill="#e01b1b" fill-opacity=".6"')
        for q in ((500, 511, 3400, Z1), (4490, 4501, 3400, Z1), (500, 4501, 3400, 3411)): poly(bx(q), 'fill="#444"')
        txt(4380, 3375, 'Tembok luar lama', 10, '#444', 'end')
        _, b2 = vault_site(a); poly(bx(b2), 'fill="none" stroke="#7a2fa0" stroke-width="1.5" stroke-dasharray="5 3"')
        (x, y), (xx, yy) = P(axis_x(a, Z0), Z0), P(axis_x(a, Z1), Z1); o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{xx:.1f}" y2="{yy:.1f}" stroke="#b8860b" stroke-width="1.5" stroke-dasharray="8 5"/>'); txt(a[0]-300, a[1], 'ISTANA', 13, '#5c2117')
        o.append(f'<text x="{ox:.0f}" y="{PH+102:.0f}" font-size="12" fill="#2b2b2b">Di dalam jarak 32 blok: {", ".join({VAULT: "Vault", GARDEN: "Taman Timur"}.get(k, k) for k in hits(a)) or "tidak ada"}</text>')
    w, h = 40+3*PW+2*G, PH+150
    leg = 'Merah terang: tabrakan · Ungu putus-putus: lokasi pindah Vault yang diuji · Emas putus-putus: poros istana 2,5° · Utara di atas · Usulan, bukan denah bangunan'
    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" font-family="sans-serif"><rect width="100%" height="100%" fill="#fff"/><text x="{w/2:.0f}" y="30" font-size="20" font-weight="bold" text-anchor="middle" fill="#2b2b2b">ADR-002 — Diagram konflik posisi Forbidden City (koordinat lokal kota)</text>'+''.join(o)+f'<text x="{w/2:.0f}" y="{h-14:.0f}" font-size="12" text-anchor="middle" fill="#444">{leg}</text></svg>\n', encoding='utf-8')

if __name__ == '__main__':
    print('theta', e.THETA); report()
    if '--search' in sys.argv: search()
    if '--svg' in sys.argv: svg(__import__('pathlib').Path(sys.argv[sys.argv.index('--svg')+1]))
