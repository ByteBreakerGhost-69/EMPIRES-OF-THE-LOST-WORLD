"""The palace block family (empires:*): furniture, ornaments and building parts that Minecraft does not have, in the Minecraft manner (16 pixel textures, box models).
One line per block; USE below says what each one does when it is used. The front of the model looks north. Boxes are (x0, y0, z0, x1, y1, z1, texture) in sixteenths; a texture may name faces, for example 'f=mirror,*=gold' (f front, b back, l, r, t, d; '!' stretches the whole picture over the face).
Writes a resource tree under palace_blocks/ and the list that the mod registers. Usage: palace_blocks.py --out FOLDER"""
import json, sys
from pathlib import Path
NS = 'empires'; DEF = {}
def B(name, id_, en, boxes, light=0, sound='wood', full=False, soft=False, clear=False, cutout=False, col=None, note=''): DEF[name] = dict(id=id_, en=en, boxes=boxes, light=light, sound=sound, full=full, soft=soft, clear=clear or soft, cutout=cutout, col=col, note=note)
F = (0, 0, 0, 16, 16, 16); legs = lambda x0, x1, z0, z1, h, m, w=2, y=0: [(a, y, c, a+w, h, c+w, m) for a in (x0, x1-w) for c in (z0, z1-w)]
# --- building parts
B('palace_window', 'Jendela kisi istana', 'Palace Lattice Window', [(0, 0, 6, 16, 16, 10, 'f=lattice,b=lattice,*=lacquer')], clear=True)
B('palace_door_skirt', 'Panel bawah pintu istana', 'Palace Door Panel', [(0, 0, 6, 16, 16, 10, 'f=skirt,b=skirt,*=lacquer')], clear=True)
B('palace_door_leaf', 'Daun pintu kisi', 'Palace Door Leaf', [(0, 0, 13, 16, 16, 16, 'f=lattice,b=lattice,*=lacquer')], clear=True); B('palace_door_leaf_skirt', 'Daun pintu, bagian bawah', 'Palace Door Leaf Base', [(0, 0, 13, 16, 16, 16, 'f=skirt,b=skirt,*=lacquer')], clear=True)
B('palace_door', 'Pintu kisi istana', 'Palace Lattice Door', [(0, 0, 6, 16, 16, 10, 'f=lattice,b=lattice,*=lacquer')], clear=True); B('palace_door_lower', 'Pintu kisi, bagian bawah', 'Palace Lattice Door Base', [(0, 0, 6, 16, 16, 10, 'f=skirt,b=skirt,*=lacquer')], clear=True); B('gate_door', 'Pintu gerbang', 'Palace Gate Door', [(0, 0, 6, 16, 16, 10, 'f=studs,b=lacquer,*=lacquer')], clear=True)
B('gate_leaf', 'Daun gerbang berpaku emas', 'Studded Gate Leaf', [(0, 0, 13, 16, 16, 16, 'f=studs,b=lacquer,*=lacquer')], clear=True)
B('lacquer_panel', 'Panel lak merah', 'Red Lacquer Panel', [(*F, 'f=panel,b=panel,l=panel,r=panel,*=lacquer')], full=True)
B('palace_column', 'Kolom lak merah', 'Red Lacquer Column', [(*F, 't=lacquer,d=lacquer,*=column')], full=True); B('palace_column_top', 'Kepala kolom lukis', 'Painted Column Head', [(*F, 't=lacquer,d=lacquer,*=column_ring')], full=True)
B('column_base', 'Umpak kolom marmer', 'Marble Column Base', [(-1, 0, -1, 17, 5, 17, 'marble'), (0, 5, 0, 16, 16, 16, 'column')], sound='stone', col=[F])
for k, a, e in (('beam_dragon', 'Balok lukis naga', 'Painted Beam, Dragon'), ('beam_dragon_end', 'Balok lukis naga, ujung', 'Painted Beam End, Dragon'), ('beam_phoenix', 'Balok lukis naga, tengah', 'Painted Beam Centre, Dragon'), ('beam_whirl', 'Balok lukis pusaran', 'Painted Beam, Whirl'), ('beam_whirl_end', 'Balok lukis pusaran, ujung', 'Painted Beam End, Whirl')): t = dict(beam_dragon='beam_field', beam_dragon_end='beam_end', beam_phoenix='beam_center').get(k, k); B(k, a, e, [(*F, f't=beam_under,d=beam_under,*={t}')], full=True)
B('dougong', 'Braket kayu dougong', 'Dougong Bracket', [(6, 0, 9, 10, 3, 14, 'bracket_blue'), (7, 3, 3, 9, 6, 16, 'bracket_green'), (2, 3, 10, 14, 6, 12, 'bracket_green'), (1, 6, 9, 4, 8, 13, 'bracket_blue'), (12, 6, 9, 15, 8, 13, 'bracket_blue'), (6, 6, 1, 10, 8, 5, 'bracket_blue'), (0, 8, 1, 16, 11, 4, 'bracket_green'), (0, 8, 9, 16, 11, 16, 'bracket_green'), (0, 11, 0, 16, 16, 16, 'd=roof_board,*=rafter')], clear=True, col=[(0, 8, 0, 16, 16, 16)])
B('eave_rafters', 'Kasau tepi atap', 'Painted Eave Rafters', [(0, 12, 0, 16, 16, 16, 'd=roof_board,*=rafter'), (2, 8, 0, 6, 12, 16, 'f=rafter_end!,b=rafter_end!,*=rafter'), (10, 8, 0, 14, 12, 16, 'f=rafter_end!,b=rafter_end!,*=rafter')], clear=True, col=[(0, 8, 0, 16, 16, 16)])
B('dragon_ceiling', 'Langit-langit naga', 'Dragon Coffer Ceiling', [(0, 0, 0, 16, 3, 16, 'd=coffer,*=beam_under')])
B('hall_wall', 'Dinding aula: luar merah, dalam kertas dinding', 'Hall Wall', [(*F, 'f=mc:red_terracotta,b=wallpaper,*=mc:red_terracotta')], sound='stone', full=True); B('hall_wall_border', 'Dinding aula, tepi atas', 'Hall Wall with Border', [(*F, 'f=mc:red_terracotta,b=wallpaper_border,*=mc:red_terracotta')], sound='stone', full=True); B('hall_wall_base', 'Dinding aula bawah: luar bata, dalam panel kayu', 'Hall Wall Base', [(*F, 'f=mc:stone_bricks,b=wainscot,*=mc:stone_bricks')], sound='stone', full=True)
B('palace_floor', 'Bata lantai istana', 'Palace Floor Tile', [(*F, 'floor_tile')], sound='stone', full=True); B('marble_relief', 'Relief marmer', 'Carved Marble Relief', [(*F, 't=marble,d=marble,*=relief')], sound='stone', full=True); B('marble_cloud', 'Ukiran awan marmer', 'Carved Marble Clouds', [(*F, 't=marble,d=marble,*=relief_edge')], sound='stone', full=True)
bd = lambda g, top=False, bot=False: [(0, 0, 13, 16, 16, 16, f'f=board_{g}!,*=gold'), (-2, 0, 12, 0, 16, 16, 'gold'), (16, 0, 12, 18, 16, 16, 'gold')]+([(-3, 16, 11, 19, 19, 16, 'gold_carved')] if top else [])+([(-3, -3, 11, 19, 0, 16, 'gold_carved')] if bot else [])
B('board_jing', 'Papan nama: 景', 'Name Board: Jing', bd('jing', True), clear=True); B('board_ren', 'Papan nama: 仁', 'Name Board: Ren', bd('ren'), clear=True); B('board_gong', 'Papan nama: 宮', 'Name Board: Gong', bd('gong', bot=True), clear=True)
hb = lambda g, end=0: [(0, 0, 13, 16, 16, 16, f'f=board_{g}!,*=gold'), (0, 16, 12, 16, 18, 16, 'gold'), (0, -2, 12, 16, 0, 16, 'gold')]+([(16, -2, 12, 18, 18, 16, 'gold')] if end > 0 else [(-2, -2, 12, 0, 18, 16, 'gold')] if end < 0 else [])
B('gate_board_men', 'Papan gerbang: 門', 'Gate Board: Men', hb('men', 1), clear=True); B('gate_board_ren', 'Papan gerbang: 仁', 'Gate Board: Ren', hb('ren'), clear=True); B('gate_board_jing', 'Papan gerbang: 景', 'Gate Board: Jing', hb('jing', -1), clear=True)
tb = lambda g, end=0: [(-8, 0, 13, 8, 16, 16, f'f=tablet_{g}!,*=gold'), (-8, 16, 12, 8, 18, 16, 'gold_carved'), (-8, -2, 12, 8, 0, 16, 'gold_carved')]+([(8, -2, 12, 10, 18, 16, 'gold')] if end > 0 else [(-10, -2, 12, -8, 18, 16, 'gold')] if end < 0 else [])
for g, n, e in (('wei', '闈', 1), ('gong', '宮', 0), ('de', '德', 0), ('zan', '贊', -1)): B('tablet_'+g, 'Papan nama dalam: '+n, 'Hall Tablet: '+g.capitalize(), tb(g, e), clear=True, col=[(0, 0, 13, 16, 16, 16)])
# --- light
B('palace_lantern', 'Lentera istana', 'Palace Lantern', [(6, 14, 6, 10, 16, 10, 'gold'), (3, 12, 3, 13, 14, 13, 'rosewood'), (4, 4, 4, 12, 12, 12, 't=lacquer,d=lacquer,*=lantern_paper!'), *legs(3, 13, 3, 13, 13, 'rosewood', 1, 3), (3, 2, 3, 13, 4, 13, 'rosewood'), *[(a, -4, b, a+1, 2, b+1, 'tassel') for a in (3, 12) for b in (3, 12)], (7, -5, 7, 9, 2, 9, 'tassel')], light=15, clear=True, col=[(3, 2, 3, 13, 14, 13)])
B('palace_floor_lamp', 'Lampu berdiri istana', 'Palace Floor Lamp', [(3, 0, 3, 13, 2, 13, 'rosewood_carved'), (7, 2, 7, 9, 14, 9, 'rosewood'), (3, 13, 3, 13, 15, 13, 'rosewood'), (4, 15, 4, 12, 25, 12, '*=lantern_paper!'), (3, 25, 3, 13, 27, 13, 'rosewood'), (7, 27, 7, 9, 29, 9, 'gold')], light=14, clear=True)
B('stone_lantern', 'Lentera batu', 'Stone Lantern', [(2, 0, 2, 14, 3, 14, 'marble'), (6, 3, 6, 10, 8, 10, 'marble'), (3, 8, 3, 13, 10, 13, 'relief_edge'), (4, 10, 4, 12, 17, 12, '*=stone_lamp!'), (1, 17, 1, 15, 20, 15, 'marble'), (4, 20, 4, 12, 22, 12, 'marble'), (7, 22, 7, 9, 25, 9, 'marble')], light=15, sound='stone', clear=True)
B('crane_candlestick', 'Tempat lilin bangau', 'Crane Candlestick', [(3, 0, 3, 13, 2, 13, 'bronze'), (7, 2, 7, 8, 10, 8, 'bronze'), (9, 2, 8, 10, 10, 9, 'bronze'), (6, 10, 4, 11, 15, 13, 'bronze'), (7, 15, 3, 10, 23, 6, 'bronze'), (7, 21, 0, 10, 24, 5, 'bronze'), (8, 22, -3, 9, 23, 0, 'gold'), (7, 24, 1, 10, 25, 4, 'gold'), (8, 25, 2, 9, 30, 3, 'candle')], light=12, sound='metal', clear=True)
B('charcoal_brazier', 'Anglo arang', 'Charcoal Brazier', [*legs(3, 13, 3, 13, 5, 'rosewood'), (2, 5, 2, 14, 8, 14, 'bronze'), (3, 8, 3, 13, 9, 13, 'coals'), (2, 8, 2, 14, 10, 3, 'gold'), (2, 8, 13, 14, 10, 14, 'gold'), (2, 8, 3, 3, 10, 13, 'gold'), (13, 8, 3, 14, 10, 13, 'gold')], light=9, sound='metal', clear=True)
# --- seats, tables and what stands on them
B('dragon_throne', 'Singgasana naga', 'Dragon Throne', [(-3, 0, 1, 19, 3, 16, 'gold_carved'), (-1, 3, 2, 17, 8, 15, 't=silk_yellow,*=gold_carved'), (-2, 8, 3, 1, 16, 15, 'gold_carved'), (15, 8, 3, 18, 16, 15, 'gold_carved'), (-2, 8, 13, 18, 16, 16, 'gold_carved'), (0, 16, 13, 16, 32, 16, 'f=gold_dragon!,b=gold_dragon!,*=gold'), (-2, 16, 13, 0, 28, 16, 'gold'), (16, 16, 13, 18, 28, 16, 'gold'), (1, 8, 11, 15, 14, 13, 'silk_yellow')], clear=True)
B('official_chair', 'Kursi kayu merah', 'Rosewood Armchair', [*legs(2, 14, 2, 14, 8, 'rosewood'), (2, 8, 2, 14, 10, 14, 'rosewood'), (3, 10, 3, 13, 11, 12, 'silk_red'), (2, 10, 12, 4, 24, 14, 'rosewood'), (12, 10, 12, 14, 24, 14, 'rosewood'), (1, 22, 12, 15, 24, 14, 'rosewood'), (6, 10, 12, 10, 22, 13, 'rosewood_carved'), (2, 16, 2, 4, 18, 12, 'rosewood'), (12, 16, 2, 14, 18, 12, 'rosewood'), (2, 10, 2, 4, 16, 4, 'rosewood'), (12, 10, 2, 14, 16, 4, 'rosewood')], clear=True)
B('drum_stool', 'Bangku tong porselen', 'Porcelain Drum Stool', [(4, 0, 4, 12, 11, 12, 'porcelain'), (3, 2, 3, 13, 9, 13, 'porcelain'), (4, 11, 4, 12, 12, 12, 'silk_blue')], sound='stone', clear=True)
top = (0, 14, 0, 16, 16, 16, 'rosewood'); ap = (1, 11, 1, 15, 14, 15, 'rosewood_carved')
B('rosewood_table', 'Meja kayu merah', 'Rosewood Table', [top, ap, *legs(1, 15, 1, 15, 11, 'rosewood')], clear=True); B('rosewood_table_end', 'Meja panjang, ujung', 'Long Rosewood Table End', [top, (1, 11, 1, 16, 14, 15, 'rosewood_carved'), (1, 0, 1, 3, 11, 3, 'rosewood'), (1, 0, 13, 3, 11, 15, 'rosewood')], clear=True); B('rosewood_table_middle', 'Meja panjang, tengah', 'Long Rosewood Table Middle', [top, (0, 11, 1, 16, 14, 15, 'rosewood_carved')], clear=True)
B('tea_set', 'Perangkat teh', 'Tea Set', [(1, 0, 2, 15, 1, 14, 'rosewood'), (6, 1, 6, 11, 5, 11, 'porcelain'), (11, 3, 8, 13, 4, 9, 'porcelain'), (4, 2, 8, 6, 5, 9, 'porcelain'), (7, 5, 7, 10, 6, 10, 'porcelain'), (8, 6, 8, 9, 7, 9, 'gold'), *[(a, 1, c, a+2, 3, c+2, 'porcelain') for a, c in ((2, 3), (12, 3), (2, 11), (12, 11))]], sound='glass', clear=True)
B('writing_set', 'Perangkat tulis', 'Writing Set', [(1, 0, 2, 10, 1, 14, 't=paper_ink!,*=cotton_white'), (12, 0, 2, 15, 1, 6, 'ink'), (12, 0, 10, 15, 5, 13, 'jade'), (13, 5, 11, 14, 11, 12, 'bark'), (12, 5, 11, 13, 9, 12, 'bark'), (14, 5, 10, 15, 10, 11, 'bark'), (11, 0, 7, 12, 2, 9, 'gold')], clear=True)
B('food_dishes', 'Hidangan', 'Palace Dishes', [q for a, c, m in ((1, 1, 'food'), (9, 1, 'greens'), (1, 9, 'peach'), (9, 9, 'food')) for q in ((a, 0, c, a+6, 1, c+6, 'porcelain'), (a+1, 1, c+1, a+5, 3, c+5, m))], sound='glass', clear=True)
B('fruit_plate', 'Piring buah', 'Fruit Plate', [(5, 0, 5, 11, 2, 11, 'porcelain'), (2, 2, 2, 14, 3, 14, 'porcelain'), (3, 3, 3, 7, 7, 7, 'peach'), (8, 3, 4, 12, 7, 8, 'peach'), (4, 3, 8, 8, 7, 12, 'peach'), (9, 3, 9, 12, 6, 12, 'greens'), (6, 7, 6, 10, 10, 10, 'peach')], sound='glass', clear=True)
B('go_board', 'Papan go', 'Go Board', [(2, 0, 2, 14, 2, 14, 't=go_board!,*=rosewood')], clear=True)
B('kang_tea_table', 'Meja kang dengan teh', 'Low Kang Table with Tea', [(1, 2, 1, 15, 4, 15, 'rosewood'), *legs(2, 14, 2, 14, 2, 'rosewood_carved'), (6, 4, 6, 10, 8, 10, 'porcelain'), (10, 6, 7, 12, 7, 8, 'porcelain'), (3, 4, 4, 5, 6, 6, 'porcelain'), (11, 4, 11, 13, 6, 13, 'porcelain')], clear=True); B('kang_go_table', 'Meja kang dengan papan go', 'Low Kang Table with Go', [(1, 2, 1, 15, 4, 15, 't=go_board!,*=rosewood'), *legs(2, 14, 2, 14, 2, 'rosewood_carved')], clear=True)
B('guqin', 'Guqin', 'Guqin Zither', [(-7, 1, 5, 8, 3, 11, 't=guqin,*=dark_lacquer'), (8, 1, 5, 23, 3, 11, 't=guqin,*=dark_lacquer'), (-6, 0, 6, -4, 1, 10, 'rosewood'), (20, 0, 6, 22, 1, 10, 'rosewood')], clear=True, col=[(0, 0, 5, 16, 3, 11)]); B('open_scroll', 'Lukisan di atas meja', 'Unrolled Painting', [(1, 0, 2, 15, 1, 14, 't=embroidery!,*=cotton_white'), (0, 0, 1, 2, 2, 15, 'rosewood'), (14, 0, 1, 16, 2, 15, 'rosewood')], clear=True)
B('bonsai', 'Bonsai pinus', 'Pine Bonsai', [(3, 0, 4, 13, 3, 12, 'cloisonne'), (4, 3, 5, 12, 4, 11, 'leaf'), (7, 4, 7, 9, 9, 9, 'bark'), (9, 7, 7, 12, 8, 9, 'bark'), (3, 9, 4, 11, 12, 11, 'leaf'), (9, 8, 6, 15, 10, 11, 'leaf'), (5, 12, 5, 10, 14, 10, 'leaf')], sound='grass', clear=True)
B('table_clock', 'Jam meja istana', 'Palace Table Clock', [(2, 0, 4, 14, 2, 13, 'rosewood'), (3, 2, 5, 13, 11, 12, 'f=clock!,*=gold'), (2, 11, 4, 14, 13, 13, 'gold_carved'), (5, 13, 6, 11, 16, 11, 'cloisonne'), (7, 16, 7, 9, 19, 10, 'gold')], light=0, sound='metal', clear=True); B('mirror_stand', 'Cermin rias', 'Dressing Mirror', [(2, 0, 5, 14, 3, 13, 'f=rosewood_carved,*=rosewood'), (3, 3, 9, 13, 14, 11, 'f=mirror!,*=gold'), (6, 14, 9, 10, 16, 11, 'gold'), (3, 3, 5, 5, 5, 7, 'jade'), (11, 3, 5, 13, 6, 7, 'cloisonne')], sound='glass', clear=True)
B('incense_burner', 'Pedupaan meja', 'Incense Burner', [*legs(4, 12, 4, 12, 3, 'bronze'), (3, 3, 3, 13, 8, 13, 'bronze'), (4, 8, 4, 12, 11, 12, 'bronze_open'), (6, 11, 6, 10, 13, 10, 'gold'), (1, 6, 7, 3, 10, 9, 'gold'), (13, 6, 7, 15, 10, 9, 'gold')], sound='metal', clear=True)
# --- on the floor
B('cloisonne_vase', 'Vas kloisone besar', 'Large Cloisonne Vase', [(5, 0, 5, 11, 2, 11, 'gold'), (3, 2, 3, 13, 12, 13, 'cloisonne'), (5, 12, 5, 11, 14, 11, 'cloisonne'), (6, 14, 6, 10, 19, 10, 'cloisonne'), (4, 19, 4, 12, 21, 12, 'gold')], sound='glass', clear=True)
B('plum_vase', 'Vas porselen dengan bunga plum', 'Porcelain Vase with Plum Blossom', [(5, 0, 5, 11, 1, 11, 'porcelain'), (4, 1, 4, 12, 9, 12, 'porcelain'), (6, 9, 6, 10, 13, 10, 'porcelain'), (7, 13, 7, 8, 25, 8, 'bark'), (8, 17, 7, 13, 18, 8, 'bark'), (3, 20, 7, 7, 21, 8, 'bark'), (12, 18, 7, 13, 24, 8, 'bark'), *[(a, b, c, a+2, b+2, c+2, 'blossom') for a, b, c in ((6, 24, 6), (11, 23, 7), (3, 21, 6), (9, 16, 7), (12, 19, 6), (6, 18, 8), (2, 18, 7), (8, 21, 6))]], sound='glass', clear=True)
B('bronze_tripod', 'Pedupaan perunggu besar', 'Large Bronze Tripod', [(2, 0, 2, 5, 6, 5, 'bronze'), (11, 0, 2, 14, 6, 5, 'bronze'), (6, 0, 11, 10, 6, 14, 'bronze'), (1, 6, 1, 15, 14, 15, 'bronze'), (0, 14, 0, 16, 16, 16, 'gold'), (3, 16, 3, 13, 21, 13, 'bronze_open'), (5, 21, 5, 11, 24, 11, 'bronze'), (7, 24, 7, 9, 27, 9, 'gold'), (-1, 12, 6, 1, 20, 10, 'bronze'), (15, 12, 6, 17, 20, 10, 'bronze')], sound='metal', clear=True)
B('gilt_vat', 'Tempayan air berlapis emas', 'Gilt Water Vat', [(4, 0, 4, 12, 2, 12, 'marble'), (2, 2, 2, 14, 5, 14, 'gold'), (0, 5, 0, 16, 14, 16, 'gold'), (-1, 14, -1, 17, 16, 2, 'gold'), (-1, 14, 14, 17, 16, 17, 'gold'), (-1, 14, 2, 2, 16, 14, 'gold'), (14, 14, 2, 17, 16, 14, 'gold'), (2, 14, 2, 14, 15, 14, 'water'), (-2, 8, 6, 0, 12, 10, 'gold_carved'), (16, 8, 6, 18, 12, 10, 'gold_carved')], sound='metal', clear=True)
B('scroll_jar', 'Guci gulungan', 'Scroll Jar', [(3, 0, 3, 13, 11, 13, 'porcelain'), (4, 11, 5, 6, 19, 7, 'paper'), (7, 11, 4, 9, 22, 6, 'cotton_white'), (10, 11, 7, 12, 18, 9, 'silk_red'), (5, 11, 9, 7, 21, 11, 'silk_blue'), (9, 11, 9, 11, 16, 11, 'cotton_white')], sound='glass', clear=True)
B('flower_tub', 'Bunga dalam pot besar', 'Flower Tub', [(3, 0, 3, 13, 8, 13, 'porcelain'), (2, 7, 2, 14, 9, 14, 'porcelain'), (3, 9, 3, 13, 13, 13, 'leaf'), (2, 13, 4, 12, 18, 14, 'leaf'), (6, 14, 2, 14, 20, 10, 'leaf'), *[(a, b, c, a+3, b+3, c+3, 'blossom') for a, b, c in ((1, 16, 5), (6, 18, 11), (12, 17, 3), (8, 19, 3), (4, 12, 1), (12, 12, 10))]], sound='grass', clear=True)
# --- cabinets
fr = lambda: [(0, 0, 14, 16, 16, 16, 'rosewood'), (0, 0, 2, 1, 16, 14, 'rosewood'), (15, 0, 2, 16, 16, 14, 'rosewood'), (0, 0, 2, 16, 1, 14, 'rosewood'), (0, 15, 2, 16, 16, 14, 'rosewood')]
B('curio_shelf', 'Rak barang antik', 'Curio Shelf', fr()+[(1, 8, 3, 9, 9, 14, 'rosewood'), (8, 1, 3, 9, 16, 14, 'rosewood'), (9, 11, 3, 15, 12, 14, 'rosewood'), (3, 1, 6, 7, 6, 10, 'porcelain'), (3, 9, 6, 6, 13, 10, 'jade'), (10, 1, 5, 14, 8, 10, 'cloisonne'), (11, 8, 6, 13, 10, 9, 'gold'), (10, 12, 6, 14, 15, 10, 'bronze')], clear=True, col=[(0, 0, 2, 16, 16, 16)])
B('curio_shelf_upper', 'Rak barang antik, atas', 'Upper Curio Shelf', fr()+[(0, 15, 1, 16, 16, 16, 'rosewood_carved'), (7, 6, 3, 15, 7, 14, 'rosewood'), (6, 1, 3, 7, 15, 14, 'rosewood'), (2, 1, 6, 5, 10, 10, 'cloisonne'), (3, 10, 7, 4, 13, 9, 'gold'), (9, 1, 6, 13, 5, 10, 'gold'), (8, 7, 6, 11, 12, 10, 'jade'), (12, 7, 6, 14, 11, 9, 'porcelain')], clear=True, col=[(0, 0, 2, 16, 16, 16)])
B('book_cabinet', 'Rak buku jilid benang', 'Thread-bound Book Cabinet', [(0, 0, 3, 16, 16, 16, 'f=books!,*=rosewood')], clear=True); B('wardrobe', 'Lemari pakaian', 'Rosewood Wardrobe', [(0, 0, 2, 16, 2, 16, 'rosewood_carved'), (0, 2, 1, 16, 16, 16, 'f=wardrobe_low!,*=rosewood')], clear=True); B('wardrobe_upper', 'Lemari pakaian, atas', 'Upper Rosewood Wardrobe', [(0, 0, 1, 16, 14, 16, 'f=wardrobe_up!,*=rosewood'), (-1, 14, 0, 17, 16, 16, 'rosewood_carved')], clear=True, col=[(0, 0, 1, 16, 16, 16)])
B('lacquer_chest', 'Peti lak', 'Lacquer Chest', [(1, 0, 3, 15, 9, 14, 'f=chest_front!,*=dark_lacquer'), (0, 9, 2, 16, 12, 15, 'dark_lacquer'), (7, 7, 1, 9, 11, 3, 'gold')], clear=True); B('medicine_cabinet', 'Lemari obat seratus laci', 'Hundred-drawer Medicine Cabinet', [(0, 0, 2, 16, 16, 16, 'f=drawers!,*=rosewood')], clear=True)
B('silk_shelf', 'Rak gulungan sutra', 'Silk Roll Shelf', [(0, 0, 3, 16, 16, 16, 'f=silk_rolls!,*=rosewood')], sound='wool', clear=True); B('crockery_shelf', 'Rak mangkuk', 'Crockery Shelf', fr()+[(1, 8, 3, 15, 9, 14, 'rosewood'), *[(a, b, 6, a+3, b+3, 10, m) for a, b, m in ((2, 1, 'porcelain'), (6, 1, 'jade'), (11, 1, 'porcelain'), (2, 9, 'jar'), (7, 9, 'porcelain'), (11, 9, 'jade'))]], clear=True, col=[(0, 0, 2, 16, 16, 16)])
# --- beds, couches, textiles
B('silk_couch', 'Dipan kang berlapis sutra', 'Silk Kang Couch', [(0, 0, 0, 16, 12, 16, 'f=rosewood_carved,*=rosewood'), (0, 12, 0, 16, 16, 16, 'silk_yellow')], sound='wool', clear=True); B('silk_couch_cushion', 'Dipan kang dengan bantal', 'Silk Kang Couch with Cushions', [(0, 0, 0, 16, 12, 16, 'f=rosewood_carved,*=rosewood'), (0, 12, 0, 16, 16, 16, 'silk_yellow'), (2, 16, 11, 14, 24, 15, 'silk_red'), (3, 16, 8, 9, 21, 11, 'silk_blue')], sound='wool', clear=True)
# the great bed: head to the north, four places wide, two deep; posts and canopy reach three blocks up
def bed(side, part):
    post_ = {'left': (0, 2), 'right': (14, 16)}.get(side); head = part == 'head'
    b = [(0, 0, 0, 16, 7, 16, 'l=rosewood_carved,r=rosewood_carved,b=rosewood_carved,*=rosewood'), (0, 7, 1 if head else 0, 16, 10, 16 if head else 15, 'silk_red' if not head else 'cotton_white')]
    if head: b += [(0, 7, 0, 16, 30, 1, 'b=rosewood_carved,*=rosewood'), (2, 10, 2, 14, 13, 7, 'silk_yellow'), (0, 10, 9, 16, 11, 16, 'silk_red')]
    else: b += [(0, 10, 0, 16, 11, 14, 'silk_red')]
    if post_: x0, x1 = post_; b += [(x0, 10, 0 if head else 14, x1, 32, 2 if head else 16, 'rosewood')]+([(x0 if side == 'left' else 15, 10, 1, 1 if side == 'left' else 16, 18, 16, 'rosewood_carved')] if head else [(x0 if side == 'left' else 15, 10, 0, 1 if side == 'left' else 16, 15, 15, 'rosewood_carved')])
    return b
