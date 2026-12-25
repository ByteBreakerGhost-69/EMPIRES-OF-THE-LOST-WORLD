"""Compares a copy with the flat world it came from, block by block, from the files alone: no Minecraft, no mod.

  python tools/compare_worlds.py ORIGINAL COPY [--out FILE.json]

Every chunk of the original must be flat ground of one kind; that column is the measure for all chunks of the copy, also for those that were generated later.
It counts blocks that differ, block entities, stored entities, block light that is left over, and settings of the world that changed. Both folders are only read."""
import gzip, json, math, os, struct, sys, zlib
import numpy as np
import world_files as wf
class Tag:
    """A small, quick reader of uncompressed NBT; arrays come as numpy."""
    def __init__(s, b): s.b, s.i = b, 0
    def text(s): n = struct.unpack_from(">H", s.b, s.i)[0]; r = s.b[s.i+2:s.i+2+n].decode("utf8", "replace"); s.i += 2+n; return r
    def num(s, f, n): r = struct.unpack_from(f, s.b, s.i)[0]; s.i += n; return r
    def array(s, t, n): c = s.num(">i", 4); r = np.frombuffer(s.b, t, c, s.i); s.i += c*n; return r
    def value(s, t):
        if t == 10:
            d = {}
            while (k := s.b[s.i]): s.i += 1; name = s.text(); d[name] = s.value(k)
            s.i += 1; return d
        if t == 9: k = s.b[s.i]; s.i += 1; return [s.value(k) for _ in range(s.num(">i", 4))]
        if t == 8: return s.text()
        if t in (7, 11, 12): return s.array({7: ">i1", 11: ">i4", 12: ">i8"}[t], {7: 1, 11: 4, 12: 8}[t])
        return s.num(*{1: (">b", 1), 2: (">h", 2), 3: (">i", 4), 4: (">q", 8), 5: (">f", 4), 6: (">d", 8)}[t])
def root(b): t = Tag(b); t.i = 1; t.text(); return t.value(10)
def chunks(folder, kind="region"):
    """(chunk x, chunk z, data) of every chunk stored in region/, entities/ or poi/."""
    d = os.path.join(folder, kind)
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if not f.endswith(".mca"): continue
        rx, rz = map(int, f.split(".")[1:3]); b = open(os.path.join(d, f), "rb").read()
        if len(b) < 8192: continue
        for i in range(1024):
            e = struct.unpack_from(">I", b, i*4)[0]
            if not e >> 8: continue
            o = (e >> 8)*4096; n, c = struct.unpack_from(">IB", b, o); raw = b[o+5:o+4+n]; yield rx*32+i % 32, rz*32+i//32, root(zlib.decompress(raw) if c == 2 else gzip.decompress(raw) if c == 1 else raw)
NAMES = {}
def number(p): k = p["Name"]+("["+",".join(f"{a}={b}" for a, b in sorted(p["Properties"].items()))+"]" if "Properties" in p else ""); return NAMES.setdefault(k, len(NAMES))
def blocks(c):
    """Blocks of a chunk as {section y: 4096 numbers}; a section that is not stored is air."""
    out = {}
    for s in c.get("sections", []):
        q = s.get("block_states")
        if not q: continue
        pal = np.array([number(p) for p in q["palette"]])
        if len(pal) == 1: out[s["Y"]] = np.full(4096, pal[0]); continue
        bits = max(4, math.ceil(math.log2(len(pal)))); per = 64//bits; L = q["data"].astype(np.uint64); v = ((L[:, None] >> (np.arange(per, dtype=np.uint64)*np.uint64(bits))) & np.uint64((1 << bits)-1)).reshape(-1)[:4096]; out[s["Y"]] = pal[v.astype(int)]
    return out
