"""May this building stand here? Looks at the place in the records and in the files of the world. Reads only, moves nothing.

  python tools/site_check.py BUILDING [--world FOLDER]        BUILDING is an id in the placement manifest, or the file of a trial

Checked are the coordinates, the height, the footprint, every building that stands or is planned, the lanes between them, and whether every gate can still be reached. Any open point stops a construction. A building that stands is never moved to make room.
Two numbers are working figures of the project and no historical facts: the least width of a lane, 5, from the readiness report, and the least width of a way to a gate, 3. A smaller lane needs a decision of the owner, written into the placement as approved_gaps."""
import collections, json, os, sys
import numpy as np
import buildings as bd, compare_worlds as cw, world_files as wf
LANE, WAY, EDGE, AROUND = 5, 3, 2, 24
COURT, BOTTOM, TOP, MARGIN = 64, -64, 320, 16
PALACE = (23249, -2764, 24509, -1168)          # outer faces of the palace wall, ADR-002
STEP = dict(north=(0, -1), south=(0, 1), west=(-1, 0), east=(1, 0))
SOLID = {"minecraft:grass_block[snowy=false]", "minecraft:dirt", "minecraft:stone", "minecraft:deepslate[axis=y]", "minecraft:bedrock"}
def gap(a, b):
    """Free blocks between two boxes; below zero when they cover each other."""
    d = [max(a[i]-b[i+2], b[i]-a[i+2]) for i in (0, 1)]; return max(d) if max(d) >= 0 else -1
def coordinates(b):
    d = bd.blueprint(b.blueprint); bad, r = [], b.record; w, l = b.area[2]-b.area[0], b.area[3]-b.area[1]; size = (d["bounds"]["x"][1], d["bounds"]["z"][1]); a = r["anchor"]; e = bd.load(os.path.join(bd.PLAN, "WORLD-CONFIG.json"))["java_envelopes"]["qing_empire"]
    if b.rotation != "NONE": bad.append(f"rotation {b.rotation}: the tool builds only along the grid as drawn")
    if (w, l) != size or (r["area"]["width_x"], r["area"]["length_z"]) != size: bad.append(f"the area is {w} x {l}, the blueprint {size[0]} x {size[1]}")
    if (b.x+a["in_blueprint"][0], b.z+a["in_blueprint"][1]) != (a["x"], a["z"]): bad.append("the anchor and the corner of the area do not belong together")
    if a.get("capital_local"):
        k = bd.load(bd.MANIFEST)["capital_to_world"]
        if (a["capital_local"][0]+k["x"], a["capital_local"][1]+k["z"]) != (a["x"], a["z"]): bad.append("the coordinates of the capital and of the world differ")
    if (b.sha, r["geometry_revision"], b.record["structure_id"] if b.status == "SIMULATION" else d["structure_id"]) != (d["sha256_expected"], d["geometry_revision"], b.id): bad.append("the placement was made for another blueprint or revision")
    if not (e["x_min"] <= b.x and b.area[2] <= e["x_max"] and e["z_min"] <= b.z and b.area[3] <= e["z_max"]): bad.append("outside the area of the Qing empire")
    if (b.id.startswith("qing:forbidden_city/") or b.status == "SIMULATION") and not (PALACE[0] <= b.x and b.area[2] <= PALACE[2] and PALACE[1] <= b.z and b.area[3] <= PALACE[3]): bad.append("outside the walls of the Forbidden City")
    return bad
def height(b, world, others):
    """The court lies at 64 on level ground; two columns around the site count as well, but not the floor of a neighbour."""
    bad = []; ys = [y for _, y, _ in b.cells]; x0, z0, x1, z1 = b.area[0]-EDGE, b.area[1]-EDGE, b.area[2]+EDGE, b.area[3]+EDGE
    if b.y != COURT: bad.append(f"the court is at {b.y} instead of {COURT}")
    if min(ys) < BOTTOM+MARGIN or max(ys) >= TOP: bad.append(f"the building reaches from {min(ys)} to {max(ys)}")
    w = cw.window(world, x0, z0, x1, z1, COURT-8, COURT+2); solid = np.isin(w, [cw.name_number(s) for s in SOLID]); taken = {c for o in others for c in o.columns}; low = high = 0
    for x in range(x0, x1):
        for z in range(z0, z1):
            if (x, z) in taken: continue
            c = solid[:, z-z0, x-x0]; low += not c[:9].all(); high += bool(c[9])
    if low: bad.append(f"{low} columns are too low, hollow or under water")
    if high: bad.append(f"{high} columns are too high")
    return bad
