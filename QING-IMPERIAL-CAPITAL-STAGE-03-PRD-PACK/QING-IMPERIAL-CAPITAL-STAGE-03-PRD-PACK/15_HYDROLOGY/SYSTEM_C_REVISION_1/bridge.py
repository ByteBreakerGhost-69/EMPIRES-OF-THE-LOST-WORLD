#!/usr/bin/env python3
"""System C revision 1 (PROPOSED): the bridge that carries the road to Andingmen over W28. Checks position, slope, clear width, water under the deck and walking routes on a block grid.
The gate stands at X 3190 give or take 110 blocks, so every position of the road is tried. Nothing was tested in Minecraft."""
import collections, sys
import numpy as np
import revision as r
CORRIDOR = (3060, 3320); GATE, UNSURE = 3190, 110; Z0, WIDE = 1000, r.WIDE28; TOP = 64; DECK = 1; UNDER = TOP-DECK; BED = int(r.BED28); ROADS = {'jalan utama 41 + bahu 2 × 2': 45, 'jalan sekunder 25 + bahu 2 × 2': 29}; BODY = 5; STRIP = 5; LONG = 80
def positions(width):
    """Centres of the road, inside the uncertainty of the gate, for which the whole deck stays between the two meadows."""
    ok = [x for x in range(GATE-UNSURE, GATE+UNSURE+1) if x-width//2 >= CORRIDOR[0] and x+width//2+1 <= CORRIDOR[1]]; return min(ok), max(ok), len(ok), 2*UNSURE+1
def grid(centre, width, bridge=True):
    """Free ground of the corridor around W28: the channel is open water or a drop, the deck is flush with the road, parapets of one block stand on both edges of the deck above the channel only."""
    a, b = Z0-WIDE//2, Z0+WIDE//2+1; free = set()
    for x in range(*CORRIDOR):
        for z in range(Z0-LONG, Z0+LONG+1):
            on = abs(x-centre) <= width//2
            if a <= z < b and not (bridge and on and abs(x-centre) < width//2): continue
            free.add((x, z))
    return free
def walk(free, body, start, goal):
    """Can a body of body × body blocks get from start to goal? Body = 5 is the narrowest main route allowed for NPCs."""
    G = np.zeros((CORRIDOR[1]-CORRIDOR[0]+1, 2*LONG+2), int); G[[x-CORRIDOR[0]+1 for x, _ in free], [z-Z0+LONG+1 for _, z in free]] = 1; P = G.cumsum(0).cumsum(1); full = P[body:, body:]-P[:-body, body:]-P[body:, :-body]+P[:-body, :-body] == body*body; ok = {(int(a)+CORRIDOR[0], int(b)+Z0-LONG) for a, b in zip(*np.nonzero(full))}; q = collections.deque(p for p in ok if start(p)); seen = set(q)
    while q:
        x, z = q.popleft()
        if goal((x, z)): return True
        for n in ((x+1, z), (x-1, z), (x, z+1), (x, z-1)):
            if n in ok and n not in seen: seen.add(n); q.append(n)
    return False
def routes(centre, width):
    F = grid(centre, width); no = grid(centre, width, False); north, south = (lambda p: p[1] == Z0-LONG), (lambda p: p[1] > Z0+WIDE); side = width-2
    return dict(utara_selatan_lebar_penuh=walk(F, side, north, south), utara_selatan_npc=walk(F, BODY, north, south), tanpa_jembatan=walk(no, BODY, north, south), jalur_rawat_utara=walk({p for p in F if Z0-WIDE//2-STRIP <= p[1] < Z0-WIDE//2}, STRIP, lambda p: p[0] == CORRIDOR[0], lambda p: p[0] == CORRIDOR[1]-STRIP), jalur_rawat_selatan=walk({p for p in F if Z0+WIDE//2 < p[1] <= Z0+WIDE//2+STRIP}, STRIP, lambda p: p[0] == CORRIDOR[0], lambda p: p[0] == CORRIDOR[1]-STRIP))
def facts(level): return dict(deck_top=TOP, underside=UNDER, bed=BED, span=WIDE, slope=0, dry_clearance=UNDER-BED, water_clearance=round(UNDER-level, 2))
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for k, wd in ROADS.items(): p = positions(wd); print(k, p, [routes(x, wd) for x in (p[0], GATE, p[1])])
    print(facts(62.34))