for n, i, e in (('left', 'kiri', 'Left'), ('middle', 'tengah', 'Middle'), ('right', 'kanan', 'Right')):
    B('imperial_bed_'+n, 'Ranjang besar istana, '+i, 'Imperial Bed '+e, bed(n, 'foot'), sound='wool', clear=True, col=[(0, 0, 0, 16, 10, 16)]); DEF['imperial_bed_'+n]['head'] = bed(n, 'head')
B('maid_bed', 'Dipan berkasur', 'Cotton Bed', [*legs(1, 15, 1, 15, 5, 'bark'), (0, 5, 0, 16, 7, 16, 'bark'), (0, 7, 0, 16, 10, 16, 'cotton')], sound='wool', clear=True, col=[(0, 0, 0, 16, 10, 16)]); DEF['maid_bed']['head'] = [*legs(1, 15, 1, 15, 5, 'bark'), (0, 5, 0, 16, 7, 16, 'bark'), (1, 7, 1, 15, 9, 16, 'cotton_white'), (3, 9, 2, 13, 12, 7, 'cotton'), (0, 7, 0, 16, 15, 1, 'bark')]
def canopy(side, drawn):
    """Roof of the great bed over the foot side; the curtains hang down in front of the opening, which looks south."""
    b = [(0, 0, 0, 16, 3, 16, 'd=silk_yellow,*=rosewood_carved'), (0, 3, 0, 16, 5, 16, 'gold_carved'), (0, -5, 15, 16, 0, 16, 'fringe')]
    if side != 'middle': x0, x1 = (0, 1) if side == 'left' else (15, 16); b += [(x0, -5, 0, x1, 0, 15, 'fringe')]
    if drawn: b += [(0, -16, 13, 16, 0, 14, 'curtain')]
    elif side != 'middle': b += [(1, -16, 11, 5, 0, 14, 'curtain') if side == 'left' else (11, -16, 11, 15, 0, 14, 'curtain')]
    return b
