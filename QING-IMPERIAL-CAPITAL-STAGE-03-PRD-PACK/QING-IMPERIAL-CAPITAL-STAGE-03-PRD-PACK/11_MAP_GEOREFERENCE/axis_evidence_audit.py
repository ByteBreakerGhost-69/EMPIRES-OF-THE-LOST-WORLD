#!/usr/bin/env python3
"""ADR-005 evidence audit: measures every published and project axis definition with one method. PROPOSED study; writes no canonical data.
Reads AXIS_EVIDENCE_RAW.json (OSM, WGS84). Angles are degrees west of geographic north. Usage: axis_evidence_audit.py [--points FILE] [--table FILE] [--svg FILE]"""
import csv, json, math, random, sys
from pathlib import Path
H = Path(__file__).resolve().parent; D = json.loads((H/'AXIS_EVIDENCE_RAW.json').read_text(encoding='utf-8')); O = D['outlines']; LA0, LO0 = 39.9168, 116.3908
A = 6378137.0; E2 = (2-1/298.257223563)/298.257223563
def enu(lat, lon):                                                                # exact local east/north of the WGS84 ellipsoid, metres
    def x(f, l): f, l = math.radians(f), math.radians(l); N = A/math.sqrt(1-E2*math.sin(f)**2); return N*math.cos(f)*math.cos(l), N*math.cos(f)*math.sin(l), N*(1-E2)*math.sin(f)
    a, b = x(LA0, LO0), x(lat, lon); dx, dy, dz = (q-p for p, q in zip(a, b)); p, q = math.radians(LA0), math.radians(LO0)
    return -math.sin(q)*dx+math.cos(q)*dy, -math.sin(p)*math.cos(q)*dx-math.sin(p)*math.sin(q)*dy+math.cos(p)*dz
def centroid(p):
    ox, oy = p[0]; q = [(x-ox, y-oy) for x, y in p]; c = [(u[0]*v[1]-v[0]*u[1], u, v) for u, v in zip(q, q[1:])]; a = sum(k[0] for k in c); return ox+sum((u[0]+v[0])*k for k, u, v in c)/3/a, oy+sum((u[1]+v[1])*k for k, u, v in c)/3/a
west = lambda a, b: -math.degrees(math.atan2(b[0]-a[0], b[1]-a[1])); fold = lambda d: (d+45) % 90-45
P = {k: [enu(*q) for q in v['nodes']] for k, v in O.items()}
def fit(p):                                                                       # orthogonal line through points: angle, residuals (east positive), standard error, length
    n = len(p); mx, my = sum(q[0] for q in p)/n, sum(q[1] for q in p)/n; a, b, d = sum((q[0]-mx)**2 for q in p), sum((q[0]-mx)*(q[1]-my) for q in p), sum((q[1]-my)**2 for q in p); t = .5*math.atan2(2*b, a-d); w = fold(math.degrees(t)-90); ew = abs(math.cos(t)) > .7; r = held([(q[1], -q[0]) for q in p] if ew else p, w)
    s = [q[0]*math.cos(t)+q[1]*math.sin(t) for q in p]; m = sum(s)/n; return w, r, math.degrees(math.sqrt(sum(v*v for v in r)/max(1, n-2)/sum((v-m)**2 for v in s))), max(s)-min(s)
def held(p, w): t = math.radians(w); o = [q[0]*math.cos(t)+q[1]*math.sin(t) for q in p]; m = sum(o)/len(o); return [v-m for v in o]
def body(p):                                                                      # direction of a building body from its edges
    s = c = 0
    for a, b in zip(p, p[1:]):
        L = math.dist(a, b)
        if L > 3: t = math.radians(4*west(a, b)); s += L*L*math.sin(t); c += L*L*math.cos(t)
    return math.degrees(math.atan2(s, c))/4
