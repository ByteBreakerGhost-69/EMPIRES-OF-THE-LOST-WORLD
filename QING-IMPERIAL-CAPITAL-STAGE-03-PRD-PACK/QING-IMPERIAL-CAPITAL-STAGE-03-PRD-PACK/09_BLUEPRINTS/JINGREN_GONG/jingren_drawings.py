"""Drawing set of the Jingren Gong blueprint, taken straight from the voxel model. Usage: jingren_drawings.py --out FOLDER [--png]"""
import collections, sys
from pathlib import Path
import jg_view as v, jg_checks as k, jingren_model as m, jingren_outputs as o, custom_blocks as cb
from jg_blocks import *
from jg_view import colour, sh
FONT = 'font-family="Segoe UI, Arial, sans-serif"'; hx = lambda c: '#%02x%02x%02x' % tuple(c)
class Sheet:
    def __init__(s, w, h, title, sub=''): s.w, s.h, s.t = w, h, []; s.text(24, 30, title, 19, w=1); s.text(24, 50, sub, 12.5, '#555')
    def text(s, x, y, t, z=11, c='#1d1d1d', an='start', w=0, rot=0): s.t.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" text-anchor="{an}"{" font-weight=" + chr(34) + "700" + chr(34) if w else ""}{f" transform={chr(34)}rotate({rot} {x:.1f} {y:.1f}){chr(34)}" if rot else ""}>{t}</text>')
    def rect(s, x, y, w, h, f, st='none', sw=1, op=1): s.t.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}"{f" stroke={chr(34)}{st}{chr(34)} stroke-width={chr(34)}{sw}{chr(34)}" if st != "none" else ""}{f" opacity={chr(34)}{op}{chr(34)}" if op != 1 else ""}/>')
    def line(s, x0, y0, x1, y1, c='#333', w=1, dash=''): s.t.append(f'<path d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}" stroke="{c}" stroke-width="{w}"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>')
    def dim(s, x0, y0, x1, y1, t):
        """Dimension line with end ticks and the size in blocks."""
        s.line(x0, y0, x1, y1, '#0b57c9', 1.1); hz = y0 == y1
        for x, y in ((x0, y0), (x1, y1)): s.line(x-(0 if hz else 4), y-(4 if hz else 0), x+(0 if hz else 4), y+(4 if hz else 0), '#0b57c9', 1.1)
        s.text((x0+x1)/2-(0 if hz else 5), (y0+y1)/2-(4 if hz else 0), t, 11, '#0b57c9', 'middle', 1, 0 if hz else -90)
    def save(s, p): Path(p).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w:.0f} {s.h:.0f}" width="{s.w:.0f}" height="{s.h:.0f}" {FONT}><rect width="100%" height="100%" fill="#fff"/>'+''.join(s.t)+'</svg>\n', encoding='utf-8', newline='\n')