for n, i, e in (('left', 'kiri', 'Left'), ('middle', 'tengah', 'Middle'), ('right', 'kanan', 'Right')):
    B('bed_canopy_'+n, 'Kelambu ranjang, '+i, 'Bed Canopy '+e, canopy(n, False), sound='wool', clear=True, col=[(0, 0, 0, 16, 5, 16)]); DEF['bed_canopy_'+n]['alt'] = canopy(n, True)
B('bed_canopy_rear', 'Atap ranjang, belakang', 'Bed Canopy Rear', [(0, 0, 0, 16, 3, 16, 'd=silk_yellow,*=rosewood_carved'), (0, 3, 0, 16, 5, 16, 'gold_carved'), (0, -2, 0, 16, 0, 1, 'rosewood_carved')], sound='wool', clear=True)
B('bed_step', 'Undakan ranjang', 'Bed Step', [(0, 0, 0, 16, 4, 12, 'f=rosewood_carved,b=rosewood_carved,*=rosewood')], clear=True)
B('palace_mirror', 'Cermin besar istana', 'Grand Palace Mirror', [(-6, 0, 5, 22, 3, 13, 'rosewood_carved'), (-6, 3, 7, -3, 32, 11, 'gold_carved'), (19, 3, 7, 22, 32, 11, 'gold_carved'), (-3, 3, 7, 19, 5, 11, 'gold_carved'), (-3, 5, 9, 19, 32, 10, 'f=mirror,*=gold')], sound='glass', clear=True, col=[(0, 0, 5, 16, 16, 13)])
B('palace_mirror_crown', 'Mahkota cermin', 'Mirror Crown', [(-3, 0, 9, 19, 4, 10, 'f=mirror,*=gold'), (-6, 0, 7, -3, 4, 11, 'gold_carved'), (19, 0, 7, 22, 4, 11, 'gold_carved'), (-6, 4, 7, 22, 8, 11, 'gold_carved'), (2, 8, 7, 14, 12, 11, 'gold_dragon'), (6, 12, 8, 10, 15, 10, 'gold')], sound='metal', clear=True, col=[(0, 0, 7, 16, 12, 11)])
for n, i, e in (('left', 'kiri', 'Left'), ('middle', 'tengah', 'Middle'), ('right', 'kanan', 'Right')): B('folding_screen_'+n, 'Sekat lukis, '+i, 'Painted Screen '+e, [(0, 0, 7, 16, 16, 9, f'f=screen_{n}_low!,b=screen_{n}_low!,*=gold'), (0, 16, 7, 16, 32, 9, f'f=screen_{n}_up!,b=screen_{n}_up!,*=gold'), (1, 0, 3, 3, 3, 13, 'rosewood'), (13, 0, 3, 15, 3, 13, 'rosewood')], clear=True)
for n, i, e in (('landscape', 'pemandangan', 'Landscape'), ('flowers', 'bunga dan burung', 'Flowers')): B('painting_'+n, 'Lukisan gantung '+i, 'Hanging Scroll, '+e, [(2, 0, 15, 14, 16, 16, f'f={n}_low!,*=cotton_white'), (2, 16, 15, 14, 32, 16, f'f={n}_up!,*=cotton_white'), (1, -1, 14, 15, 1, 16, 'rosewood')], soft=True)
B('calligraphy_fu', 'Kaligrafi 福', 'Calligraphy, Fu', [(1, 1, 15, 15, 15, 16, 'f=fu!,*=gold'), (0, 0, 14, 16, 1, 16, 'gold'), (0, 15, 14, 16, 16, 16, 'gold'), (0, 1, 14, 1, 15, 16, 'gold'), (15, 1, 14, 16, 15, 16, 'gold')], soft=True)
for n, i, e in (('center', 'tengah', 'Centre'), ('field', 'bidang', 'Field'), ('edge', 'tepi', 'Edge'), ('corner', 'sudut', 'Corner')): B('dragon_carpet_'+n, 'Karpet naga, '+i, 'Dragon Carpet '+e, [(0, 0, 0, 16, 1, 16, f't=rug_{n},*=lacquer')], sound='wool', soft=True)
B('robe_rack', 'Gantungan jubah naga', 'Dragon Robe Stand', [(1, 0, 5, 3, 2, 11, 'rosewood'), (13, 0, 5, 15, 2, 11, 'rosewood'), (7, 0, 7, 9, 28, 9, 'rosewood'), (-2, 25, 7, 18, 27, 9, 'gold'), (0, 10, 6, 16, 26, 7, 'f=robe_up!,b=robe_up!,*=silk_yellow'), (0, 2, 6, 16, 10, 7, 'f=robe_low!,b=robe_low!,*=silk_yellow')], sound='wool', clear=True, cutout=True)
B('embroidery_frame', 'Bingkai sulam', 'Embroidery Frame', [*legs(1, 15, 2, 14, 10, 'rosewood'), (0, 10, 1, 16, 12, 15, 't=embroidery!,*=rosewood')], clear=True); B('spinning_wheel', 'Roda pintal', 'Spinning Wheel', [(1, 0, 4, 15, 2, 12, 'bark'), (9, 2, 7, 11, 14, 9, 'bark'), (4, 5, 6, 16, 7, 7, 'bark'), (4, 17, 6, 16, 19, 7, 'bark'), (4, 7, 6, 6, 17, 7, 'bark'), (14, 7, 6, 16, 17, 7, 'bark'), (6, 11, 6, 14, 13, 7, 'bark'), (9, 7, 6, 11, 17, 7, 'bark'), (1, 2, 7, 3, 9, 9, 'bark'), (0, 8, 6, 4, 11, 10, 'cotton_white')], clear=True)
# --- kitchen, bath, store, watch
B('clay_stove', 'Tungku tanah liat', 'Clay Stove', [(0, 0, 0, 16, 13, 16, 'f=stove!,*=clay'), (1, 13, 1, 15, 15, 15, 'iron'), (2, 15, 2, 14, 16, 14, 'food')], light=9, sound='stone', clear=True); B('steamer_stack', 'Kukusan bambu', 'Bamboo Steamers', [(2, 0, 2, 14, 5, 14, 't=steamer_top,*=steamer'), (2, 5, 2, 14, 10, 14, 't=steamer_top,*=steamer'), (3, 10, 3, 13, 12, 13, 't=steamer_top!,*=steamer')], clear=True); B('kitchen_stove', 'Tungku dengan kukusan', 'Stove with Steamers', [(0, 0, 0, 16, 13, 16, 'f=stove!,*=clay'), (1, 13, 1, 15, 14, 15, 'iron'), (2, 14, 2, 14, 19, 14, 'steamer'), (2, 19, 2, 14, 24, 14, 'steamer'), (3, 24, 3, 13, 26, 13, 't=steamer_top!,*=steamer')], light=9, sound='stone', clear=True)
B('water_jar', 'Tempayan air tanah liat', 'Glazed Water Jar', [(4, 0, 4, 12, 2, 12, 'jar'), (1, 2, 1, 15, 12, 15, 'jar'), (2, 12, 2, 14, 14, 14, 't=water,*=jar'), (9, 13, 9, 11, 20, 11, 'bark')], sound='stone', clear=True); B('chopping_table', 'Meja dapur', 'Kitchen Table', [(0, 13, 0, 16, 16, 16, 'bark'), *legs(1, 15, 1, 15, 13, 'bark'), (2, 16, 2, 7, 19, 7, 'greens'), (9, 16, 3, 14, 17, 9, 'straw_board'), (10, 17, 4, 13, 19, 7, 'peach'), (3, 16, 10, 8, 18, 14, 'food')], clear=True)
B('hanging_herbs', 'Ramuan gantung', 'Hanging Herbs', [(0, 14, 13, 16, 16, 15, 'bark'), (0, 0, 14, 16, 14, 15, 'f=herbs!,b=herbs!,*=bark')], sound='grass', soft=True, cutout=True); B('mortar', 'Lumpang obat', 'Medicine Mortar', [(4, 0, 4, 12, 2, 12, 'bronze'), (3, 2, 3, 13, 8, 13, 'bronze'), (4, 8, 4, 12, 9, 12, 'herb_mix'), (8, 8, 8, 10, 15, 10, 'gold')], sound='stone', clear=True)
B('bathtub', 'Bak mandi kayu, separuh', 'Wooden Bathtub Half', [(0, 0, 1, 16, 2, 15, 'tub'), (0, 2, 1, 16, 13, 3, 'tub'), (0, 2, 13, 16, 13, 15, 'tub'), (0, 2, 3, 2, 13, 13, 'tub'), (2, 2, 3, 16, 10, 13, 'water')], clear=True); B('basin_stand', 'Meja baskom', 'Wash Basin Stand', [*legs(3, 13, 3, 13, 10, 'rosewood'), (2, 10, 2, 14, 14, 14, 't=water,*=porcelain'), (3, 10, 13, 5, 26, 15, 'rosewood'), (11, 10, 13, 13, 26, 15, 'rosewood'), (2, 24, 13, 14, 26, 15, 'rosewood'), (5, 15, 12, 11, 25, 13, 'cotton')], clear=True)
B('wicker_basket', 'Keranjang anyam', 'Wicker Basket', [(2, 0, 2, 14, 9, 14, 'wicker'), (1, 9, 1, 15, 11, 15, 'wicker'), (3, 11, 3, 13, 12, 13, 'cotton')], clear=True); B('broom_rack', 'Rak sapu', 'Broom Rack', [(0, 12, 13, 16, 14, 16, 'bark'), *[(a, 3, 12, a+1, 22, 13, 'bark') for a in (3, 8, 12)], *[(a-1, 0, 11, a+2, 6, 14, 'straw_board') for a in (3, 8, 12)]], clear=True); B('storage_jar', 'Guci simpan bersegel', 'Sealed Storage Jar', [(3, 0, 3, 13, 11, 13, 'jar'), (4, 11, 4, 12, 13, 12, 'silk_red'), (5, 13, 5, 11, 14, 11, 'rope')], sound='stone', clear=True)
B('watch_gong', 'Gong jaga malam', 'Night Watch Gong', [(1, 0, 5, 3, 22, 7, 'rosewood'), (13, 0, 5, 15, 22, 7, 'rosewood'), (0, 0, 3, 4, 2, 9, 'rosewood'), (12, 0, 3, 16, 2, 9, 'rosewood'), (0, 20, 5, 16, 22, 7, 'rosewood_carved'), (4, 7, 5, 12, 17, 7, 'f=gong!,b=gong!,*=gold'), (7, 17, 5, 9, 20, 7, 'rope')], sound='metal', clear=True)
B('well_winch', 'Kerekan sumur', 'Well Winch', [(-14, 0, 22, -11, 15, 26, 'bark'), (27, 0, 22, 30, 15, 26, 'bark'), (-14, 11, 23, 8, 13, 25, 'bark'), (8, 11, 23, 30, 13, 25, 'bark'), (3, 10, 22, 13, 14, 26, 'rope'), (7, -8, 23, 9, 10, 25, 'rope'), (4, -16, 20, 12, -8, 28, 'tub')], clear=True, col=[(0, 0, 14, 16, 4, 16)])
# --- use: what a right click does. The number after ':' is a size (slots), a height (seat, sixteenths) or a topic
USE = {'chest:27': 'lacquer_chest wardrobe wardrobe_upper medicine_cabinet', 'chest:9': 'curio_shelf curio_shelf_upper crockery_shelf silk_shelf cloisonne_vase storage_jar wicker_basket', 'read:jingren': 'book_cabinet', 'read:palace': 'scroll_jar', 'read:painting': 'open_scroll',
       'sit:8': 'dragon_throne', 'sit:11': 'official_chair', 'sit:12': 'drum_stool', 'sit:16': 'silk_couch silk_couch_cushion', 'sit:4': 'bathtub bed_step', 'sit:1': 'dragon_carpet_center dragon_carpet_field dragon_carpet_edge dragon_carpet_corner', 'light': 'palace_lantern palace_floor_lamp stone_lantern crane_candlestick charcoal_brazier', 'incense': 'incense_burner bronze_tripod',
       'cook': 'clay_stove kitchen_stove', 'workbench': 'chopping_table', 'eat': 'food_dishes fruit_plate steamer_stack', 'drink': 'tea_set kang_tea_table', 'go': 'go_board kang_go_table', 'music': 'guqin', 'gong': 'watch_gong', 'clock': 'table_clock', 'write': 'writing_set', 'spin': 'spinning_wheel', 'embroider': 'embroidery_frame', 'grind': 'mortar', 'herbs': 'hanging_herbs',
       'water': 'water_jar gilt_vat well_winch basin_stand', 'robe': 'robe_rack', 'smell': 'bonsai plum_vase flower_tub', 'sweep': 'broom_rack', 'picture': 'painting_landscape painting_flowers calligraphy_fu', 'table': 'rosewood_table rosewood_table_end rosewood_table_middle', 'mirror': 'palace_mirror palace_mirror_crown mirror_stand', 'door': 'palace_door palace_door_lower gate_door palace_door_leaf palace_door_leaf_skirt gate_leaf', 'window': 'palace_window',
       'screen': 'folding_screen_left folding_screen_middle folding_screen_right', 'bed': 'imperial_bed_left imperial_bed_middle imperial_bed_right maid_bed', 'curtain': 'bed_canopy_left bed_canopy_middle bed_canopy_right', 'say': 'board_jing board_ren board_gong gate_board_men gate_board_ren gate_board_jing tablet_wei tablet_gong tablet_de tablet_zan'}
