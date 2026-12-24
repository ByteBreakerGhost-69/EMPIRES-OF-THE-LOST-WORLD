#!/usr/bin/env python3
"""Forbidden City construction readiness audit: construction zones, position and status of every building, and rough quantities. Reads project data; changes none of it.
Positions follow the accepted decisions (ADR-001 relative places, ADR-002 centre block, ADR-005 axis, ADR-012 size and rounding). Outlines are present-day OpenStreetMap shapes at palace scale, not the 1790 plan and not a blueprint.
Usage: readiness.py --out FOLDER"""
import csv, json, math, sys
from pathlib import Path
import numpy as np
S3 = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(S3/'12_GRID_QUANTIZATION'))
import grid_quantization as gq
CENTRE, SIZE, WALL = (2378, 3033), (1201, 1551), 9                          # accepted centre block and size; wall thickness is still a working value
READY, BLUE, DECIDE, BLOCKED = 'READY FOR CONSTRUCTION', 'NEEDS BLUEPRINT', 'NEEDS DESIGN DECISION', 'BLOCKED BY EXTERNAL DEPENDENCY'
# construction zones as rectangles in the palace frame (u east, v south, blocks); the first zone that covers a cell owns it, the wall ring comes first
ZONES = [('FC-01', 'Tembok, gerbang samping dan utara, menara sudut', None), ('FC-02', 'Wumen dan Air Emas Dalam', [(370, 820, 1370, 1551)]), ('FC-03', 'Taihemen dan halaman upacara', [(370, 820, 1045, 1370)]), ('FC-04', 'Tiga Aula Utama', [(370, 820, 670, 1045)]), ('FC-05', 'Poros Istana Dalam', [(480, 710, 255, 540), (370, 820, 540, 670)]), ('FC-06', 'Taman Kekaisaran', [(480, 710, 0, 255)]), ('FC-07', 'Enam Istana Barat dan Yangxin Dian', [(325, 480, 0, 540)]), ('FC-08', 'Enam Istana Timur, Zhai Gong, dan Fengxian Dian', [(710, 965, 0, 540)]), ('FC-09', 'Kompleks Ningshou dan Taman Qianlong', [(965, 1201, 0, 700)]), ('FC-10', 'Kompleks Cining dan kuil barat', [(0, 325, 0, 700), (325, 370, 540, 700)]), ('FC-11', 'Kawasan Wenhua dan layanan timur', [(820, 965, 540, 700), (820, 1201, 700, 1551)]), ('FC-12', 'Kawasan Wuying dan layanan barat', [(0, 370, 700, 1551)])]
NAME = {z[0]: z[1] for z in ZONES}; RING = ('东华门', '西华门', '神武门', '西北城墙', '西南城墙', '东南城墙', '东北城墙')
def owner():
    """Zone index of every block of the 1201 x 1551 footprint."""
    g = np.full((SIZE[1], SIZE[0]), -1); r = np.zeros(g.shape, bool); r[:WALL] = r[-WALL:] = True; r[:, :WALL] = r[:, -WALL:] = True; g[r] = 0
    for i, (_, _, B) in enumerate(ZONES):
        for a, b, c, d in B or []: m = np.zeros(g.shape, bool); m[c:d, a:b] = True; g[m & (g < 0)] = i
    return g
def outlines():
    O = json.loads((S3/'11_MAP_GEOREFERENCE'/'PALACE_BUILDING_OUTLINES.json').read_text(encoding='utf-8'))['outlines']; out = []
    for o in O: p = o['uv']; u, v = zip(*p); out.append(dict(name=o['name'], u0=min(u), u1=max(u), v0=min(v), v1=max(v), cu=(min(u)+max(u))/2, cv=(min(v)+max(v))/2, area=abs(sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(p, p[1:]+p[:1])))/2, poly=p))
    return out
def zone_of(o, g=None):
    if o['name'] in RING: return 'FC-01'
    if o['name'] == '午门': return 'FC-02'
    if not (0 <= o['cu'] < SIZE[0] and 0 <= o['cv'] < SIZE[1]): return ''
    for z, _, B in ZONES[1:]:
        if any(a <= o['cu'] < b and c <= o['cv'] < d for a, b, c, d in B): return z