CP = [(k, O[v]['name'], v, centroid(P[v])) for k, v in D['control_points'].items()]; XY = [c[3] for c in CP]; rms = lambda v: math.sqrt(sum(x*x for x in v)/len(v))
def corners():
    s = {k: {tuple(q) for q in O[D['walls'][k]]['nodes']} for k in ('utara', 'timur', 'selatan', 'barat')}; return {n: enu(*(s[a] & s[b]).pop()) for n, a, b in (('NW', 'utara', 'barat'), ('NE', 'utara', 'timur'), ('SE', 'selatan', 'timur'), ('SW', 'selatan', 'barat'))}
def gcj(lat, lon):                                                                # public approximation of the offset used by Chinese web maps
    x, y = lon-105, lat-35; p = math.pi; k = (20*math.sin(6*x*p)+20*math.sin(2*x*p))*2/3
    a = -100+2*x+3*y+.2*y*y+.1*x*y+.2*math.sqrt(abs(x))+k+(20*math.sin(y*p)+40*math.sin(y/3*p))*2/3+(160*math.sin(y/12*p)+320*math.sin(y*p/30))*2/3
    b = 300+x+2*y+.1*x*x+.1*x*y+.1*math.sqrt(abs(x))+k+(20*math.sin(x*p)+40*math.sin(x/3*p))*2/3+(150*math.sin(x/12*p)+300*math.sin(x/30*p))*2/3
    f = math.radians(lat); ee = .00669342162296594323; m = 1-ee*math.sin(f)**2; aa = 6378245.0; return lat+a*180/((aa*(1-ee))/(m*math.sqrt(m))*p), lon+b*180/(aa/math.sqrt(m)*math.cos(f)*p)
def points(path):
    w, r, se, L = fit(XY); print(f'== 19 control points, rebuilt from raw outlines: {w:.3f} deg, standard error {se:.3f}, span {L:.0f} m'); old = {q['id']: (float(q['east_m']), float(q['north_m'])) for q in csv.DictReader((H/'CONTROL_POINTS.csv').open(encoding='utf-8-sig'))}
    dif = [(c[3][0]-old[c[0]][0], c[3][1]-old[c[0]][1]) for c in CP]; print(f'  difference from CONTROL_POINTS.csv: largest east {max(abs(d[0]) for d in dif):.2f} m, north {max(abs(d[1]) for d in dif):.2f} m'); out = []; R = {t: held(XY, t) for t in (2.2, 7/3, 2.5)}
    for i, c in enumerate(CP):
        loo = fit(XY[:i]+XY[i+1:])[0]; lat, lon = centroid([(a-LA0, b-LO0) for a, b in O[c[2]]['nodes']]); o = O[c[2]]
        out.append([c[0], c[1], c[2], o['version'], o['edited'], o['newest_node'], len(o['nodes'])-1, f'{lat+LA0:.7f}', f'{lon+LO0:.7f}', f'{c[3][0]:.2f}', f'{c[3][1]:.2f}', f'{r[i]:.2f}', f'{R[2.2][i]:.2f}', f'{R[7/3][i]:.2f}', f'{R[2.5][i]:.2f}', f'{loo:.3f}', f'{body(P[c[2]]):.2f}'])
        print(f'  {c[0]} {c[1]:5} E {c[3][0]:8.2f} N {c[3][1]:9.2f} residual {r[i]:6.2f} | 2.2 {R[2.2][i]:6.2f} | 2.33 {R[7/3][i]:6.2f} | 2.5 {R[2.5][i]:7.2f} | without it {loo:.3f} | body {body(P[c[2]]):.2f}')
    if path:
        with open(path, 'w', encoding='utf-8-sig', newline='') as f: q = csv.writer(f); q.writerow('id,name,osm_object,osm_version,object_edited,newest_node,vertices,latitude_wgs84,longitude_wgs84,east_m,north_m,residual_best_fit_m,residual_2p20_m,residual_2p33_m,residual_2p50_m,angle_without_this_point,body_angle_deg_west'.split(',')); q.writerows(out)
    random.seed(5)
    for sd in (1, 2, 5): v = sorted(fit([(x+random.gauss(0, sd), y+random.gauss(0, sd)) for x, y in XY])[0] for _ in range(2000)); print(f'  random position error {sd} m per point: 95% of results {v[50]:.3f}..{v[1949]:.3f}')
    med = sorted(west(a, b) if a[1] < b[1] else west(b, a) for i, a in enumerate(XY) for b in XY[i+1:] if abs(a[1]-b[1]) > 500); print(f'  median of {len(med)} point pairs over 500 m apart: {med[len(med)//2]:.3f} (does not use least squares)')
    half = [c for c in range(19)]; ev, od = [XY[i] for i in half[::2]], [XY[i] for i in half[1::2]]; print(f'  split into two halves: {fit(ev)[0]:.3f} and {fit(od)[0]:.3f}')
