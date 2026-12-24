#!/usr/bin/env python3
"""Static validation for the construction-first lowland PRD pack v3.0.
This validates authored data only; it does NOT claim an in-game Minecraft test.
"""
from pathlib import Path
import json, sys, csv, re

ROOT = Path(__file__).resolve().parents[1]
errors = []
checks = []
def check(condition, message):
    if condition:
        checks.append(message)
    else:
        errors.append(message)
def load(rel):
    try:
        return json.loads((ROOT / rel).read_text(encoding='utf-8'))
    except Exception as exc:
        errors.append(f'Cannot load {rel}: {exc}')
        return {}

# All JSON files must parse.
json_files = list(ROOT.rglob('*.json'))
for path in json_files:
    try:
        json.loads(path.read_text(encoding='utf-8'))
    except Exception as exc:
        errors.append(f'Invalid JSON {path.relative_to(ROOT)}: {exc}')
check(not any(e.startswith('Invalid JSON') for e in errors), 'All JSON files parse')

layout = load('WORLD_LAYOUT_MASTER.json')
placements = load('SITE_PLACEMENT_MASTER.json')
reg = load('blueprints/json/structure_registry.json')
structures = reg.get('structures', [])
ids = [s.get('id') for s in structures]
check(len(structures) == 38, f'38 registered structure archetypes (found {len(structures)})')
check(len(ids) == len(set(ids)), 'Structure IDs unique')

