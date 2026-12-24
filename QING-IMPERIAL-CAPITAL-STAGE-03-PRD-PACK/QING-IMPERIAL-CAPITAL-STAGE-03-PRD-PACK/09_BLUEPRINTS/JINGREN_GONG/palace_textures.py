"""Original 16 x 16 textures of the palace blocks, drawn by formula. The characters on the name boards are glyphs of GNU Unifont 15.1.05 (SIL Open Font License 1.1)."""
from PIL import Image
GLYPH = dict(zan='28503E7C4890FEFE1528264A44861FF010101FF010101FF010101FF008201010', de='104010402FFE404097FC14A424A467FCA0002FFE204020242522250A290820F8', gong='020001007FFE400280041FF0101010101FF0020004003FF8200820083FF82008', wei='7C7C44447C7C44447C7C42044FC444445FF448244FE441044FE451045FF44108', jing='1FF010101FF010101FF00100FFFE00001FF0101010101FF00100210845040200', ren='08000800080013FC1000300030005000900010001000100017FE100010001000', men='00003E7C224422443E7C224422443E7C20042004200420042004200420142008', fu='400023FE2000F9FC1104110421FC30006BFEAA22222223FE2222222223FE2202')
C = dict(red=(150, 34, 28), dred=(104, 22, 20), wood=(92, 44, 30), dwood=(60, 28, 20), gold=(232, 180, 58), dgold=(170, 116, 30), lgold=(255, 226, 120), green=(34, 122, 92), dgreen=(20, 78, 66), blue=(36, 74, 160), dblue=(22, 44, 104), sky=(92, 160, 210), white=(240, 236, 224), paper=(236, 226, 196), ink=(34, 32, 36), grey=(120, 122, 126), marble=(226, 224, 216), dmarble=(186, 186, 180), jade=(120, 176, 140), pink=(236, 150, 170), bronze=(112, 92, 52), dbronze=(74, 62, 40), clay=(150, 104, 74), dclay=(110, 74, 54), straw=(206, 174, 104), dstraw=(160, 126, 66), silk=(226, 176, 44), water=(60, 110, 190), coal=(48, 40, 40), fire=(250, 140, 40), leaf=(70, 122, 52), floor=(74, 78, 82), dfloor=(52, 56, 62), brown=(120, 80, 44), purple=(110, 60, 130))
def nz(x, y, k=5): return ((x*31+y*17+x*y*7+(x ^ y)*3) % (2*k+1))-k
def mk(f, k=4):
    im = Image.new('RGBA', (16, 16))
    for y in range(16):
        for x in range(16):
            c = f(x, y)
            if c is None: im.putpixel((x, y), (0, 0, 0, 0)); continue
            c = C[c] if isinstance(c, str) else c; n = nz(x, y, k) if k else 0; im.putpixel((x, y), tuple(max(0, min(255, v+n)) for v in c)+(255,))
    return im
mix = lambda a, b, t: tuple(round(C.get(a, a)[i]*(1-t)+C.get(b, b)[i]*t) if isinstance(a, str) else round(a[i]*(1-t)+b[i]*t) for i in range(3))
def M(a, b, t): a, b = (C[q] if isinstance(q, str) else q for q in (a, b)); return tuple(round(a[i]*(1-t)+b[i]*t) for i in range(3))
def art(rows, key, k=3):
    """Texture from 16 rows of letters."""
    return mk(lambda x, y: key[rows[y][x]], k)
