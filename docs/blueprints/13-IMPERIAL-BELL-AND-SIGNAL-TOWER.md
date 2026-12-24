# Blueprint 13 — Imperial Bell and Signal Tower

> **ARCHIVED_LEGACY (ADR-016, 2026-12-23).** Kept unchanged as a design reference; do not build at this location. Content below is the original text.

**ID:** `qing:palace/imperial_bell_tower` · **Centre:** (24,000,−395) · **Envelope:** 33×33 · **Footprint:** 1,089 blocks² · **Maximum height:** 73 · **Levels:** 5 · **Wall thickness:** 3 nominal.

## Site fit
The tower is located north of the Palace of Heavenly Purity within the 1,201×901 Forbidden City compound. Palace of Heavenly Purity ends at approximately Z=−335; tower begins at approximately Z=−411, leaving a target 43-block clear gap. Verify the final bounds from the registry. It is the compound's tallest vertical landmark and explains the compound-level +73 maximum.

## Floor schedule
- L0 (datum +0): 9×11 entrance vestibule, guard/control room 7×9 and stair core 5×5.
- L1 (+13): bell mechanism/maintenance gallery, clear ring path ≥3.
- L2 (+29): records/signalling chamber 9×11 and equipment store.
- L3 (+45): lookout ring, 5 clear wide, with safe parapet.
- L4 (+61): enclosed bell/signal chamber 13×13; ridge and bell canopy reach +73.

## Elevation and construction
Stone base and lower support, timber upper frame, tiered roof with 3–5 block overhang. Primary vertical support grid 8 blocks where possible; compact 4-block subgrid. Provide roof maintenance access and safe ladder/stair transition. Keep all bell/signal interactions local and event-triggered; no world-wide ticking system.

## Acceptance
All five levels accessible; bell chamber does not exceed 33×33 footprint; tower's maximum is +73 from plaza datum; it does not overlap the palace residence; upper lookout is safe; sound/interaction feature has platform fallback.