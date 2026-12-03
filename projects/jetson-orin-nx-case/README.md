# Jetson Orin NX Case

A two-part, 3D-printable protective case for the NVIDIA Jetson Orin NX module, designed in Autodesk Fusion. The case locates the module on four standoffs, opens the SO-DIMM connector edge, and ventilates the module through a slotted lid.

![Isometric view](docs/images/01_iso_front_right.png)

## Product details

| Item | Value |
|---|---|
| Product | Protective case for the NVIDIA Jetson Orin NX module |
| Parts | Base and lid (2 printed parts) |
| Outer size | 82.8 x 57.2 x 22.4 mm assembled |
| Base | 82.8 x 57.2 x 20 mm, 2 mm floor, 2.4 mm walls |
| Lid | 82.8 x 57.2 x 2.4 mm |
| Internal cavity | 78.0 x 52.4 mm |
| Printed volume | Base 20.98 cm3, lid 9.97 cm3 |
| Fasteners | 4 x corner screws, M2.5 self-tapping (2.2 mm pilot holes) |
| Module mounting | 4 x standoffs, 6.5 mm OD, 4 mm high, 2.7 mm screw bore |

## Module specifications

| Item | Value |
|---|---|
| Module size | 69.6 x 45 mm |
| Module weight | 0.028 kg |
| PCB thickness | 1.20 +/- 0.12 mm |
| Connector | 260-pin SO-DIMM edge connector |
| Mounting holes | 4 x O3.2 mm at x = 11.20 / 54.40 mm, y = 4.41 / 36.00 mm (NVIDIA module drawing) |
| Drawing tolerances | .X +/- 0.25, .XX +/- 0.1, angle +/- 1 deg |

## Design summary

- **Base:** open-top tray with a 2 mm floor, four module standoffs placed from the NVIDIA mechanical drawing, four corner screw bosses, and a 66 x 9 mm opening on the connector edge.
- **Lid:** flat cover with five 46 x 2.4 mm ventilation slots over the module and four corner screw holes aligned with the base bosses.
- **Clearance:** 4.2 mm and 3.7 mm side clearance around the module, with about 14 mm of height above the PCB for a heatsink and fan.
- **Printing:** base open side up with support under the connector opening; lid flat. PETG or ABS, 0.2 mm layers, 3 perimeters.

## Image gallery

| | |
|---|---|
| ![Isometric, front right](docs/images/01_iso_front_right.png)<br>Isometric, front right | ![Isometric, front left](docs/images/02_iso_front_left.png)<br>Isometric, front left |
| ![Isometric, back right](docs/images/03_iso_back_right.png)<br>Isometric, back right | ![Isometric, back left](docs/images/04_iso_back_left.png)<br>Isometric, back left |
| ![Underside, isometric](docs/images/05_underside_iso.png)<br>Underside, isometric | ![Top view (vented lid)](docs/images/06_top_view.png)<br>Top view (vented lid) |
| ![Connector-edge view](docs/images/07_connector_edge_view.png)<br>Connector-edge view | ![Rear view](docs/images/08_rear_view.png)<br>Rear view |
| ![Left view](docs/images/09_left_view.png)<br>Left view | ![Right view](docs/images/10_right_view.png)<br>Right view |
| ![Interior, isometric (lid removed)](docs/images/11_interior_iso.png)<br>Interior, isometric (lid removed) | ![Interior plan (lid removed)](docs/images/12_interior_plan.png)<br>Interior plan (lid removed) |

## Files

| File | Description |
|---|---|
| `cad/Jetson_Orin_NX_Case.f3d` | Editable Autodesk Fusion design |
| `cad/Jetson_Orin_NX_Case.step` | Full assembly, STEP |
| `print/Orin_NX_Case_Base.stl` | Base, print-ready STL |
| `print/Orin_NX_Case_Lid.stl` | Lid, print-ready STL |
| `drawings/Orin_NX_Case_Base_Plan.dxf` | Base 2D plan, DXF |
| `drawings/Orin_NX_Case_Lid_Plan.dxf` | Lid 2D plan, DXF |
| `docs/images/` | Renders from multiple angles |
