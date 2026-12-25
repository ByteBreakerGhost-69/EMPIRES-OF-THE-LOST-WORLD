"""Reads the production world a second time, apart from production_build.py and from the mod, and counts every block of every building that stands. Changes nothing.

  python tools/recheck_building.py [OUT.json] [--world FOLDER]

The ground is a rule of its own, and the blueprints are decoded again. Every cell that differs from the ground must belong to one of the buildings on record."""
import collections, json, os, sys
import numpy as np
import buildings as bd, compare_worlds as cw, production_build as pb
def ground(y): return "minecraft:air" if y > 64 else "minecraft:grass_block[snowy=false]" if y == 64 else "minecraft:dirt" if y > 54 else "minecraft:stone" if y >= 0 else "minecraft:deepslate[axis=y]" if y > -64 else "minecraft:bedrock"
def split(s): n, _, p = s.partition("["); return n, set(p[:-1].split(",")) if p else set()
def fits(want, have): (a, p), (b, q) = split(want), split(have); return a == b and p <= q
def read(world, standing):
    changed, chunks, data = {}, 0, collections.Counter(); air = np.full(4096, cw.number({"Name": "minecraft:air"})); ground_ = {y: cw.name_number(ground(y)) for y in range(-64, 320)}
    for cx, cz, c in cw.chunks(world):
        b = cw.blocks(c); full = c["Status"] == "minecraft:full"; chunks += full
        for sy in range(-4, 20):
            v = b.get(sy, air); g = np.repeat(np.array([ground_[sy*16+y] for y in range(16)]), 256)
            for i in np.flatnonzero(v != g):
                n = cw.BACK[int(v[i])]
                if full or n != "minecraft:air": changed[cx*16+int(i) % 16, sy*16+int(i)//256, cz*16+int(i)//16 % 16] = n
        for e in c.get("block_entities", []): data[e["id"]] += 1
    out, owned = {}, set()
    for b in standing:
        d = bd.blueprint(b.blueprint); a = b.record["anchor"]; X, Z = a["x"]-a["in_blueprint"][0], a["z"]-a["in_blueprint"][1]; want = {(X+x+i, int(y)+b.y-64, Z+z): d["palette"][k] for y, runs in d["layers"].items() for z, x, n, k, *_ in runs for i in range(n)}; solid = {p: s for p, s in want.items() if split(s)[0] != "minecraft:air"}; wrong = {p for p, s in want.items() if not fits(s, changed.get(p, ground(p[1])))}; owned |= set(want)
        out[b.id] = dict(blocks_in_the_blueprint=len(solid), blocks_right=sum(p not in wrong for p in solid), cells_wrong=len(wrong), lowest=[min(p[i] for p in solid) for i in range(3)], highest=[max(p[i] for p in solid) for i in range(3)], custom_blocks=sum(s.startswith("empires:") for s in solid.values()))
    strange = [p for p in changed if p not in owned]; return dict(chunks_read=chunks, buildings=out, changed_but_in_no_building=len(strange), examples=[" ".join(map(str, p))+" "+changed[p] for p in strange[:3]], blocks_that_hold_data=dict(sorted(data.items())))
def main():
    r = read(sys.argv[sys.argv.index("--world")+1] if "--world" in sys.argv else pb.at(pb.HOME), bd.standing()); print(json.dumps(r, indent=1))
    if len(sys.argv) > 1 and not sys.argv[1].startswith("--"): open(sys.argv[1], "w", encoding="utf-8", newline="\n").write(json.dumps(r, indent=1)+"\n")
    return 0 if r["buildings"] and not r["changed_but_in_no_building"] and all(q["blocks_right"] == q["blocks_in_the_blueprint"] and not q["cells_wrong"] for q in r["buildings"].values()) else 1
if __name__ == "__main__": sys.exit(main())