for u, names in USE.items():
    for n in names.split(): DEF[n]['use'] = u
use = lambda n: DEF[n].get('use', '').partition(':')[0]
OFF = dict(lantern_paper='lantern_off', stone_lamp='stone_lamp_off', candle='candle_off', coals='coals_off'); FOOD = ('food', 'greens', 'peach')
def swap(boxes, table):
    import re
    return [b[:6]+(re.sub(r'\w+', lambda q: table.get(q[0], q[0]), b[6]),) for b in boxes]
def states(n):
    """Property values besides facing: name -> (default, values)."""
    u = use(n); return dict(lit=('false' if u == 'cook' else 'true', ('true', 'false'))) if u in ('light', 'incense', 'cook') else dict(open=('true', ('true', 'false'))) if u in ('door', 'curtain', 'screen') else dict(open=('false', ('true', 'false'))) if u in ('window', 'robe') else dict(servings=('3', tuple('0123'))) if u in ('eat', 'go') else dict(occupied=('false', ('true', 'false')), part=('foot', ('head', 'foot'))) if u == 'bed' else {}
def look(n, p):
    """(suffix of the model, its boxes) for the property values p."""
    q = DEF[n]; b = q['boxes']; u = use(n)
    if u == 'bed': return ('_head', q['head']) if p['part'] == 'head' else ('', b)
    if u == 'light' and p['lit'] == 'false': return '_off', swap(b, OFF)
    if u == 'cook' and p['lit'] == 'false': return '_off', swap(b, dict(stove='stove_off'))
    if u == 'curtain' and p['open'] == 'false': return '_drawn', q['alt']
    if u == 'door' and (p['open'] == 'true') == (n in ('palace_door', 'palace_door_lower', 'gate_door')): return '_away', []           # an open door is folded beside the opening
    if u == 'window' and p['open'] == 'true': return '_open', [(0, 14, 6, 16, 16, 10, 'lacquer'), (0, 0, 6, 1, 14, 10, 'lacquer'), (15, 0, 6, 16, 14, 10, 'lacquer'), (0, 0, 6, 16, 1, 10, 'lacquer'), (1, 13, -7, 15, 14, 6, 't=lattice,d=lattice,*=lacquer')]
    if u == 'screen' and p['open'] == 'false': return '_folded', [(1, 0, 0, 3, 16, 16, b[0][6]), (1, 16, 0, 3, 32, 16, b[1][6]), (4, 0, 0, 6, 16, 16, 'gold'), (4, 16, 0, 6, 32, 16, 'gold')]
    if u == 'robe' and p['open'] == 'true': return '_empty', b[:4]
    if u == 'eat' and p['servings'] == '0': return '_empty', [x for x in b if x[6] not in FOOD]
    if u == 'go' and p['servings'] != '3': return '_'+p['servings'], swap(b, dict(go_board='go_board_'+p['servings']))
    return '', b
