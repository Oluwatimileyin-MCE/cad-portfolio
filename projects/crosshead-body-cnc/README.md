# Crosshead Body (CH-001): Cast-Iron CNC Part

Crosshead body (Item 1 of a steam-engine crosshead assembly), designed in Autodesk Fusion for 3-axis CNC machining from grey cast iron. The release covers the 3D model, an A3 drawing with GD&T, a manufacturing plan, a three-setup CAM program with posted NC code, and a machine simulation video.

![Crosshead body, front-right isometric](images/crosshead-body-iso-front-right.png)

## Specification

| Property | Value |
|---|---|
| Part | Crosshead Body, Item 1 (drawing CH-001, Rev A) |
| Material | Grey cast iron, ASTM A48 Class 30 (approx. EN-GJL-250 / IS 210 FG260) |
| Envelope | 204 x 112 x 274 mm |
| Volume / mass | 1,689 cm3 / 12.49 kg |
| General tolerance | ISO 2768-mK |
| Machine class | 3-axis vertical machining centre (Haas VF-2 class) |

### Key features and tolerances

| Feature | Specification |
|---|---|
| Rod-end bore | D50 H7, position D0.1 to datums B, A, C, cylindricity 0.01 |
| Brass seat | R36 D-shaped pocket, 72 H7 width, profile 0.05 to A, B, wall parallelism 0.03 to A |
| Bolt holes (2x) | D28 H12, 130 apart, position D0.2 to datums B, A, C |
| Cover face | Flatness 0.05, parallelism 0.05 to B |
| Base underside (datum A) | Flatness 0.05, Ra 3.2 |
| Stem | 56 wide, 45 deg x 10 flare to 76 |
| Housing top | R25 corners |

Datums: **A** base underside, **B** rod-end face of the housing, **C** housing median plane.

## Views

| | |
|---|---|
| ![Rod-end side](images/crosshead-body-iso-rod-end-side.png) | ![Underside](images/crosshead-body-iso-underside.png) |
| ![Rear](images/crosshead-body-iso-rear.png) | ![Front](images/crosshead-body-front.png) |
| ![Right side](images/crosshead-body-right.png) | ![Top](images/crosshead-body-top.png) |

## Technical drawing

A3 sheet with front, side and top views, full dimensions, datum scheme, GD&T frames, tolerance schedule, surface-texture requirements and title block.

| Format | File |
|---|---|
| PDF | [drawings/CH-001_crosshead_body_drawing.pdf](drawings/CH-001_crosshead_body_drawing.pdf) |
| DXF (2D, AutoCAD-compatible, mm, layers: OUTLINE, THIN, HIDDEN, CENTER, TEXT) | [drawings/CH-001_crosshead_body_drawing.dxf](drawings/CH-001_crosshead_body_drawing.dxf) |
| SVG | [drawings/CH-001_crosshead_body_drawing.svg](drawings/CH-001_crosshead_body_drawing.svg) |
| PNG | [drawings/CH-001_crosshead_body_drawing.png](drawings/CH-001_crosshead_body_drawing.png) |

![Technical drawing](drawings/CH-001_crosshead_body_drawing.png)

## CNC manufacturing

Three setups on a 3-axis machine (the two Z faces, then the X-axis holes and bore), 14 operations and six tools, post-processed to Haas NGC programs in [cam/nc](cam/nc).

| Setup | Operations |
|---|---|
| OP10 (+Z) | Face, 3D adaptive rough, steep-wall finish, sloped-zone finish, flat finish |
| OP20 (-Z) | Same sequence on the second face |
| OP30 (+X) | Spot drill, D25 drill, circular-mill D28 bolt holes, circular-mill D50 bore |

| Roughing (adaptive) | Finishing |
|---|---|
| ![Adaptive roughing toolpath](images/toolpath-op10-adaptive-roughing.png) | ![Finishing toolpaths](images/toolpath-op10-finishing.png) |

The full process record (setups, tooling, cutting data, per-operation times, workholding, inspection plan and production scenarios) is in [docs/manufacturing-plan.md](docs/manufacturing-plan.md).

## Machine simulation

Haas VF-2 machine simulation in Fusion Manufacture, showing the machine, the part and the toolpaths: [video/machine-simulation.mp4](video/machine-simulation.mp4).

## Repository contents

```
cad/        crosshead-body.step, crosshead-body.stl, crosshead-body.f3d
drawings/   CH-001 drawing (PDF, DXF, SVG, PNG)
images/     model views and toolpath images
cam/nc/     Haas NGC programs 1001-1014, one per operation
docs/       manufacturing plan
video/      machine simulation
```

## Tools

Autodesk Fusion (CAD and CAM), Haas NGC post processor.
