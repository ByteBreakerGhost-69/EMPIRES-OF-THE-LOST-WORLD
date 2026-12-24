#!/usr/bin/env python3
"""Revision of both Jingshan retaining walls (ADR-008, PROPOSED). Stepped gravity walls in stone, checked as a whole and joint by joint.
Soil, stone and stiffness values are ASSUMPTIONS, 1 block = 1 m; no soil was surveyed, so a pass never means that a wall is safe. Reads project data only. Usage: wall_revision.py [--out FOLDER]"""
import csv, math, sys
from pathlib import Path
G, MOIST, SAT, STONE, QTOP, SLOPE = 9.81, 19., 20.5, 23., 5., math.atan(.5)
GROUND, UNDER, DRAIN, SLAB = 64, 62, 63, 2                                 # ground; underside of the slab; bed of the drain at the foot; slab thickness
# the seven water states of 15_HYDROLOGY/wall_reaudit.py: share of the wall height that stands full of water, moat level, class
STATES = [('Drainase bekerja, moat Y 62,30', 0., 62.3, 'normal'), ('Drainase bekerja, moat Y 63', 0., 63., 'normal'), ('Setengah tersumbat, moat Y 62,30', .5, 62.3, 'terganggu'), ('Drainase bekerja, moat Y 64', 0., 64., 'terganggu'), ('Setengah tersumbat, moat Y 64', .5, 64., 'ekstrem'), ('Jenuh penuh, moat Y 62,30', 1., 62.3, 'ekstrem'), ('Jenuh penuh, moat surut cepat ke Y 62', 1., 62., 'ekstrem')]
LIMIT = {'normal': dict(slide=1.5, turn=2., bear=3., ecc=1/6), 'terganggu': dict(slide=1.3, turn=1.5, bear=2.5, ecc=1/4), 'ekstrem': dict(slide=1.1, turn=1.3, bear=2., ecc=1/3)}
MU_BASE, MU_JOINT, STONE_MAX = .5, .6, 1000.                               # friction under the slab and between courses; allowed pressure in lime-mortar masonry, kPa
def ka(phi, beta=SLOPE): c, f = math.cos(beta), math.cos(math.radians(phi)); r = math.sqrt(max(0., c*c-f*f)); return c*(c-r)/(c+r)
def section(d, y0, share, moat, phi, back):
    """Forces per block of wall on everything above level y0. y0 = underside of the slab, or a joint of the stem. Moments about the front edge."""
    h, w, B = d['h'], d['stem'], d['base']; lip = GROUND+h; surf = lambda x: lip+x/2; b = B if y0 < GROUND else w[int(y0-GROUND)]; lvl = max(min(moat, lip), DRAIN if share == 0 else UNDER+share*(lip-UNDER)); wb, wf = max(0., lvl-y0), max(0., min(moat, GROUND)-y0); N = M = 0.
    for i in range(b):
        x = i+.5; top = lip+i//2 if i < w[-1] else max([GROUND]+[GROUND+k+1 for k in range(h) if i < w[k]]) if y0 >= GROUND or i < w[0] else GROUND
        s = STONE*max(0., top-y0); a = max(0., surf(x)-top); wet = min(a, max(0., lvl-top)); s += MOIST*(a-wet)+SAT*wet; N += s; M += s*x
    H = surf(b)-y0; k = ka(back if back else phi); hw = min(wb, H); dry = H-hw; s1 = QTOP+MOIST*dry; P = [(QTOP*dry, hw+dry/2), (MOIST*dry*dry/2, hw+dry/3), (s1*hw, hw/2), ((SAT-G)*hw*hw/2, hw/3)]; T = k*sum(p for p, _ in P); Th = T*math.cos(SLOPE)+G*(hw*hw-wf*wf)/2; Tv = T*math.sin(SLOPE); Mo = k*math.cos(SLOPE)*sum(p*a for p, a in P)+G*(hw**3-wf**3)/6; U = G*(hw+wf)/2*b; Mu = G*wf*b*b/2+G*(hw-wf)*b*b/3
    N += Tv; Mr = M+Tv*b; Nn = N-U; x = (Mr-Mo-Mu)/Nn; e = b/2-x; peak = Nn/b*(1+6*e/b) if 0 <= e <= b/6 else 2*Nn/(3*x) if 0 < x < b/3 else Nn/b*(1+6*abs(e)/b) if x > 0 else 9999.; return dict(b=b, N=Nn, H=Th, slide=Nn/Th, turn=Mr/(Mo+Mu), ecc=e/b, e=e, peak=peak, water=G*(hw*hw-wf*wf)/2)
