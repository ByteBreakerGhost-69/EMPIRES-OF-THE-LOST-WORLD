"""Compares a copy with the world it came from, block by block, from the files alone: no Minecraft, no mod.

  python tools/compare_worlds.py ORIGINAL COPY [--out FILE.json]

The original may be empty or full of buildings. A chunk that both have must hold the same blocks and the same things inside its blocks; a chunk that only the copy has must be the plain ground that the world generator makes.
With a new building, (cells, area), its own cells are judged by its blueprint and everything else by the original. Creatures are known by their number, not by their place. Both folders are only read."""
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
def chunks(folder, kind="region", only=None):
    """(chunk x, chunk z, data) of every chunk stored in region/, entities/ or poi/, or only of those that are asked for."""
    d = os.path.join(folder, kind)
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if not f.endswith(".mca"): continue
        rx, rz = map(int, f.split(".")[1:3])
        if only is not None and not any((x >> 5, z >> 5) == (rx, rz) for x, z in only): continue
        b = open(os.path.join(d, f), "rb").read()
        if len(b) < 8192: continue
        for i in range(1024):
            e = struct.unpack_from(">I", b, i*4)[0]; x, z = rx*32+i % 32, rz*32+i//32
            if not e >> 8 or only is not None and (x, z) not in only: continue
            o = (e >> 8)*4096; n, c = struct.unpack_from(">IB", b, o); raw = b[o+5:o+4+n]; yield x, z, root(zlib.decompress(raw) if c == 2 else gzip.decompress(raw) if c == 1 else raw)
NAMES, BACK = {}, []
def name_number(k):
    if k not in NAMES: NAMES[k] = len(NAMES); BACK.append(k)
    return NAMES[k]
def number(p): return name_number(p["Name"]+("["+",".join(f"{a}={b}" for a, b in sorted(p["Properties"].items()))+"]" if "Properties" in p else ""))
AIR, GRASS, DIRT = name_number("minecraft:air"), name_number("minecraft:grass_block[snowy=false]"), name_number("minecraft:dirt")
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
def ground(folder):
    """The plain ground of the world, {y: block number}, as its generator lays it: read from level.dat, so that no chunk has to be empty."""
    g = wf.nbt(os.path.join(folder, "level.dat"))["Data"]["WorldGenSettings"]["dimensions"]["minecraft:overworld"]["generator"]
    if g["type"] != "minecraft:flat": raise ValueError("The generator of this world is not flat: "+g["type"])
    y, out = -64, {}
    for q in g["settings"]["layers"]:
        n = {"minecraft:grass_block": "minecraft:grass_block[snowy=false]", "minecraft:deepslate": "minecraft:deepslate[axis=y]"}.get(q["block"], q["block"])
        for _ in range(q["height"]): out[y] = name_number(n); y += 1
    return out
def plain(folder):
    """A chunk of that ground, section by section."""
    g = ground(folder); return {sy: np.repeat(np.array([g.get(sy*16+y, AIR) for y in range(16)]), 256) for sy in range(-4, 20)}
def things(c): return {(e["x"], e["y"], e["z"]): repr(sorted((k, str(v)) for k, v in e.items() if k != "keepPacked")) for e in c.get("block_entities", [])}
def fits(have, name, props): n, _, p = BACK[have].partition("["); return n == name and (not props or props.items() <= dict(q.split("=") for q in p[:-1].split(",")).items() if p else not props)
def window(folder, x0, z0, x1, z1, y0, y1):
    """Block numbers [y, z, x] of a part of the world; what is not stored yet is plain ground."""
    a = np.empty((y1-y0, z1-z0, x1-x0), int); g = ground(folder)
    for y in range(y0, y1): a[y-y0] = g.get(y, AIR)
    for cx, cz, c in chunks(folder, only={(x, z) for x in range(x0 >> 4, (x1-1 >> 4)+1) for z in range(z0 >> 4, (z1-1 >> 4)+1)}):
        if c["Status"] != "minecraft:full": continue
        b = blocks(c); X0, X1, Z0, Z1 = max(x0, cx*16), min(x1, cx*16+16), max(z0, cz*16), min(z1, cz*16+16)
        for y in range(y0, y1): q = b.get(y >> 4); a[y-y0, Z0-z0:Z1-z0, X0-x0:X1-x0] = AIR if q is None else q.reshape(16, 16, 16)[y & 15, Z0 & 15:(Z1-1 & 15)+1, X0 & 15:(X1-1 & 15)+1]
    return a
