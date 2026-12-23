#!/usr/bin/env python3
"""ADR-007 reconciliation (PROPOSED): both Jingshan walls, their footing, drain layer and soil saturation again, with the levels of the new flood runs.
Soil and stone values are ASSUMPTIONS, 1 block = 1 m. This never verifies a structure: a pass means only that the assumed numbers meet the assumed targets. Usage: wall_reaudit.py [--out FOLDER]"""
import csv, math, sys
from pathlib import Path
import jingshan_hydrology as j
G = 9.81
# proposed targets: sliding, overturning, bearing, largest eccentricity as a share of the base
TARGET = {'normal': (1.5, 2.0, 3.0, 1/6), 'terganggu': (1.3, 1.5, 2.5, 1/4), 'ekstrem': (1.1, 1.3, 2.0, 1/3)}
# state: water behind the wall above Y 62 as a share of (height + 2), moat level, class
STATES = [('Drainase bekerja, moat Y 62,3', 0., 62.3, 'normal'), ('Drainase bekerja, moat Y 63', 0., 63., 'normal'), ('Setengah tersumbat, moat Y 62,3', .5, 62.3, 'terganggu'), ('Drainase bekerja, moat Y 64', 0., 64., 'terganggu'), ('Setengah tersumbat, moat Y 64', .5, 64., 'ekstrem'), ('Jenuh penuh, moat Y 62,3', 1., 62.3, 'ekstrem'), ('Jenuh penuh, moat surut cepat ke Y 62', 1., 62., 'ekstrem')]
def ka(phi, beta): c, r = math.cos(beta), math.radians(phi); s = math.sqrt(max(0, c*c-math.cos(r)**2)); return c*(c-s)/(c+s)
def check(h, stem, base, deep=1., phi=30, back_phi=None, pad=0., key=0., share=0., moat=62.3, q=5., mu=None):
    """Slab 2 thick with its underside at Y 63 - deep. All forces per block of wall about the toe. Water under the slab runs from the level behind to the moat side level.
    pad: thickness of a compacted gravel layer (35 degrees) under the slab; the soil below it is checked again with the load spread 1:2."""
    B = math.atan(.5); under = 63-deep; k = ka(back_phi or phi, B); mu = mu or .5; H = h+1+deep; top = under+H; wb = under+share*(top-under) if share else max(under, 63.); wb = max(wb, min(moat, top)); wf = max(under, min(moat, 64)); heel = base-stem; Hv = H+heel/2; hw = wb-under; dry = Hv-hw; g1, g2 = 19., 20.5; s1 = q+g1*dry; P = [(q*dry, hw+dry/2), (g1*dry*dry/2, hw+dry/3), (s1*hw, hw/2), ((g2-G)*hw*hw/2, hw/3)]; T = k*sum(p for p, _ in P); fw = wf-under
    Ho = T*math.cos(B)+G*(hw*hw-fw*fw)/2; V = T*math.sin(B); soil = H-2; ws = max(0, min(soil, hw-2)); W = [(23*stem*soil, stem/2), (23*base*2, base/2), (heel*(g1*(soil-ws)+g2*ws), stem+heel/2), (g1*heel*heel/4, stem+heel*2/3)]; U = G*(hw+fw)/2*base; N = sum(x for x, _ in W)+V-U; Mr = sum(x*a for x, a in W)+V*base; Mo = k*math.cos(B)*sum(p*a for p, a in P)+G*(hw**3-fw**3)/6+G*fw*base*base/2+G*(hw-fw)*base*base/3; cover = min(deep, 1+deep-1); gp = (g1-G if wf > under else g1); kp = math.tan(math.pi/4+math.radians(phi)/2)**2; d = 1+key; passive = .5*.5*gp*kp*d*d if key else 0
    slide = (mu*N+passive)/Ho; turn = (Mr)/(Mo); x = (Mr-Mo)/N; e = base/2-x; B1 = base-2*abs(e); tilt = max(.01, 1-max(0, Ho-passive)/N); wet = min(max(wf, under), 63.)-under; over = 19*(deep-wet)+10.7*wet
    def cap(ph, width, load, z): f = math.radians(ph); Nq = math.exp(math.pi*math.tan(f))*math.tan(math.pi/4+f/2)**2; return ((over+10.7*z)*Nq*tilt**2+.5*10.7*width*2*(Nq+1)*math.tan(f)*tilt**3)/load
    bear = cap(35 if pad else phi, B1, N/B1, 0); bear = min(bear, cap(phi, B1+pad, N/(B1+pad)+10.7*pad, pad)) if pad else bear; return dict(slide=round(slide, 2), turn=round(turn, 2), bear=round(bear, 2), ecc=round(e/base, 3), press=round(N/B1), toe=round(N/base*(1+6*e/base)) if abs(e) <= base/6 else round(2*N/(3*x)), push=round(Ho), water=round(G*(hw*hw-fw*fw)/2))