def frames():
    n = [q for v in D['control_points'].values() for q in [centroid([(a-LA0, b-LO0) for a, b in O[v]['nodes']])]]; ll = [(a+LA0, b+LO0) for a, b in n]; true = fit(XY)[0]; print('== effect of the reference frame on the same 19 points')
    merc = fit([(math.radians(b-LO0)*A, A*math.log(math.tan(math.pi/4+math.radians(a)/2))) for a, b in ll])[0]; plate = fit([((b-LO0), a) for a, b in ll])[0]; g = [gcj(a, b) for a, b in ll]; gg = fit([enu(*q) for q in g])[0]; con = (LO0-117)*math.sin(math.radians(LA0)); sh = enu(*gcj(LA0, LO0))
    print(f'  WGS84 ellipsoid, geographic north {true:.3f} | Web Mercator {merc:.3f} | UTM 50N grid north {true+con:.3f} (convergence {con:.3f}) | GCJ-02 shifted map {gg:.3f} (shift {math.hypot(*sh):.0f} m) | raw degrees without cos(latitude) {plate:.3f} | magnetic north of today, 6.83 west, would read {true-6.83:.2f}')
    print(f'  meridian convergence between the two ends of the axis: {abs(ll[0][1]-ll[-1][1])*math.sin(math.radians(LA0)):.4f} deg')