def bearing(d, r, moat, phi):
    """Vesic with inclined and eccentric load: in the gravel pad, and in the soil below it. In the south the pad cannot reach forward, so the load spreads only to the back."""
    B1 = r['b']-2*abs(r['e']); t = max(.01, 1-r['H']/r['N']); wet = min(max(moat, UNDER), DRAIN)-UNDER; over = MOIST*(1-wet)+10.7*wet; T = d['pad']
    def cap(ph, width, load, z): f = math.radians(ph); q = math.exp(math.pi*math.tan(f))*math.tan(math.pi/4+f/2)**2; return ((over+10.7*z)*q*t*t+.5*10.7*width*2*(q+1)*math.tan(f)*t**3)/load
    if not T: return cap(phi, B1, r['N']/B1, 0)
    W = B1+T*(1 if d['spread'] else .5); return min(cap(35, B1, r['N']/B1, 0), cap(phi, W, r['N']/W+10.7*T, T))
def check(d, state, phi=30):
    """One wall in one water state: the whole wall on the ground, and every joint of the stem."""
    _, share, moat, c = state; L = LIMIT[c]; r = section(d, UNDER, share, moat, phi, d['back']); bear = bearing(d, r, moat, phi); J = [section(d, GROUND+i, share, moat, phi, d['back']) for i in range(d['h'])]; jo = max(abs(j['ecc']) for j in J); js = min(MU_JOINT*j['slide'] for j in J); jp = max(j['peak'] for j in J); out = dict(slide=MU_BASE*r['slide'], turn=r['turn'], bear=bear, ecc=r['ecc'], press=r['N']/(r['b']-2*abs(r['e'])), peak=r['peak'], push=r['H'], water=r['water'], joint_ecc=jo, joint_slide=js, joint_press=jp)
    out['outside'] = out['slide'] >= L['slide'] and out['turn'] >= L['turn'] and out['bear'] >= L['bear'] and abs(out['ecc']) <= L['ecc']; out['inside'] = jo <= L['ecc'] and js >= L['slide'] and jp <= STONE_MAX; return out
old = lambda h, s, b, **k: dict(h=h, stem=[s]*h, base=b, pad=k.get('pad', 0), back=k.get('back'), spread=h == 7)
OLD = {'Lama, telapak 11 dan 9': dict(utara=old(7, 3, 11), selatan=old(5, 2, 9)), 'Usulan hidrologi, telapak 15 dan 13': dict(utara=old(7, 3, 15, pad=3, back=35), selatan=old(5, 2, 13, pad=3, back=35))}
def steps(h, top, bottom): return [round(bottom-(bottom-top)*i/(h-1)) for i in range(h)]
def stone(d): return d['base']*SLAB+sum(d['stem'])