def border(x, y, n=0): return min(x, y, 15-x, 15-y) == n
def disc(x, y, cx, cy, r): return (x-cx)**2+(y-cy)**2 <= r*r
grain = lambda a, b: (lambda x, y: M(a, b, .7 if (y*5+x//5*3) % 7 == 0 else .35 if (y+x//7) % 4 == 0 else 0))
def glyph(name, fg, bg, x, y): row = int(GLYPH[name][y*4:y*4+4], 16); return fg if row >> (15-x) & 1 else bg
DR = ['................', '.....gg.........', '....gyyg...gg...', '...gyrgyg.gyg...', '...gyyygggyg....', '....ggyyyyg..g..', '..g...ggyyg.gg..', '..gg....gyygyg..', '...gyg..gyyyg...', '....gyygyyyg....', '..g..gyyyyg..g..', '..gg..gyyg..gg..', '...gygyyg.gyg...', '....gyyggyyg....', '.....gg..gg.....', '................']
def dragon(bg): return art(DR, {'.': bg, 'g': 'dgold', 'y': 'lgold', 'r': 'red'})
def frame(inner, edge='gold', n=1): return lambda x, y: edge if min(x, y, 15-x, 15-y) < n else inner(x, y)
def textures():
    T = {}
    lat = lambda x, y: ('dred' if (x+y) % 3 == 0 else 'red') if x in (0, 15) or y in (0, 15) else 'gold' if (x, y) in ((5, 5), (10, 5), (5, 10), (10, 10)) else 'red' if x in (5, 10) or y in (5, 10) or (x in (7, 8) and y in (2, 13)) or (y in (7, 8) and x in (2, 13)) else 'paper'
    T['lattice'] = mk(lat, 3); T['lacquer'] = mk(lambda x, y: M('red', 'dred', .25 if x % 5 == 0 else 0), 4)
    T['skirt'] = mk(lambda x, y: 'dred' if border(x, y) else 'gold' if border(x, y, 2) else ('gold' if abs(x-7.5)+abs(y-7.5) in (4, 3) or disc(x, y, 7.5, 7.5, 1.3) else 'red'), 3)
    T['studs'] = mk(lambda x, y: next((('lgold' if disc(x, y, cx-.5, cy-.5, .8) else 'gold' if disc(x, y, cx, cy, 1.5) else 'dgold') for cx in (3, 11) for cy in (3, 11) if disc(x, y, cx, cy, 2.3)), M('red', 'dred', .3 if x in (0, 7, 15) else 0)), 3)
    T['panel'] = mk(lambda x, y: 'dred' if border(x, y) else 'gold' if border(x, y, 1) and (x in (1, 14)) != (y in (1, 14)) and (3 <= x <= 12 or 3 <= y <= 12) else M('red', 'dred', .35) if border(x, y, 2) else 'red', 3)
    T['column'] = mk(lambda x, y: M('red', 'dred', .55 if x in (0, 15) else .25 if x in (1, 14, 2) else 0) if x not in (5, 6) else M('red', 'white', .12), 3)
    T['column_ring'] = mk(lambda x, y: 'gold' if y in (2, 13) else ('green' if (x//2+y//2) % 3 == 0 else 'blue' if (x//2+y//2) % 3 == 1 else 'dgold') if 3 < y < 12 else 'red', 3)
    T['beam_field'] = mk(lambda x, y: 'gold' if y in (1, 14) else 'dblue' if y in (0, 15) else ('lgold' if DR[y][x] == 'y' else 'gold' if DR[y][x] == 'g' else 'green'), 3)
    T['beam_end'] = mk(lambda x, y: 'gold' if y in (1, 14) else 'dblue' if y in (0, 15) else (lambda q: 'white' if q == 0 else 'blue' if q < 4 else 'gold' if q == 4 else 'green')((x+abs(y-7)) % 8), 3)
    T['beam_center'] = mk(lambda x, y: 'gold' if y in (1, 14) or x in (0, 15) else 'dblue' if y in (0, 15) else ('lgold' if DR[y][x] == 'y' else 'gold' if DR[y][x] == 'g' else 'blue'), 3)
    whirl = lambda x, y: 'white' if y in (1, 14) else 'dgreen' if y in (0, 15) else (lambda r: 'dblue' if r < 1.3 else 'white' if r < 2 else 'blue' if r < 3.6 else 'white' if r < 4.4 else 'green' if r < 6 else 'dgreen')(((x % 16-7.5)**2+(y-7.5)**2)**.5)
    T['beam_whirl'] = mk(whirl, 3); T['beam_whirl_end'] = mk(lambda x, y: 'white' if y in (1, 14) else 'dgreen' if y in (0, 15) else (lambda q: 'white' if q == 0 else 'blue' if q < 3 else 'green')((x+abs(y-7)) % 6), 3); T['beam_under'] = mk(lambda x, y: 'dblue' if x in (0, 15) or y in (0, 15) else 'gold' if (x*3+y*5) % 13 == 0 else 'dgreen', 3)
    T['bracket_green'] = mk(lambda x, y: 'white' if border(x, y) and (x+y) % 2 == 0 else 'green', 4); T['bracket_blue'] = mk(lambda x, y: 'white' if border(x, y) and (x+y) % 2 == 0 else 'blue', 4)
    T['rafter'] = mk(grain('green', 'dgreen'), 4); T['rafter_end'] = mk(lambda x, y: 'lgold' if disc(x % 4, y % 4, 1.5, 1.5, 1.1) else 'dblue', 2); T['roof_board'] = mk(grain('red', 'dred'), 4)
    T['coffer'] = mk(lambda x, y: 'dred' if border(x, y) else 'gold' if border(x, y, 1) else 'green' if border(x, y, 2) or (x in (3, 12) and y in (3, 12)) else ('lgold' if DR[y][x] == 'y' else 'gold' if DR[y][x] == 'g' else 'dblue') if disc(x, y, 7.5, 7.5, 5.4) else 'gold' if disc(x, y, 7.5, 7.5, 6.2) else 'jade', 3)
    T['floor_tile'] = mk(lambda x, y: 'dfloor' if x == 0 or y == 0 else M('floor', 'white', .10) if x == 1 or y == 1 else M('floor', 'white', .05 if (x*y) % 7 == 0 else 0), 3)
    T['marble'] = mk(lambda x, y: M('marble', 'dmarble', .6 if (x*2+y*3+(x*y) % 5) % 19 == 0 else 0), 4)
    T['relief'] = mk(lambda x, y: 'dmarble' if border(x, y) else M('marble', 'white', .5) if border(x, y, 1) else M('marble', 'grey', .45) if DR[y][x] == 'g' else 'white' if DR[y][x] == 'y' else 'marble', 3)
    T['relief_edge'] = mk(lambda x, y: 'dmarble' if border(x, y) else M('marble', 'grey', .4) if (x+y) % 8 in (0, 1) and (x-y) % 8 < 5 else 'marble', 3)
    for g in ('jing', 'ren', 'gong', 'men'): T['board_'+g] = mk(lambda x, y, g=g: glyph(g, 'lgold', 'dblue', x, y), 2)
    for g in ('zan', 'de', 'gong', 'wei'): T['tablet_'+g] = mk(lambda x, y, g=g: glyph(g, 'lgold', 'ink', x, y), 2)
    T['fu'] = mk(lambda x, y: glyph('fu', 'ink', 'red', x, y), 3)
    T['rosewood'] = mk(grain('wood', 'dwood'), 4); T['rosewood_carved'] = mk(lambda x, y: 'dwood' if border(x, y) or border(x, y, 3) else M('wood', 'white', .12) if (x+y) % 6 == 0 or (x-y) % 6 == 0 else 'wood', 4)
    T['gold'] = mk(lambda x, y: M('gold', 'dgold', .6 if (x+y) % 7 == 0 else 0) if x not in (3, 4) else 'lgold', 5); T['gold_carved'] = mk(lambda x, y: 'dgold' if border(x, y) else 'dgold' if DR[y][x] == '.' and (x*y) % 4 else 'lgold' if DR[y][x] == 'y' else 'gold', 4); T['gold_dragon'] = mk(lambda x, y: 'lgold' if border(x, y) else 'red' if DR[y][x] == '.' else 'lgold' if DR[y][x] == 'y' else 'gold', 3)
    sil = lambda a, b: (lambda x, y: b if disc(x % 8, y % 8, 3.5, 3.5, 1.6) and not disc(x % 8, y % 8, 3.5, 3.5, .8) or (x % 8 == 7 and y % 8 == 7) else M(a, b, .12 if (x+y) % 2 else 0))
    T['silk_yellow'] = mk(sil('silk', 'lgold'), 3); T['silk_red'] = mk(sil('red', 'gold'), 3); T['silk_blue'] = mk(sil('blue', 'sky'), 3); T['cotton'] = mk(lambda x, y: 'white' if x % 4 == 0 or y % 4 == 0 else 'blue', 3); T['cotton_white'] = mk(lambda x, y: M('white', 'grey', .12 if (x+y) % 5 == 0 else 0), 3)
    T['curtain'] = mk(lambda x, y: 'gold' if y > 13 else M('silk', 'dgold', .5 if x % 4 == 0 else .2 if x % 4 == 1 else 0), 3); T['fringe'] = mk(lambda x, y: 'red' if y < 5 else 'gold' if y < 7 else ('gold' if x % 2 else 'dgold'), 3)
    T['porcelain'] = mk(lambda x, y: 'blue' if y in (1, 14) or disc(x % 8, y, 3.5, 7.5, 1.4) or (abs(x % 8-3.5) + abs(y-7.5) == 4) else 'white', 3); T['cloisonne'] = mk(lambda x, y: 'gold' if y % 8 == 0 or (x+y//2) % 8 == 0 else 'red' if disc(x % 8, y % 8, 4, 4, 1.2) else 'sky' if (x+y) % 5 == 0 else M('blue', 'sky', .4), 3)
    T['bronze'] = mk(lambda x, y: M('bronze', 'dbronze', .6 if y % 6 == 0 else .2 if (x//2+y//2) % 3 == 0 else 0), 5); T['bronze_open'] = mk(lambda x, y: 'coal' if (x+y) % 4 == 0 and (x-y) % 4 == 0 else 'bronze', 5); T['iron'] = mk(lambda x, y: 'coal', 5)
    T['lantern_paper'] = mk(lambda x, y: 'gold' if border(x, y) else 'red' if (x in (3, 12) and 3 <= y <= 12) or (y in (3, 12) and 3 <= x <= 12) else (255, 236, 170) if not disc(x, y, 7.5, 7.5, 3) else (255, 250, 214), 3); T['tassel'] = mk(lambda x, y: 'red' if x % 2 else 'dred', 3)
    T['stone_lamp'] = mk(lambda x, y: 'dmarble' if x in (0, 1, 7, 8, 14, 15) or y in (0, 1, 14, 15) else (255, 214, 120), 3); T['candle'] = mk(lambda x, y: 'fire' if y < 3 else 'red' if y < 14 else 'gold', 2); T['coals'] = mk(lambda x, y: 'fire' if (x*7+y*5) % 6 == 0 else M('red', 'fire', .4) if (x+y*3) % 5 == 0 else 'coal', 5)
    # folding screen: clouds and sun above, sea and hills below, one picture over three panels
    hill = (9, 8, 7, 6, 6, 5, 4, 4, 3, 4, 5, 6, 7, 8, 8, 9, 9, 8, 6, 5, 4, 2, 1, 0, 0, 1, 2, 4, 5, 6, 8, 9, 9, 8, 7, 7, 6, 5, 5, 4, 5, 6, 6, 7, 8, 9, 9, 9)
    for i, n in enumerate(('left', 'middle', 'right')):
        T[f'screen_{n}_low'] = mk(lambda x, y, i=i: 'dgold' if y > 14 or (x == 0 and i == 0) or (x == 15 and i == 2) else ('white' if (x+y*2) % 7 == 0 else 'blue' if y > 11 else 'sky') if y > 9 else ('dgreen' if y-hill[i*16+x] < 2 else 'green') if y >= hill[i*16+x] else 'silk', 3)
        T[f'screen_{n}_up'] = mk(lambda x, y, i=i: 'dgold' if y < 1 or (x == 0 and i == 0) or (x == 15 and i == 2) else ('red' if disc(x, y, 7.5, 6, 3.2) else 'white' if (disc(x, y, 3, 11, 2.2) or disc(x, y, 12, 12, 2.4)) else 'silk') if i == 1 else ('white' if disc(x, y, 5, 5, 2.4) or disc(x, y, 8, 6, 2.2) or disc(x, y, 11, 11, 1.8) else 'gold' if (x*3+y) % 17 == 0 else 'silk'), 3)
    pic = lambda f: (lambda x, y: 'silk' if x in (0, 15) else M('silk', 'dgold', .5) if x in (1, 14) else f(x, y))
    T['landscape_up'] = mk(lambda x, y: 'dwood' if y == 0 else pic(lambda x, y: 'silk' if y < 3 else M('ink', 'paper', .25) if y > 6 and abs(x-9) < (y-6)*.8 else M('ink', 'paper', .6) if y > 9 and abs(x-5) < (y-9) else 'paper')(x, y), 3); T['landscape_low'] = mk(lambda x, y: 'dwood' if y == 15 else pic(lambda x, y: 'silk' if y > 12 else ('green' if (x*5+y*3) % 7 == 0 else M('ink', 'paper', .3+y*.08)) if y < 5+(x % 5 == 0) else 'sky' if y in (7, 9, 11) and (x+y) % 5 else 'red' if (x, y) in ((5, 8), (6, 8)) else 'paper')(x, y), 3)
    T['flowers_up'] = mk(lambda x, y: 'dwood' if y == 0 else pic(lambda x, y: 'silk' if y < 3 else 'pink' if (x, y) in ((5, 7), (6, 7), (5, 8), (6, 8), (10, 10), (11, 10), (10, 11), (11, 11), (8, 5), (9, 5), (8, 13), (9, 13)) else 'brown' if x-y//2 == 4 or (y == 10 and 7 < x < 10) else 'paper')(x, y), 3); T['flowers_low'] = mk(lambda x, y: 'dwood' if y == 15 else pic(lambda x, y: 'silk' if y > 12 else 'pink' if (x, y) in ((4, 3), (5, 3), (4, 4), (5, 4), (10, 6), (11, 6)) else 'brown' if 12-x == y or (x == 5 and 5 < y < 11) else 'jade' if disc(x, y, 6, 11, 2) else 'paper')(x, y), 3)
    T['robe_up'] = mk(lambda x, y: None if y < 2 or (y < 5 and x in (0, 15)) else 'blue' if x in (7, 8) and y < 6 else 'gold' if x in (0, 15) or y == 2 else 'lgold' if DR[(y+2) % 16][x] in 'gy' and 3 < x < 12 else 'silk', 3); T['robe_low'] = mk(lambda x, y: None if x in (0, 1, 14, 15) and y < 5 else ('white' if (x+y) % 4 == 0 else 'blue' if (x-y) % 4 else 'green') if y > 10 else 'gold' if y == 10 else 'silk', 3)
    T['books'] = mk(lambda x, y: 'dwood' if y in (0, 8) else 'white' if (x % 4 == 1 and y % 8 in (2, 5)) else M('blue', 'dblue', .5) if x % 4 == 0 else ('blue' if (x//4+y//8) % 3 else 'jade'), 4); T['wardrobe_up'] = mk(lambda x, y: 'dwood' if border(x, y) or x in (7, 8) else 'gold' if border(x, y, 2) and 2 < y < 13 else 'gold' if x in (6, 9) and 12 < y else ('lgold' if disc(x % 8, y, 4, 7.5, 1.2) else 'wood'), 3); T['wardrobe_low'] = mk(lambda x, y: 'dwood' if border(x, y) or x in (7, 8) or y == 12 else 'lgold' if x in (6, 9) and y < 4 else 'gold' if y in (3, 9) and 2 < x < 13 else 'wood', 3)
    T['chest_front'] = mk(lambda x, y: 'gold' if x in (0, 15) or y in (0, 15) else 'lgold' if disc(x, y, 7.5, 7, 2.2) else 'gold' if x in (4, 11) else 'dred', 3); T['dark_lacquer'] = mk(lambda x, y: 'gold' if (x in (0, 15)) != (y in (0, 15)) and (x+y) % 3 else 'dred', 4); T['drawers'] = mk(lambda x, y: 'dwood' if x % 4 == 0 or y % 4 == 0 else 'paper' if x % 4 == 2 and y % 4 == 1 else 'gold' if x % 4 == 2 and y % 4 == 3 else 'wood', 3)
    T['silk_rolls'] = mk(lambda x, y: (('red', 'silk', 'blue', 'jade', 'pink', 'purple')[(x//4+y//4*2) % 6] if disc(x % 4, y % 4, 1.5, 1.5, 1.6) else 'dwood') if not (x % 4 in (1, 2) and y % 4 in (1, 2) and (x+y) % 4 == 2) else 'white', 3); T['clock'] = mk(lambda x, y: 'gold' if border(x, y) or not disc(x, y, 7.5, 7.5, 6.3) else 'dgold' if not disc(x, y, 7.5, 7.5, 5.4) else 'ink' if (x == 7 and 3 < y < 9) or (y == 8 and 7 <= x < 11) or (x, y) in ((7, 2), (7, 13), (2, 7), (13, 7)) else 'white', 2)
    T['mirror'] = mk(lambda x, y: 'gold' if border(x, y) else M('sky', 'white', .75 if (x+y) % 9 < 2 else .45), 2); T['go_board'] = mk(lambda x, y: 'ink' if (x, y) in ((5, 5), (9, 7), (7, 9), (11, 11), (5, 9)) else 'white' if (x, y) in ((7, 5), (9, 9), (5, 7), (11, 5), (7, 11)) else 'dstraw' if x % 2 or y % 2 else 'straw', 2); T['guqin'] = mk(lambda x, y: 'white' if y in (4, 6, 8, 10) else 'gold' if x % 5 == 0 and y == 13 else 'dred', 3); T['paper_ink'] = mk(lambda x, y: 'ink' if 2 < y < 14 and x % 4 == 2 and (x*y) % 5 else 'white', 2); T['ink'] = mk(lambda x, y: 'ink', 5); T['jade'] = mk(lambda x, y: M('jade', 'white', .25 if (x+y) % 6 == 0 else 0), 4)
    T['food'] = mk(lambda x, y: ('leaf', 'fire', 'brown', 'white')[(x//2+y//2*3) % 4], 6); T['peach'] = mk(lambda x, y: M('pink', 'fire', .4 if y > 8 else .1), 5); T['greens'] = mk(lambda x, y: M('leaf', 'white', .4 if (x*3+y) % 7 == 0 else 0), 6); T['herbs'] = mk(lambda x, y: None if x % 5 == 4 or y > 13-(x//5) % 3*2 else 'dstraw' if y < 3 else ('leaf', 'brown', 'straw')[(x//5) % 3], 8)
    T['blossom'] = mk(lambda x, y: 'white' if (x*5+y*3) % 9 == 0 else 'pink', 6); T['leaf'] = mk(lambda x, y: M('leaf', 'dgreen', .5 if (x*3+y*7) % 5 == 0 else 0), 8); T['bark'] = mk(lambda x, y: 'brown' if x % 3 else 'dwood', 6)
    T['stove'] = mk(lambda x, y: ('fire' if y > 11 and (x+y) % 3 else 'coal') if 4 <= x <= 11 and y > 6 and not (y == 7 and x in (4, 11)) else 'dclay' if y % 5 == 0 or (x+y//5*4) % 8 == 0 else 'clay', 5); T['clay'] = mk(lambda x, y: 'dclay' if y % 5 == 0 or (x+y//5*4) % 8 == 0 else 'clay', 5); T['steamer'] = mk(lambda x, y: 'dstraw' if y % 5 == 0 else 'straw' if x % 2 else M('straw', 'dstraw', .4), 4); T['steamer_top'] = mk(lambda x, y: 'dstraw' if border(x, y, 1) or (x+y) % 3 == 0 else 'straw', 4)
    T['jar'] = mk(lambda x, y: M('brown', 'gold', .35) if y in (3, 4) else M('brown', 'coal', .35 if x % 5 == 0 else .1), 5); T['water'] = mk(lambda x, y: M('water', 'white', .35 if (x+y*2) % 9 == 0 else 0), 5); T['tub'] = mk(lambda x, y: 'gold' if y in (3, 12) else M('straw', 'brown', .7 if x % 4 == 0 else .35), 4); T['embroidery'] = mk(lambda x, y: 'wood' if border(x, y) else 'pink' if disc(x, y, 5, 6, 1.6) or disc(x, y, 10, 9, 1.8) else 'leaf' if x+y == 13 or (x, y) in ((7, 5), (8, 11)) else 'white', 2); T['wicker'] = mk(lambda x, y: 'dstraw' if (x//2+y//2) % 2 else 'straw', 5); T['rope'] = mk(lambda x, y: 'dstraw' if (x+y) % 3 == 0 else 'straw', 4); T['gong'] = mk(lambda x, y: 'lgold' if disc(x, y, 7.5, 7.5, 2) else 'gold' if disc(x, y, 7.5, 7.5, 5) else 'dgold', 4)
    T['wallpaper'] = mk(lambda x, y: M('paper', 'gold', .45) if disc(x % 8, y % 8, 3.5, 3.5, 1.2) and (x//8+y//8) % 2 == 0 else M('paper', 'silk', .35) if (x % 8, y % 8) in ((7, 7), (0, 0)) else M('paper', 'white', .25), 3)
    T['wallpaper_border'] = mk(lambda x, y: 'gold' if y in (0, 5) else ('blue' if (x+y) % 4 < 2 else 'jade') if y < 5 else M('paper', 'gold', .45) if disc(x % 8, y % 8, 3.5, 3.5, 1.2) and y > 8 and x < 8 else M('paper', 'white', .25), 3)
    T['wainscot'] = mk(lambda x, y: 'dwood' if x in (0, 15) or y in (0, 15) else 'dgold' if min(x, y, 15-x, 15-y) == 2 else M('wood', 'white', .10) if disc(x, y, 7.5, 7.5, 2.5) else 'wood', 4)
    # stand-ins for two vanilla textures, used only in drawings; the game shows its own
    T['mc:red_terracotta'] = mk(lambda x, y: (143, 61, 47), 3); T['mc:stone_bricks'] = mk(lambda x, y: (96, 96, 96) if y % 8 == 7 or (x+y//8*8) % 16 == 0 else (124, 124, 124), 4)
    T['lantern_off'] = mk(lambda x, y: 'dgold' if border(x, y) else 'dred' if (x in (3, 12) and 3 <= y <= 12) or (y in (3, 12) and 3 <= x <= 12) else (176, 164, 136), 3); T['stone_lamp_off'] = mk(lambda x, y: 'dmarble' if x in (0, 1, 7, 8, 14, 15) or y in (0, 1, 14, 15) else (96, 92, 88), 3)
    T['candle_off'] = mk(lambda x, y: 'coal' if y < 2 else 'red' if y < 14 else 'gold', 2); T['coals_off'] = mk(lambda x, y: 'coal' if (x*7+y*5) % 6 else (70, 62, 62), 5); T['stove_off'] = mk(lambda x, y: 'coal' if 4 <= x <= 11 and y > 6 and not (y == 7 and x in (4, 11)) else 'dclay' if y % 5 == 0 or (x+y//5*4) % 8 == 0 else 'clay', 5)
    game = ((5, 5, 1), (9, 7, 0), (7, 9, 1), (11, 11, 0), (5, 9, 1), (7, 5, 0), (9, 9, 1), (5, 7, 0), (11, 5, 1), (7, 11, 0), (9, 5, 1), (11, 9, 0), (3, 7, 1), (9, 11, 0))
    for s, k in ((0, 0), (1, 4), (2, 9)): T[f'go_board_{s}'] = mk(lambda x, y, k=k: next(('ink' if c else 'white' for a, b, c in game[:k] if (a, b) == (x, y)), 'dstraw' if x % 2 or y % 2 else 'straw'), 2)
    # carpet pieces; the edge runs along the north side, the corner is north-west
    fld = lambda x, y: 'gold' if disc(x % 8, y % 8, 3.5, 3.5, 1.5) and (x+y) % 2 else 'red'
    T['rug_center'] = mk(lambda x, y: 'lgold' if DR[y][x] == 'y' else 'gold' if DR[y][x] == 'g' else 'red', 4); T['rug_field'] = mk(fld, 4); T['rug_edge'] = mk(lambda x, y: ('gold' if x % 2 else 'dgold') if y == 0 else 'dblue' if y < 5 and not (y == 3 and x % 4 == 1) else 'gold' if y == 5 or y == 3 else fld(x, y), 4)
    T['rug_corner'] = mk(lambda x, y: ('gold' if (x+y) % 2 else 'dgold') if min(x, y) == 0 else 'dblue' if min(x, y) < 5 and not (min(x, y) == 3 and max(x, y) % 4 == 1) else 'gold' if min(x, y) in (5, 3) else fld(x, y), 4)
    return T
def robe_item():
    """Inventory picture of the dragon robe."""
    rows = ('................', '...oo......oo...', '..oyyo.bb.oyyo..', '.oyyyybbbbyyyyo.', 'oyyyyyybbyyyyyyo', 'oyyoyyyggyyyoyyo', 'oyo.oyygGgyo.oyo', 'obo.oygGggyo.obo', '....oyyggyyo....', '....oyyyyyyo....', '....oyyyyyyo....', '....owbwbwbo....', '....obwbwbwo....', '....oooooooo....', '................', '................')
    key = dict(o='dgold', y='silk', b='blue', g='gold', G='lgold', w='white'); return mk(lambda x, y: key.get(rows[y][x]), 3)
def robe_armour():
    """Worn robe, 64 x 32 in the armour layout: body, arms and the long skirt on the legs, of yellow silk with a dragon on chest and back, a blue belt and a wave hem."""
    im = Image.new('RGBA', (64, 32)); put = lambda x, y, c: im.putpixel((x, y), tuple(max(0, min(255, v+nz(x, y, 3))) for v in (C[c] if isinstance(c, str) else c))+(255,))
    for x in range(16, 40):
        for y in range(16, 32):
            if y < 20 and not 20 <= x < 36: continue
            front = 20 <= x < 28 or 32 <= x < 40; k = (x-20) % 12 if x < 28 else x-32
            put(x, y, 'blue' if y == 20 else ('gold' if x in (23, 24) else 'blue') if y == 30 else ('lgold' if DR[2+(y-21)*2 % 12][2+k*3 // 2] == 'y' else 'gold' if DR[2+(y-21)*2 % 12][2+k*3 // 2] == 'g' else 'silk') if front and 21 <= y < 28 else 'silk')
    for x in range(40, 56):
        for y in range(16, 32):
            if y < 20 and not 44 <= x < 52: continue
            put(x, y, 'blue' if y > 30 else 'gold' if y == 30 else ('white' if (x+y) % 3 == 0 else 'blue') if y == 29 else 'silk')
    for x in range(0, 16):                                      # the skirt; its last pixel row stays open, so that the shoes can be seen
        for y in range(16, 31):
            if y < 20 and not 4 <= x < 8: continue
            put(x, y, ('white' if (x+y) % 3 == 0 else 'blue') if y > 28 else ('blue' if x % 4 == 1 else 'gold') if y == 28 else 'lgold' if (x % 8, y) in ((5, 23), (6, 24), (5, 25), (4, 24)) else 'silk')
    return im