def block(u, v):
    """Accepted transform: palace frame to local block and world block. The axis is the exact 1:26 raster of ADR-012."""
    n = math.sqrt(677); c, s = 26/n, 1/n; du, dv = u-600, v-775; x, y = 2378.5+du*c+dv*s, 3033.5-du*s+dv*c; b = (gq.block_of(x), gq.block_of(y)); return b, gq.to_world(*b)
# building: id, names, outline names, zone if it has no outline, status, height in blocks where a source gives one, what is missing
GEN = 'Denah, potongan, atap, dan interior belum ada'
B = [
 ('gate/wumen', 'Wumen', ['午门'], '', DECIDE, '', 'Badan 95 × 41 dan bentuk U masih usulan (ADR-014); tinggi total dan tebal tembok belum ditetapkan'),
 ('water/inner_golden_water', 'Sungai Air Emas Dalam dan lima jembatan', [], 'FC-02', DECIDE, '', 'Jalur 2.988 blok belum disahkan; arti muka air Y belum ditetapkan'),
 ('gate/taihemen', 'Taihemen', ['太和门'], '', DECIDE, '', 'Badan belum bisa diturunkan; bangunan sekarang dari sesudah kebakaran 1888'),
 ('court/tirenge', 'Tiren Ge', ['体仁阁'], '', BLUE, 40, GEN), ('court/hongyige', 'Hongyi Ge', ['弘义阁'], '', BLUE, 38, GEN),
 ('court/taihedian', 'Taihe Dian', ['太和殿'], '', DECIDE, '56 atau 69', 'Badan 103 × 59 dan tinggi 56 atau 69 menunggu ADR-014'),
 ('court/zhonghedian', 'Zhonghe Dian', ['中和殿'], '', DECIDE, '', 'Badan 39 × 39 menunggu ADR-014; tinggi belum ada'), ('court/baohedian', 'Baohe Dian', ['保和殿'], '', DECIDE, 47, 'Badan 79 × 41 menunggu ADR-014'),
 ('gate/qianqingmen', 'Qianqingmen', ['乾清门'], '', BLUE, 26, GEN), ('inner/qianqinggong', 'Qianqing Gong', ['乾清宫'], '', DECIDE, '32 atau lebih', 'Bangunan sekarang dari 1798; badan 81 × 45 menunggu ADR-014'),
 ('inner/jiaotaidian', 'Jiaotai Dian', ['交泰殿'], '', DECIDE, '', 'Badan belum ditetapkan (ADR-014)'), ('inner/kunninggong', 'Kunning Gong', ['坤宁宫'], '', DECIDE, '', 'Badan belum ditetapkan (ADR-014)'),
 ('garden/imperial_garden', 'Taman Kekaisaran', [], 'FC-06', BLUE, '', 'Letak paviliun, kolam, dan bukit batu ada di garis peta; denah taman belum digambar'), ('garden/qinandian', "Qin'an Dian", ['钦安殿'], '', BLUE, '', GEN),
 ('inner/yangxindian', 'Yangxin Dian', ['养心殿'], '', BLUE, '', GEN+'; bentuk 1790 perlu sumber'),
 ('inner/yongshougong', 'Yongshou Gong', ['永寿宫'], '', BLUE, '', GEN), ('inner/yikungong', 'Yikun Gong', ['翊坤宫'], '', DECIDE, '', 'Disatukan dengan Chuxiu Gong pada akhir Qing; bentuk 1790 perlu diputuskan'), ('inner/chuxiugong', 'Chuxiu Gong', ['储秀宫'], '', DECIDE, '', 'Gerbang dibongkar 1884; bentuk 1790 perlu diputuskan'), ('inner/xianfugong', 'Xianfu Gong', ['咸福宫'], '', BLUE, '', GEN), ('inner/changchungong', 'Changchun Gong', ['长春宫'], '', DECIDE, '', 'Disatukan dengan Taiji Dian pada akhir Qing; bentuk 1790 perlu diputuskan'), ('inner/qixianggong', 'Qixiang Gong (kini Taiji Dian)', ['太极殿'], '', DECIDE, '', 'Nama 1790 sudah jelas; bentuk 1790 perlu diputuskan'),
 ('inner/jingrengong', 'Jingren Gong', ['景仁宫'], '', BLUE, '', GEN), ('inner/chengqiangong', 'Chengqian Gong', ['承干宫'], '', BLUE, '', GEN), ('inner/zhongcuigong', 'Zhongcui Gong', ['钟粹宫'], '', BLUE, '', GEN), ('inner/jingyanggong', 'Jingyang Gong', ['景阳宫'], '', BLUE, '', GEN), ('inner/yonghegong', 'Yonghe Gong', ['永和宫'], '', BLUE, '', GEN), ('inner/yanxigong', 'Yanxi Gong', ['延禧宫'], '', DECIDE, '', 'Terbakar 1845; bentuk sekarang tidak boleh dipakai untuk 1790'),
 ('inner/zhaigong', 'Zhai Gong', ['斋宫'], '', BLUE, '', GEN), ('inner/yuqinggong', 'Yuqing Gong', ['毓庆宫'], '', BLUE, '', GEN), ('inner/fengxiandian', 'Fengxian Dian', ['奉先殿'], '', BLUE, '', GEN),
 ('inner/cininggong', 'Cining Gong', ['慈宁宫'], '', BLUE, '', GEN), ('inner/shoukanggong', 'Shoukang Gong', ['寿康宫'], '', BLUE, '', GEN), ('garden/yuhuage', 'Yuhua Ge', ['雨花阁'], '', BLUE, '', GEN), ('inner/chonghuagong', 'Chonghua Gong', ['重华宫'], '', BLUE, '', GEN),
 ('ningshou/ningshou-men', 'Ningshou Men', ['宁寿门'], '', BLUE, '', GEN), ('ningshou/huangjidian', 'Huangji Dian', ['皇极殿'], '', BLUE, '', GEN), ('ningshou/ningshougong', 'Ningshou Gong', ['宁寿宫'], '', BLUE, '', GEN), ('ningshou/yangxingdian', 'Yangxing Dian', ['养性殿'], '', BLUE, '', GEN), ('ningshou/leshoutang', 'Leshou Tang', ['乐寿堂'], '', BLUE, '', GEN), ('ningshou/yihexuan', 'Yihe Xuan', ['颐和轩'], '', BLUE, '', GEN), ('ningshou/changyinge', 'Changyin Ge', ['畅音阁'], '', BLUE, '', GEN+'; panggung bertingkat perlu potongan khusus'), ('ningshou/yueshilou', 'Yueshi Lou', ['阅是楼'], '', BLUE, '', GEN),
 ('garden/qianlong_garden', 'Taman Qianlong, empat halaman', [], 'FC-09', DECIDE, '', 'Daftar 27 bangunan belum disahkan dari sumber museum'), ('garden/guhuaxuan', 'Guhua Xuan', ['古华轩'], '', BLUE, '', GEN), ('garden/suichutang', 'Suichu Tang', ['遂初堂'], '', BLUE, '', GEN), ('garden/fuwangge', 'Fuwang Ge', ['符望阁'], '', BLUE, '', GEN), ('garden/juqinzhai', 'Juanqin Zhai', ['倦勤斋'], '', BLUE, '', GEN),
 ('court/wenhuadian', 'Wenhua Dian', ['文华殿'], '', BLUE, '', GEN), ('library/wenyuange', 'Wenyuan Ge', ['文渊阁'], '', BLUE, '', GEN), ('inner/nansan-suo', 'Nansan Suo (撷芳殿)', ['撷芳殿'], '', BLUE, '', GEN+'; letaknya kini ditemukan di sisi timur Outer Court'), ('court/wuyingdian', 'Wuying Dian', ['武英殿'], '', BLUE, '', GEN),
 ('gate/shenwumen', 'Shenwumen', ['神武门'], '', DECIDE, 50, 'Badan belum ditetapkan (ADR-014); tebal tembok belum diputuskan'), ('gate/donghuamen', 'Donghuamen', ['东华门'], '', DECIDE, '', 'Ukuran, tinggi, dan tebal tembok belum diputuskan'), ('gate/xihuamen', 'Xihuamen', ['西华门'], '', DECIDE, '', 'Ukuran, tinggi, dan tebal tembok belum diputuskan'),
 ('wall/palace_wall', 'Tembok istana', [], 'FC-01', DECIDE, '', 'Tebal, tinggi, dan bentuk siku atau miring belum diputuskan (ADR-005, ADR-012)'), ('wall/corner_towers', 'Empat menara sudut', [], 'FC-01', DECIDE, 44, 'Mengikuti tebal tembok; denah belum ada'), ('water/tongzihe', 'Moat Tongzihe', [], 'FC-01', DECIDE, '', 'Lebar 80 dan bentuk di Wumen masih nilai kerja; arti muka air Y belum ditetapkan'),
 ('service/imperial_kitchen', 'Dapur istana (御茶膳房)', ['御茶膳房'], '', BLUE, '', GEN), ('service/medical', 'Balai tabib (太医院)', ['太医院'], '', BLUE, '', GEN), ('service/guards', 'Barak dan pos jaga', [], '', DECIDE, '', 'Belum ditempatkan'), ('service/storehouses', 'Gudang istana', [], '', DECIDE, '', 'Belum ditempatkan'), ('service/ice_storage', 'Gudang es', [], '', DECIDE, '', 'Letak bersejarah belum terverifikasi'), ('service/workshops', 'Bengkel istana', [], '', DECIDE, '', 'Belum ditempatkan'),
 ('underground/complex', 'Kompleks bawah tanah', [], '', BLOCKED, '', 'ADR-004 belum ditulis: tidak ada ukuran, letak, atau kedalaman')]
