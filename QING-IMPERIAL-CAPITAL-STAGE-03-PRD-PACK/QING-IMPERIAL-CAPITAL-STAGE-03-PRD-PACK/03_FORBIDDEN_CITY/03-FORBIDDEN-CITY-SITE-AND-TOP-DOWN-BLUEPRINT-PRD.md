# 03 — Forbidden City Site & Top-Down Blueprint PRD

**Status:** Proposed site design; coordinate migration gate required.  
**Proposed local centre:** `(2600,3275)`  
**Proposed unrotated envelope:** 1,200 X × 1,550 Z blocks  
**Main axis:** 2.2° west of geographic north (ADR-005, Accepted 2026-12-23; first proposed as 2.5°). Building bodies and the palace wall shape are not set by this angle. Sections 3 and 4 still show the original 2.5° transform and anchor until ADR-002 and ADR-012 are decided.

## 1. Objective
Create a monumental but historically legible Forbidden City compound, enlarged for Minecraft exploration while preserving the real palace's spatial hierarchy: south-facing ceremonial entrance, Outer Court in the south, Inner Court in the north, Six Eastern/Western Palaces, northern garden, eastern Ningshou precinct and separate service/security circulation.

The 1,200 × 1,550 dimensions are a project scale proposal. They are not measured historical dimensions and are not to be described as such.

## 2. Critical relation to the existing repository
Existing canonical data records a 1,201 × 901 compound at global centre `(24000,0)`. This proposal shifts and enlarges that compound. Claude must perform the migration ADR in `01_GOVERNANCE/01-REPOSITORY-AUDIT-AND-MIGRATION-ADR.md` before canonical changes or generation. The legacy surface History Hall and Imperial Vault must be included in the conflict matrix.

## 3. Coordinate frames

City grid remains cardinal. Define palace-local coordinates:

- `u`: west-to-east, positive east.
- `v`: north-to-south, positive south.
- Local palace rectangle: `u ∈ [0,1200)`, `v ∈ [0,1550)`.
- Palace local centre: `(u=600,v=775)`.
- World/city-local anchor: `(Xc=2600,Zc=3275)`.
- Angle: `theta=+2.5°` where the north/south palace axis is rotated west of geographic north.

For any palace-local point `(u,v)`:

```
du = u - 600
dv = v - 775
Xlocal = 2600 + du*cos(theta) + dv*sin(theta)
Zlocal = 3275 - du*sin(theta) + dv*cos(theta)
worldX = 21500 + Xlocal
worldZ = -5000 + Zlocal
```

Use floating-point calculations for transform, then deterministic rounding policy for block anchors. Do not independently round each wall segment; transform the continuous polygon/centre-line first, then rasterise on a shared grid to avoid cracks. Record both ideal and snapped coordinates.

Approximate local axis-aligned bounding box after rotation: X about `[1967,3233]`, Z about `[2475,4076)`. Exact bounds must be recalculated by the geometry tool and checked against neighbouring precincts.

## 4. Perimeter, wall and moat concept

- One main rectangular palace wall, rotated with palace frame.
- Four perimeter gates only: Wumen (south), Shenwumen (north), Donghuamen (east), Xihuamen (west).
- Do not assume Donghuamen and Xihuamen sit at the exact midpoint of their walls. Baratta & Magli (2021) discuss the side gates as displaced south of the enclosure midline. Map their actual relative positions from historic plans before assigning local `v` coordinates.
- Four corner towers at each wall corner, with their own stable IDs.
- Tongzihe moat surrounds the four sides; moat width proposal 70–85 blocks for the enlarged Minecraft complex. This is a scale design choice, not a conversion of the historic 52-metre moat into blocks.
- Main ceremonial access is from the south through Wumen.
- East/west/north gates have separate operational roles; do not create additional public entrances without reason.
- Gate bridge geometry must preserve water continuity, accessible approaches and security thresholds.

## 5. Top-down zone order

The top-down drawing must preserve this south-to-north sequence on the palace axis:

1. Wumen and outer forecourt.
2. Inner Golden Water River and its five major marble bridges in front of Taihe Dian.
3. Taihe Men and principal Outer Court court.
4. Taihe Dian, Zhonghe Dian and Baohe Dian, in that order.
5. Qianqing Men transition gate.
6. Qianqing Gong, Jiaotai Dian and Kunning Gong on the northern axis.
7. Imperial Garden and Shenwumen at the northern end.

The eastern/western sides contain Six Eastern and Six Western Palaces and support compounds. Ningshou Palace precinct occupies the eastern/northeastern portion of the palace complex. Qianlong Garden is a subcomplex within the Ningshou precinct; source references describe four court complexes and 27 buildings. Do not fabricate names for all 27 without evidence.

## 6. Major spatial groups

### Outer Court
- Hall of Supreme Harmony (太和殿), Hall of Central Harmony (中和殿), Hall of Preserving Harmony (保和殿).
- Taihe Men, ceremonial courts and terraces.
- Tiren Ge and Hongyi Ge as supporting pavilions.
- Wenhua Dian, Wuying Dian and Wenyuan Ge as separate institutional/palace building groups, positioned by map overlay rather than guessed adjacency.

### Inner Court
- Qianqing Gong, Jiaotai Dian, Kunning Gong.
- Yangxin Dian and its service/court access.
- Southern Three Institutes / prince residences where verified for the selected period.
- Eastern and western palace compounds.

### Northern and special precincts
- Imperial Garden.
- Ningshou precinct, Huangji Dian, Ningshou Gong, Leshou Tang, Yihe Xuan, Yangxing Dian, Changyin Ge, Yue Shi Lou.
- Qianlong Garden as a detailed four-courtyard subproject.
- Buddhist shrine/temple buildings whose existence and 1790 usage are checked.

### Service and security
- Kitchens, storehouses, ice storage, workshops, medical service, servants' quarters, stable/service access and guard posts. If a named historic structure cannot be verified, classify as `GAMEPLAY_FACILITY` instead of inventing a historical building name.

## 7. Spatial design rules

- Preserve visual sightlines along the south–north axis.
- Outer Court courtyards must be larger and more formal than ordinary residential courts.
- Major buildings require forecourts and service access; no hall should be a façade-only shell.
- Keep the main procession route free of columns, fences and NPC spawn collisions.
- Place eastern/western palace compounds as nested courtyard clusters, not detached single buildings.
- Separate public approach, staff circulation, imperial private routes and restricted stores.
- Allocate enough space for ramps/stairs and Minecraft player pathing.
- Use the architectural Style Bible; do not use identical roof tiers on all buildings.

## 8. Drawing package required before build

- Top-down site plan at 1:1 block grid, north arrow, local origin, palace rotation, bounding box and moat.
- Separate top-down overlays: wall/gates, axial halls, residential compounds, Ningshou/Qianlong Garden, service/security, water and underground reservation.
- Four exterior elevations and at least two sections through the main axis and cross-axis.
- Dimensioned individual floor plans for every major building.
- Column grid, foundation, stair/ramp, roof and water crossing plans.
- Coordinate registry with exact local and world coordinates and confidence status.

## 9. Acceptance criteria

- All four perimeter gates and four corner towers are placed on the same transformed geometry.
- Outer Court and Inner Court are correctly ordered south-to-north.
- No unregistered overlap between wall, moat, bridges, building footprints and underground envelope.
- Each landmark is labelled historical/proposed/gameplay and has a source/provenance record.
- Top-down screenshot and drawing export agree with machine-readable registry.
- Real-game prototype can be walked from Wumen through the main axis without dead ends.
- No canonical coordinates are changed until the migration ADR is explicitly approved.
