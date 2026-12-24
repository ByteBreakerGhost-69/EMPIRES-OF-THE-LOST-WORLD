# 14 — Historical Map Georeferencing & Landmark Placement PRD

## 1. Purpose
Convert the historic Beijing maps and Palace Museum plans into defensible relative site locations for the Minecraft masterplan. This PRD is required because a name list or a modern tourism map is not enough to place 1790-era gates, palace compounds, water lines or government sites to block coordinates.

## 2. Required source set

At minimum compare:

- `Qianlong Jingcheng Quantu` / Complete Map of Peking, c. 1750 (Toyo Bunko/NII digital archive).
- `Jinghui Beijing Tu` / Detailed Map of Beijing, 1747–1776 (British Library shelfmark Maps S.T.P.485; catalogued by Academia Sinica Digital Atlas).
- Palace Museum official layout and detailed plans/images for the Forbidden City and specific compounds.
- Late-Qing city map for comparative morphology only, not as a direct 1790 plan.
- UNESCO Beijing Central Axis map/description for broad central-axis relationships.
- Baratta & Magli (2021) for the 2.5° palace/wall orientation hypothesis and the distinction between this axis and the broader cardinal urban grid.

## 3. Georeferencing workflow

1. Download/view the complete map sheets at the highest resolution and lawful access allowed by the collection.
2. Record source scale, orientation, projection assumptions, sheet boundaries, drawing date, copy/print date and known distortions.
3. Identify control points visible both on the historic map and on a modern reliable base: surviving city gates, palace corners, moat corners, temple precinct boundaries, street intersections and water crossings.
4. Use enough well-distributed control points; do not georeference using only the Forbidden City corners if the city map has sheet distortion.
5. Fit at least two models for comparison: a similarity/affine transform and a more flexible local transform only if source distortion justifies it.
6. Record root-mean-square error and residual error at each control point. Exclude uncertain points with a written reason, not silently.
7. Compare independent maps. Note which features survive across both, which are changed and which are missing.
8. Derive historic feature polygons/centre-lines with confidence labels. Do not invent geometry where the map is too schematic.
9. Convert real-map relationships into the project-local city layout only after selecting an explicit game scale and reference anchors.
10. Store original source coordinates and transformed city-local coordinates separately.

## 4. Accuracy and confidence labels

- `A_SOURCE_DIMENSIONED`: official/archival dimensioned plan or surveyed measured drawing.
- `B_MAP_REGISTERED_HIGH`: multiple control points and low residual; visible landmark identity is clear.
- `C_MAP_REGISTERED_MEDIUM`: map registration workable but source is pictorial/generalised or residual is moderate.
- `D_APPROXIMATE_RELATIONSHIP`: only adjacency, orientation or broad location is clear.
- `E_DESIGN_PROPOSAL`: project-defined placement with no claim to exact historical coordinates.
- `UNPLACED`: do not assign a coordinate until evidence arrives.

Store numerical residual units (source pixels and/or map metres where scale is verified), confidence class and reviewer.

## 5. 2.5-degree palace orientation

> **Superseded for the main axis by ADR-005 (Accepted 2026-12-23): 2.2° west of geographic north.** The paper's text says 2.5°, but its Table 2 lists an azimuth of 177°40′, which is 2.33°. The project's own measurement of major north–south streets is about 1.65°, so a cardinal grid is a design choice. The original text is kept below.

Baratta & Magli (2021) report a 2.5° westward deviation of the Forbidden City axis and a surviving Ming wall section; they also report the wider urban grid they measured to be close to cardinal. This is a scholarly interpretation of Ming planning. The owner has selected the 2.5° orientation as a design direction for the palace. It must not be generalized to the entire city grid. The exact bearing used by the project must record whether it is geographic north, a true/magnetic azimuth, the paper's reference meridian, and the chosen sign convention.

The same study discusses the east and west side gates as displaced southward relative to the enclosure midline. Therefore:

- Do not put Donghuamen and Xihuamen at the exact midpoint of the palace east/west walls by default.
- Their local `v` coordinates remain `UNPLACED` until map/plan overlay.
- The provided coordinate helper intentionally leaves the side gates unresolved.
- The SVG moves their markers southward only as a schematic cue, not as measured coordinates.

## 6. Qianlong-period filter

The project target is around 1790. For each item, distinguish:

- established by 1790;
- altered or rebuilt after 1790;
- present-day museum name or route;
- known earlier Ming/Yuan predecessor;
- uncertain date/use;
- proposed gameplay addition.

A current structure may preserve a historic footprint but have different interior details, occupant or function. Record period-specific confidence.

## 7. Landmark placement workbook fields

`landmark_id`, `source_id`, `source_sheet`, `source_pixel_x`, `source_pixel_y`, `source_geometry_type`, `control_point_ids`, `transform_model`, `transform_parameters`, `rms_error`, `local_x`, `local_z`, `local_u`, `local_v`, `orientation`, `confidence`, `period_status`, `reviewer`, `notes`.

## 8. Deliverables

- Original map reference index and usage/license record.
- Control-point table.
- Georeferencing transform file.
- Historic landmark polygons / road / water centre-lines in GeoJSON or equivalent.
- `HISTORIC_TO_GAME_COORDINATE_REPORT.md`.
- `MAP_GEOREFERENCE_RESIDUALS.csv`.
- Updated proposed building registry with coordinate confidence.
- Side-gate offset evidence and coordinate record.

## 9. Acceptance and stop conditions

- At least two independent period-appropriate map sources compared for the historic city where available.
- Every exact coordinate has source, transform and confidence.
- The main axis angle (2.2°, ADR-005) does not rotate unrelated city roads or individual building bodies without a recorded decision.
- Side gate offsets are not guessed.
- Source distortion and uncertainty are disclosed.
- If a feature cannot be reliably placed, mark `UNPLACED` and move to owner review rather than fabricating precision.
