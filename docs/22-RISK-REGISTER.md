# Risk Register — Construction and World Engineering

| ID | Risk | Impact | Mitigation | Closure evidence |
|---|---|---|---|---|
| R01 | Authored terrain drifts into high relief | Breaks lowland brief and site fit | Height-grid validator and lowland seed/world template | Relief report for each region |
| R02 | Structure envelope mistaken for finished blueprint | Empty interiors, roof/plan collisions | Mandatory plans/elevations/sections/material take-off | As-built package |
| R03 | Overlapping fixed placements | Destructive overwrite or unusable access | Site placement registry and overlap validator | Clean collision report |
| R04 | Bedrock Android performance below target | Stutter/crash | Conservative active NPC caps, prebuilt world, no-shader fallback | 20-minute device soak |
| R05 | Unverified worldgen/API assumption | Build failure or unsupported feature | Pinned version spike and fallback route | Compile/import evidence |
| R06 | Water enters underground structures | Basement unusable | Drainage, lining, sump, outfall, flood simulation | Dry basement test |
| R07 | Generation interrupted or duplicated | Corrupt world | Transaction manifest, chunk batches, backups | Fault-injection restore test |
| R08 | NPC routines consume excess CPU | FPS loss | Event-driven schedules and aggregate distant simulation | Profiler report |
| R09 | Historical claims are inaccurate | Museum misinformation | Source ledger and review state | Exhibit citation audit |
| R10 | Unreviewed external skill/dependency | Security/supply-chain risk | Pin, inspect and checksum dependencies | Dependency register review |

Risk owner and status must be completed during implementation. Do not mark mitigations closed without evidence.