mk = lambda bn, bs, **k: dict(utara=dict(h=7, stem=3, base=bn, **k), selatan=dict(h=5, stem=2, base=bs, **k))
DESIGNS = [('ADR-008 sekarang, 11 dan 9', mk(11, 9)), ('Usulan pertama, 15 dan 11', mk(15, 11)), ('15 dan 11, isian kerikil', mk(15, 11, back_phi=35)), ('15 dan 13, isian kerikil, bantalan 3', mk(15, 13, back_phi=35, pad=3))]
def ok(r, c): t = TARGET[c]; return r['slide'] >= t[0] and r['turn'] >= t[1] and r['bear'] >= t[2] and abs(r['ecc']) <= t[3]
def table(phi=30):
    out = []
    for nm, d in DESIGNS:
        for k, v in d.items():
            for s, share, moat, c in STATES: r = check(**v, phi=phi, share=share, moat=moat); out.append([nm, k, s, c, r['slide'], r['turn'], r['bear'], r['ecc'], r['press'], r['push'], r['water'], 'memenuhi' if ok(r, c) else 'TIDAK'])
    return out
def search(phi, side, back=35, pad=0):
    """Smallest slab that meets every target in every state."""
    h, stem = (7, 3) if side == 'utara' else (5, 2)
    for base in range(9, 31):
        if all(ok(check(h, stem, base, phi=phi, back_phi=back, pad=pad, share=s, moat=m), c) for _, s, m, c in STATES): return base
def drain_layer():
    """Water that the gravel layer and the weep holes must take, against what they can take, per block of wall."""
    r = []
    for k, d, catch in (('utara', 9, 22), ('selatan', 7, 27)):
        for lab, mm in (('hujan 200 mm/hari, tanpa lapisan kedap', 200), ('lapisan kedap menahan 90%', 20)): need = catch*mm/1000/86400*1000; layer = 1e-2*1*1*1000; pipe = .6*math.pi*.05**2*math.sqrt(2*G*.3)*1000/3; r.append([k, lab, round(need, 4), layer, round(pipe, 2), round(layer/need)])
    return r
def settle(E=30e3):
    """Settlement of a stiff strip under the mean pressure; E is an assumption (30 MPa loose to medium sand, 60 MPa compacted)."""
    return [[k, v['base'], check(**v)['press'], round(check(**v)['press']*v['base']*(1-.3**2)*1.0/E*1000), round(check(**v)['press']*v['base']*(1-.3**2)/60e3*1000)] for k, v in DESIGNS[-1][1].items()]
def main():
    for phi in (30, 28):
        print('phi', phi)
        for r in table(phi): print('  ', r[0][:22], r[1], r[2], r[4:8], r[11]) if r[11] == 'TIDAK' or r[0] == DESIGNS[-1][0] else None
    print('smallest slab', {(p, s, b, k): search(p, s, b, k) for p in (30, 28) for s in ('utara', 'selatan') for b in (None, 35) for k in (0, 2, 3, 4)}); print('drain layer', *drain_layer(), sep='\n  '); print('settlement mm', settle())
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()