NEW = dict(utara=dict(h=7, stem=[13, 11, 10, 8, 6, 5, 3], base=15, pad=3, back=30, spread=True), selatan=dict(h=5, stem=[11, 9, 7, 4, 2], base=13, pad=3, back=30, spread=False))      # back = 30: ordinary compacted fill, no credit for gravel
# ---------------------------------------------------------------- settlement: strips of load on layered ground, plane strain, one-dimensional strain
E_PAD, REBOUND = 100., 3.                                                  # MPa of the gravel pad; stiffness of preloaded ground against first loading
def strip(x, z, a, b): f = lambda u: math.atan(u/z)+(u/z)/(1+(u/z)**2); return (f(b-x)-f(a-x))/math.pi
def hill(face_h, limit=18.): return lambda x: min(limit, face_h+x/2) if x >= 0 else 0.
def settlement(d, E, depth, what='wall', at=None):
    """Settlement in mm under the front edge, middle and back edge of the slab. what: 'wall' = wall with the fill that rests on it; 'hill' = the rest of the hill; 'all' = both.
    The hill is 36 to 49 blocks wide from the face to beyond its middle; its far side is mirrored at the summit."""
    top = hill(d['h']); b = d['base']; half = 35 if d['h'] == 7 else 40; r = section(d, UNDER, 0., 62.3, 30, d['back']); p = lambda x: max(0., r['N']/b*(1-12*r['e']/b*(x-b/2)/b))-2*MOIST; load = []
    if what in ('wall', 'all'): load += [(i, i+1, p(i+.5)) for i in range(b)]
    if what in ('hill', 'all'): load += [(i, i+1, MOIST*top(min(i, 2*half-i)+.5)) for i in range(b, 2*half)]
    out = []
    for x in (0., b/2, float(b)):
        s, z = 0., .25
        while z < depth: e = E_PAD if z < d['pad'] else E; s += sum(q*strip(x, z, a, c) for a, c, q in load)*.5/(e*1e3); z += .5
        out.append(s*1000)
    return out
def old_formula(d, E): r = section(d, UNDER, 0., 62.3, 30, d['back']); return r['N']/(r['b']-2*abs(r['e']))*r['b']*(1-.3**2)/(E*1e3)*1000

# ---------------------------------------------------------------- lower parts of the walls, extra checks, geometry
def part(d, h): w = d['stem'][-h:]; return {**d, 'h': h, 'stem': w, 'base': w[0]+SLAB}      # same steps from the top down; the heel never sticks out more than the slab is thick
def meets(d, phi=30): return all(c['outside'] and c['inside'] for s in STATES for c in [check(d, s, phi)])
def pipe_level(d): return check(d, ('Air sampai atas telapak, Y 64', 2/(d['h']+2), 62.3, 'normal'), 30)   # the collector lies on the slab, so water can stand one block above the drain bed
def quake(phi=30): return math.tan(math.radians(phi)-SLOPE)                # horizontal shaking, in g, at which the bare 1:2 slope itself starts to slide
def beside(d, E, depth, x):
    """Settlement in mm of the ground x blocks in front of the wall, from the wall and the whole hill."""
    b, top, half = d['base'], hill(d['h']), 35 if d['h'] == 7 else 40; r = section(d, UNDER, 0., 62.3, 30, d['back']); L = [(0, b, r['N']/b-2*MOIST)]+[(i, i+1, MOIST*top(min(i, 2*half-i)+.5)) for i in range(b, 2*half)]; s, z = 0., .25
    while z < depth: s += sum(q*strip(-x, z, a, c) for a, c, q in L)*.5/(E*1e3); z += .5
    return s*1000
def geometry():
    """The buried steps, slab and pad against the hill, the pavilion terrace, the paths and the buildings. Returns facts, all in local blocks."""
    import alternative2_audit as a2
    n = a2.n; out = {}; edge = min(a2.EDGE[6][x] for x in a2.NOTCH)
    for k, face, s in (('utara', n.NORTH_FACE, 1), ('selatan', n.SOUTH_FACE, -1)):
        d = NEW[k]; at = lambda x, i: a2.at(x, face+i if s > 0 else face-1-i); stone_, before, pad, poke, hs = 0, 0, 0, 0, []
        for x in a2.NOTCH:
            h = at(x, 0); q = part(d, h); hs.append(h); before += OLD['Lama, telapak 11 dan 9'][k]['base']*SLAB+OLD['Lama, telapak 11 dan 9'][k]['stem'][0]*h; stone_ += stone(q); pad += d['pad']*(q['base']+(4 if d['spread'] else 2)); poke += sum(1 for lv, w in enumerate(q['stem']) for i in range(w) if lv+1 > at(x, i)) + sum(1 for i in range(q['stem'][0], q['base']) if at(x, i) < 1)
        z = lambda i: face+s*i; heel = z(d['base']); padback = z(d['base']+2); front = z(-2 if d['spread'] else 0); cut = front-s*(d['pad']+GROUND-UNDER); near = a2.GATE[3] if s > 0 else a2.QI[2]; terrace = a2.ZC-13 if s > 0 else a2.ZC+14
        out[k] = dict(face=face, heights=(max(hs), min(hs)), length=len(hs), base=(min(face, heel), max(face, heel)), pad=(min(front, padback), max(front, padback)), terrace_gap=abs(terrace-padback), building_gap=abs(near-face), pad_gap=abs(near-front), cut_edge=cut, cut_hits=max(0, s*(near-cut)), poke=poke, stone=stone_, stone_before=before, pad_blocks=pad)
    out['between_pads'] = out['selatan']['pad'][0]-out['utara']['pad'][1]; out['moat_gap'] = edge-n.SOUTH_FACE; return out