INREG = {'inner/yongshougong', 'inner/yikungong', 'inner/chuxiugong', 'inner/xianfugong', 'inner/changchungong', 'inner/qixianggong', 'inner/jingrengong', 'inner/chengqiangong', 'inner/zhongcuigong', 'inner/jingyanggong', 'inner/yonghegong', 'inner/yanxigong', 'garden/qinandian', 'inner/zhaigong', 'inner/yuqinggong', 'inner/fengxiandian', 'inner/chonghuagong', 'wall/palace_wall', 'wall/corner_towers', 'underground/complex'}   # not in the registry yet
odd = lambda v: 2*round((v-1)/2)+1
def buildings():
    O = {o['name']: o for o in outlines()}; rows = []
    for id_, n, names, z, st, h, why in B:
        o = O.get(names[0]) if names else None
        if o: b, w = block(o['cu'], o['cv']); rows.append([f'qing:forbidden_city/{id_}', n, zone_of(o), st, *b, *w, odd(o['u1']-o['u0']), odd(o['v1']-o['v0']), h, 'tidak' if id_ in INREG else 'ya', 'tidak ada', why])
        else: rows.append([f'qing:forbidden_city/{id_}', n, z, st, '', '', '', '', '', '', h, 'tidak' if id_ in INREG else 'ya', 'tidak ada', why])
    return rows
