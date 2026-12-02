# Start here: Crosshead Body (CH-001)

**One-page guide for contractors and reviewers**

## Which file to open

| You want to | Open |
|---|---|
| Open the model in any CAD tool | `cad/crosshead-body.step` |
| Edit the parametric model in Fusion | `cad/crosshead-body.f3d` |
| View or print the mesh | `cad/crosshead-body.stl` |
| Read the drawing with GD&T | `drawings/CH-001_crosshead_body_drawing.pdf` |
| Use the drawing geometry in 2D CAD | `drawings/CH-001_crosshead_body_drawing.dxf` |
| See setups, tooling, workholding and inspection plan | `docs/manufacturing-plan.md` |
| Load the CNC programs | `cam/nc/` (Haas NGC, one file per operation) |
| Watch the machine simulation | `video/machine-simulation.mp4` |

## Import check

After importing the STEP file you should see **1 body**: 204 x 112 x 274 mm overall, volume 1,689 cm3. The base plate is 204 x 112 x 28 mm; the housing above it is 90 deep x 76 wide x 190 high.

## Status

Design release, Rev A: 3D model, A3 drawing with size tolerances and GD&T (PDF, DXF, SVG), manufacturing plan, three-setup Fusion Manufacture program (14 operations, toolpaths generated, NC programs posted) and machine simulation video.

## Key facts

- 204 x 112 x 274 mm overall, 12.49 kg in grey cast iron (ASTM A48 Class 30)
- Rod-end bore D50 H7, brass seat 72 H7 (R36), two D28 H12 bolt holes 130 apart
- CAM: 3 setups, 14 operations, about 15.1 h programmed machining time from a solid block

## Questions?

**Oluwatimileyin Oluleye**, Enclosure & Product Design Engineer: oluwatimileyinoluleye@gmail.com