def compare(original, copy, building=None):
    """With a building its cells must hold the building and every other cell the original; bare grass inside its area may have turned to dirt."""
    flat = plain(original); was = {}; empty = np.full(4096, AIR)
    for x, z, c in chunks(original):
        if c["Status"] == "minecraft:full": was[x, z] = (blocks(c), things(c))
    r = dict(original_chunks=len(was), chunks_compared=0, chunks_new=0, unfinished_chunks=0, chunks_lost=0, blocks_compared=0, different_blocks=0, examples=[], block_entities=0, block_entities_changed=0, block_entity_examples=[], entities=0, entities_lost=0, entities_new=0, building_cells_right=0, building_cells_wrong=0, building_cells_still_old=0, grass_turned_to_dirt=0, wrong_examples=[], foreign_examples=[]); places = {}; area = building[1] if building else None; missing = set(was)
    if building:
        for (x, y, z), s in building[0].items(): places.setdefault((x >> 4, z >> 4), {}).setdefault(y >> 4, []).append(((y & 15) << 8 | (z & 15) << 4 | x & 15, s))
    for x, z, c in chunks(copy):
        done = c["Status"] == "minecraft:full"; b = blocks(c); old, inside = was.get((x, z), (None, {}))
        if not done and old is not None: continue                    # the original has it finished, the copy does not: lost
        missing.discard((x, z)); mine = places.pop((x, z), {}) if done else {}; r["chunks_compared" if done else "unfinished_chunks"] += 1; r["chunks_new"] += done and old is None; own = set()
        for y in (range(-4, 20) if done else sorted(b)):
            have, want = b.get(y, empty), (flat if old is None else old).get(y, empty); bad = have != want; r["blocks_compared"] += 4096
            if not done: bad &= have != AIR                          # a chunk at the edge that the game had not finished: empty, or already the right layer
            for i, (name, props) in mine.get(y, ()):
                own.add((x*16+i % 16, y*16+i//256, z*16+i//16 % 16)); right = fits(int(have[i]), name, props); same = bool(have[i] == want[i] or have[i] == DIRT and want[i] == GRASS); r["building_cells_right" if right else "building_cells_wrong"] += 1; bad[i] = False; r["building_cells_still_old"] += not right and same
                for key, on, most in (("wrong_examples", not right, 8), ("foreign_examples", not right and not same, 3)):
                    if on and len(r[key]) < most: r[key].append(f"{x*16+i % 16} {y*16+i//256} {z*16+i//16 % 16}: {BACK[int(have[i])]} instead of {name}{props or ''}")
            if not bad.any(): continue
            i = np.flatnonzero(bad); wx, wz = x*16+i % 16, z*16+i//16 % 16
            if area: turned = (have[i] == DIRT) & (want[i] == GRASS) & (wx >= area[0]) & (wx < area[2]) & (wz >= area[1]) & (wz < area[3]); r["grass_turned_to_dirt"] += int(turned.sum()); i = i[~turned]
            r["different_blocks"] += len(i)
            for q in i[:max(0, 8-len(r["examples"]))]: r["examples"].append(f"{x*16+int(q) % 16} {y*16+int(q)//256} {z*16+int(q)//16 % 16}: {BACK[int(have[q])]} instead of {BACK[int(want[q])]}")
        now = things(c); r["block_entities"] += len(now)
        for p in {k for k in set(now) | set(inside) if now.get(k) != inside.get(k)}-own:
            r["block_entities_changed"] += 1
            if len(r["block_entity_examples"]) < 3: r["block_entity_examples"].append(" ".join(map(str, p)))
    lost = sum(len(v) for q in places.values() for v in q.values()); r["building_cells_wrong"] += lost; r["building_cells_still_old"] += lost          # a chunk that was never stored will be made anew as the old ground
    r["chunks_lost"] = len(missing); a, b = ({str(list(e["UUID"])): e for _, _, c in chunks(f, "entities") for e in c.get("Entities", [])} for f in (original, copy)); r["entities"], r["entities_lost"], r["entities_new"] = len(b), len(set(a)-set(b)), len(set(b)-set(a)); r["entity_examples"] = [f"{q.get('id')} at {' '.join(str(round(float(v))) for v in q['Pos'])} {' '.join(q.get('Tags', []))}".strip() for q in [b[k] for k in sorted(set(b)-set(a))]+[a[k] for k in sorted(set(a)-set(b))]][:3]
    a, b = (wf.nbt(os.path.join(p, "level.dat"))["Data"] for p in (original, copy)); r["world_settings_changed"] = sorted(k for k in ("WorldGenSettings", "SpawnX", "SpawnY", "SpawnZ", "DataVersion", "Difficulty", "GameType", "allowCommands", "GameRules") if a.get(k) != b.get(k))
    r["surroundings_as_before"] = not (r["different_blocks"] or r["block_entities_changed"] or r["chunks_lost"] or r["entities_lost"] or r["entities_new"]); r["blocks_as_wanted"] = r["surroundings_as_before"] and (not building or r["building_cells_wrong"] == 0 and r["building_cells_right"] == len(building[0])); r["same_as_original"] = r["blocks_as_wanted"] and not r["world_settings_changed"]
    r["left_by_the_tool"] = sorted(os.listdir(os.path.join(copy, "empires_construction"))) if os.path.isdir(os.path.join(copy, "empires_construction")) else []; return r
if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    r = compare(sys.argv[1], sys.argv[2]); print(json.dumps(r, indent=1))
    if "--out" in sys.argv: json.dump(r, open(sys.argv[sys.argv.index("--out")+1], "w", encoding="utf-8", newline="\n"), indent=1)
    sys.exit(0 if r["same_as_original"] else 1)