# Structure dimensions, footprint arithmetic, world bounds and vertical spans.
for s in structures:
    sid = s.get('id', '<missing-id>')
    w, l, h = s.get('width_x', 0), s.get('length_z', 0), s.get('height', 0)
    check(w > 0 and l > 0 and h > 0, f'{sid}: positive dimensions')
    check(s.get('footprint_area_blocks2') == w*l, f'{sid}: footprint arithmetic')
    bb = s.get('bounding_box_world')
    cx, cz = s.get('center_x'), s.get('center_z')
    if bb is not None and cx is not None and cz is not None:
        check(bb['x_max_exclusive']-bb['x_min'] == w, f'{sid}: X bounding width')
        check(bb['z_max_exclusive']-bb['z_min'] == l, f'{sid}: Z bounding length')
        check(bb['x_min'] == cx-w//2 and bb['z_min'] == cz-l//2,
              f'{sid}: centre-to-bounds convention')
        check(bb['x_max_exclusive'] == cx+(w//2)+1 and bb['z_max_exclusive'] == cz+(l//2)+1,
              f'{sid}: exclusive bounds convention')
    vb = s.get('vertical_bounds_y')
    if vb:
        check(vb['max_exclusive'] > vb['min_inclusive'], f'{sid}: positive vertical span')
        check(vb['max_exclusive']-vb['min_inclusive'] >= h,
              f'{sid}: vertical span covers declared height')

# Canonical region and separation arithmetic.
regions = layout.get('regions', {})
for faction in ('qing_empire', 'mongol_empire'):
    r = regions.get(faction, {})
    for edition in ('java_envelope', 'bedrock_envelope'):
        e = r.get(edition, {})
        check(e.get('x_max',0)-e.get('x_min',0) == e.get('width_x'), f'{faction}.{edition}: X span')
        check(e.get('z_max',0)-e.get('z_min',0) == e.get('length_z'), f'{faction}.{edition}: Z span')
qj = regions['qing_empire']['java_envelope']; mj = regions['mongol_empire']['java_envelope']
qb = regions['qing_empire']['bedrock_envelope']; mb = regions['mongol_empire']['bedrock_envelope']
check(qj['x_min']-mj['x_max'] == 38000, 'Java empire envelope separation = 38,000 blocks')
check(qb['x_min']-mb['x_max'] == 43000, 'Bedrock empire envelope separation = 43,000 blocks')

# Major structures fit their canonical parent envelopes.
def struct(sid):
    return next((x for x in structures if x.get('id') == sid), None)
outer = struct('qing:capital/outer_wall'); compound = struct('qing:palace/forbidden_city_compound')
museum = struct('qing:museum/great_imperial_history_hall')
if outer and compound and museum:
    ox, cb, mbb = outer['bounding_box_world'], compound['bounding_box_world'], museum['bounding_box_world']
    check(ox['x_min'] <= cb['x_min'] and cb['x_max_exclusive'] <= ox['x_max_exclusive'] and ox['z_min'] <= cb['z_min'] and cb['z_max_exclusive'] <= ox['z_max_exclusive'], 'Forbidden City fits within outer wall')
    check(ox['x_min'] <= mbb['x_min'] and mbb['x_max_exclusive'] <= ox['x_max_exclusive'] and ox['z_min'] <= mbb['z_min'] and mbb['z_max_exclusive'] <= ox['z_max_exclusive'], 'History Hall fits within outer wall')
    check(mbb['x_min'] >= cb['x_max_exclusive'], 'History Hall is east of and does not overlap Forbidden City')

# ADR-016 / ADR-017: the old palace and outer wall stay in the data unchanged, marked as archived and not buildable.
ARCHIVED = {'qing:capital/outer_wall': 'ADR-017', **{i: 'ADR-016' for i in ('qing:palace/forbidden_city_compound', 'qing:palace/meridian_gate', 'qing:palace/hall_supreme_harmony', 'qing:palace/hall_central_harmony', 'qing:palace/hall_preserving_harmony', 'qing:palace/palace_heavenly_purity', 'qing:palace/imperial_bell_tower')}}
ARCHIVE_FIELDS = ('lifecycle_status', 'buildable', 'geometry_revision', 'archived_by')
check({s['id']: s.get('archived_by') for s in structures if s.get('lifecycle_status') == 'ARCHIVED_LEGACY'} == ARCHIVED, 'Archived legacy structures are exactly those of ADR-016 and ADR-017')
check(all(struct(i).get('buildable') is False for i in ARCHIVED if struct(i)), 'Archived legacy structures are not buildable')
snapshots = list(ROOT.glob('QING-*/QING-*/08_DATA/LEGACY_PALACE_AND_WALL_SNAPSHOT.json'))
if snapshots:
    original = {r['id']: r for r in json.loads(snapshots[0].read_text(encoding='utf-8'))['registry']}
    check(all(struct(i) and {k: v for k, v in struct(i).items() if k not in ARCHIVE_FIELDS} == original.get(i) for i in ARCHIVED), 'Archived legacy records keep every original value')

# Fixed placements: recalculate bounds and detect parcel clashes within each region.
fixed = placements.get('fixed_placements', [])
for p in fixed:
    b = p['bounds']; w=p['width_x']; l=p['length_z']; cx=p['center_x']; cz=p['center_z']
    check(p.get('footprint_area_blocks2') == w*l, f"{p['placement_id']}: parcel area arithmetic")
    check(b['x_max_exclusive']-b['x_min'] == w and b['z_max_exclusive']-b['z_min'] == l,
          f"{p['placement_id']}: parcel bounds dimensions")
    check(b['x_min'] == cx-w//2 and b['z_min'] == cz-l//2,
          f"{p['placement_id']}: parcel centre/bounds")
for i,a in enumerate(fixed):
    for b in fixed[i+1:]:
        if a['region'] != b['region']:
            continue
        A, B = a['bounds'], b['bounds']
        ix = A['x_min'] < B['x_max_exclusive'] and B['x_min'] < A['x_max_exclusive']
        iz = A['z_min'] < B['z_max_exclusive'] and B['z_min'] < A['z_max_exclusive']
        check(not (ix and iz), f"No parcel overlap: {a['placement_id']} vs {b['placement_id']}")

# Museum basement is included in the physical vertical bounds, not omitted.
museum_struct = struct('qing:museum/great_imperial_history_hall')
if museum_struct:
    mv = museum_struct['vertical_bounds_y']
    check(mv['min_inclusive'] == 52 and mv['max_exclusive'] == 109, 'History Hall full vertical bounds include basement Y=52 through roof Y=108')
    check(museum_struct['height'] == 45, 'History Hall roof rise is 45 blocks above plaza datum')

# The 8-block deep-vault margin is an explicit, approval-gated exception to the default 16-block rule.
limits = layout.get('vertical_build_limits', {})
check(limits.get('minimum_excavation_margin_above_world_bottom') == 16, 'Default excavation margin is 16 blocks')
exception = limits.get('approved_site_specific_excavation_exceptions', {}).get('qing:vault/imperial_treasure_vault', {})
check(exception.get('minimum_margin_above_nominal_world_bottom') == 8 and exception.get('approval_required_before_build') is True, 'Imperial Vault 8-block margin is a gated exception')
check(len(exception.get('required_evidence', [])) >= 4, 'Imperial Vault exception has platform, ADR, prototype and rollback evidence gates')

# Deep vault: fixed 120-layer envelope and explicit nominal safety margin.
vault = struct('qing:vault/imperial_treasure_vault')
if vault:
    vv = vault['vertical_bounds_y']
    check(vault['height'] == 120 and vv['min_inclusive'] == -56 and vv['max_exclusive'] == 64, 'Imperial Vault has canonical 120-layer Y=-56..64 envelope')
    check(vv['min_inclusive'] - (-64) >= 8, 'Imperial Vault leaves at least 8 blocks above nominal Y=-64 world minimum')

# Fixed infrastructure master: unique IDs, valid centre-lines, widths and lowland Y.
network = load('INFRASTRUCTURE_NETWORK_MASTER.json')
route_items = network.get('roads_and_trails', []) + network.get('waterways', [])
route_ids = [x.get('id') for x in route_items]
check(len(route_ids) == len(set(route_ids)), 'Infrastructure route IDs unique')
check(len(network.get('roads_and_trails', [])) >= 25, 'Road/trail network contains all planned arterial and discovery routes')
check(len(network.get('waterways', [])) >= 4, 'Lowland river/canal network is defined')
for item in route_items:
    pts = item.get('polyline', [])
    check(len(pts) >= 2, f"{item.get('id')}: polyline has at least two points")
    check(all(isinstance(pt.get('x'), int) and isinstance(pt.get('z'), int) for pt in pts), f"{item.get('id')}: world coordinate vertices are integer blocks")
    width = item.get('clear_width', item.get('channel_width', 0))
    check(width > 0 and width % 2 == 1, f"{item.get('id')}: positive odd clear/channel width")
    if 'surface_y' in item:
        check(item['surface_y'] == 64, f"{item.get('id')}: road surface follows nominal lowland datum")
    if 'water_surface_y' in item:
        check(item['water_surface_y'] == 62, f"{item.get('id')}: water surface follows lowland datum")

# Lowland temple contracts; the former mountain temple must not survive as a site.
temples = layout.get('temples', {})
sahara = temples.get('great_temple_of_sahara', {})
plain = temples.get('temple_of_eternal_plain', {})
check(bool(sahara) and sahara.get('biome_requirement') == 'lowland desert basin', 'Sahara temple is a lowland desert-basin site')
check(sahara.get('footprint_width_x') == 401 and sahara.get('footprint_length_z') == 401 and sahara.get('top_elevation_y')-sahara.get('bottom_elevation_y') == 141, 'Sahara temple dimensions and vertical span')
check(bool(plain) and plain.get('biome_requirement') == 'lowland river plain / ceremonial basin', 'Eternal Plain temple is a lowland river-plain site')
check(plain.get('footprint_width_x') == 401 and plain.get('footprint_length_z') == 401 and plain.get('top_elevation_y')-plain.get('bottom_elevation_y') == 91, 'Eternal Plain dimensions and vertical span')
check(not any('mountain' in k.lower() for k in temples), 'No mountain temple key in world layout')

# Puzzle data uses the two canonical temple IDs only.
puzzle = load('data/PUZZLE_STATE_TEMPLATE.json')
puzzle_ids = {x.get('id') for x in puzzle.get('temples', [])}
check(puzzle_ids == {'temple:sahara/great_temple','temple:plain/eternal_plain'}, 'Puzzle state references both canonical lowland temples')

# Machine-readable schedule matches its actual CSV column names.
schedule = ROOT/'blueprints/blueprint-dimension-schedule.csv'
try:
    with schedule.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        area_key = 'footprint_area_blocks2'
        check(int(row[area_key]) == int(row['width_x'])*int(row['length_z']), f"CSV footprint arithmetic: {row['structure_id']}")
    check(len(rows) == 38, f'CSV contains 38 structure schedules (found {len(rows)})')
    for row in rows:
        if row['min_y_inclusive'] and row['max_y_exclusive']:
            check(int(row['vertical_span_blocks']) == int(row['max_y_exclusive'])-int(row['min_y_inclusive']), f"CSV vertical span: {row['structure_id']}")
except Exception as exc:
    errors.append(f'CSV validation failed: {exc}')

# Document and skill counts, plus stale commercial/mountain-temple identifiers.
prd_files = sorted((ROOT/'docs').glob('[0-9][0-9]-*.md'))
skills = list((ROOT/'.claude/skills').glob('*/SKILL.md'))
check(len(prd_files) == 33, f'33 numbered PRDs 00–32 (found {len(prd_files)})')
check(len(skills) == 16, f'16 local Claude Code skills (found {len(skills)})')
tests = load('tests/acceptance-test-catalog.json').get('tests', [])
check(len(tests) == 29, f'29 acceptance tests (found {len(tests)})')

# Reject project implementation/sales language, while allowing scope-boundary statements and "commercial street".
text_files = [p for p in ROOT.rglob('*') if p.is_file() and p != ROOT/'scripts/validate_pack.py' and p.suffix.lower() in {'.md','.json','.csv','.txt','.py'}]
all_text = '\n'.join(p.read_text(encoding='utf-8', errors='ignore') for p in text_files).lower()
for bad in ('bedrock premium edition','java complete edition','rp70.000','rp200.000','temple_of_eternal_mountain'):
    check(bad not in all_text, f'No obsolete v2 scope or mountain-temple identifier: {bad}')

print(f'JSON files: {len(json_files)}')
print(f'Numbered PRDs: {len(prd_files)}')
print(f'Structure archetypes: {len(structures)}')
print(f'Local Claude Code skills: {len(skills)}')
print(f'Acceptance tests: {len(tests)}')
print(f'Static checks passed: {len(checks)}')
if errors:
    print('\nVALIDATION FAILED')
    for err in errors: print(' -', err)
    sys.exit(1)
print('VALIDATION PASSED (static only; not an in-game playtest)')
