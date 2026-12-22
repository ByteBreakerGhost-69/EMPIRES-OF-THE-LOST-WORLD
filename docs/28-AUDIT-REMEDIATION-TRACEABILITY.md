# Audit Remediation Traceability — v3.0

| Earlier gap | v3.0 change | Evidence path | Remaining proof |
|---|---|---|---|
| Region anchors and placement uncertain | Canonical region JSON and fixed district/village parcels | `WORLD_LAYOUT_MASTER.json`, `SITE_PLACEMENT_MASTER.json` | Generator collision and world survey |
| Building dimensions not operational | 38 archetype registry plus dimension schedule and primary blueprint sheets | `blueprints/json/structure_registry.json`, `docs/blueprints/` | Full voxel plans, elevations, sections and as-built scan for every structure |
| Temple site required high-relief terrain | Redesigned as lowland Temple of the Eternal Plain 401×401×91 | `docs/blueprints/10-TEMPLE-OF-THE-ETERNAL-PLAIN.md`, registry, master JSON | Real world terrain prototype and vertical section |
| Project focus needed stronger construction priority | v3.0 defines construction, architecture, lowland terrain and world quality as the central scope | `docs/00-PROJECT-CHARTER.md`, `CLAUDE.md` | Keep future PRDs aligned with the construction-first charter |
| Infrastructure not engineered | Added road hierarchy, bridges, rivers, canals and drainage | PRD 19 and PRD 31 | Site-specific route and water profiles |
| Puzzle flow too conceptual | Added state machine, checkpoints, reset and reward policy | PRD 09 and temple blueprints | In-game 50-loop test |
| Recovery and player-block safety weak | Added transactions, chunk batching, backups and idempotency | PRD 15 and PRD 20 | Fault-injection and restore tests |
| Performance thresholds unclear | Added provisional FPS/NPC targets and test evidence policy | PRD 18, tests catalog | Measure on named Oppo and Java reference hardware |
| Historical claims need traceability | Added source and reconstruction review requirements | PRD 17 and museum PRD | Curated exhibit ledger |

Static files do not prove Minecraft playability. All actual game/device tests remain NOT_RUN until evidence is recorded.
