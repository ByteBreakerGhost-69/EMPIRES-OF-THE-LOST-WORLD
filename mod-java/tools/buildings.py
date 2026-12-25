"""What stands in the production world, what is planned, and what a blueprint uses. Reads the records of the project; writes nothing.

A building is a placement (where) and a blueprint (what). Placements come from FORBIDDEN_CITY_PLACEMENT_MANIFEST.json, or for a trial from a file marked SIMULATION. A building stands when WORLD-STATUS.json lists it as BUILT; the world keeps its own record of it in empires_construction."""
import functools, glob, hashlib, json, os
import compare_worlds as cw
MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(MOD); PACK = os.path.join(ROOT, *["QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK"]*2); PLAN = os.path.join(PACK, "17_MAIN_WORLD"); STATUS = os.path.join(PLAN, "WORLD-STATUS.json"); MANIFEST = os.path.join(PACK, "08_DATA", "FORBIDDEN_CITY_PLACEMENT_MANIFEST.json"); BLUEPRINTS = os.path.join(PACK, "09_BLUEPRINTS")
load = lambda p: json.load(open(p, encoding="utf-8"))
@functools.lru_cache(None)
def blueprint(name):
    f = glob.glob(os.path.join(BLUEPRINTS, "*", name+".voxels.json"))
    if len(f) != 1: raise ValueError(f"{len(f)} blueprints are called {name}")
    return load(f[0])
@functools.lru_cache(None)
def shape(name):
    """Cells of the blueprint in its own frame: {(x, y, z): (block, properties)}; air that is listed counts as a cell."""
    d = blueprint(name); parse = lambda s: (s.split("[")[0], dict(q.split("=") for q in s[s.index("[")+1:-1].split(",")) if "[" in s else {}); pal = [parse(s) for s in d["palette"]]
    return {(x+i, int(y), z): pal[k] for y, runs in d["layers"].items() for z, x, n, k, *_ in runs for i in range(n)}
class Building:
    """One placement. Coordinates are world blocks; boxes are minimum inclusive, maximum exclusive."""
    def __init__(s, record):
        s.record, s.id, s.name, s.status = record, record["structure_id"], record["name"], record["status"]; a = record["area"]; s.area = (a["x_min"], a["z_min"], a["x_max_exclusive"], a["z_max_exclusive"]); s.x, s.z, s.y = a["x_min"], a["z_min"], record["court_y"]; s.blueprint, s.sha, s.rotation = record["blueprint"], record["blueprint_sha256"], record["rotation"]
    @functools.cached_property
    def cells(s): up = s.y-64; return {(s.x+x, y+up, s.z+z): q for (x, y, z), q in shape(s.blueprint).items()}
    @functools.cached_property
    def columns(s):
        """Columns that the building uses: the tool clears its whole area above the court, except the rows that the blueprint leaves to a neighbour."""
        rows = {z for _, _, z in s.cells} if blueprint(s.blueprint)["rules"].get("reserved_cells") else range(s.area[1], s.area[3]); return {(x, z) for z in rows for x in range(s.area[0], s.area[2])}
    @property
    def box(s): c = s.columns; return min(x for x, _ in c), min(z for _, z in c), max(x for x, _ in c)+1, max(z for _, z in c)+1
    def entrances(s): return [(s.x+e["in_blueprint"][0], s.z+e["in_blueprint"][1], e["faces"]) for e in s.record.get("entrances", [])]
    def is_project(s, q): return (q["blueprint"], q["sha256"], q["x"], q["z"], q["court_y"], q["rotation"], q["dimension"]) == (s.blueprint, s.sha, s.x, s.z, s.y, s.rotation, "minecraft:overworld")
def planned(): return [Building(q) for q in load(MANIFEST)["placements"]]
def standing():
    """Buildings that the records call built, each with its approved place."""
    p = {b.id: b for b in planned()}; return [p[q["structure_id"]] for q in load(STATUS).get("buildings", []) if q["status"] == "BUILT"]
def find(what):
    """A building by its id in the manifest, or from the file of a trial."""
    if os.path.exists(what): b = Building(load(what)); return b
    q = [b for b in planned() if what in (b.id, b.blueprint)]
    if len(q) != 1: raise ValueError("No placement is called "+what)
    return q[0]
def projects(world):
    """The records that the construction tool keeps inside the world. Folders of earlier, rolled back attempts are left out."""
    d = os.path.join(world, "empires_construction"); return [dict(load(os.path.join(d, n, "project.json")), folder=n) for n in sorted(os.listdir(d)) if ".old" not in n and os.path.exists(os.path.join(d, n, "project.json"))] if os.path.isdir(d) else []
def record_print(world, folder):
    h = hashlib.sha256(); d = os.path.join(world, "empires_construction", folder); [h.update(f.encode()+b"\0"+open(os.path.join(d, f), "rb").read()) for f in sorted(os.listdir(d))]; return h.hexdigest()
def disagreement(world, buildings):
    """Where the records of the project and the records inside the world do not say the same."""
    bad, seen = [], projects(world)
    for b in buildings:
        q = [p for p in seen if b.is_project(p)]
        if not q: bad.append(f"{b.name} is on record as built, but the world does not know it")
        elif q[0]["state"] != "COMPLETE": bad.append(f"{b.name} is on record as built, but the world says {q[0]['state']}")
    for p in seen:
        if p["state"] != "ROLLED_BACK" and not any(b.is_project(p) for b in buildings): bad.append(f"the world holds a building project that is not on record as built: {p['id']}, {p['state']}; it is not continued")
    return bad
def reading(world, buildings):
    """Every cell of the given buildings, read from the files: {id: right, wrong, first wrong ones}."""
    out = {}
    for b in buildings:
        ys = [y for _, y, _ in b.cells]; y0, y1 = min(ys), max(ys)+1; w = cw.window(world, *b.area, y0, y1); wrong = [p for p, q in b.cells.items() if not cw.fits(int(w[p[1]-y0, p[2]-b.z, p[0]-b.x]), *q)]; solid = sum(q[0] != "minecraft:air" for q in b.cells.values()); out[b.id] = dict(blocks=solid, right=solid-sum(b.cells[p][0] != "minecraft:air" for p in wrong), wrong=len(wrong), examples=[" ".join(map(str, p)) for p in wrong[:3]])
    return out
