"""Developer tool: writes BLOCK_FACTS.json (properties, light, average colour) for the vanilla blocks in the blueprint.
Needs a dump of the Minecraft 1.21.1 block classes (id|light|property=values|...) and the client jar; neither is stored in this repository. Usage: block_facts.py DUMP CLIENT_JAR"""
import io, json, re, sys, zipfile
from pathlib import Path
from PIL import Image
import jingren_model as m
def main(dump, jar):
    rows = {q[0]: q[1:] for q in (l.split('|') for l in Path(dump).read_text().splitlines())}; z = zipfile.ZipFile(jar); names = set(z.namelist()); out = {}
    J = lambda p: json.loads(z.read(f'assets/minecraft/{p}.json'))
    def model(n):
        d = J('models/'+n.split(':')[-1]); t = {}
        if 'parent' in d and not d['parent'].split(':')[-1].startswith(('builtin', 'block/block')): t = model(d['parent'])
        t.update(d.get('textures', {})); return t
    def colour(n):
        b = J(f'blockstates/{n}'); v = next(iter(b['variants'].values())) if 'variants' in b else b['multipart'][0]['apply']; v = v[0] if isinstance(v, list) else v; t = model(v['model']); c = []
        for k in ('side', 'texture', 'all', 'top', 'end', 'particle'):
            q = t.get(k)
            while q and q.startswith('#'): q = t.get(q[1:])
            if q and f'assets/minecraft/textures/{q.split(":")[-1]}.png' in names:
                im = Image.open(io.BytesIO(z.read(f'assets/minecraft/textures/{q.split(":")[-1]}.png'))).convert('RGBA'); px = [p for p in im.crop((0, 0, im.width, im.width)).getdata() if p[3] > 128]
                if px: return [round(sum(p[i] for p in px)/len(px)) for i in range(3)]
    FIX = {'water': [48, 90, 200], 'oak_leaves': [72, 120, 48], 'grass_block': [110, 160, 75], 'air': None, 'white_stained_glass': [238, 236, 226], 'red_bed': [160, 30, 30], 'white_bed': [225, 225, 220], 'chest': [150, 105, 45], 'decorated_pot': [150, 80, 60], 'potted_azalea_bush': [100, 135, 55], 'lantern': [250, 190, 90], 'dark_oak_wall_sign': [60, 40, 20]}
    for n in sorted({s.partition('[')[0] for s in {v[0] for v in m.build().values()}} | {'minecraft:air'}):
        if n.startswith('empires:'): continue
        k = n.split(':')[1]; q = rows[n]; out[n] = dict(light=int(q[0]), properties={a.split('=')[0]: a.split('=')[1].split(',') for a in q[1:]}, colour=FIX[k] if k in FIX else colour(k))
    Path(__file__).with_name('BLOCK_FACTS.json').write_text(json.dumps(dict(minecraft='1.21.1', data_version=3955, source='Minecraft 1.21.1 block classes and client textures (average colour only)', blocks=out), indent=1)+'\n', encoding='utf-8', newline='\n'); print(len(out), [k for k, v in out.items() if not v['colour']])
if __name__ == '__main__': main(*sys.argv[1:3])
