# Crosshead Body: Manufacturing Process Record

Part: **Crosshead Body (Item 1)**, drawing CH-001-A, rev A  
Machine class: 3-axis vertical machining centre (Haas VF-2 class, 762 × 406 × 508 mm travel)  
Controller output: Haas NGC post (haas next generation.cps), metric

## 1. Part summary

| Property | Value |
|---|---|
| Envelope | 204 × 112 × 274 mm |
| Material | Grey cast iron, ASTM A48 Class 30 (approx. EN-GJL-250 / IS 210 FG260) |
| Volume / mass | 1,689 cm³ / 12.49 kg |
| Key features | ×50 H7 rod-end bore, 72 H7 D-shaped brass seat (R36), 2 × Ø28 H12 bolt holes (130 apart), 45° stem flare, R25 housing corners |
| Datums | A = base underside, B = rod-end face of housing, C = housing median plane |

## 2. Stock and setups

Stock: rectangular block 208 × 278 × 116 mm (2 mm allowance on every face of the finished envelope).

| Setup | Orientation (WCS Z axis) | Purpose |
|---|---|---|
| OP10 | Model +Z | Face, rough and finish first side: outer profile, stem flare, R25 corners, brass seat |
| OP20 | Model -Z (part flipped about the X axis) | Face, rough and finish second side. Stock carried over from OP10 |
| OP30 | Model +X | Bolt holes Ø28 and rod-end bore Ø50, axis along X. Stock carried over from OP20 |

Work offset G54 at stock top centre in each setup.

## 3. Tooling and cutting data (grey cast iron, dry or air blast)

| Tool | Description | Spindle | Cutting feed |
|---|---|---|---|
| T1 | Ø50 face mill, carbide inserts | 954 rpm | 572 mm/min |
| T2 | Ø20 4-flute roughing end mill, 62 mm flute (long reach) | 1,909 rpm | 610 mm/min |
| T3 | Ø16 4-flute finishing end mill, 62 mm flute (long reach) | 2,785 rpm | 557 mm/min |
| T4 | Ø12 90° spot drill | 2,100 rpm | 250 mm/min |
| T5 | Ø25 drill, carbide, through-coolant | 890 rpm | 110 mm/min (peck 25 mm) |
| T6 | Ø16 4-flute end mill, 95 mm flute (extra long reach) | 2,387 rpm | 381 mm/min |

## 4. Operation list and programmed times

| Program | Operation | Tool | Time (min) |
|---|---|---|---|
| O1001 | OP10-1 Face (+Z) | T1 | 4.3 |
| O1002 | OP10-2 3D adaptive rough, 0.5 mm left | T2 | 404.0 |
| O1003 | OP10-3 Finish steep walls (80-90°), 20 mm stepdown | T3 | 23.6 |
| O1004 | OP10-4 Finish sloped zones (0-80°), 0.8 mm stepdown | T3 | 9.9 |
| O1005 | OP10-5 Finish flat faces | T3 | 4.7 |
| O1006 | OP20-1 Face (-Z) | T1 | 4.3 |
| O1007 | OP20-2 3D adaptive rough, 0.5 mm left | T2 | 403.7 |
| O1008 | OP20-3 Finish steep walls | T3 | 23.6 |
| O1009 | OP20-4 Finish sloped zones | T3 | 9.8 |
| O1010 | OP20-5 Finish flat faces | T3 | 4.7 |
| O1011 | OP30-1 Spot drill bolt holes | T4 | 0.1 |
| O1012 | OP30-2 Drill Ø25 bolt holes (peck) | T5 | 2.0 |
| O1013 | OP30-3 Circular-mill bolt holes to Ø28 | T6 | 9.3 |
| O1014 | OP30-4 Circular-mill rod-end bore to Ø50 | T6 | 3.0 |
| | **Total programmed (from solid billet)** | | **approx. 907 min (15.1 h)** |

Times are Fusion CAM estimates (feed scale 100 %, 15 s per tool change). Rapid moves are conservatively limited in the estimate.

## 5. Manufacturing decisions

- **Three setups, no fourth axis.** Every feature is reachable from +Z, -Z or +X. The part is symmetric about Z = 0, so OP20 repeats the OP10 strategy on the opposite face.
- **Adaptive roughing with a long-reach Ø20 tool.** Constant tool engagement (2 mm radial, 12 mm axial) keeps load predictable in cast iron and makes each side 58 mm depth reachable with a single tool.
- **Finishing split by surface type.** Steep walls use a large stepdown, since vertical walls gain nothing from fine Z-levels. Only the 45° flare and R25 corners get the 0.8 mm stepdown. Flats are cleaned in a dedicated pass.
- **Holes finished by circular interpolation.** Spot, drill to Ø25, then Ø16 helical milling to Ø28 and Ø50 gives size control through tool offsets and avoids a dedicated boring bar for the Ø28 holes.
- **Cutting data held on each operation.** Spindle speed and feed are set at operation level so the posted code carries the cast-iron values.

## 6. Workholding (recommended)

- **OP10 / OP20:** clamp on the stock plate section in a machine vise or on a sub-plate with side clamps, leaving the full profile height exposed to the tool. Flip about the X axis and re-indicate from the faced surfaces.
- **OP30:** mount the part on an angle plate or tombstone with datum A (base underside) against the locating face, so the bolt-hole and bore axes run along the spindle.

## 7. Inspection plan

| Characteristic | Method |
|---|---|
| Datums A, B, C; flatness and perpendicularity of A and B faces | CMM or surface plate with indicator |
| ×50 H7 bore | Air gauge or bore gauge, plus cylindricity trace |
| 72 H7 seat width, R36 profile | CMM profile scan, micrometer for width |
| ×28 H12 holes, position Ø0.2 to B, A, C | Go/no-go gauge, CMM position |
| ×50 position Ø0.1 to B, A, C | CMM |
| Cover face flatness 0.05 and parallelism 0.05 to B | CMM or granite plate |
| General dimensions | Calipers and micrometers to ISO 2768-mK |
| Surface texture Ra 1.6 / 3.2 / 6.3 | Profilometer on seat, bore and datum faces |

## 8. Production scenarios

| Scenario | Approach | Indicative machine time |
|---|---|---|
| **Prototype / one-off** | Machine from solid block exactly as programmed above | approx. 15.1 h |
| **Small batch (10-100)** | Cast blank with about 3 mm machining allowance. Drop the adaptive roughing programs. Keep face, finish and hole operations | approx. 1.7 h of programmed finishing and hole time per part, plus allowance removal |
| **Series production** | Cast blank, dedicated fixture or tombstone with several parts per cycle, a boring head for Ø50 H7 and a gauge-controlled Ø28 | Cycle time set by fixture and tooling, with opportunity for multi-part fixturing |

The small-batch figure is the sum of the finishing, facing and hole operations in section 4 (99 min). It excludes allowance roughing and first-article work.
