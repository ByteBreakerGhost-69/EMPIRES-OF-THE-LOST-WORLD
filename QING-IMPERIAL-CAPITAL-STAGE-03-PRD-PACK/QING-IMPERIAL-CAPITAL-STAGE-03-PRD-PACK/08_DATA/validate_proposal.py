#!/usr/bin/env python3
"""Static validator for proposal data in the Stage 03 PRD pack."""
import json, csv, math
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / '08_DATA'

# Ensure every JSON file parses.
for path in DATA.glob('*.json'):
    json.loads(path.read_text(encoding='utf-8'))

master = json.loads((DATA/'CAPITAL_MASTERPLAN_PROPOSAL.json').read_text(encoding='utf-8'))
registry = json.loads((DATA/'FORBIDDEN_CITY_BUILDING_REGISTRY.json').read_text(encoding='utf-8'))
network = json.loads((DATA/'PROPOSED_INFRASTRUCTURE_NETWORK.json').read_text(encoding='utf-8'))
gates = json.loads((DATA/'PALACE_GATE_COORDINATE_EXAMPLE.json').read_text(encoding='utf-8'))
assert master['status'] == 'PROPOSED_NOT_CANONICAL'
assert registry['status'] == 'SEED_REGISTRY_UNPLACED_OR_APPROXIMATE'
assert network['status'] == 'CONCEPT_ONLY_NOT_CANONICAL'

# Zone bounds, areas and non-overlap.
zones = master['zones']
assert len(zones) == 8
area_sum = 0
for z in zones:
    b = z['bounds']
    assert 0 <= b['x_min'] < b['x_max_exclusive'] <= 5000
    assert 0 <= b['z_min'] < b['z_max_exclusive'] <= 10000
    area = (b['x_max_exclusive']-b['x_min'])*(b['z_max_exclusive']-b['z_min'])
    assert area == z['area_blocks2'], (z['id'], area, z['area_blocks2'])
    area_sum += area
for i, a in enumerate(zones):
    A = a['bounds']
    for b in zones[i+1:]:
        B = b['bounds']
        overlap_x = max(A['x_min'],B['x_min']) < min(A['x_max_exclusive'],B['x_max_exclusive'])
        overlap_z = max(A['z_min'],B['z_min']) < min(A['z_max_exclusive'],B['z_max_exclusive'])
        assert not (overlap_x and overlap_z), (a['id'],b['id'])
assert area_sum == 47_040_000, area_sum
assert 50_000_000 - area_sum == 2_960_000

# Rotated palace footprint and parent containment.
palace = master['proposed_design_values']['forbidden_city']
t = math.radians(palace['palace_axis_rotation_degrees_west_of_north'])
points = []
for u in (0,1200):
    for v in (0,1550):
        du, dv = u-600, v-775
        x = 2600 + du*math.cos(t) + dv*math.sin(t)
        z = 3275 - du*math.sin(t) + dv*math.cos(t)
        points.append((x,z))
xs = [x for x,z in points]
zs = [z for x,z in points]
calc = {
    'x_min': math.floor(min(xs)), 'x_max_exclusive': math.ceil(max(xs)),
    'z_min': math.floor(min(zs)), 'z_max_exclusive': math.ceil(max(zs))
}
assert calc == palace['approx_rotated_local_aabb'], (calc,palace['approx_rotated_local_aabb'])
for parent_id in ('qing:zone/inner_city','qing:precinct/imperial_city'):
    if parent_id == 'qing:zone/inner_city':
        parent = next(z['bounds'] for z in zones if z['id']==parent_id)
    else:
        parent = next(q['bounds'] for q in master['nested_precincts'] if q['id']==parent_id)
    assert calc['x_min'] >= parent['x_min'] and calc['x_max_exclusive'] <= parent['x_max_exclusive']
    assert calc['z_min'] >= parent['z_min'] and calc['z_max_exclusive'] <= parent['z_max_exclusive']

# Registry and gate-offset safeguards.
ids = [s['id'] for s in registry['structures']]
assert len(ids) == len(set(ids)), 'duplicate registry IDs'
assert len(registry['structures']) >= 30
assert registry['group_counts']['perimeter_gates'] == 4
assert gates['Donghuamen_east']['status'] == 'MAP_OVERLAY_REQUIRED'
assert gates['Xihuamen_west']['status'] == 'MAP_OVERLAY_REQUIRED'
assert gates['Donghuamen_east']['v'] is None and gates['Xihuamen_west']['v'] is None

# Conflict matrix must be a well-formed CSV with eight fields in every data row.
with (DATA/'LEGACY_VS_PROPOSED_CONFLICT_MATRIX.csv').open(encoding='utf-8-sig', newline='') as f:
    rows = list(csv.reader(f))
assert len(rows) >= 2 and len(rows[0]) == 8
assert all(len(r) == 8 for r in rows[1:])

# Re-export the registry CSV from JSON as a stable machine-readable companion.
with (DATA/'FORBIDDEN_CITY_BUILDING_REGISTRY.csv').open('w', newline='', encoding='utf-8-sig') as f:
    fields = ['id','name_en','name_zh','pinyin','class','group','period_check','placement']
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    for item in registry['structures']:
        writer.writerow({k:item.get(k,'') for k in fields})

result = (
    'STAGE 03 PROPOSAL STATIC VALIDATION — PASS\n'
    f'JSON files parsed: {len(list(DATA.glob("*.json")))}\n'
    f'Zones: {len(zones)}\n'
    f'Non-overlapping zone partition area: {area_sum:,} blocks²\n'
    f'Perimeter margin area: {50_000_000-area_sum:,} blocks²\n'
    f'Forbidden City calculated rotated local AABB: {calc}\n'
    f'Building registry seed entries: {len(registry["structures"])}\n'
    'East/west gate local v coordinates: intentionally unresolved pending map overlay.\n'
    'Migration conflict matrix: well-formed CSV.\n'
    'All bounds are min-inclusive/max-exclusive.\n'
    'This validates proposal data only; it does not validate historic map georeferencing, repository migration, Minecraft generation, hydrology or real-game geometry.\n'
    'Status remains PROPOSED_NOT_CANONICAL.\n'
)
(ROOT/'07_QA/STATIC-VALIDATION-RESULTS.txt').write_text(result, encoding='utf-8')
print(result)