def quantities():
    """Order of magnitude only: outline area counts as roofed floor; the exact take-off must come from the voxel map of each blueprint."""
    g = owner(); O = outlines(); rows = []
    for i, (z, n, _) in enumerate(ZONES):
        mine = [o for o in O if zone_of(o) == z]; land = int((g == i).sum()); roof = sum(o['area'] for o in mine); inside = min(roof, land); pave = max(0, land-inside)
        rows.append([z, n, land, len(mine), round(roof), round(100*inside/land) if land else 0, round(pave/1000), round(roof*2.2/1000), round(roof*1.6/1000), round(roof*2.4/1000)])
    return rows
def compound():
    """Every outline that belongs to the Jingren Gong compound, the proposed prototype."""
    box = (705, 786, 337, 434); mine = [o for o in outlines() if o['u0'] >= box[0] and o['u1'] <= box[1] and o['v0'] >= box[2] and o['v1'] <= box[3] and o['name'] != '承干门']; return box, mine
def parts():
    """The compound in plain words, from south to north, with sizes in blocks taken from the outlines."""
    _, m = compound(); mid = 745; out = []
    for o in sorted(m, key=lambda o: (-o['cv'], o['cu'])):
        w, d = o['u1']-o['u0'], o['v1']-o['v0']; side = 'barat' if o['cu'] < mid-12 else 'timur' if o['cu'] > mid+12 else 'tengah'
        n = 'Gerbang selatan' if o['name'] == '景仁门' else 'Aula utama' if o['name'] == '景仁宫' else 'Tembok keliling' if min(w, d) < 4 else 'Teras depan aula utama' if side == 'tengah' and o['cv'] > 397 else 'Aula belakang' if side == 'tengah' else 'Sayap halaman depan' if o['cv'] > 400 and d > 15 else 'Sayap halaman belakang' if 358 < o['cv'] < 382 and d > 15 else 'Kamar samping aula belakang' if o['cv'] < 358 else 'Kamar samping'
        out.append([n, side, odd(w), odd(d), round(o['u0']-705), round(o['v0']-339), round(o['area'])])
    return out
