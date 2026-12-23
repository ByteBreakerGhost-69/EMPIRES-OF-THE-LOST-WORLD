# 04 — Outer Court & Ceremonial Axis PRD

## 1. Purpose
Design the public and ceremonial southern half of Forbidden City as the most imposing axial space in the palace. The player should understand the hierarchy from gate, forecourt, river bridge, gate hall, courtyard, three great halls and transition to the Inner Court.

## 2. Historical sequence

The verified broad sequence from south to north is:

`Wumen → Taihe Men → Taihe Dian → Zhonghe Dian → Baohe Dian → Qianqing Men → Qianqing Gong`

The three principal halls are the core of the Outer Court. Wumen is the southern perimeter gate. Taihe Men is an internal gate, not an additional perimeter gate. Duanmen and Tian'anmen belong to the wider approach/Imperial City sequence and should not be mislabelled as Forbidden City perimeter gates.

## 3. Major programme

| Landmark | Mandarin | Primary programme | Design treatment |
|---|---|---|---|
| Meridian Gate | 午门 | Principal southern entry and ceremonial threshold | Monumental gate with five portals and upper pavilion composition; exact block dimensions designed individually. |
| Gate of Supreme Harmony | 太和门 | Transition to principal Outer Court | Forecourt, guard control, route to the three halls. |
| Hall of Supreme Harmony | 太和殿 | Major state ceremony, enthronement and highest formal court events | Highest ceremonial hall hierarchy, raised marble-like terrace, throne hall. |
| Hall of Central Harmony | 中和殿 | Preparation and transitional ceremonial use | Compact central hall with clear internal circulation. |
| Hall of Preserving Harmony | 保和殿 | Banquets, state events and examination-related ceremonial history | Large hall with service/preparation access and rear court connections. |
| Tiren Ge | 体仁阁 | Supporting pavilion in the outer-court hall group | Side pavilion; no fabricated independent ministerial office function. |
| Hongyi Ge | 弘义阁 | Supporting pavilion in the outer-court hall group | Side pavilion; balanced with Tiren Ge. |
| Wenhua Dian | 文华殿 | Cultural/educational court function | Separate building group; historical usage must be period-checked. |
| Wuying Dian | 武英殿 | Court activity, cultural production and later printing-related uses | Function must be recorded for the chosen Qianlong date. |
| Wenyuan Ge | 文渊阁 | Imperial library associated with Siku Quanshu | Priority landmark; archive/library storage and curator access. |

## 4. Spatial geometry

The palace axis is a rotated local frame. Place all principal axial buildings by local `u,v` anchors, then transform their full polygons. Do not position each building in the cardinal city frame and then rotate only façades. The gate, halls, platforms, roads, bridges, fences and water must share one axis geometry.

- Reserve a continuous ceremonial route with unobstructed sightline.
- The axis width changes by courtyard and gate threshold; do not make it a single uniform road.
- Each main hall receives a separately dimensioned terrace footprint, stair approaches and accessible ramp alternative where feasible.
- Main axial courtyards are open space, not unused residual area. Add paving patterns, ritual markers, drainage edges and guard standing areas only where supported by plan references.
- Keep service/loading routes off the principal ceremonial axis.

## 5. Golden Water River interface

Inner Golden Water River passes through the palace approach and forms an important water/bridge feature in front of the principal hall court. The five major bridges are arranged symmetrically around the central approach. The bridge count and river concept are historically grounded; the exact block widths, arch profiles, water levels and bridge positions must be derived from scaled reference imagery and Minecraft playability tests.

## 6. Height hierarchy

Use the current repository architecture standard and the individual approved building envelope. A hall's height is not its platform height. Record separately:

- surveyed pad Y;
- foundation bottom and terrace top;
- clear occupied floor height;
- roof/eaves level;
- ridge peak;
- parapet and ornaments.

Do not copy the old PRD's 69-block Hall of Supreme Harmony height unless the owner retains that figure after the monumental compound rescaling. Treat it as `LEGACY_PROPOSAL` until dimensions are reconciled.

## 7. Interior programme

Hall of Supreme Harmony: throne and ceremonial dais, main bay, side bays, internal columns aligned with structural grid, rear/side circulation, guard and service route. Hall of Central Harmony: central clear space, compact preparation and transition. Hall of Preserving Harmony: ceremonial hall with preparation/service rooms and controlled rear access. Every room has `room_id`, use, clear dimensions, access class, doorway count, furniture anchors and lighting plan.

## 8. NPC anchors (spatial only)

Use existing Stage 02 NPC IDs where verified. Expected anchor groups may include Qianlong, grand councillors, ministers, ceremonial officials, guards, document carriers, court attendants and service staff. This PRD defines placement zones only; schedules, AI and dialogue are later implementation stages. Do not invent new NPC models or mutate existing IDs.

## 9. Acceptance

- Axial order agrees with top-down map and registry.
- Main approach, five bridges and three great halls are dimensioned and collision-free.
- All principal halls have full interior, roof support, lighting, navigation and service route.
- The player can pass from Wumen to Qianqing Men without forced jumps or dead ends.
- NPC anchor volumes do not overlap doors, stairs or player lanes.
- All historical use statements for Wenyuan Ge/Wuying Dian are reviewed for the selected year.