VIEW = dict(south=(lambda x, y, z: (x, 94-z), 79), north=(lambda x, y, z: (78-x, z), 79), west=(lambda x, y, z: (z, x), 95), east=(lambda x, y, z: (94-z, 78-x), 95))   # looking at the face of that name: horizontal position and depth
def flat(b, face): x0, y0, z0, x1, y1, z1 = b; a = dict(south=(x0, x1), north=(16-x1, 16-x0), west=(z0, z1), east=(16-z1, 16-z0))[face]; return a[0], y0, a[1], y1
def elevation(s, C, face, X, Y, c, y0, y1, cut=None, us=None, fade=.35):
    """Orthographic view. X, Y = page position of u = us[0], y = y0; c = pixels per block; cut = depth of the section plane (cells there are drawn strong)."""
    f, U = VIEW[face]; us = us or (0, U); col = collections.defaultdict(list)
    for (x, y, z), q in C.items():
        u, d = f(x, y, z)
        if y0 <= y < y1 and us[0] <= u < us[1] and (cut is None or d >= cut): col[u, y].append((d, q))
    far = max((min(q)[0] for q in col.values()), default=1); near = cut if cut is not None else min((min(q)[0] for q in col.values()), default=0); depth = {}; runs = collections.defaultdict(list)
    for (u, y), L in col.items():
        L.sort(); stop = next((i for i, (d, q) in enumerate(L) if solid(q)), len(L)-1); depth[u, y] = L[0][0]; it = []
        for d, q in L[:stop+1][::-1]:
            strong = cut is not None and d == cut; t = 1 if strong else 1-fade*min(1, (d-near)/max(12, far-near))-.06*(cut is not None); cc = hx(sh(colour(q), t)); bc = v.box_colours(q); it += [(*flat(b, face), hx(sh(bc[i], t)) if bc else cc, strong and solid(q)) for i, b in sorted(enumerate(boxes(q)), key=lambda e: dict(south=e[1][5], north=-e[1][2], east=e[1][3], west=-e[1][0])[face])]
            if '_trapdoor[' in q and split(q)[1]['open'] == 'true' and min(flat(boxes(q)[0], face)[2]-flat(boxes(q)[0], face)[0], 16) == 16: it.append((5, 5, 11, 11, hx(sh((236, 232, 218), t)), False))
        runs[y].append((u, tuple(it)))
    for y, r in runs.items():
        r.sort(); i = 0
        while i < len(r):
            j = i
            while j+1 < len(r) and r[j+1][0] == r[j][0]+1 and r[j+1][1] == r[i][1] and all(b[0] == 0 and b[2] == 16 for b in r[i][1]): j += 1
            for a0, b0, a1, b1, cc, st in r[i][1]: s.rect(X+(r[i][0]-us[0]+a0/16)*c, Y-(y-y0+b1/16)*c, (j-i+(a1-a0)/16)*c, (b1-b0)/16*c, cc)
            i = j+1
    p = []                                                                   # outlines where the depth jumps
    for (u, y), d in depth.items():
        if not solid(min(col[u, y])[1]): continue
        for du, dy in ((1, 0), (0, 1)):
            e = depth.get((u+du, y+dy))
            if e is None or abs(e-d) >= 2: a, b = X+(u-us[0]+du)*c, Y-(y-y0+dy)*c; p.append(f'M{a:.1f} {b:.1f}'+(f'v{-c}' if du else f'h{c}'))
        for du, dy in ((-1, 0), (0, -1)):
            if (u+du, y+dy) not in depth: a, b = X+(u-us[0])*c, Y-(y-y0)*c; p.append(f'M{a:.1f} {b:.1f}'+(f'v{-c}' if du else f'h{c}'))
    s.t.append(f'<path d="{"".join(p)}" stroke="#1a1208" stroke-width=".9" fill="none" opacity=".75"/>')
def levels(s, X, Y, c, y0, marks, w):
    for y, t in marks: q = Y-(y-y0)*c; s.line(X-34, q, X+w, q, '#0b57c9', .7, '5 4'); s.text(X-38, q+4, t, 10.5, '#0b57c9', 'end')
def plan(s, C, X, Y, c, top, us=(0, 79), zs=(0, 95), poche=None, low=56, fade=.0):
    """View from above, starting below height top; cells that are cut (solid at height poche) are drawn dark."""
    col = collections.defaultdict(list)
    for (x, y, z), q in C.items():
        if low <= y < top and us[0] <= x < us[1] and zs[0] <= z < zs[1]: col[x, z].append((-y, q))
    for z in range(*zs):
        prev = None
        for x in range(us[0], us[1]+1):
            L = sorted(col.get((x, z), [])); it = []
            if L:
                stop = next((i for i, (d, q) in enumerate(L) if solid(q)), len(L)-1)
                for d, q in L[:stop+1][::-1]: cc = (52, 44, 40) if poche == -d and solid(q) else sh(colour(q), 1-fade*min(1, (top+d)/20)); bc = v.box_colours(q); it += [(max(0, b[0]), max(0, b[2]), min(16, b[3]), min(16, b[5]), hx(bc[i] if bc else cc)) for i, b in sorted(enumerate(boxes(q)), key=lambda e: e[1][4]) if min(16, b[3]) > max(0, b[0]) and min(16, b[5]) > max(0, b[2])]
            it = tuple(it)
            if prev and prev[1] == it and it and all(b[0] == 0 and b[2] == 16 for b in it): prev[2] += 1; continue
            if prev:
                for a0, b0, a1, b1, cc in prev[1]: s.rect(X+(prev[0]-us[0]+a0/16)*c, Y+(z-zs[0]+b0/16)*c, (prev[2]-1+(a1-a0)/16)*c, (b1-b0)/16*c, cc)
            prev = [x, it, 1]
def frame(s, X, Y, c, us=(0, 79), zs=(0, 95), step=10):
    for x in range(us[0], us[1]+1): 
        if x % step == 0: s.line(X+(x-us[0])*c, Y, X+(x-us[0])*c, Y+(zs[1]-zs[0])*c, '#000', .35, '2 4'); s.text(X+(x-us[0])*c, Y-5, f'X{x}', 9.5, '#666', 'middle')
    for z in range(zs[0], zs[1]+1):
        if z % step == 0: s.line(X, Y+(z-zs[0])*c, X+(us[1]-us[0])*c, Y+(z-zs[0])*c, '#000', .35, '2 4'); s.text(X-5, Y+(z-zs[0])*c+3, f'Z{z}', 9.5, '#666', 'end')