def combos(n):
    out = [{}]
    for k, (_, vs) in states(n).items(): out = [dict(c, **{k: v}) for c in out for v in vs]
    return out
ALIAS = dict(paper='cotton_white', straw_board='wicker', herb_mix='greens')
LETTER = dict(f='north', b='south', r='west', l='east', t='up', d='down'); ROT = dict(north=0, east=90, south=180, west=270)
# --- files
def faces(mat):
    """Texture and stretch flag of the six faces."""
    d = {}; rest = mat if '=' not in mat else None
    for q in mat.split(',') if '=' in mat else []:
        k, v = q.split('=')
        if k == '*': rest = v
        else: d[LETTER[k]] = v
    return {n: (ALIAS.get((v := d.get(n, rest)).rstrip('!'), v.rstrip('!')), v.endswith('!')) for n in LETTER.values()}
def span(a, b): w = b-a; s = a % 16; return (s, s+w) if s+w <= 16 else (0, min(16, w))
def model(name, boxes=None):
    q = DEF[name]; used, els = {}, []; boxes = q['boxes'] if boxes is None else boxes
    if not boxes: return dict(textures=dict(particle=f'{NS}:block/palace/lacquer'))
    for x0, y0, z0, x1, y1, z1, mat in boxes:
        f = {}; v = span(-y1, -y0); u = dict(north=span(-x1, -x0), south=span(x0, x1), west=span(z0, z1), east=span(-z1, -z0), up=span(x0, x1), down=span(x0, x1))
        for n, (t, all_) in faces(mat).items():
            used[t] = 1; w = v if n not in ('up', 'down') else span(z0, z1) if n == 'up' else span(-z1, -z0); e = dict(uv=[0, 0, 16, 16] if all_ else [u[n][0], w[0], u[n][1], w[1]], texture='#'+t); lim = dict(north=z0 == 0, south=z1 == 16, west=x0 == 0, east=x1 == 16, up=y1 == 16, down=y0 == 0)[n]
            if lim and q['full']: e['cullface'] = n
            f[n] = e
        els.append({'from': [x0, y0, z0], 'to': [x1, y1, z1], 'faces': f})
    path = lambda k: 'minecraft:block/'+k[3:] if k.startswith('mc:') else f'{NS}:block/palace/{k}'; key = lambda k: k.replace(':', '_'); t = {key(k): path(k) for k in used}; t['particle'] = path(next(iter(used)))
    for e in els:
        for q_ in e['faces'].values(): q_['texture'] = '#'+key(q_['texture'][1:])
    return dict(parent='minecraft:block/block', textures=t, elements=els)
