# Manufacturing Plan — Connecting Rod CR-001

## 1. Stock and workholding

| | |
|---|---|
| Stock | Alloy steel billet 223 × 68 × 34 mm (3 mm per side, 2 mm top and bottom) |
| WCS | Stock top centre; X along the rod axis, Z up out of the stock |
| Op10 → Op20 | Part flipped about the X axis; Op20 uses the stock left by Op10 |
| Op30 / Op40 | Stock continues from Op20; the part is presented on its side so the tool axis is −X (Op30) and +Y (Op40) |
| Machine | 3-axis vertical machining centre, Fanuc-style control |

## 2. Manufacturing decisions

| Decision | Rationale |
|---|---|
| Two-sided machining with a 19 mm cut depth per side | The part is 30 mm thick plus 2 mm facing stock per side. Each side cuts past the mid-plane (−17 mm) to −19 mm, so the two sides overlap by 4 mm and leave no uncut ridge. |
| 3D adaptive clearing, Ø12 tool, 1.2 mm optimal load, 8 mm stepdown | Constant tool engagement keeps cutting forces low in alloy steel and removes the bore cores and shank flanks without selection geometry. 0.3 mm left for finishing. |
| Outer profile finished by a 2D contour from the mid-height section outline | The outline is taken from the model (section at z = 4 mm), so the finishing path follows the real blended profile. The contour runs on the outside of the part on both sides (checked in the G-code). |
| Web recess by a Ø6 end mill in 1.5 mm stepdowns | The recess is 12 mm wide, so a Ø12 tool cannot enter it; Ø6 fits with margin. |
| Bores: adaptive → bore semi-finish (0.1 mm left) → ream (Ø22) / fine bore (Ø42) | Progressive stock removal keeps the finishing allowance small and even for H7 size. The Ø22 bore is reamed; the Ø42 bore is fine-bored in one pass for roundness and size control. |
| Lug holes drilled from the split face | The split face is a flat, unobstructed face, and the bolt holes run parallel to the rod axis. Approaching from −X gives the shortest hole depth (12 mm). |
| Oil hole last | Drilled after the bore is finished, so the bore edge is not distorted by burr removal. |
| Spot drill before every drilled hole | Keeps the Ø6.6 and Ø4 drills on location. |
| One NC program per tool and setup | Output as 14 short programs, each starting with its tool change. |

## 3. Tooling

| Tool | Description | Ø (mm) | Flutes | Speed (rpm) | Feed (mm/min) | Used in |
|---|---|---|---|---|---|---|
| T1 | Face mill, 5 inserts | 50 | 5 | 1150 | 690 | A1, B1 |
| T2 | Carbide end mill (roughing) | 12 | 4 | 3980 | 950 | A2, B2 |
| T3 | Carbide long-flute end mill (finishing) | 12 | 4 | 4775 | 955 | A4, B4, B5 |
| T4 | Carbide end mill | 6 | 4 | 6000 | 700 | A3, B3 |
| T5 | Spot drill 90° | 12 | 2 | 1500 | 150 | C1, D1 |
| T7 | Drill | 6.6 | 2 | 1450 | 175 | C2 |
| T8 | Drill | 4 | 2 | 2400 | 190 | D2 |
| T9 | Reamer | 22 | 6 | 300 | 120 | B6 |
| T10 | Fine boring head | 42 | 1 | 1100 | 90 | B7 |

All tools use flood coolant; a tool-holder model is attached to each tool for the simulation.

## 4. Operation sequence