def north(s, x, y): s.t.append(f'<path d="M{x} {y-26}l9 26l-9 -7l-9 7z" fill="#1d1d1d"/>'); s.text(x, y+15, 'U', 13, an='middle', w=1)
NOTE = 'Semua ukuran dalam blok. Asal gambar: sudut barat laut (X 0, Z 0). Badan bangunan sejajar grid.'
def sheets(P):
    V = m.build(); C = k.cells(); c = 9; X, Y = 90, 110; W, Hh = 79*c, 95*c; full = lambda t, n, sub, extra=330: Sheet(X+W+extra, Y+Hh+70, f'{n}  {t}', sub)
    def base(s, zones=True):
        frame(s, X, Y, c); north(s, X+W+30, Y+30); s.dim(X, Y+Hh+22, X+W, Y+Hh+22, '79'); s.dim(X-46, Y, X-46, Y+Hh, '95')
        if zones: s.rect(X, Y, W, 3*c, '#c9c9c9', '#777', 1); s.text(X+W/2, Y+2*c, 'Z 0–2: tembok Chengqian Gong, tidak disentuh', 10.5, '#444', 'middle')
    def tag(s, x, z, t, z_=11): w = len(t)*z_*.56+10; s.rect(X+x*c-w/2, Y+z*c-9, w, 17, '#fff', '#1d1d1d', .9, .93); s.text(X+x*c, Y+z*c+4, t, z_, an='middle', w=1)
    s = full('Denah keseluruhan, tampak atas', 'A-01', NOTE); plan(s, C, X, Y, c, 99); base(s); B = [('Aula utama', 39, 48), ('Aula belakang', 39, 16), ('Sayap depan barat', 10, 73), ('Sayap depan timur', 68, 73), ('Sayap belakang barat', 10, 30), ('Sayap belakang timur', 68, 30), ('Gerbang', 39, 91), ('Teras', 39, 63), ('Tembok layar', 39, 80), ('Sumur', 21, 34), ('Halaman depan', 39, 75), ('Halaman belakang', 40, 31)]
    for t, x, z in B: tag(s, x, z, t)
    q = X+W+24; s.dim(X+W+8, Y+38*c, X+W+8, Y+59*c, '21'); s.dim(X+17*c, Y+59.6*c, X+62*c, Y+59.6*c, '45'); s.text(q, Y+90, 'Ukuran atap dan badan', 14, w=1)
    for i, (n, r, b) in enumerate((('Aula utama', '45 × 21', '41 × 17'), ('Aula belakang', '41 × 15', '41 × 11'), ('Sayap depan', '14 × 21', '11 × 21'), ('Sayap belakang', '14 × 19', '11 × 19'), ('Kamar samping utara', '9 × 11', '7 × 11'), ('Kamar samping selatan', '9 × 7', '7 × 7'), ('Kamar samping belakang', '15 × 9', '15 × 7'), ('Gerbang', '11 × 7', '11 × 5'), ('Teras depan', '–', '29 × 11'), ('Paviliun sumur', '7 × 7', '5 × 5'))): s.text(q, Y+116+i*20, n, 12); s.text(q+185, Y+116+i*20, r, 12, an='middle'); s.text(q+255, Y+116+i*20, b, 12, an='middle')
    s.text(q+185, Y+98, 'atap', 11, '#555', 'middle'); s.text(q+255, Y+98, 'badan', 11, '#555', 'middle'); s.save(P/'A-01-SITE-PLAN.svg')
    s = full('Denah lantai dan ruang', 'F-01', NOTE+' Potongan mendatar pada Y 68.'); plan(s, C, X, Y, c, 69, poche=68); base(s)
    for t, _, f_, x, z, y, w, h in m.OPENINGS:
        if t == 'main' and _ == 'jendela' or _ == 'jendela': hz = f_ in ('north', 'south'); s.rect(X+x*c+(0 if hz else 3), Y+z*c+(3 if hz else 0), w*c if hz else 3, 3 if hz else w*c, '#4aa3df')
    for r in m.ROOMS: tag(s, (r[2]+r[4])/2, (r[3]+r[5])/2, r[0], 10.5)
    s.text(q, Y+90, 'Ruang (ukuran bersih)', 14, w=1)
    for i, r in enumerate(m.ROOMS): s.text(q, Y+114+i*20, r[0], 12, w=1); s.text(q+48, Y+114+i*20, r[1], 12); s.text(q+290, Y+114+i*20, f'{r[4]-r[2]} × {r[5]-r[3]}', 12, an='end')
    s.rect(q, Y+474, 16, 10, '#342c28'); s.text(q+24, Y+483, 'dinding dan kolom terpotong', 12); s.rect(q, Y+496, 16, 4, '#4aa3df'); s.text(q+24, Y+503, 'jendela kisi', 12); s.text(q, Y+530, 'Fungsi ruang adalah asumsi desain.', 12, '#a3271f'); s.save(P/'F-01-FLOOR-PLAN.svg')
    s = full('Pondasi, kolom, dan drainase', 'S-01', NOTE+' Tampak di bawah Y 65.'); plan(s, {p: q for p, q in C.items() if p[1] <= 63 or V[p][1] == 'drain'}, X, Y, c, 65); base(s)
    for h in m.H.values():
        for a in h.cols:
            for b in {-h.W, h.W}|{g for i, g in h.inner if i == a}: x, z = h.xz(a, b); s.rect(X+x*c+1, Y+z*c+1, c-2, c-2, '#7a1f16')
    for x, z0 in ((3, 11), (75, 11), (17, 24), (61, 24)): s.line(X+(x+.5)*c, Y+z0*c, X+(x+.5)*c, Y+95*c, '#1273c4', 2.4); s.t.append(f'<path d="M{X+(x+.5)*c-5} {Y+95*c}h10l-5 9z" fill="#1273c4"/>')
    for i, a in enumerate([0, 8, 16, 24, 32, 40]): s.text(X+(19+a+.5)*c, Y+37*c, f'K{i+1}', 10, '#7a1f16', 'middle', 1)
    [s.dim(X+(19.5+a)*c, Y+36*c, X+(27.5+a)*c, Y+36*c, '8') for a in range(0, 40, 8)]
    for i, (t, d) in enumerate((('Kolom', 'kotak merah; aula utama dan belakang memakai modul 8'), ('Umpak kolom', 'Y 61–62, batu andesit'), ('Lapisan dasar', 'Y 63, bata batu atau kerikil'), ('Saluran', 'garis biru; setengah blok lebih rendah dari halaman'), ('Lubang keluar', 'empat, di tembok selatan pada Y 64'), ('Sumur', 'air Y 60–62, sama dengan muka air acuan Y 62'), ('Titik terdalam', 'Y 59, di atas batas Y 57'))): s.text(q, Y+92+i*42, t, 12.5, w=1); s.text(q, Y+109+i*42, d, 11.5, '#444')
    s.save(P/'S-01-FOUNDATION-COLUMNS-DRAINAGE.svg')
    s = full('Rangka kayu atap, tampak atas', 'R-01', NOTE+' Genteng dan papan dilepas.'); plan(s, {p: q for p, q in C.items() if V[p][2] in (3, 4) and 'dragon_ceiling' not in V[p][0]}, X, Y, c, 99, low=66, fade=.12); base(s)
    for i, (t, d) in enumerate((('Balok melintang', 'di setiap garis kolom, membawa atap ke kolom'), ('Gording', 'searah bubungan; jarak bebas paling lebar 3 blok'), ('Balok bertingkat', 'aula utama: Y 74, 76, dan 78'), ('Balok lukis', 'naga emas di dua aula; pusaran biru-hijau di sayap'))): s.text(q, Y+92+i*42, t, 12.5, w=1); s.text(q, Y+109+i*42, d, 11.5, '#444')
    s.save(P/'R-01-ROOF-FRAME.svg')
    s = full('Peta NPC: titik kegiatan dan jalur', 'N-01', NOTE+' Semua jalur dihitung untuk tubuh 0,6 × 1,95 blok, tanpa melompat.'); plan(s, C, X, Y, c, 69, poche=68); s.rect(X, Y, W, Hh, '#fff', op=.55); base(s); pc = ['#c62828', '#1565c0', '#2e7d32', '#6a1b9a', '#00838f', '#ef6c00', '#5d4037', '#ad1457', '#37474f', '#827717']
    for i, r in enumerate(o.routes()): s.t.append(f'<path d="M'+'L'.join(f'{X+(x+.5)*c+(i%3-1)*1.6:.1f} {Y+(z+.5)*c+(i%3-1)*1.6:.1f}' for x, z, y in r[5])+f'" fill="none" stroke="{pc[i]}" stroke-width="2.2" opacity=".85"/>'); s.rect(q, Y+84+i*20, 18, 4, pc[i]); s.text(q+26, Y+91+i*20, f'{r[0]}  {r[1]}', 12); s.text(q+298, Y+91+i*20, f'{r[4]}', 12, an='end')
    for i, a in enumerate(o.ANCHORS): s.t.append(f'<circle cx="{X+(a[3]+.5)*c}" cy="{Y+(a[5]+.5)*c}" r="6.5" fill="#fff" stroke="#1d1d1d" stroke-width="1.6"/>'); s.text(X+(a[3]+.5)*c, Y+(a[5]+.5)*c+3, str(i+1), 8.5, an='middle', w=1); s.text(q, Y+330+i*18.5, f'{i+1}', 11.5, w=1); s.text(q+22, Y+330+i*18.5, f'{a[1]}  {a[7]} ({a[8]})', 11.5)
    s.text(q, Y+72, 'Jalur dan panjangnya (langkah)', 13.5, w=1); s.text(q, Y+310, 'Titik kegiatan', 13.5, w=1); s.save(P/'N-01-NPC-MAP.svg')
    s = full('Cahaya di lantai', 'L-01', NOTE+' Cahaya blok pada malam hari, dihitung konservatif.'); plan(s, C, X, Y, c, 69, poche=68); L = k.lightmap(C); s.rect(X, Y, W, Hh, '#fff', op=.35)
    bad = set(k.dark(C, L))
    for (x, z, y) in k.surfaces(C):
        if y < 68: g = L.get((x, y+1, z), 0); s.rect(X+x*c, Y+z*c, c, c, '#b3001b' if (x, y, z) in bad else '#5b6f8f' if g == 0 else hx((int(70+g*13), int(50+g*13), 40)), op=.62)
    base(s)
    for i, g in enumerate((0, 1, 4, 8, 11, 14)): s.rect(q, Y+84+i*22, 18, 15, '#5b6f8f' if g == 0 else hx((int(70+g*13), int(50+g*13), 40))); s.text(q+26, Y+96+i*22, f'cahaya {g}'+(' (pelat saluran; monster tidak bisa muncul)' if g == 0 else ''), 12)
    s.text(q, Y+240, f'Sumber cahaya: {sum(k.light(t) > 0 for t in C.values())}', 12.5, w=1); s.text(q, Y+262, f'Lantai tempat monster bisa muncul: {len(bad)}', 12.5, w=1); s.save(P/'L-01-LIGHTING.svg')
    # elevations of the whole compound
    s = Sheet(1180, 1330, 'B-01  Tampak keseluruhan kompleks', NOTE); mk = [(65, 'halaman, blok Y 64'), (73, 'puncak tembok, Y 72'), (86, 'puncak aula, Y 85')]
    for i, (f, t) in enumerate((('south', 'Tampak depan (selatan)'), ('north', 'Tampak belakang (utara)'), ('west', 'Tampak samping (barat)'), ('east', 'Tampak samping (timur)'))): yb = 330+i*315; s.text(170, yb-30*8.6-6+6, t, 14, w=1); elevation(s, C, f, 170, yb, 8.6, 60, 88); levels(s, 170, yb, 8.6, 60, mk, VIEW[f][1]*8.6); s.dim(170, yb+16, 170+VIEW[f][1]*8.6, yb+16, str(VIEW[f][1]))
    s.save(P/'B-01-COMPOUND-ELEVATIONS.svg')
    s = Sheet(1240, 1370, 'D-01  Potongan kompleks', NOTE+' Bagian yang terpotong digambar paling kuat.'); cz = 10.4
    for i, (f, cut, t) in enumerate((('west', 39, 'Potongan memanjang X 39, dilihat ke timur: lorong, aula belakang, aula utama, teras, gerbang'), ('south', 94-48, 'Potongan melintang Z 48: aula utama'), ('south', 94-73, 'Potongan melintang Z 73: dua sayap depan, dengan aula utama di belakang'), ('south', 94-16, 'Potongan melintang Z 16: aula belakang'))): yb = 370+i*325; s.text(150, yb-28*cz-8+6, t, 13.5, w=1); elevation(s, C, f, 150, yb, cz, 59, 87, cut=cut); levels(s, 150, yb, cz, 59, [(63, 'muka air, Y 62'), (65, 'halaman, Y 64'), (67, 'lantai aula, Y 66'), (86, 'puncak, Y 85')], VIEW[f][1]*cz)
    s.save(P/'D-01-COMPOUND-SECTIONS.svg')
    for i, (h, n) in enumerate((('main', 'H-01'), ('rear', 'H-02'), ('front_B', 'H-03'), ('back_B', 'H-04'), ('north_B', 'H-05'), ('south_B', 'H-06'), ('ear_B', 'H-07'), ('gate', 'H-08'))): building(P, V, h, n)
    b = Sheet(1240, 900, 'H-09  Paviliun sumur, tembok layar, dan tembok keliling', NOTE); Q = {p: q[0] for p, q in V.items() if q[1] == 'well' and q[0] != k.AIR}; z = 24
    b.text(60, 90, 'Sumur: tampak timur', 13.5, w=1); elevation(b, Q, 'east', 60, 520, z, 59, 74, us=(56, 65)); b.text(330, 90, 'Sumur: potongan Z 34', 13.5, w=1); elevation(b, Q, 'south', 330, 520, z, 59, 74, cut=60, us=(17, 27)); b.text(620, 90, 'Sumur: atap', 13.5, w=1); plan(b, Q, 620, 110, z, 99, (17, 26), (30, 39))
    Q = {p: q[0] for p, q in V.items() if q[1] == 'screen'}; b.text(60, 580, 'Tembok layar: tampak selatan (9 × 1 × 5)', 13.5, w=1); elevation(b, Q, 'south', 60, 780, z, 63, 70, us=(34, 45)); Q = {p: q[0] for p, q in V.items() if q[1] == 'wall'}; b.text(400, 580, 'Tembok keliling: potongan, tebal 3, puncak Y 72', 13.5, w=1); elevation(b, Q, 'south', 440, 860, 22, 62, 74, cut=34, us=(0, 6)); b.text(760, 580, 'Tembok keliling: tampak barat, Z 60–80', 13.5, w=1); elevation(b, Q, 'west', 760, 860, 20, 62, 74, us=(60, 80)); b.save(P/'H-09-WELL-SCREEN-WALL.svg')
    roof_detail(P, V); palette(P, V)