def table(path):
    K = corners(); rows = []; ends = lambda L: 4/L*180/math.pi
    def add(g, n, w, half, basis): rows.append((g, n, w, half, basis))
    add('Publikasi', 'Sparavigna 2017, istana', 2.0, .15, 'dinyatakan penulis'); add('Publikasi', 'Baratta & Magli 2021, Tabel 2, istana', 7/3, 1/12, 'azimut 177°40′; setengah langkah 10′'); add('Publikasi', 'Baratta & Magli 2021, angka di teks', 2.5, None, 'tanpa ketelitian')
    sets = (('Sumbu 19 titik, Yongdingmen–Menara Lonceng', XY), ('Sumbu 18 titik, tanpa Yongdingmen (bangunan baru)', XY[1:]), ('Sumbu di dalam istana, Wumen–Shenwumen', XY[4:15]), ("Garis pendek, Tian'anmen–Shouhuang Dian", XY[2:17]), ('Sumbu di luar istana saja', XY[:4]+XY[15:]))
    for n, p in sets: w, r, se, L = fit(p); add('Garis sumbu', n, w, .1 if len(p) == 19 else ends(L), 'rentang kerja antar-ruas' if len(p) == 19 else '±2 m di tiap ujung')
    a, b = (centroid(P[k]) for k in D['temple_of_heaven']); add('Garis sumbu', 'Sumbu Temple of Heaven, Qiniandian–Yuanqiu', west(b, a), ends(math.dist(a, b)), '±2 m di tiap ujung'); side = {}
    for n, p, q in (('Dinding istana timur', 'SE', 'NE'), ('Dinding istana barat', 'SW', 'NW'), ('Dinding istana utara', 'NW', 'NE'), ('Dinding istana selatan', 'SW', 'SE')): w = fold(west(K[p], K[q])); side[n[15:]] = w; add('Tembok istana', n, w, ends(math.dist(K[p], K[q])), '±2 m di tiap ujung')
    add('Tembok istana', 'Rata-rata keempat dinding', sum(side.values())/4, ends(850), 'persegi panjang tembok'); wall = P[D['walls']['sisa tembok Ming']]; add('Tembok kota', 'Sisa tembok Ming dekat stasiun', body(wall), ends(1260), 'arah tepi garis'); t = centroid(P['way/488647832']); z = CP[1][3]; add('Tembok kota', 'Zhengyangmen–menara sudut tenggara', fold(west(z, t)), ends(math.dist(z, t)), '±2 m di tiap ujung')
    ST = {k: [[enu(*q) for q in w] for w in v.values()] for k, v in D['streets'].items()}
    def street(names):
        p = [q for n in names for w in ST[n] for a, b in zip(w, w[1:]) for q in ((a[0]+(b[0]-a[0])*i/max(1, round(math.dist(a, b)/20)), a[1]+(b[1]-a[1])*i/max(1, round(math.dist(a, b)/20))) for i in range(max(1, round(math.dist(a, b)/20))))]; return fit(p)
    for n, q in (('Jalan utara–selatan timur, Yonghegong–Chongwenmen', ('雍和宫大街', '东四北大街', '东四南大街', '东单北大街', '崇文门内大街')), ('Jalan utara–selatan barat, Xinjiekou–Xuanwumen', ('新街口南大街', '西四北大街', '西四南大街', '西单北大街', '宣武门内大街')), ('Nanluoguxiang', ('南锣鼓巷',)), ('Jalan timur–barat, Chaoyangmennei', ('朝阳门内大街',)), ('Jalan timur–barat, Fuchengmennei', ('阜成门内大街',)), ('Jalan timur–barat, Gulou Dongdajie', ('鼓楼东大街',)), ('Gang Dongsi Santiao dan Liutiao', None)):
        if q: w, r, se, L = street(q); print(f'  street check {n}: span {L:.0f} m, largest bend {max(map(abs, r)):.0f} m'); add('Grid jalan', n, w, ends(L)*2.5, '±5 m di tiap ujung')
        else: u = [street((k,)) for k in ('东四三条', '东四六条')]; add('Grid jalan', n, sum(x[0] for x in u)/2, ends(u[0][3])*2.5, '±5 m di tiap ujung')
    print('== one table, degrees west of geographic north'); [print(f'  {g:14} {n:52} {w:.2f}' + (f' +- {h:.2f}' if h else '') + f'  ({b})') for g, n, w, h, b in rows]
    print('  palace corner angles off square:', f"{side['utara']-side['barat']:.2f} at NW, {side['selatan']-side['timur']:.2f} at SE; long walls mean {(side['timur']+side['barat'])/2:.2f}, short walls mean {(side['utara']+side['selatan'])/2:.2f}"); print('  building bodies:', {n: round(body(P[v]), 2) for n, v in (('Yongdingmen', 'way/228041535'), ('Zhengyangmen', 'way/25109960'), ("Tian'anmen", 'relation/8847697'), ('Duanmen', 'way/25097188'), ('Wumen', 'way/638156366'), ('Taihe Dian', 'way/638449347'), ('Shenwumen', 'way/638741722'), ('Drum Tower', 'way/267371087'), ('Bell Tower', 'way/425993664'))})
    if path:
        with open(path, 'w', encoding='utf-8-sig', newline='') as f: q = csv.writer(f); q.writerow('group,definition,degrees_west_of_geographic_north,half_range,basis_of_range'.split(',')); q.writerows([g, n, f'{w:.3f}', f'{h:.3f}' if h else '', b] for g, n, w, h, b in rows)
    return rows, K, ST
def effect():
    print('== what the angle changes in the game'); dz = {'Zhengyangmen': 5501-3033, 'Yongdingmen': 7265-3033}
    for w in (2.17, 2.2, 7/3, 2.43, 2.5): t = math.radians(w); print(f'  {w:.2f}: x at', {k: round(2378+v*math.tan(t)) for k, v in dz.items()}, f'; palace corner NE ({2378+600*math.cos(t)-775*math.sin(t):.1f}, {3033-600*math.sin(t)-775*math.cos(t):.1f})')
