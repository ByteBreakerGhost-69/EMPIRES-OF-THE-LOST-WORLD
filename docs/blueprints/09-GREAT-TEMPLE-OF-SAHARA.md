# Blueprint 09 — Great Temple of Sahara

**ID:** `temple:sahara/great_temple` · **Centre:** (7,500,2,500) · **Outer envelope:** 401×401 · **Area:** 160,801 blocks² · **Total vertical envelope:** 141 blocks (63 above surface + up to 78 underground) · **3 surface + 3 underground levels**.

## Exterior
Sandstone monumental composition with broad forecourt, four main corner masses/pillars, central entrance, carved/relief bands, shaded porticos and a clearly visible high silhouette. Avoid making every wall feature identical. Main entrance 9 blocks clear wide and 11 high. Forecourt 41 blocks deep. Outer stair 7 blocks wide.

## Six vertical levels (separate from eight puzzle-room IDs)
| Level | Elevation from surveyed surface datum | Rooms / function |
|---|---:|---|
| F0 — surface/entry | 0 to +21 | S0 approach/courtyard, S1 entry vestibule, lower part of S2 orientation room |
| F1 — upper gallery | +22 to +41 | upper part of S2 and S3 sun-shadow hall |
| F2 — roof/observatory | +42 to +63 | observation deck, clue sightline and roof service route; optional route, not a mandatory puzzle gate |
| B1 — underground 1 | −1 to −18 | S4 water-channel logic room |
| B2 — underground 2 | −19 to −45 | S5 sealed tomb gallery and symbol sequence |
| B3 — underground 3 | −46 to −78 | S6 guardian/trap corridor and S7 final Atlas Vault |

Puzzle-room IDs S0–S7 are logical quest spaces, not a one-to-one count of storeys. Actual world Y values shift to the surveyed site datum. The lowest underground floor must remain at least 8 blocks above the configured minimum build height; reduce depth and reflow B-levels where required.

## Puzzle sequence
S0 approach/courtyard → S1 entry vestibule → S2 four-pillar orientation room → S3 sun-shadow hall → S4 water-channel logic room → S5 sealed tomb gallery → S6 guardian/trap corridor → S7 final Atlas Vault. This sequence exactly matches PRD 09. Every mandatory puzzle has reset/recovery. Trap cues use visible block/light cues, not invisible instant-kill hazards.

## Engineering
Use 8-block main bay and 4-block partitions. Corridors 5 clear; public stairs 5–7; chambers at least 17×17; final chamber 25×25. Separate water channel from treasure storage with waterproof lining. Keep redstone/scripting accessible to author for maintenance.

## Acceptance
All 6 vertical levels accessible; traps are telegraphed; room sequence matches PRD state machine; atlas only grants once; underground build height validated; all entrances/exits navigable.