def slip_rows():
    import final_audit as f
    return [[k, d['base'], phi, c, *(f.slip(d['h'], d['base'], phi, c, ru) for ru in (0, .15, .3))] for k, d in NEW.items() for phi, c in ((30, 0), (28, 0), (28, 5), (30, 5))]
def settle_rows():
    out = []
    for k, d in NEW.items():
        for E in (30, 45, 60, 100):
            for D in (15, 30): w, a = settlement(d, E, D), settlement(d, E, D, 'all'); p = max(a)/REBOUND; out.append([k, E, D, round(max(w)), round(max(a)), round(p), round(d['base']*1000/abs(a[2]-a[0])), 'memenuhi' if max(a) <= 50 else 'TIDAK', 'memenuhi' if p <= 50 else 'TIDAK'])
    return out
# ---------------------------------------------------------------- drawing
def drawing(F):
    import alternative2_audit as a2
    k, t = 15, []; T = lambda x, y, v, s=12, c='#444', a='start', b=False: t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{s}" fill="{c}" text-anchor="{a}"{" font-weight=\'700\'" if b else ""}>{v}</text>')
    for name, y0, near in (('utara', 372, 'jalur 9'), ('selatan', 806, 'Qiwang Lou')):
        d = NEW[name]; h, w, B, P = d['h'], d['stem'], d['base'], d['pad']; X = lambda x: 70+(x+13)*k; Y = lambda y: y0-(y-64)*k; f0 = -2 if d['spread'] else 0
        def R(a, b, lo, hi, f, st='none', sw=1): t.append(f'<rect x="{X(a):.1f}" y="{Y(hi):.1f}" width="{(b-a)*k:.1f}" height="{(hi-lo)*k:.1f}" fill="{f}" stroke="{st}" stroke-width="{sw}"/>')
        T(70, y0-18*k-14, f'Dinding {name}: tinggi {h}, badan bertangga {w[0]} ke {w[-1]}, telapak {B} × {SLAB}, bantalan {P}', 15, '#222', 'start', True); R(-13, 26, 57, 64, '#cbb78d'); surf = lambda i: 64+min(18, h+i//2)
        for i in range(26): R(i, i+1.03, 64, surf(i), '#a08a5c'); R(i, i+1.03, max(64, surf(i)-2), surf(i), '#8c6a45'); R(i, i+1.03, surf(i)-.4, surf(i), '#5f8f45')
        R(f0, B+2, 59, 62, '#b9b3a5', '#777'); [R(i, i+1, 59, 62, 'none', '#a39d8e', .5) for i in range(f0, B+2)]
        for lv in range(h): R(w[lv], w[lv]+1, 64+lv, 65+lv, '#e6e0d0', '#999')
        R(0, B, 62, 64, '#5b5b5b', '#222')
        for lv in range(h): R(0, w[lv], 64+lv, 65+lv, '#6a6a6a', '#222')
        for i in range(w[-1]): R(i, i+1, 64+h, surf(i), '#6a6a6a', '#222') if surf(i) > 64+h else None
        R(0, 1, 64+h, 65+h, '#b98a4a', '#333'); R(w[-1], w[-1]+1, surf(w[-1])-1, surf(w[-1]), '#2f7fb0', '#205a80'); R(-3, 0, 63, 64, '#fff'); R(-3, 0, 63, 63.35, '#2f7fb0'); t.append(f'<line x1="{X(0):.1f}" y1="{Y(64.5):.1f}" x2="{X(w[0]):.1f}" y2="{Y(64.5):.1f}" stroke="#9fd0ea" stroke-width="4"/><circle cx="{X(w[0]+.5):.1f}" cy="{Y(64.5):.1f}" r="5" fill="#fff" stroke="#205a80" stroke-width="2"/>')
        if name == 'selatan': R(-13, -3, 64, 70, '#a5442f', '#5c2117'); T(X(-8), Y(66.6), near, 13, '#fff', 'middle', True)
        else: T(X(-8), Y(64)-6, near, 13, '#4a1f66', 'middle', True)
        for lv, lab, dy in ((62.3, 'moat normal 62,30', 12), (64, 'terburuk 64,00', -4 if name == 'selatan' else 13), (58, 'air tanah acuan 58', -4)): t.append(f'<line x1="{X(-13):.1f}" y1="{Y(lv):.1f}" x2="{X(0 if lv > 60 else 26):.1f}" y2="{Y(lv):.1f}" stroke="#1d5f86" stroke-dasharray="6 4" stroke-width="1.4"/>'); T(X(-13)+4 if not (name == 'selatan' and lv == 64) else X(-13)-4, Y(lv)+(dy if not (name == 'selatan' and lv == 64) else 4), lab if not (name == 'selatan' and lv == 64) else '64', 11, '#1d5f86', 'start' if not (name == 'selatan' and lv == 64) else 'end')
        for lv in (59, 62): T(X(26)+5, Y(lv)+4, f'Y {lv}', 11)
        T(X(26)+5, Y(64)+4, 'Y 64', 11); t.append(f'<line x1="{X(0)-7:.1f}" y1="{Y(64):.1f}" x2="{X(0)-7:.1f}" y2="{Y(64+h):.1f}" stroke="#b3261e" stroke-width="2"/>'); T(X(0)-13, Y(64+h/2)+4, h, 13, '#b3261e', 'end', True); t.append(f'<line x1="{X(0):.1f}" y1="{Y(56.3):.1f}" x2="{X(B):.1f}" y2="{Y(56.3):.1f}" stroke="#b3261e" stroke-width="2"/>'); T(X(B/2), Y(56.3)+16, f'telapak {B}', 12.5, '#b3261e', 'middle', True)
    x = 700
    for i, (c, v) in enumerate((('#6a6a6a', 'Batu berspesi kapur; muka tegak, tangga terkubur'), ('#5b5b5b', 'Telapak batu, Y 62–64'), ('#b9b3a5', 'Bantalan padat 3 blok, Y 59–62'), ('#e6e0d0', 'Lapisan pengering kerikil 1 blok, dengan saringan pasir'), ('#a08a5c', 'Isian berpasir, dipadatkan, sudut geser 30° atau lebih'), ('#8c6a45', 'Penutup tanah padat berkohesi, 2 blok'), ('#2f7fb0', 'Saluran bibir dan saluran kaki, dasar Y 63'), ('#9fd0ea', 'Lubang air tiap 4 blok'), ('#ffffff', 'Pipa pengumpul, dua jalur terpisah'), ('#b98a4a', 'Pagar pembatas'))): t.append(f'<rect x="{x}" y="{100+i*24}" width="20" height="13" fill="{c}" stroke="#555"/>'); T(x+28, 111+i*24, v)
    for i, v in enumerate(('BELUM BOLEH DIBANGUN', 'Penghalang: penurunan tanah melewati 50 mm', 'tanpa prabeban, dan tanahnya belum disurvei.', 'Semua angka tanah masih asumsi.')): T(x, 372+i*20, v, 13 if i == 0 else 12, '#b3261e' if i == 0 else '#444', 'start', i == 0)
    t.append(f'<rect x="{x}" y="480" width="370" height="122" fill="#fff" stroke="#999"/>'); T(x+10, 500, 'Bagian yang lebih rendah di dekat tangga', 12.5, '#222', 'start', True)
    for i, v in enumerate(('Tangga batunya sama, dihitung dari atas ke bawah.', 'Telapak selalu 2 blok lebih lebar dari tangga terbawah.', f'Utara: tinggi 7 memakai telapak 15, tinggi 4 memakai {part(NEW["utara"], 4)["base"]}.', f'Selatan: tinggi 5 memakai telapak 13, tinggi 2 memakai {part(NEW["selatan"], 2)["base"]}.')): T(x+10, 522+i*20, v)
    (F/'WALL-REVISION-SECTION.svg').write_text(a2.n.head(1100, 950, 'Revisi kedua dinding penahan Jingshan (PROPOSED)', 'Potongan pada titik tertinggi, dalam blok. Hitungan dengan asumsi, bukan rancangan struktur yang disahkan.')+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
def main():
    every = {**OLD, 'Revisi': NEW}; rows = []
    for nm, D in every.items():
        for k, d in D.items():
            for phi in (30, 28):
                for s in STATES: c = check(d, s, phi); rows.append([nm, k, phi, s[0], s[3], *(round(c[q], 2) for q in ('slide', 'turn', 'bear')), round(c['ecc'], 3), round(c['press']), round(c['water']), round(c['joint_slide'], 2), round(c['joint_ecc'], 3), round(c['joint_press']) if c['joint_press'] < 5000 else 'runtuh', 'memenuhi' if c['outside'] else 'TIDAK', 'memenuhi' if c['inside'] else 'TIDAK'])
    low = [[k, h, ' '.join(map(str, q['stem'])), q['base'], stone(q), 'memenuhi' if meets(q) and meets(q, 28) else 'TIDAK'] for k, d in NEW.items() for h in range(d['h'], (3 if k == 'utara' else 1), -1) for q in [part(d, h)]]; st, sl, geo = settle_rows(), slip_rows(), geometry(); grows = [[k, a, ' '.join(map(str, v)) if isinstance(v, tuple) else v] for k, r in geo.items() if isinstance(r, dict) for a, v in r.items()]+[['', k, v] for k, v in geo.items() if not isinstance(v, dict)]
    for r in rows: print(*r) if r[2] == 30 else None
    print(*low, sep='\n'); print(*st, sep='\n'); print(*sl, sep='\n'); print(*grows, sep='\n'); print('air di Y 64', {k: {q: round(v, 2) for q, v in pipe_level(d).items()} for k, d in NEW.items()}); print('gempa, g', round(quake(), 3)); print('tanah di gerbang dan Qiwang Lou, mm', {k: [round(beside(NEW[k], E, D, x)) for E in (30, 60) for D in (15, 30)] for k, x in (('utara', 12), ('selatan', 3))}, 'sisi jauh Qiwang Lou', [round(beside(NEW['selatan'], E, D, 20)) for E in (30, 60) for D in (15, 30)]); print('prabeban, blok tanah', {k: round(settle_load(d), 1) for k, d in NEW.items()})
    if '--out' in sys.argv:
        F = Path(sys.argv[sys.argv.index('--out')+1])
        for f, hd, r in (('WALL_REVISION_STATES.csv', ['design', 'wall', 'phi', 'state', 'class', 'sliding', 'overturning', 'bearing', 'eccentricity', 'pressure_kPa', 'net_water_kN', 'joint_sliding', 'joint_eccentricity', 'joint_pressure_kPa', 'whole_wall', 'inside_stone'], rows), ('WALL_REVISION_HEIGHTS.csv', ['wall', 'height', 'steps_bottom_to_top', 'base', 'stone_area', 'seven_states_phi_30_and_28'], low), ('WALL_REVISION_SETTLEMENT.csv', ['wall', 'stiffness_MPa', 'soft_depth', 'wall_only_mm', 'wall_and_hill_mm', 'after_preload_mm', 'tilt_one_in', 'without_preload', 'with_preload'], st), ('WALL_REVISION_SLIP.csv', ['wall', 'base', 'phi', 'cohesion_kPa', 'dry', 'wet', 'very_wet'], sl), ('WALL_REVISION_GEOMETRY.csv', ['wall', 'check', 'value'], grows)):
            with open(F/f, 'w', encoding='utf-8-sig', newline='') as o: w = csv.writer(o); w.writerow(hd); w.writerows(r)
        drawing(F)
def settle_load(d): r = section(d, UNDER, 0., 62.3, 30, d['back']); return r['N']/(r['b']-2*abs(r['e']))/MOIST     # height of temporary soil that presses as hard as the finished wall
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