def svg(path, rows, K, ST):
    B, Q, G, INK = '#1f5fa8', '#d2691e', '#7a3f98', '#222'; o = []
    def txt(x, y, t, s=12, c=INK, a='start', b=False): o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{s}" fill="{c}" text-anchor="{a}"' + (' font-weight="bold"' if b else '') + f'>{t}</text>')
    def ln(p, c, w=1.5, d='', op=1): o.append('<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in p) + f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-opacity="{op}"' + (f' stroke-dasharray="{d}"' if d else '') + '/>')
    txt(40, 34, 'Rekonsiliasi sudut poros: garis mana yang diukur?', 20, b=True); txt(40, 55, 'Derajat ke barat dari utara geografis (WGS84). Garis bangunan dan jalan modern dari OpenStreetMap, bukan kondisi 1790. ADR-005 tetap PROPOSED.', 12, '#555')
    k = .071; M = lambda x, y: (200+x*k, 366-y*k); txt(40, 88, 'A. Yang diukur di lapangan', 14, b=True); o.append('<rect x="40" y="98" width="400" height="660" fill="#faf8f2" stroke="#999"/><svg x="40" y="98" width="400" height="660"><g transform="translate(-40,-98)">')
    for n, w in ST.items(): [ln([M(*q) for q in s], '#8a8f86', 2) for s in w]
    ln([M(*q) for q in P[D['walls']['parit']]], '#7fb0c8', 2); ln([M(*K[c]) for c in ('NW', 'NE', 'SE', 'SW', 'NW')], G, 2.5); ln([M(*q) for q in P[D['walls']['sisa tembok Ming']]], G, 4); w0 = fit(XY)[0]; c0 = (sum(p[0] for p in XY)/19, sum(p[1] for p in XY)/19)
    ln([M(c0[0]-(y-c0[1])*math.tan(math.radians(w0)), y) for y in (-5150, 2800)], B, 2); a, b = (centroid(P[v]) for v in D['temple_of_heaven']); ln([M(*a), M(*b)], B, 2.5, '3 3'); [o.append('<circle cx="%.1f" cy="%.1f" r="3.2" fill="%s"/>' % (*M(*p), B)) for p in XY]; o.append('</g></svg>')
    for t, x, y, an in (('Menara Lonceng', 60, 2700, 'start'), ('Istana', 520, 60, 'start'), ('Zhengyangmen', -120, -2080, 'end'), ('Yongdingmen', 330, -5130, 'start'), ('Temple of Heaven', 1480, -4260, 'start')): txt(*M(x, y), t, 11, a=an)
    txt(434, M(0, -2230)[1], 'sisa tembok Ming', 11, G, 'end'); o.append('<path d="M66 160 L66 122 M60 132 L66 121 L72 132" stroke="#222" stroke-width="2" fill="none"/>'); txt(66, 174, 'U', 12, a='middle', b=True); ln([(60, 738), (60+1000*k, 738)], INK, 2); txt(66+1000*k, 742, '1 km', 11)
    for i, (c, t) in enumerate(((B, 'Garis sumbu lewat titik tengah bangunan'), (G, 'Tembok: diukur dari sisi dinding'), ('#8a8f86', 'Jalan kota'))): ln([(40, 782+i*18), (66, 782+i*18)], c, 3); txt(74, 786+i*18, t, 11)
    txt(480, 88, 'B. Simpangan 19 titik dari garis 2,2°', 14, b=True); yy = lambda n: 366-n*k; X = lambda m: 645+m*4.6; tn = lambda w: math.tan(math.radians(w)); o.append('<rect x="480" y="98" width="330" height="660" fill="#fff" stroke="#999"/>')
    for m in (-30, -20, -10, 0, 10, 20, 30): ln([(X(m), 98), (X(m), 758)], '#e3e0d8', 1); txt(X(m), 772, f'{m} m', 10, '#666', 'middle')
    for w, c, d in ((2.5, Q, '7 4'), (7/3, G, '2 3'), (2.2, B, '')): ln([(X((n-c0[1])*(tn(2.2)-tn(w))), yy(n)) for n in (2950, -5350)], c, 2.2, d)
    dev = [p[0]-c0[0]+(p[1]-c0[1])*tn(2.2) for p in XY]
    for p, m in zip(XY, dev): o.append(f'<circle cx="{X(m):.1f}" cy="{yy(p[1]):.1f}" r="4" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    for n, i, dx, an in (('Menara Lonceng', 18, 9, 'start'), ('Menara Genderang', 17, 9, 'start'), ('Wumen', 4, -9, 'end'), ('Zhengyangmen', 1, -9, 'end'), ('Yongdingmen (2004)', 0, -9, 'end')): txt(X(dev[i])+dx, yy(XY[i][1])+4, n, 11, a=an)
    txt(486, 112, 'utara', 10, '#666'); txt(486, 752, 'selatan', 10, '#666')
    for i, (c, d, n) in enumerate(((B, '', '2,2° (dasar draf)'), (G, '2 3', '2,33° (Tabel 2 Baratta &amp; Magli)'), (Q, '7 4', '2,5° (teks Baratta &amp; Magli)'))): ln([(480, 800+i*18), (510, 800+i*18)], c, 2.5, d); txt(518, 804+i*18, n, 11)
    txt(850, 88, 'C. Sudut menurut definisi yang diukur', 14, b=True); x0, x1 = 1180, 1500; V = lambda w: x0+w/3*(x1-x0); y = 118; top = y-6; last = None; body_ = []
    for g, n, w, h, bs in rows:
        if g != last: y += 12 if last else 0; txt(850, y+4, g, 12, b=True); y += 21; last = g
        c = {'Garis sumbu': B, 'Tembok istana': G, 'Tembok kota': G, 'Grid jalan': '#5f665b', 'Publikasi': INK}[g]; txt(860, y+4, n.replace('&', '&amp;').replace('Jalan utara–selatan', 'U–S').replace('Jalan timur–barat', 'T–B'), 11)
        if h: body_.append(((V(max(0, w-h)), y), (V(min(3, w+h)), y), c))
        body_.append((V(w), y, c)); txt(1512, y+4, f'{w:.2f}'.replace('.', ',')+'°', 11, c); y += 21
    for w in (0, 1, 2, 3): ln([(V(w), top), (V(w), y)], '#e3e0d8', 1); txt(V(w), y+14, f'{w}°', 10, '#666', 'middle')
    ln([(V(2.2), top), (V(2.2), y)], B, 1.5, '', .6); ln([(V(2.5), top), (V(2.5), y)], Q, 1.5, '6 4', .8); txt(V(2.2)-3, top-4, '2,2°', 11, B, 'end'); txt(V(2.5)+3, top-4, '2,5°', 11, Q)
    for b_ in body_:
        if isinstance(b_[0], tuple): ln([b_[0], b_[1]], b_[2], 2.5, '', .45)
        else: o.append(f'<circle cx="{b_[0]:.1f}" cy="{b_[1]}" r="4.2" fill="{b_[2]}"/>')
    txt(850, y+40, 'Garis mendatar: rentang menurut penulis, pembulatan, atau kesalahan ujung', 11, '#555'); txt(850, y+55, 'yang diasumsikan. Angka teks 2,5° tidak disertai ketelitian.', 11, '#555')
    Path(path).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1580 860" width="1580" height="860" font-family="sans-serif"><rect width="1580" height="860" fill="#fff"/>'+''.join(o)+'</svg>\n', encoding='utf-8', newline='\n')
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); arg = lambda k: sys.argv[sys.argv.index(k)+1] if k in sys.argv else None
    points(arg('--points')); frames(); r = table(arg('--table')); effect()
    if arg('--svg'): svg(arg('--svg'), *r)