def npcs():
    """Where the 112 Stage 02 characters belong in the palace, by role. A design assignment, not a historical claim."""
    root = S3.parents[1]; rows = []
    for p in sorted(root.glob('CHARACTER_PRODUCTION/CHARACTERS/*/*/metadata.json')):
        d = json.loads(p.read_text(encoding='utf-8')); c, r, i = d['category'], d['role'], d['character_id']
        if c == 'IMPERIAL_FAMILY': g, z = 'Penghuni', {'Kaisar': 'FC-07 FC-05 FC-04', 'Selir kaisar': 'FC-08 FC-07', 'Putra kaisar': 'FC-11 FC-08', 'Putri kaisar': 'FC-08 FC-07'}[r]
        elif c == 'PALACE_ADMINISTRATION': g, z = 'Pegawai istana', 'semua zona'
        elif c == 'GRAND_COUNCIL': g, z = 'Pejabat yang bekerja di istana', 'FC-05 FC-07 FC-03'
        elif i in ('GEN-MIL-03', 'GEN-MIL-10', 'GEN-MIL-15', 'GEN-MIL-16', 'GEN-MIL-17'): g, z = 'Penjaga istana', 'FC-01 FC-02 FC-05'
        elif c == 'GOVERNMENT_OFFICIALS' and not any(k in r for k in ('Gubernur', 'provinsi')): g, z = 'Pejabat pusat, datang untuk audiensi', 'FC-03 FC-04'
        elif c == 'GOVERNMENT_OFFICIALS': g, z = 'Pejabat daerah, hanya upacara', 'FC-03'
        elif i in ('GEN-OTH-04', 'GEN-OTH-07', 'GEN-OTH-08', 'GEN-OTH-11', 'GEN-OTH-12', 'GEN-OTH-13'): g, z = 'Layanan istana', 'FC-11 FC-12'
        else: g, z = 'Di luar Forbidden City', ''
        rows.append([i, d['display_name'], r, g, z, d['historical_status']])
    return rows
