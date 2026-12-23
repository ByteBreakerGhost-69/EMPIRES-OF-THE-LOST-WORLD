#!/usr/bin/env python3
"""Draws two schematic top-down sheets for provisional candidate C from data. Usage: candidate_c_blueprint.py OUTPUT_FOLDER"""
import json, sys
from pathlib import Path
import candidate_c_audit as c
e, m, C, BAND, BERM = c.e, c.m, c.C, c.BAND, c.BERM
D = json.loads((Path(__file__).parent/'PALACE_BUILDING_OUTLINES.json').read_text(encoding='utf-8'))
NAMES = [('午门', 'Wumen'), ('太和门', 'Taihemen'), ('太和殿', 'Taihe Dian'), ('中和殿', 'Zhonghe Dian'), ('保和殿', 'Baohe Dian'), ('乾清门', 'Qianqingmen'), ('乾清宫', 'Qianqing Gong'), ('交泰殿', 'Jiaotai Dian'), ('坤宁宫', 'Kunning Gong'), ('钦安殿', "Qin'an Dian"), ('神武门', 'Shenwumen'), ('东华门', 'Donghuamen'), ('西华门', 'Xihuamen'), ('体仁阁', 'Tiren Ge'), ('弘义阁', 'Hongyi Ge'), ('文华殿', 'Wenhua Dian'), ('文渊阁', 'Wenyuan Ge'), ('武英殿', 'Wuying Dian'), ('养心殿', 'Yangxin Dian'), ('慈宁宫', 'Cining Gong'), ('寿康宫', 'Shoukang Gong'), ('雨花阁', 'Yuhua Ge'), ('奉先殿', 'Fengxian Dian'), ('皇极殿', 'Huangji Dian'), ('宁寿宫', 'Ningshou Gong'), ('养性殿', 'Yangxing Dian'), ('乐寿堂', 'Leshou Tang'), ('畅音阁', 'Changyin Ge'), ('符望阁', 'Fuwang Ge'), ('倦勤斋', 'Juanqinzhai'), ('景仁宫', 'Jingren Gong'), ('承乾宫', 'Chengqian Gong'), ('钟粹宫', 'Zhongcui Gong'), ('景阳宫', 'Jingyang Gong'), ('永和宫', 'Yonghe Gong'), ('延禧宫', 'Yanxi Gong'), ('永寿宫', 'Yongshou Gong'), ('翊坤宫', 'Yikun Gong'), ('储秀宫', 'Chuxiu Gong'), ('咸福宫', 'Xianfu Gong'), ('长春宫', 'Changchun Gong'), ('太极殿', 'Qixiang Gong (kini Taiji Dian)')]
class Sheet:
    def __init__(s, x0, z0, x1, z1, f, side, title, sub): s.x0, s.z0, s.x1, s.z1, s.f, s.o = x0, z0, x1, z1, f, []; s.W, s.H = (x1-x0)*f+60+side, (z1-z0)*f+130; s.title, s.sub = title, sub
    def P(s, x, z): return 50+(x-s.x0)*s.f, 80+(z-s.z0)*s.f
    def poly(s, ps, fill='none', stroke='#333', w=1, dash='', op=1): s.o.append('<polygon clip-path="url(#w)" points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s"%s/>' % (' '.join('%.1f,%.1f' % s.P(*p) for p in ps), fill, op, stroke, w, f' stroke-dasharray="{dash}"' if dash else ''))
    def line(s, ps, stroke, w=1, dash=''): s.o.append('<polyline clip-path="url(#w)" points="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (' '.join('%.1f,%.1f' % s.P(*p) for p in ps), stroke, w, f' stroke-dasharray="{dash}"' if dash else ''))
    def text(s, x, z, t, size=11, col='#222', an='middle', bold=False): px, py = s.P(x, z); s.raw(px, py, t, size, col, an, bold)
    def raw(s, px, py, t, size=11, col='#222', an='start', bold=False): s.o.append(f'<text x="{px:.1f}" y="{py:.1f}" font-size="{size}" fill="{col}" text-anchor="{an}"{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{t}</text>')
    def box(s, b, **k): b = (max(b[0], s.x0), min(b[1], s.x1), max(b[2], s.z0), min(b[3], s.z1)); b[0] < b[1] and b[2] < b[3] and s.poly([(b[0], b[2]), (b[1], b[2]), (b[1], b[3]), (b[0], b[3])], **k)
    def grid(s, step):
        for x in range(-(-s.x0//step)*step, s.x1+1, step): s.line([(x, s.z0), (x, s.z1)], '#d9d4c8', .6); s.text(x, s.z0-14/s.f, str(x), 9, '#777')
        for z in range(-(-s.z0//step)*step, s.z1+1, step): s.line([(s.x0, z), (s.x1, z)], '#d9d4c8', .6); s.text(s.x0-6/s.f, z+3/s.f, str(z), 9, '#777', 'end')
    def save(s, path):
        head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.W:.0f} {s.H:.0f}" width="{s.W:.0f}" height="{s.H:.0f}" font-family="sans-serif"><rect width="100%" height="100%" fill="#fff"/><defs><clipPath id="w"><rect x="50" y="80" width="{(s.x1-s.x0)*s.f:.1f}" height="{(s.z1-s.z0)*s.f:.1f}"/></clipPath></defs><text x="50" y="28" font-size="19" font-weight="bold" fill="#222">{s.title}</text><text x="50" y="48" font-size="12" fill="#555">{s.sub}</text>'
        Path(path).write_text(head+''.join(s.o)+'</svg>\n', encoding='utf-8', newline='\n')
def uv(p): return e.place(C, *p)
def palace(s, buildings=True):
    outer, inner = e.ring(C, BAND), e.ring(C, BERM); s.poly(outer, '#a9cbdc', '#4b7f98', 1); s.poly(inner, '#e9e2cf', '#4b7f98', 1); s.poly([uv(p) for p in ((440, 1540), (760, 1540), (760, 1660), (440, 1660))], '#e9e2cf', 'none', 0)
    s.poly(e.ring(C), '#f6efdf', '#8f3b2a', 5 if buildings else 3)
    for u, v in ((0, 0), (1200, 0), (1200, 1550), (0, 1550)): s.poly(m.rect(C, u, v, 26, 26), '#6e3a2c', '#3a1d15', 1)
    if not buildings: s.poly(m.rect(C, *m.WUMEN), '#a5442f', '#5c2117', 1); return
    s.poly([uv(p) for p in D['inner_golden_water']], '#6fb0cc', '#39748f', .8); major = dict(NAMES)
    for o in D['outlines']: k = o['name'] in major; s.poly([uv(p) for p in o['uv']], '#c65a3f' if k else '#d9c7a6', '#5c2117' if k else '#a08c68', .8 if k else .4)
def north(s, x, y): s.o.append(f'<path d="M{x} {y+34} L{x} {y} M{x-6} {y+10} L{x} {y} L{x+6} {y+10}" stroke="#222" stroke-width="2" fill="none"/>'); s.raw(x, y-6, 'U', 13, '#222', 'middle', True)

def sheet1(path):
    s = Sheet(1600, 2110, 3160, 4000, .62, 330, 'Forbidden City: Kandidat C (PROVISIONAL), lembar 1', f'Pusat lokal ({C[0]}, {C[1]}) = dunia ({C[0]+e.OX}, −{-(C[1]+e.OZ)}) · 1.200 × 1.550 blok · poros 2,5° ke barat · angka tepi = koordinat lokal kota')
    s.grid(250); palace(s); s.line([(m.axis_x(C, 2120), 2120), (m.axis_x(C, 3995), 3995)], '#b8860b', 1.2, '8 5'); s.box(m.LEG[m.VAULT], fill='#7a2fa0', stroke='#7a2fa0', op=.2); big = {}
    for o in D['outlines']:
        a = [max(q[i] for q in o['uv'])-min(q[i] for q in o['uv']) for i in (0, 1)]
        if a[0]*a[1] > big.get(o['name'], (0,))[0]: big[o['name']] = (a[0]*a[1], [sum(max(q[i] for q in o['uv']) if j else min(q[i] for q in o['uv']) for j in (0, 1))/2 for i in (0, 1)])
    x0 = 50+(s.x1-s.x0)*s.f+24; s.raw(x0, 92, 'Bangunan utama', 13, '#222', bold=True); y = 112
    for i, (zh, name) in enumerate(NAMES, 1):
        if zh in big:
            px, py = s.P(*uv(big[zh][1])); s.o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="8" fill="#fff" stroke="#5c2117"/>'); s.raw(px, py+3.5, str(i), 9, '#5c2117', 'middle', True); s.raw(x0, y, f'{i}. {name} {zh}', 11)
        else: s.raw(x0, y, f'{i}. {name} {zh}: garis tidak ada di data', 11, '#b00')
        y += 17
    y += 12
    for fill, st, t in (('#c65a3f', '#5c2117', 'Bangunan utama'), ('#d9c7a6', '#a08c68', 'Bangunan lain (garis modern)'), ('#a9cbdc', '#4b7f98', 'Parit: jalur tanah 20 + air 80 blok'), ('#6fb0cc', '#39748f', 'Sungai Air Emas Dalam'), ('#d9c3e4', '#7a2fa0', 'Imperial Vault lama (tetap)')): s.o.append(f'<rect x="{x0}" y="{y-10}" width="16" height="11" fill="{fill}" stroke="{st}"/>'); s.raw(x0+23, y, t, 11); y += 18
    for t in ('Skema dari garis bangunan masa kini, bukan', 'denah 1790 dan bukan gambar siap bangun.', '© kontributor OpenStreetMap, ODbL 1.0'): y += 15; s.raw(x0, y, t, 10, '#666')
    north(s, x0+270, 95); s.save(path)

IMPERIAL, Z = c.IMPERIAL, c.ZONES
def sheet2(path):
    s = Sheet(1000, 1750, 4450, 5700, .27, 330, 'Kandidat C dan Imperial City (PROVISIONAL), lembar 2', 'Batas Imperial City dan zona adalah usulan kerja; situs lama tetap di koordinat kanonisnya'); s.grid(500); L = m.LEG
    s.poly(IMPERIAL, '#efe0bd', '#8a6a2a', 2.5, '', .55)
    for b, t in ((Z['Xiyuan lakes'], 'Danau Xiyuan'), (Z['Nanhai'], 'Nanhai')): s.box(b, fill='#a9cbdc', stroke='#4b7f98', op=.8); s.text((b[0]+b[1])/2, (b[2]+b[3])/2, t, 10, '#1f5068')
    s.box(Z['Jingshan'], fill='#a9c39a', stroke='#54764a', op=.9); s.text(2340, 2020, 'Jingshan (rendah)', 10, '#2f4d27')
    palace(s, False); s.text(2080, 3020, 'FORBIDDEN CITY', 13, '#5c2117', bold=True)
    for b, t in ((Z['Shejitan zone'], 'Zona Shejitan'), (Z['Taimiao zone'], 'Zona Taimiao')): s.box(b, fill='#e3cfa0', stroke='#8a6a2a', dash='4 3', op=.8); s.text((b[0]+b[1])/2, 4200, t, 10, '#5b431a')
    for k, b in L.items():
        if b[2] > 5600: continue
        col = {m.VAULT: '#7a2fa0', m.GARDEN: '#2f7d3b'}.get(k, '#777'); s.box(b, fill=col, stroke=col, w=1.4, dash='' if k in (m.VAULT, m.GARDEN) else '6 3', op=.2 if k in (m.VAULT, m.GARDEN) else .06)
        t = {m.VAULT: 'Vault lama', m.GARDEN: 'Taman Timur lama', 'great_imperial_history_hall': 'History Hall lama', 'legacy_forbidden_city': 'Forbidden City lama (kanonis)', 'district_military': 'Militer', 'district_admin': 'Administrasi'}[k]; s.text(max(1300, (b[0]+b[1])/2), (b[2]+b[3])/2+15, t, 10, col)
    for z, n in ((c.DUAN_Z, 'Duanmen'), (c.TIAN_Z, "Tian'anmen")): b = c.gate(z); s.box(b, fill='#a5442f', stroke='#5c2117'); s.text((b[0]+b[1])/2, (b[2]+b[3])/2+12, n, 9, '#fff', 'middle', True)
    s.line([(1650, 4500), (3120, 4500)], '#4b7f98', 3); s.text(3140, 4512, 'Sungai Air Emas Luar', 9, '#1f5068', 'start')
    x = m.axis_x(C, 5182); s.box((x-30, x+30, 5172, 5192), fill='#a5442f', stroke='#5c2117'); s.text(x+45, 5195, 'Daqingmen (PROPOSED)', 10, '#5c2117', 'start', True)
    x = m.axis_x(C, 5500); s.box((x-88, x+88, 5483, 5519), fill='#a5442f', stroke='#5c2117'); s.text(x+110, 5560, 'Zhengyangmen (PROPOSED)', 10, '#5c2117', 'start', True)
    s.line([(1000, 5501), (4449, 5501)], '#6b5836', 2, '10 4'); s.line([(1000, 4550), (4400, 4550)], '#6b5836', 1.2, '3 4'); s.line([(4449, 1750), (4449, 5501)], '#6b5836', 2)
    s.text(4380, 5480, 'Batas Inner City Z 5483: PROPOSED', 9, '#6b5836', 'end'); s.text(4380, 4535, 'Batas S1, Z 4550: usulan sebelumnya', 9, '#6b5836', 'end')
    s.line([(1000, 3405), (4450, 3405)], '#444', 3); s.text(3300, 3385, 'Tembok luar lama', 9, '#444', 'start'); s.line([(1000, 3465), (4440, 3465)], '#c98a00', 1.5, '5 3'); s.text(3300, 3510, 'Jalan lingkar utara lama', 9, '#8a5f00', 'start')
    s.line([(m.axis_x(C, 1760), 1760), (m.axis_x(C, 5690), 5690)], '#b8860b', 1.4, '9 5'); y0 = [uv((1200, 1339)), uv((0, 1334))]; s.line([y0[0], (3271, y0[0][1])], '#b8860b', 2.5); s.line([y0[1], (1325, y0[1][1])], '#b8860b', 2.5)
    lx = 50+(s.x1-s.x0)*s.f+20; y = 95; s.raw(lx, y, 'Konflik yang tersisa', 13, bold=True)
    for t in ('1. Tembok luar lama melewati istana', '2. Jalan lingkar utara lama melewati istana', '3. Forbidden City lama berada di poros,', '    antara Tian’anmen dan Zhengyangmen', '4. Vault di bawah alun-alun Wumen', '5. Tembok timur Imperial City terjepit', '    antara parit dan Taman Timur', '6. Batas Inner City Z 5483 masih PROPOSED', '7. Kompleks bawah tanah baru belum berukuran'): y += 19; s.raw(lx, y, t, 11)
    y += 34; s.raw(lx, y, 'Jarak upacara (Z 5483)', 13, bold=True)
    for t in (f'Wumen – Duanmen: {c.DUAN_Z-e.box(m.rect(C, *m.WUMEN))[3]:.0f} blok', 'Duanmen – Tian’anmen: 99 blok', 'Tian’anmen – Zhengyangmen: 1.003 blok'): y += 19; s.raw(lx, y, t, 11)
    for t in ('', 'Zona danau, Jingshan, Taimiao, dan Shejitan', 'hanya menunjukkan urutan dan ruang.', 'Bukan denah bersejarah atau gambar bangun.'): y += 15; s.raw(lx, y, t, 10, '#666')
    north(s, lx+275, 95); s.save(path)
if __name__ == '__main__':
    out = Path(sys.argv[1]); sheet1(out/'CANDIDATE-C-FORBIDDEN-CITY-TOPDOWN.svg'); sheet2(out/'CANDIDATE-C-IMPERIAL-CITY-CONTEXT.svg')
