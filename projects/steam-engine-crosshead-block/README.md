# Steam Engine Crosshead Block (Part 1)

Production-oriented CAD/CAM package for the forked piston-rod end ("block") of a steam engine crosshead (Fig. 18.2, Part 1). Designed in Autodesk Fusion, with a dimensioned and toleranced A3 drawing including GD&T, STEP/STL models and a four-setup CNC milling process with generated toolpaths and a machine simulation.

| Iso - top right | Iso - top left |
|---|---|
| ![Iso top right](images/crosshead-block-iso-top-right.png) | ![Iso top left](images/crosshead-block-iso-top-left.png) |
| **Iso - bottom right** | **Iso - bottom left** |
| ![Iso bottom right](images/crosshead-block-iso-bottom-right.png) | ![Iso bottom left](images/crosshead-block-iso-bottom-left.png) |

| Front | Top | Right |
|---|---|---|
| ![Front](images/crosshead-block-front.png) | ![Top](images/crosshead-block-top.png) | ![Right](images/crosshead-block-right.png) |

## Part specification

| Item | Value |
|---|---|
| Part | Crosshead block (fork end), Part No. 1 of 5, Qty 1 |
| Material | Carbon steel (CS), C45 / EN8 equivalent |
| Overall size | 160 x 62 x 100 mm |
| Volume / mass | 355.4 cm3 / 2.79 kg (at 7.85 g/cm3) |
| Collar | D62 x 12 |
| Shank | D50, 70 long (to fork transition) |
| Tapered bore (piston rod seat) | D25 to D20 over 92 mm depth, Ra 1.6 |
| Cotter slot | 24 x 25 through, 32 mm from end face |
| Fork | 100 overall, 40 H9 gap, 30 mm prongs, R5 root radii |
| Pin hole | D32 H7 (+0.025 / 0), centre 130 mm from end face, through both prongs |
| Prong end | R30 |
| General tolerance | ISO 2768-mK |

## Tolerancing and GD&T (drawing XH-CH-001, Rev A)

| Feature | Control |
|---|---|
| Datum A | Collar end face |
| Datum B | Axis of tapered bore |
| Datum C | Outer face of lower prong |
| Pin hole D32 H7 | Position D0.05 \| A \| B (basic 130), cylindricity 0.01, perpendicularity 0.02 \| C |
| Tapered bore | Perpendicularity D0.03 \| A |
| Shank / collar | Circular runout 0.05 \| B |
| Prong outer face | Flatness 0.03 |
| Gap faces | Parallelism 0.03 \| C |
| Cotter slot width | 25 +/-0.1 |

Drawing: [`drawings/XH-CH-001_crosshead_block_drawing.pdf`](drawings/XH-CH-001_crosshead_block_drawing.pdf) (A3, third-angle, side view, plan view, end view, Section A-A, notes and title block).

![Technical drawing](drawings/XH-CH-001_crosshead_block_drawing.png)

## CNC manufacturing process

Target machine: 3-axis vertical machining centre (HAAS VF-2 class). Stock: rectangular carbon-steel bar with 2 mm allowance per side. Four setups, 14 operations, all toolpaths generated in Fusion Manufacture with no errors or warnings.

| Setup | Orientation | Operations | Est. time |
|---|---|---|---|
| 1 - Top side | Y+ up | Face D50, adaptive rough D25, rest machining D12, parallel finish D10 ball | 49.5 min |
| 2 - Bottom side | Y- up (flip) | Same as Setup 1 on the opposite side | 49.5 min |
| 3 - Pin hole | Z+ up | Face D50, drill D25, helical bore D16 | 3.9 min |
| 4 - Tapered bore | X- up (collar end) | Face D50, drill D20 x 92, adaptive taper clearing D12 | 17.0 min |
| **Total** | | | **about 120 min per part** (Fusion estimate) |

Full process plan, tooling, workholding and production scenarios: [`docs/manufacturing-plan.md`](docs/manufacturing-plan.md).

## Machine simulation

Machine simulation on a HAAS VF-2 vertical machining centre, showing the machine, vise, tool and holder, and the stock being cut: [`video/machine-simulation.mp4`](video/machine-simulation.mp4) (28 s).

## Files

```
cad/        steam-engine-crosshead-block.step, .stl (and .f3d)
drawings/   XH-CH-001_crosshead_block_drawing.pdf / .png
images/     3D views of the finished design
docs/       manufacturing-plan.md
video/      machine-simulation.mp4
```

- **STEP**: neutral CAD exchange model for CAM, CAE and CMM programming
- **STL**: mesh for visualisation and fit-check prototypes

**Oluwatimileyin Oluleye**, Enclosure & Product Design Engineer: oluwatimileyinoluleye@gmail.com
