#!/usr/bin/env python3
"""What the in-game survey looks at beyond the site of Jingren Gong: the whole Forbidden City out to the edge of its moat, and the lines of the plan for the pictures.
Usage: palace_survey_job.py --out FOLDER ; then mod-java/tools/survey_site.py WORLD --more FOLDER/job.json --overlay ../09_BLUEPRINTS/JINGREN_GONG/SITE_SURVEY/site_overlay.json --render 16"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent/'09_BLUEPRINTS/JINGREN_GONG/SITE_SURVEY')]
import terrain_plan as tp, site_survey as ss
r = ss.r; MOAT = tp.w.n.MOAT; AREA = [min(a for a, _ in MOAT.values())+tp.DX, min(MOAT)+tp.DZ, max(b for _, b in MOAT.values())+tp.DX, max(MOAT)+1+tp.DZ]          # outer edge of the moat, world blocks
VIEWS = [('20_palace_centre', (23878, 250, -1940, 23878, 64, -1967)), ('21_south_gate_and_moat', (24020, 170, -990, 23915, 64, -1175)), ('22_northwest_corner', (23190, 160, -2850, 23300, 64, -2720)), ('23_along_the_axis_from_the_south', (23906, 67, -1200, 23882, 65, -1800)), ('24_place_of_jingshan', (23841, 190, -2800, 23841, 64, -2925))]
def lines():
    at = lambda u, v: list(r.block(u, v)[1]); W, H = 1201, 1551
    wall = {tuple(at(u, v)) for t in range(3) for u in range(W) for v in (t, H-1-t)} | {tuple(at(u, v)) for t in range(3) for v in range(H) for u in (t, W-1-t)}; axis = {tuple(at(600, v)) for v in range(-120, 1680)}
    rows = sorted(MOAT); moat = {(x, z) for z in rows for a, b in [MOAT[z]] for x in (a, a+1, b-2, b-1)}
    for z, p in ((rows[0], None), (rows[-1], None)): moat |= {(x, z) for x in range(*MOAT[z])}
    for a, b in zip(rows, rows[1:]): (p, q), (s, t) = MOAT[a], MOAT[b]; moat |= {(x, a) for x in range(min(p, s), max(p, s)+1)} | {(x, a) for x in range(min(q, t)-1, max(q, t))}
    roof = set()
    for i in range(len(r.outlines())): c = ss.cells(i, 2); roof |= {(x+ss.o.WX, z+ss.o.WZ) for x, z in c if not all((x+a, z+b) in c for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))}
    hill = {(x+tp.DX, z+tp.DZ) for x, z in tp.HILL if not all((x+a, z+b) in tp.HILL for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))}
    own = lambda p: ss.o.WX <= p[0] < ss.o.WX+79 and ss.o.WZ <= p[1] < ss.o.WZ+95
    return dict(wall=sorted(wall), axis=sorted(axis-roof), moat=sorted((x+tp.DX, z+tp.DZ) for x, z in moat), roof=sorted(p for p in roof if not own(p)), hill=sorted(hill))
def job(folder):
    g = tp.CONFIG['generator']; return dict(area=AREA, layers={q['block']: q['height'] for q in g['layers_bottom_to_top']}, lines=str(Path(folder).resolve()/'lines.json'), views=[dict(name=n, camera=list(c)) for n, c in VIEWS])
if __name__ == '__main__':
    P = Path(sys.argv[sys.argv.index('--out')+1]); P.mkdir(parents=True, exist_ok=True); L = lines(); (P/'lines.json').write_text(json.dumps(L, separators=(',', ':')), encoding='utf-8'); (P/'job.json').write_text(json.dumps(job(P)), encoding='utf-8'); print(AREA, {k: len(v) for k, v in L.items()})