def compare(original, copy, building=None):
    """With a building, (cells, area), its cells must hold the building and every other cell the original; grass under it may have turned to dirt."""
    air = number({"Name": "minecraft:air"}); flat = None; n0 = 0
    for x, z, c in chunks(original):
        if c["Status"] != "minecraft:full": continue
        b = blocks(c); n0 += 1; layers = {y: v.reshape(16, 256) for y, v in b.items()}
        if not all((v == v[:, :1]).all() for v in layers.values()): sys.exit(f"The original is not flat in chunk {x} {z}")
        col = {y: tuple(v[:, 0]) for y, v in layers.items() if (v != air).any()}
        if flat is None: flat = col
        elif col != flat: sys.exit(f"The original has different layers in chunk {x} {z}")
    r = dict(original_chunks=n0, layers={str(y): [k for k, v in NAMES.items() if v in set(col)] for y, col in flat.items()}, chunks_compared=0, unfinished_chunks=0, blocks_compared=0, different_blocks=0, examples=[], block_entities=0, entities=0, sections_with_block_light=0, points_of_interest=0, building_cells_right=0, building_cells_wrong=0, building_cells_still_old=0, grass_turned_to_dirt=0, wrong_examples=[], foreign_examples=[]); full = {y: np.repeat(np.array(c), 256) for y, c in flat.items()}; empty = np.full(4096, air)
    places = {}; area = building[1] if building else None; grass, dirt = number({"Name": "minecraft:grass_block", "Properties": {"snowy": "false"}}), number({"Name": "minecraft:dirt"})
    if building:
        for (x, y, z), s in building[0].items(): places.setdefault((x >> 4, z >> 4), {}).setdefault(y >> 4, []).append(((y & 15) << 8 | (z & 15) << 4 | x & 15, s))
    for x, z, c in chunks(copy):
        done = c["Status"] == "minecraft:full"; b = blocks(c); mine = places.pop((x, z), {}) if done else {}; r["chunks_compared" if done else "unfinished_chunks"] += 1
        for y in (range(-4, 20) if done else sorted(b)):
            have, want = b.get(y, empty), full.get(y, empty); bad = have != want
            if y in mine:                                          # the cells of the building are judged by the blueprint, not by the old ground
                back = {v: k for k, v in NAMES.items()}
                for i, (name, props) in mine[y]:
                    n = back[int(have[i])]; got = dict(q.split("=") for q in n[n.index("[")+1:-1].split(",")) if "[" in n else {}; right = n.split("[")[0] == name and all(got.get(k) == v for k, v in props.items()); r["building_cells_right" if right else "building_cells_wrong"] += 1; bad[i] = False; r["building_cells_still_old"] += not right and bool(have[i] == want[i] or have[i] == dirt and want[i] == grass)
                    if not right and not (have[i] == want[i] or have[i] == dirt and want[i] == grass) and len(r["foreign_examples"]) < 3: r["foreign_examples"].append(f"{x*16+i % 16} {y*16+i//256} {z*16+i//16 % 16} {n}")
                    if not right and len(r["wrong_examples"]) < 8: r["wrong_examples"].append(f"{x*16+i % 16} {y*16+i//256} {z*16+i//16 % 16}: {n} instead of {name}{props or ''}")
            if area and done and y == 4 and x*16 < area[2] and x*16+16 > area[0] and z*16 < area[3] and z*16+16 > area[1]:
                i = np.arange(4096); wx, wz = x*16+i % 16, z*16+i//16 % 16; turned = bad & (have == dirt) & (want == grass) & (wx >= area[0]) & (wx < area[2]) & (wz >= area[1]) & (wz < area[3]); r["grass_turned_to_dirt"] += int(turned.sum()); bad = bad & ~turned
            if not done: bad &= have != air                     # a chunk at the edge that the game had not finished: empty, or already the right layer
            r["blocks_compared"] += 4096
            if bad.any():
                r["different_blocks"] += int(bad.sum()); back = {v: k for k, v in NAMES.items()}
                for i in np.flatnonzero(bad)[:max(0, 8-len(r["examples"]))]: r["examples"].append(f"{x*16+int(i) % 16} {y*16+int(i)//256} {z*16+int(i)//16 % 16}: {back[int(have[i])]} instead of {back[int(want[i])]}")
        r["block_entities"] += len(c.get("block_entities", [])); r["sections_with_block_light"] += sum(bool(np.any(s["BlockLight"])) for s in c.get("sections", []) if "BlockLight" in s)
    for x, z, c in chunks(copy, "entities"): r["entities"] += len(c.get("Entities", []))
    for x, z, c in chunks(copy, "poi"): r["points_of_interest"] += sum(len(s.get("Records", [])) for s in c.get("Sections", {}).values())
    a, b = (wf.nbt(os.path.join(p, "level.dat"))["Data"] for p in (original, copy)); r["world_settings_changed"] = sorted(k for k in ("WorldGenSettings", "SpawnX", "SpawnY", "SpawnZ", "DataVersion", "Difficulty", "GameType", "allowCommands", "GameRules") if a.get(k) != b.get(k))
    lost = sum(len(v) for q in places.values() for v in q.values()); r["building_cells_wrong"] += lost; r["building_cells_still_old"] += lost          # a chunk that was never stored will be made anew as the old ground
    r["same_as_original"] = r["different_blocks"] == 0 and r["entities"] == 0 and not r["world_settings_changed"] and (r["block_entities"] == 0 if not building else r["building_cells_wrong"] == 0 and r["building_cells_right"] == len(building[0]))
    r["left_by_the_tool"] = sorted(os.listdir(os.path.join(copy, "empires_construction"))) if os.path.isdir(os.path.join(copy, "empires_construction")) else []; return r
if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    r = compare(sys.argv[1], sys.argv[2]); print(json.dumps(r, indent=1))
    if "--out" in sys.argv: json.dump(r, open(sys.argv[sys.argv.index("--out")+1], "w", encoding="utf-8", newline="\n"), indent=1)
    sys.exit(0 if r["same_as_original"] else 1)
