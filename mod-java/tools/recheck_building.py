"""Reads the production world a second time, apart from production_build.py and from the mod, and counts every block of Jingren Gong. Changes nothing.

  python tools/recheck_building.py [OUT.json]

The place is written out here, the ground is a rule of its own, and the blueprint is decoded again. Every cell that differs from the ground must belong to the blueprint."""
import collections, json, os, sys
import numpy as np
import compare_worlds as cw, production_build as pb
X0, Z0, W, D = 24009-39, -2359-48, 79, 95
def ground(y): return "minecraft:air" if y > 64 else "minecraft:grass_block[snowy=false]" if y == 64 else "minecraft:dirt" if y > 54 else "minecraft:stone" if y >= 0 else "minecraft:deepslate[axis=y]" if y > -64 else "minecraft:bedrock"
def split(s): n, _, p = s.partition("["); return n, set(p[:-1].split(",")) if p else set()
def fits(want, have): (a, p), (b, q) = split(want), split(have); return a == b and p <= q
def main():
    world = os.path.join(pb.HOME, "saves", pb.FOLDER); d = json.load(open(pb.BLUE, encoding="utf-8")); want = {(X0+x+i, int(y), Z0+z): d["palette"][k] for y, runs in d["layers"].items() for z, x, n, k, *_ in runs for i in range(n)}; changed, chunks, data = {}, 0, collections.Counter(); air = np.full(4096, cw.number({"Name": "minecraft:air"}))
    for cx, cz, c in cw.chunks(world):
        b = cw.blocks(c); full = c["Status"] == "minecraft:full"; chunks += full; name = {v: k for k, v in cw.NAMES.items()}
        for sy in range(-4, 20):
            v = b.get(sy, air)
            for y in range(16):
                layer = v[y*256:y*256+256]
                for i in np.flatnonzero(layer != cw.NAMES.get(ground(sy*16+y), -1)):
                    if full or name[int(layer[i])] != "minecraft:air": changed[cx*16+int(i) % 16, sy*16+y, cz*16+int(i)//16] = name[int(layer[i])]
        for e in c.get("block_entities", []): data[e["id"]] += 1
    solid = {p: s for p, s in want.items() if split(s)[0] != "minecraft:air"}; wrong = [p for p, s in want.items() if not fits(s, changed.get(p, ground(p[1])))]; inside = lambda p: X0 <= p[0] < X0+W and Z0 <= p[2] < Z0+D
    r = dict(chunks_read=chunks, blocks_in_the_blueprint=len(solid), blocks_right=sum(p not in set(wrong) for p in solid), cells_wrong=len(wrong), changed_outside_the_footprint=sum(not inside(p) for p in changed), changed_inside_but_not_in_the_blueprint=sum(inside(p) and p not in want for p in changed), lowest=[min(p[i] for p in solid) for i in range(3)], highest=[max(p[i] for p in solid) for i in range(3)], custom_blocks=sum(s.startswith("empires:") for s in solid.values()), blocks_that_hold_data=dict(sorted(data.items())))
    print(json.dumps(r, indent=1))
    if len(sys.argv) > 1: open(sys.argv[1], "w", encoding="utf-8", newline="\n").write(json.dumps(r, indent=1)+"\n")
    return 0 if r["blocks_right"] == len(solid) and not wrong and not r["changed_outside_the_footprint"] and not r["changed_inside_but_not_in_the_blueprint"] else 1
if __name__ == "__main__": sys.exit(main())
