"""Does the grid-aligned compound fit at its candidate place in the capital? Compares it with the mapped neighbours, which follow the 2.2 degree axis. Reads project data only."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
import jingren_outputs as o
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'16_FORBIDDEN_CITY_READINESS'))
import readiness as r
def neighbours():
    """(name, blocks shared with the compound x 0..78, z 8..94, blocks shared with the lane z 3..7) for every outline near it."""
    _, own = r.compound(); keep = {id(q) for q in own}; own = {tuple(map(tuple, q['poly'])) for q in own}; out = []
    for q in r.outlines():
        if tuple(map(tuple, q['poly'])) in own or q['name'] == '景仁门' or not (660 < q['cu'] < 830 and 290 < q['cv'] < 480): continue
        s = 4; u0, v0 = q['u0']-1, q['v0']-1; im = Image.new('1', (int((q['u1']-u0+2)*s), int((q['v1']-v0+2)*s))); ImageDraw.Draw(im).polygon([((a-u0)*s, (b-v0)*s) for a, b in q['poly']], fill=1); px = im.load(); hit = set()
        for i in range(im.width):
            for j in range(im.height):
                if px[i, j]: (x, z), _ = r.block(u0+(i+.5)/s, v0+(j+.5)/s); hit.add((x-o.LX, z-o.LZ))
        a = sum(0 <= x < 79 and 8 <= z < 95 for x, z in hit); b = sum(0 <= x < 79 and 3 <= z < 8 for x, z in hit); c = sum(0 <= x < 79 and 0 <= z < 3 for x, z in hit)
        if a or b or c: out.append((q['name'] or 'tanpa nama', a, b, c, round(q['cu'], 1), round(q['cv'], 1)))
    return out
ROOFS = dict(main=(17, 38, 62, 59), rear=(19, 9, 60, 24), ear_B=(4, 9, 19, 18), ear_T=(60, 9, 75, 18), back_B=(3, 21, 17, 40), back_T=(62, 21, 76, 40), north_B=(3, 52, 12, 63), north_T=(67, 52, 76, 63), front_B=(3, 63, 17, 84), front_T=(62, 63, 76, 84), south_B=(3, 84, 12, 91), south_T=(67, 84, 76, 91), terrace=(25, 58, 54, 71), gate=(34, 88, 45, 95))
OUTLINES = dict(main=11, rear=14, ear_B=16, ear_T=15, back_B=13, back_T=12, north_B=7, north_T=8, front_B=5, front_T=4, south_B=3, south_T=2, terrace=6)       # place of each outline in readiness.compound(), sorted from south to north
def deviation():
    """Largest distance in blocks between a roof edge of the blueprint and the mapped outline."""
    _, own = r.compound(); q = sorted(own, key=lambda q: (-q['cv'], q['cu'])); d = {n: q[i] for n, i in OUTLINES.items()}; d['gate'] = next(e for e in r.outlines() if e['name'] == '景仁门')
    return {n: round(max(abs(a-b) for a, b in zip(ROOFS[n], (e['u0']-705.8, e['v0']-339.2, e['u1']-705.8, e['v1']-339.2))), 1) for n, e in d.items()}
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); print((o.LX, o.LZ), (o.WX, o.WZ)); print(deviation()); print(*neighbours(), sep='\n')