def building(P, V, h, n):
    H = m.H[h]; Q = {p: q[0] for p, q in V.items() if q[1] == h and q[0] != k.AIR}; x0, x1 = min(p[0] for p in Q), max(p[0] for p in Q)+1; z0, z1 = min(p[2] for p in Q), max(p[2] for p in Q)+1; y0, y1 = min(p[1] for p in Q), max(p[1] for p in Q)+1
    big = max(x1-x0, z1-z0); c = 11 if big > 30 else 15 if big > 17 else 20; ur = dict(south=(x0, x1), north=(79-x1, 79-x0), west=(z0, z1), east=(95-z1, 95-z0)); hh = (y1-y0)*c; wid = lambda f: (ur[f][1]-ur[f][0])*c; order = dict(south=('south', 'north', 'west', 'east'), east=('east', 'west', 'south', 'north'))[H.front]
    a, b_ = wid(order[0]), wid(order[2]); Wd = max(130+a+110+b_+60, 900); s = Sheet(Wd, 160+3*(hh+62)+(z1-z0)*c+60, f'{n}  {H.name}', NOTE); lv = [(H.floor+1, f'lantai, Y {H.floor}'), (H.wall, f'atas balok, Y {H.wall-1}'), (H.top+2, f'puncak, Y {H.top+1}')]; yy = 108+hh; xs = (130, 130+a+110)
    for r, fs in enumerate((order[:2], order[2:])):
        for j, f in enumerate((order[0], order[2]) if r == 0 else (order[1], order[3])): X = xs[j]; s.text(X, yy-hh-20, dict(south='Tampak selatan', north='Tampak utara', west='Tampak barat', east='Tampak timur')[f]+(' (depan)' if f == H.front else ''), 13, w=1); elevation(s, Q, f, X, yy, c, y0, y1, us=ur[f], fade=.25); levels(s, X, yy, c, y0, lv, wid(f)) if j == 0 else None; s.dim(X, yy+14, X+wid(f), yy+14, str(ur[f][1]-ur[f][0]))
        yy += hh+62
    door = H.xz(H.door if H.door is not None else 5, 0); mid = H.xz((H.L-1)//2, 0); q = H.xz(H.cols[1]+3 if H.L > 16 else (H.L-1)//2, 0)
    for j, (f, u, t) in enumerate(((order[0], door, 'Potongan sejajar bubungan'), (order[2], door, 'Potongan melintang lewat pintu'))): d = VIEW[f][0](u[0], 0, u[1])[1]; X = xs[j]; s.text(X, yy-hh-20, t, 13, w=1); elevation(s, Q, f, X, yy, c, y0, y1, cut=d, us=ur[f], fade=.25); levels(s, X, yy, c, y0, lv, wid(f)) if j == 0 else None
    yy += 40; s.text(130, yy-8, 'Denah lantai', 13, w=1); plan(s, Q, 130, yy+8, c, H.floor+4, (x0, x1), (z0, z1), poche=H.floor+3); X = 130+(x1-x0)*c+110; s.text(X, yy-8, 'Denah atap', 13, w=1); plan(s, Q, X, yy+8, c, 99, (x0, x1), (z0, z1)); s.dim(130, yy+8+(z1-z0)*c+16, 130+(x1-x0)*c, yy+8+(z1-z0)*c+16, str(x1-x0)); s.dim(116, yy+8, 116, yy+8+(z1-z0)*c, str(z1-z0)); s.w = max(s.w, X+(x1-x0)*c+50); s.save(P/f'{n}-{h.split("_")[0].upper()}{"-SIDE-ROOM" if h.split("_")[0] in ("north", "south", "ear") else "-WING" if h.split("_")[0] in ("front", "back") else "-HALL" if h != "gate" else ""}.svg')
def roof_detail(P, V):
    c = 34; s = Sheet(1330, 1010, 'T-01  Detail atap aula utama', 'Potongan X 31, dari bubungan ke tepi depan. Satu kotak = satu blok.'); Q = {p: q[0] for p, q in V.items() if q[1] == 'main' and p[2] >= 47}; X, Y = 90, 620; f = VIEW['east']; elevation(s, Q, 'west', X, Y, c, 72, 88, cut=31, us=(47, 61), fade=.2)
    for i in range(15): s.line(X+i*c, Y-16*c, X+i*c, Y, '#000', .3, '2 4')
    for i in range(17): s.line(X, Y-i*c, X+14*c, Y-i*c, '#000', .3, '2 4'); (i < 16 and s.text(X-8, Y-i*c-12, f'Y{72+i}', 10.5, '#0b57c9', 'end'))
    h = m.H['main']; [s.text(X+(d+1.5)*c, Y+16, f'{d}', 10.5, '#0b57c9', 'middle') for d in range(11)]; s.text(X+6.5*c, Y+34, 'baris atap dihitung dari bubungan', 11.5, '#0b57c9', 'middle'); T_ = X+15.2*c
    s.text(T_, 90, 'Susunan dari luar ke dalam', 14.5, w=1)
    for i, (r, t, y) in enumerate((('10', 'Tepi atap (eave), dengan lidah tetesan', 75), ('9', 'Genteng penuh; di bawahnya braket (dougong)', 75), ('8', 'Pelat genteng, tepat di atas kolom depan', 76), ('7', 'Genteng penuh', 76), ('6–2', 'Tangga genteng, naik satu blok tiap baris', '77–81'), ('1', 'Genteng penuh dan tangga, naik dua blok', '82–83'), ('0', 'Genteng penuh, lalu bubungan utama', '84–85'))): s.text(T_, 118+i*22, r, 12.5, w=1); s.text(T_+46, 118+i*22, t, 12.5); s.text(T_+400, 118+i*22, f'Y {y}', 12.5, '#0b57c9')
    s.text(T_, 300, 'Struktur', 14.5, w=1)
    for i, t in enumerate(('Papan atap (spruce) langsung di bawah genteng', 'Gording pada baris 4, 2, dan 0; jarak bebas 3, 1, dan 1 blok', 'Balok melintang Y 74, lalu Y 76 dan Y 78 di atas tiang pendek', 'Langit-langit Y 75: panel naga', 'Balok lukis Y 74–75: naga emas di atas hijau dan biru')): s.text(T_, 326+i*21, '• '+t, 12.5)
    s.text(T_, 460, 'Sudut dan ujung', 14.5, w=1)
    for i, t in enumerate(('Lima patung kecil di tiap sudut (lima hewan atap, sumber [1])', 'Ornamen ujung di kedua ujung bubungan', 'Segitiga atap merah dengan aksen emas, baris ke-5 dari sisi', 'Kemiringan: 0,5 di tepi, 1 di tengah, 2 di dekat bubungan')): s.text(T_, 486+i*21, '• '+t, 12.5)
    s.text(90, 700, 'Sisi samping aula utama', 14.5, w=1); Q = {p: q[0] for p, q in V.items() if q[1] == 'main'}; elevation(s, Q, 'west', 90, 980, 11, 64, 87, us=(37, 60)); s.text(420, 700, 'Atap dari atas, sudut barat daya', 14.5, w=1); plan(s, Q, 420, 716, 20, 99, (17, 36), (46, 59)); s.text(850, 700, 'Atap sayap depan, potongan Z 72', 14.5, w=1); Q = {p: q[0] for p, q in V.items() if q[1] == 'front_B'}; elevation(s, Q, 'south', 850, 980, 17, 64, 79, cut=22, us=(3, 18)); s.save(P/'T-01-ROOF-DETAIL.svg')
def palette(P, V):
    r = o.materials(); s = Sheet(1180, 130+(len(r)+1)//2*21+30, 'P-01  Palet blok dan jumlahnya', f'{sum(q[2] for q in r):,} blok, {len(r)} jenis. Blok kustom ditandai K.'.replace(',', '.', 1))
    for i, q in enumerate(r): x, y = 30+(i // ((len(r)+1)//2))*580, 86+(i % ((len(r)+1)//2))*21; s.rect(x, y-12, 26, 16, hx(colour(q[0])), '#555', .7); s.text(x+36, y, q[0].replace('minecraft:', ''), 12.5, w=q[1] == 'kustom'); s.text(x+400, y, f'{q[2]:,}'.replace(',', '.'), 12.5, an='end'); q[1] == 'kustom' and s.text(x+414, y, 'K', 12.5, '#a3271f', w=1)
    s.save(P/'P-01-BLOCK-PALETTE.svg')
def pictures(P):
    from PIL import Image, ImageDraw, ImageFont
    C = k.cells(); v.iso(C, P/'VIEW-01-COMPOUND.png', s=10); v.iso(C, P/'VIEW-02-INTERIOR-CUTAWAY.png', s=11, keep=lambda x, y, z: y < 71 and not (y > 68 and z > 40) and y < 71)
    D = {p: q for p, q in C.items() if m.V[p][1] in ('main', 'terrace')}; v.iso(D, P/'VIEW-03-MAIN-HALL-CUTAWAY.png', s=17, keep=lambda x, y, z: not (z > 48 and x > 27) or y < 67, flip=False)
    f = lambda z: ImageFont.truetype('segoeui.ttf', z); im = Image.new('RGB', (1180, 700), 'white'); d = ImageDraw.Draw(im); d.text((24, 14), 'K-01  Keluarga genteng kaca kuning: 8 blok kustom', font=f(22), fill='#1d1d1d'); tx = cb.textures()
    show = dict(tile=T('tile'), tile_stairs=T('tile_stairs', facing='west'), tile_slab=T('tile_slab'), eave=T('eave'), ridge=T('ridge', axis='z'), ridge_end=T('ridge_end', facing='south'), slope_ridge=T('slope_ridge', facing='west'), hip_ridge=T('hip_ridge', corner='se', figure='2', profile='upper'))
    under = dict(slope_ridge=T('tile_stairs', facing='west'), hip_ridge=T('tile'), ridge=T('tile'), ridge_end=T('tile'))
    for i, (n, q) in enumerate(show.items()):
        cx, cy = 20+(i % 4)*288, 56+(i // 4)*270; tmp = {(0, 1, 0): q}
        if n in under: tmp[0, 0, 0] = under[n]
        import io as _io; b = _io.BytesIO(); g = iso_small(tmp, 58); im.paste(g, (cx+140-g.width//2, cy+158-g.height)); d.text((cx+140, cy+164), cb.SPEC[n][0], font=f(17), fill='#1d1d1d', anchor='ma'); d.text((cx+140, cy+188), 'yellow_glazed_'+n, font=f(13), fill='#666', anchor='ma')
    d.text((24, 592), 'Tekstur asli 16 × 16', font=f(16), fill='#1d1d1d')
    for i, (n, t) in enumerate(tx.items()): im.paste(t.resize((64, 64), 0), (210+i*190, 590)); d.text((210+i*190+32, 658), n.replace('yellow_glazed_', ''), font=f(13), fill='#444', anchor='ma')
    im.save(P/'K-01-CUSTOM-BLOCKS.png', optimize=True)
    import palace_catalog as pc; pc.sheet(list(pc.pb.DEF), P/'K-02-PALACE-BLOCKS.png', title=f'K-02  Keluarga blok istana: {len(pc.pb.DEF)} blok bergaya Minecraft')
def iso_small(cells, s):
    import tempfile, os; from PIL import Image
    p = os.path.join(tempfile.mkdtemp(), 'a.png'); v.iso(cells, p, s=s, bg='#ffffff'); return Image.open(p).convert('RGB')
if __name__ == '__main__':
    P = Path(sys.argv[sys.argv.index('--out')+1]); P.mkdir(exist_ok=True, parents=True); sheets(P)
    if '--png' in sys.argv: pictures(P)