COL = ['#f3dede', '#f7e7cf', '#fbf3cf', '#fde2b8', '#f5d0c5', '#d5ecd0', '#d9e4f7', '#cfe0f5', '#e6daf3', '#ddeceb', '#ece9e0', '#e3e6ea']
def draw(P):
    k = .5; X, Y = lambda u: 60+u*k, lambda v: 96+v*k; t = []; T = lambda a, b, s, z=12, c='#1d1d1d', an='start', w='': t.append(f'<text x="{a:.1f}" y="{b:.1f}" font-size="{z}" fill="{c}" text-anchor="{an}"{" font-weight=%s700%s" % (chr(34), chr(34)) if w else ""}>{s}</text>'); R = lambda a, b, c, d, f, s='none', w=1: t.append(f'<rect x="{a:.1f}" y="{b:.1f}" width="{c:.1f}" height="{d:.1f}" fill="{f}" stroke="{s}" stroke-width="{w}"/>')
    R(X(-20-80), Y(-100), 1401*k, 1751*k, '#cfe2ee'); R(X(-20), Y(-20), 1241*k, 1591*k, '#f7f5ee')
    for i, (_, _, B) in enumerate(ZONES[1:], 1): [R(X(a), Y(c), (b-a)*k, (d-c)*k, COL[i], '#ffffff', 1.5) for a, b, c, d in B]
    for o in outlines(): t.append(f'<path d="M{" ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in o["poly"])}Z" fill="#8a4b3c" fill-opacity=".62"/>')
    R(X(4), Y(4), 1193*k, 1543*k, 'none', '#7a1f16', 5); a, b, c, d = compound()[0]; R(X(a)-2, Y(c)-2, (b-a)*k+4, (d-c)*k+4, 'none', '#0b57c9', 3.5)
    spot = {'FC-01': (600, -8), 'FC-02': (600, 1460), 'FC-03': (600, 1190), 'FC-04': (460, 780), 'FC-05': (600, 480), 'FC-06': (600, 175), 'FC-07': (385, 420), 'FC-08': (880, 90), 'FC-09': (1155, 640), 'FC-10': (75, 400), 'FC-11': (1010, 1300), 'FC-12': (110, 1000)}
    for z, (u, v) in spot.items(): R(X(u)-24, Y(v)-11, 48, 21, '#fff', '#1d1d1d', 1.2); T(X(u), Y(v)+4.5, z, 12.5, an='middle', w=1)
    q = {r[0]: r for r in quantities()}; p = 750; T(p, 100, 'Zona konstruksi', 15.5, w=1); st = {}; [st.setdefault(r[2], {}).__setitem__(r[3], st.get(r[2], {}).get(r[3], 0)+1) for r in buildings()]
    for i, (z, n, _) in enumerate(ZONES): y = 126+i*42; R(p, y-13, 26, 19, COL[i], '#555'); T(p+36, y, f'{z}  {n}', 13, w=1); s = st.get(z, {}); T(p+36, y+17, f'{q[z][3]} garis bangunan; bisa digambar {s.get(BLUE, 0)}, perlu keputusan {s.get(DECIDE, 0)}', 12, '#5a5a5a')
    y = 650; R(p, y-14, 26, 19, '#fff', '#0b57c9', 3.5); T(p+36, y, 'Prototipe yang disarankan: Jingren Gong, 79 × 95', 13, w=1); R(p, y+18, 26, 19, '#cfe2ee', '#555'); T(p+36, y+32, 'Moat Tongzihe, lebar kerja 80', 13)
    for i, s in enumerate(('Garis bangunan: keadaan masa kini pada skala istana.', 'Bukan denah 1790 dan bukan gambar siap bangun.', 'Kerangka istana, utara di atas. Di dunia, seluruhnya', 'miring 2,2° ke barat menurut ADR-005.')): T(p, y+72+i*20, s, 12.5, '#a3271f' if i < 2 else '#5a5a5a')
    (P/'CONSTRUCTION-ZONES.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1170 1010" width="1170" height="1010" font-family="Segoe UI, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/><text x="40" y="30" font-size="20" font-weight="700">Forbidden City: 12 zona konstruksi</text>'+''.join(t)+'</svg>\n', encoding='utf-8', newline='\n')
def write(P, f, h, r):
    with open(P/f, 'w', encoding='utf-8-sig', newline='') as p: q = csv.writer(p); q.writerow(h); q.writerows(r)
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); P = Path(sys.argv[sys.argv.index('--out')+1]); b = buildings(); q = quantities()
    write(P, 'BUILDING_STATUS.csv', ['id', 'name', 'zone', 'status', 'local_x', 'local_z', 'world_x', 'world_z', 'outline_x', 'outline_z', 'height', 'in_registry', 'blueprint', 'missing'], b)
    write(P, 'CONSTRUCTION_ZONES.csv', ['zone', 'name', 'land_blocks2', 'outlines', 'roofed_blocks2', 'roofed_pct', 'paving_thousand_blocks', 'roof_thousand_blocks', 'timber_thousand_blocks', 'platform_thousand_blocks'], q)
    c = parts(); n = npcs(); write(P, 'PROTOTYPE_PARTS.csv', ['part', 'side', 'size_x', 'size_z', 'offset_x', 'offset_z', 'outline_blocks2'], c); write(P, 'NPC_PLACEMENT.csv', ['id', 'name', 'role', 'group', 'zones', 'historical_status'], n); draw(P); import collections; print(*c, sep='\n'); print(collections.Counter(r[3] for r in n), len(n), 'atap prototipe', sum(r[6] for r in c if r[0] not in ('Tembok keliling', 'Teras depan aula utama')))
    import collections; print(collections.Counter(r[3] for r in b), len(b), 'belum di registri', sum(r[11] == 'tidak' for r in b)); print(*q, sep='\n'); print(sum(r[2] for r in q), 1201*1551, 'sel tanpa zona', int((owner() < 0).sum()), 'garis di luar', [o['name'] for o in outlines() if zone_of(o) in ('', None)]); box, m = compound(); print(len(m))