def footprint(b, world):
    """Everything in the way of the building that is not plain ground, whether or not somebody wrote it down."""
    y0, y1 = (y+b.y-64 for y in bd.blueprint(b.blueprint)["bounds"]["y"]); w = cw.window(world, *b.area, y0, y1); g = cw.ground(world); rows = sorted({z for _, z in b.columns}); n, first = 0, ""
    for y in range(y0, y1):
        q = w[y-y0]; odd = (q != g.get(y, cw.AIR)) & ~((q == cw.DIRT) & (g.get(y) == cw.GRASS))
        for i, j in zip(*np.nonzero(odd)):
            if int(i)+b.z not in rows: continue
            n += 1; first = first or f"{b.x+int(j)} {y} {b.z+int(i)} {cw.BACK[int(q[i, j])]}"
    alive = sum(b.area[0] <= e["Pos"][0] < b.area[2] and b.area[1] <= e["Pos"][2] < b.area[3] for _, _, c in cw.chunks(world, "entities", {(x, z) for x in range(b.area[0] >> 4, (b.area[2] >> 4)+1) for z in range(b.area[1] >> 4, (b.area[3] >> 4)+1)}) for e in c.get("Entities", []))
    return ([f"{n} blocks are in the way, the first at {first}"] if n else [])+([f"{alive} creatures or things are in the way"] if alive else [])
def neighbours(b, others, word):
    bad, lanes = [], {}; allowed = b.record.get("approved_gaps", {})
    for o in others:
        both = b.columns & o.columns; d = gap(b.box, o.box); lanes[o.id] = d; least = allowed.get(o.id, LANE)
        if both: x, z = min(both); bad.append(f"covers {o.name}, which {word}, in {len(both)} columns, the first at {x} {z}")
        elif d < least: bad.append(f"only {max(d, 0)} blocks from {o.name}, which {word}; at least {least} are needed")
    return bad, lanes
def access(b, others, world):
    """From the first step outside every gate a way of WAY blocks must lead to open ground, for the new building and for all that stand."""
    all_ = [b, *others]; x0, z0, x1, z1 = min(o.area[0] for o in all_)-AROUND, min(o.area[1] for o in all_)-AROUND, max(o.area[2] for o in all_)+AROUND, max(o.area[3] for o in all_)+AROUND; w = cw.window(world, x0, z0, x1, z1, COURT, COURT+3); solid = np.isin(w[0], [cw.name_number(s) for s in SOLID]); free = solid & (w[1] == cw.AIR) & (w[2] == cw.AIR)
    for o in all_:
        for x, z in o.columns: free[z-z0, x-x0] = False
    r = WAY//2; wide = free.copy()
    for dz in range(-r, r+1):
        for dx in range(-r, r+1): wide &= np.roll(np.roll(free, dz, 0), dx, 1)
    wide[:r] = wide[-r:] = False; wide[:, :r] = wide[:, -r:] = False; H, W = wide.shape; seen = np.zeros_like(wide); q = collections.deque((i, j) for i in range(H) for j in range(W) if wide[i, j] and (i in (r, H-1-r) or j in (r, W-1-r))); [seen.__setitem__(p, True) for p in q]
    while q:
        i, j = q.popleft()
        for p in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
            if 0 <= p[0] < H and 0 <= p[1] < W and wide[p] and not seen[p]: seen[p] = True; q.append(p)
    bad = []
    for o in all_:
        if not o.entrances(): bad.append(f"{o.name} has no gate on record")
        for x, z, f in o.entrances():
            dx, dz = STEP[f]
            if not seen[z+dz*r-z0, x+dx*r-x0]: bad.append(f"no way of {WAY} blocks leads to the {f} gate of {o.name} at {x} {z}")
    return bad
def check(b, world, others=None, plans=None):
    """All open points by kind, and the lanes to the neighbours."""
    others = bd.standing() if others is None else others; plans = [p for p in bd.planned() if p.id not in {o.id for o in others}] if plans is None else plans; others, plans = [o for o in others if o.id != b.id], [p for p in plans if p.id != b.id]; r = dict(building=b.id, place=dict(x_min=b.area[0], z_min=b.area[1], x_max_exclusive=b.area[2], z_max_exclusive=b.area[3], court_y=b.y), standing=[o.id for o in others], planned=[p.id for p in plans]); o = dict(coordinates=coordinates(b))
    o["footprint"] = [] if any("the area is" in q for q in o["coordinates"]) else footprint(b, world); o["height"] = height(b, world, others); n, lanes = neighbours(b, others, "stands"); m, more = neighbours(b, plans, "is planned"); o["neighbours"] = n+m; r["lanes"] = {**lanes, **more}; o["access"] = access(b, others, world); r["open"] = o; r["ok"] = not any(o.values()); return r
def lines(r): return [f"{k}: {q}" for k, v in r["open"].items() for q in v]
if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    w = sys.argv[sys.argv.index("--world")+1] if "--world" in sys.argv else os.path.join(os.path.dirname(bd.ROOT), "MAIN_WORLD_CANDIDATE", "saves", bd.load(os.path.join(bd.PLAN, "WORLD-CONFIG.json"))["folder"])
    if wf.is_open(w): sys.exit("The world is open in Minecraft. Close it first.")
    r = check(bd.find(sys.argv[1]), w); print(json.dumps(r, indent=1)); sys.exit(0 if r["ok"] else 1)
