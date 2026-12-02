# Start here: Raspberry Pi 5 Enclosure

**One-page guide for contractors and reviewers**

## Which file to open

| You want to | Open |
|---|---|
| Edit the design in Fusion | `cad/RPi5_Case.f3d` |
| Open it in any other CAD tool | `cad/RPi5_Case_Assembly.step` (base, lid and board reference) or the single-part STEP files |
| Print it | `cad/RPi5_Case_Base.stl` and `cad/RPi5_Case_Lid_print_orientation.stl` (already in print orientation) |
| Read the drawings | `drawings/RPi5_Case_Technical_Drawing.pdf` (2 sheets, A3, 1:1) |
| Use the 2D geometry | `drawings/*.dxf` |
| Watch the print simulation | `simulation/RPi5_Case_Print_Simulation.mp4` |
| See every dimension and opening | `README.md` |

## Status

Complete design release, Rev A: parametric 3D model, two-sheet drawing set, STEP and STL files, interference-checked against a Raspberry Pi 5 reference model, print simulation.

## Key facts

- Overall size 90.0 x 61.0 x 26.7 mm, two parts (base and lid)
- PETG or ABS, no supports needed on either part
- Fasteners: 4 x M2.5 x 12 mm self-tapping screws
- Access to USB-C, 2 x micro-HDMI, 2 x USB 3.0, 2 x USB 2.0, Ethernet, CSI/DSI, GPIO and microSD