| Op | Setup | Operation | Tool | Fusion cutting-time estimate |
|---|---|---|---|---|
| A1 | Op10 | Face top | T1 | 0.9 min |
| A2 | Op10 | 3D adaptive rough | T2 | 41.4 min |
| A3 | Op10 | Web pocket | T4 | 3.7 min |
| A4 | Op10 | Outer profile finish | T3 | 1.4 min |
| B1 | Op20 | Face top | T1 | 0.9 min |
| B2 | Op20 | 3D adaptive rough | T2 | 41.5 min |
| B3 | Op20 | Web pocket | T4 | 3.7 min |
| B4 | Op20 | Outer profile finish | T3 | 1.4 min |
| B5 | Op20 | Bore semi-finish, both bores | T3 | 3.3 min |
| B6 | Op20 | Ream Ø22 H7 | T9 | 0.5 min |
| B7 | Op20 | Fine bore Ø42 H7 | T10 | 0.8 min |
| C1 | Op30 | Spot drill lug holes | T5 | 0.3 min |
| C2 | Op30 | Drill Ø6.6 lug holes | T7 | 0.2 min |
| D1 | Op40 | Spot drill oil hole | T5 | 0.2 min |
| D2 | Op40 | Drill Ø4 oil hole | T8 | 0.1 min |
| | | **Total cutting time** | | **≈ 100 min** |

Times exclude tool changes, setup and workpiece handling.

## 5. NC programs

Post processor: Fanuc. Output units: millimetres. Folder: `cam/nc/`.

| File | Program | Contents |
|---|---|---|
| `OP10_T01_FACE_MILL.nc` | O1011 | A1 |
| `OP10_T02_ROUGHING.nc` | O1012 | A2 |
| `OP10_T04_WEB_POCKET.nc` | O1013 | A3 |
| `OP10_T03_PROFILE_FINISH.nc` | O1014 | A4 |
| `OP20_T01_FACE_MILL.nc` | O1021 | B1 |
| `OP20_T02_ROUGHING.nc` | O1022 | B2 |
| `OP20_T04_WEB_POCKET.nc` | O1023 | B3 |
| `OP20_T03_PROFILE_AND_BORE_FINISH.nc` | O1024 | B4, B5 |
| `OP20_T09_REAM_D22.nc` | O1025 | B6 |
| `OP20_T10_FINE_BORE_D42.nc` | O1026 | B7 |
| `OP30_T05_SPOT_DRILL.nc` | O1031 | C1 |
| `OP30_T07_DRILL_D6_6.nc` | O1032 | C2 |
| `OP40_T05_SPOT_DRILL.nc` | O1041 | D1 |
| `OP40_T08_DRILL_D4.nc` | O1042 | D2 |

Rapid moves in these files are output at cutting feed, a Fusion personal-use output setting. Re-posting from the Fusion model with a full subscription gives unrestricted rapids and a single combined program per setup.

## 6. Production scenarios

| Scenario | Approach |
|---|---|
| **Prototype / one-off** (this plan) | Billet stock, four setups, general-purpose vice with soft jaws for Op10/Op20; angle plate or tilting vice for Op30/Op40. |
| **Small batch (10–100)** | Dedicated soft jaws and stops for Op10/Op20; one fixture plate holding the part on its side for Op30 and Op40 together; tool-life counters on T2 (the long adaptive passes); touch-probe on the WCS and on bore size. |
| **Series (1 000+)** | Closed-die forged near-net blank in place of billet, so only datum faces, bores and holes are machined. Cap separated from the rod after forging (saw cut or fracture split), then both machined as a pair. Bores finished by honing after assembly of the torqued cap. Op30/Op40 move onto a horizontal machining centre or a 4-axis fixture. |

## 7. Inspection plan

| Feature | Specification | Method |
|---|---|---|
| Centre distance | 195 H6 | CMM, or bore-to-bore gauge on a surface plate |
| Ø42 bore | H7, cylindricity 0.008, Ra 0.8 | Bore gauge or air gauge at three depths and two angles; roundness trace |
| Ø22 bore | H7, Ra 0.8 | Plug gauge (GO / NO-GO) |
| Bore parallelism | 0.020, datum A | CMM, or test mandrels in both bores |
| Big-end and small-end width | 30 g6, 28 g6, parallelism 0.020 | Micrometer, 4 points |
| Split face | Flatness 0.010, Ra 1.6 | Surface plate with dial indicator or CMM |
| Lug holes | 2 × Ø6.6, position Ø0.10 | CMM; pin gauge |
| Oil hole | Ø4, position Ø0.20 | Pin gauge; visual check of the countersink |
| Wall thickness at bolt holes and big-end ring | Per drawing geometry | Ultrasonic or CMM probe check on first article |
| Cracks and laps | None | Magnetic-particle inspection |