def clip(b): c = [max(0, min(16, v)) for v in b[:6]]; return c if all(c[i] < c[i+3] for i in range(3)) else None
def shape(name, boxes=None):
    """Collision and outline in the block's own cell, front to the north."""
    q = DEF[name]; bs = [clip(b) for b in (boxes or q['col'] or q['boxes'])]; bs = [b for b in bs if b]
    if not boxes and q['col'] or len(bs) == 1: return [list(b) for b in bs]
    return [[min(b[i] for b in bs) for i in range(3)]+[max(b[i] for b in bs) for i in range(3, 6)]]
def files():
    out = {}; J = lambda p, d: out.__setitem__(p, json.dumps(d, indent=1, ensure_ascii=False)+'\n'); A = f'assets/{NS}/'
    for n, q in DEF.items():
        v = {}
        for c in combos(n):
            suffix, b = look(n, c); J(A+f'models/block/palace/{n}{suffix}.json', model(n, b))
            for f, y in ROT.items(): v[','.join(f'{k}={x}' for k, x in sorted(dict(c, facing=f).items()) if k != 'occupied')] = dict(model=f'{NS}:block/palace/{n}{suffix}', **({'y': y} if y else {}))
        J(A+f'blockstates/{n}.json', dict(variants=v)); item = n+(look(n, {k: d for k, (d, _) in states(n).items()})[0] if n not in ('palace_door', 'palace_door_lower', 'gate_door') else ''); J(A+f'models/item/{n}.json', dict(parent=f'{NS}:block/palace/{item}'))
        cond = [dict(condition='minecraft:survives_explosion')]+([dict(condition='minecraft:block_state_property', block=f'{NS}:{n}', properties=dict(part='head'))] if use(n) == 'bed' else []); J(f'data/{NS}/loot_table/blocks/{n}.json', dict(type='minecraft:block', pools=[dict(rolls=1, entries=[dict(type='minecraft:item', name=f'{NS}:{n}')], conditions=cond)]))
    J(f'data/{NS}/palace_blocks.json', dict(note='Read by the mod when it registers the family; shapes face north', blocks={n: dict(use=q.get('use', ''), light=q['light'], sound=q['sound'], full=q['full'], soft=q['soft'], cutout=q['cutout'], shape=shape(n), **({'folded': shape(n, look(n, dict(open='false'))[1])} if use(n) == 'screen' else {})) for n, q in DEF.items()}))
    J(A+'models/item/dragon_robe.json', dict(parent='minecraft:item/generated', textures=dict(layer0=f'{NS}:item/dragon_robe')))
    J('LANG_ADDITIONS.json', dict(id_id={f'block.{NS}.{n}': q['id'] for n, q in DEF.items()}, en_us={f'block.{NS}.{n}': q['en'] for n, q in DEF.items()})); return out
def write(P):
    import palace_textures as pt
    P = Path(P)
    for f, t in files().items(): (P/f).parent.mkdir(parents=True, exist_ok=True); (P/f).write_text(t, encoding='utf-8', newline='\n')
    d = P/f'assets/{NS}/textures/block/palace'; d.mkdir(parents=True, exist_ok=True); T = pt.textures(); used = {t for n in DEF for c in combos(n) for b in look(n, c)[1] for t, _ in faces(b[6]).values()}; assert used <= set(T), used-set(T)
    for k in sorted(k for k in used if not k.startswith('mc:')): T[k].save(d/(k+'.png'), optimize=True)
    (P/f'assets/{NS}/textures/item').mkdir(parents=True, exist_ok=True); (P/f'assets/{NS}/textures/models/armor').mkdir(parents=True, exist_ok=True); pt.robe_item().save(P/f'assets/{NS}/textures/item/dragon_robe.png', optimize=True); pt.robe_armour().save(P/f'assets/{NS}/textures/models/armor/dragon_robe_layer_1.png', optimize=True)
    return len(used), sorted(set(T)-used)
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); print(len(DEF), 'blok', write(sys.argv[sys.argv.index('--out')+1]))
