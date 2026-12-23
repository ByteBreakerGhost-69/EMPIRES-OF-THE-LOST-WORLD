# 07 — Imperial Underground Complex PRD

**Classification:** Expanded Canon + Gameplay Facility, designed beneath/adjacent to the Forbidden City precinct.  
**Owner requirement:** monumental complex with public museum-style access; Treasury, History Hall and Archive; museum history up to Qianlong era / approximately 1790.

## 1. Mission
Create a monumental underground complex integrated with the surface palace masterplan. It must feel like an imperial subterranean institution with ceremonial entry, galleries, archival areas, storage, security and maintenance circulation. Public access is not restricted to the emperor; only restricted collections and secret vaults are access-controlled.

## 2. Mandatory subprojects

### A. Imperial Treasury — 皇室宝库
Purpose: display and controlled storage of imperial treasures and collections, including gold, jade, porcelain, precious objects, court gifts, ceremonial objects, selected weapons and documents.

Required zones:
- Public Treasury Exhibition: curated displays, provenance plaques and safe circulation.
- Royal Collection Hall: selected high-value artefacts.
- Secure Storage: staff-only collection storage; not a public loot room.
- Inventory and Conservation: cataloguing, repairs and preservation workspace.
- Restricted Imperial Vault: secret reserve/plot space with emperor-only access.
- Security control, loading, maintenance and emergency route.

Historical items and quantities must not be invented as fact. Gameplay item quantities are explicitly fictional/balanced values.

### B. Imperial History Hall — 大清历史殿堂
Purpose: monumental public history museum, not a hidden emperor-only room.

The in-world permanent exhibition's historical endpoint is Qianlong-era China around 1790. Its route should cover early Chinese civilizations, archaeological evidence, Xia tradition/evidence debate, Shang, Zhou, Qin, Han, periods of division and reunification, Sui, Tang, Five Dynasties, Song and contemporary regimes, Yuan, Ming and Qing up to Qianlong. Do not flatten complex periods into a simplistic uninterrupted succession.

Every exhibit record contains:
- stable exhibit ID;
- period/date range;
- title, short summary and detailed text keys;
- source(s) and last review date;
- uncertainty label (`ARCHAEOLOGICAL_EVIDENCE`, `TEXTUAL_TRADITION`, `LEGEND`, `SCHOLARLY_DEBATE`, `CONSENSUS`, `UNCERTAIN`);
- media provenance and reconstruction label;
- location and access class.

Distinguish fact, tradition and legend. Do not create fake archival documents, fake quotations, false artefact provenance or AI imagery presented as an authentic photograph. Any exhibit with no source remains `DRAFT_UNVERIFIED` and is not published.

Visitor experience:
- grand orientation lobby;
- chronological route and central atrium;
- gallery zones for periods and transitions;
- dioramas, maps, models and daily-life scenes;
- optional detailed alcoves;
- accessible circulation, seating, toilets/service rooms where represented;
- curator NPC anchor (dialogue/AI is later stage);
- short and long routes with no dead ends.

### C. Imperial Archive — 皇家档案馆
Purpose: records, court documents, maps, administrative registers and conservation. Archive reading/research area may have controlled official and scholar access; storage stacks and original collection stores remain staff-only. The Archive is distinct from the public museum galleries.

## 3. Access model

| Area | Visitor | Museum staff | Authorized officials | Emperor |
|---|---|---|---|---|
| Public entrance/lobby | Yes | Yes | Yes | Yes |
| History Hall galleries | Yes | Yes | Yes | Yes |
| Public Treasury exhibition | Yes | Yes | Yes | Yes |
| Staff conservation/storage | No | Yes | By permit | Yes |
| Restricted archive | No | Yes | By permit | Yes |
| Secret Imperial Vault | No | No | Explicit special permission only | Yes |
| Security/maintenance | No | Yes | By role | Yes |

## 4. Vertical and horizontal envelope

A previous discussion proposed a broad underground complex and four provisional levels. This pack does not freeze those values because the repository already contains a separate Imperial Vault at Y=-56 with an 8-block world-bottom margin exception. Current canonical project policy defaults to 16-block excavation clearance. Before any excavation:

1. Verify actual min/max world build height in the target Minecraft Java version and any Bedrock profile.
2. Survey surface foundations, terrain, water routes and existing basement/vault placements.
3. Decide whether the legacy vault is preserved, merged, moved or deferred through ADR.
4. Design a full vertical section with structural supports, waterproofing, sump, drainage outlet, ventilation, stairs/elevators and emergency exits.
5. Keep all finished floors above the approved minimum clearance. The old Y=-56 vault exception is not blanket approval for new excavation.

Do not automatically adopt suggested levels Y=48/32/16/0 as fixed until site survey and world bounds are proven. They are a starting concept only.

## 5. Safety and engineering

- Independent public and service routes.
- At least two egress routes where geometry permits.
- No closed drainage basin around any basement.
- Perimeter drains, waterproof shell, sump and verified outfall.
- Ventilation and lighting representation.
- No mass dropped-item entities for treasures; use containers, data-driven inventories or display entities within performance limits.
- No trap can permanently block the only exit.
- Public path must never enter restricted storage by mistake.
- Backup/rollback is mandatory before any excavation or placement.

## 6. Construction dependencies

The underground complex is planned concurrently with surface building foundations, moat, Golden Water River and district drainage. It is built only after a combined surface/subsurface clash map is accepted. No after-the-fact tunnelling under existing foundations.

## 7. Acceptance

- History Hall is public and its in-world chronology ends around 1790.
- Treasury has public exhibit and restricted storage zones.
- Archive has research and controlled storage separation.
- Every exhibit has traceable source and uncertainty label.
- Water-tightness/soak and save-reload tests pass.
- Surface/subsurface collision check shows zero unapproved clashes.
- Egress and access-control paths are tested in the actual game.
